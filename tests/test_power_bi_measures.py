"""The report's DAX formulas, from invented purchases to the value on the page.

Purchases -> the project's dbt SQL -> Gold tables -> the 235 published formulas,
in an Analysis Services engine started for these tests. Power BI Desktop is never
opened. The tests that read the Power BI project are skipped when it is absent.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import subprocess
from dataclasses import replace
from pathlib import Path
from typing import Any, Iterable

import pytest

from support import dax
from support.mini_dbt import ROOT, DuckDBEngine, Project
from support.shop import (
    END, INDICATORS, MONDAY, PRIOR_START, START, STORES, TICKETS, Selection, expected, return_order,
    seed_shop, shop_lines,
)

PBIP = ROOT / "powerbi" / "rapport" / "projet"
MODEL = PBIP / "Walmart_Streaming_Flow.SemanticModel" / "definition" / "tables"
PAGES = PBIP / "Walmart_Streaming_Flow.Report" / "definition" / "pages"
EXPORT = ROOT / "powerbi" / "rapport" / "site" / "exporter-donnees.ps1"
needs_pbip = pytest.mark.skipif(not MODEL.is_dir(), reason="projet PBIP absent de cette copie")
PERIOD = {"start": START, "end": END}
SELECTIONS = {
    "network": Selection(**PERIOD),
    "all dates": Selection(),
    "province": Selection(**PERIOD, province="Ontario"),
    "store": Selection(**PERIOD, store="Laval"),
    "online": Selection(**PERIOD, channel="En ligne"),
    "in store": Selection(**PERIOD, channel="En magasin"),
    "category": Selection(**PERIOD, category="Jouets"),
    "province and category": Selection(**PERIOD, province="Québec", category="Épicerie"),
    "three filters": Selection(**PERIOD, province="Québec", channel="En magasin", category="Épicerie"),
    "one week": Selection(start=dt.date(2026, 10, 5), end=END),
}


# ---------------------------------------------------------------------------
# One network, one engine
# ---------------------------------------------------------------------------

@pytest.fixture(scope="module")
def purchases():
    return {"monday": shop_lines(), "tuesday": return_order(shop_lines(), 4201)}


@pytest.fixture(scope="module")
def gold(purchases, tmp_path_factory):
    """Gold before and after the return, built from the source lines by the project's SQL."""
    projects = {}
    for day, lines in purchases.items():
        project = Project(DuckDBEngine())
        seed_shop(project, lines, tmp_path_factory.mktemp(day))
        project.build_silver()
        project.build_gold()
        projects[day] = project
    yield projects
    for project in projects.values():
        project.engine.close()


class Report:
    """Two models with the published formulas: before and after the return."""

    def __init__(self, engine: dax.DaxEngine, projects: dict[str, Project]) -> None:
        self.engine, published = engine, dax.published_measures()
        self.tables = {
            day: {name: project.engine.query(f"SELECT * FROM {project.relation(name)}") for name in dax.TABLES}
            for day, project in projects.items()
        }
        engine.load("monday", self.tables["monday"], published)
        engine.load("tuesday", self.tables["tuesday"], published)

    def values(self, model: str, measures: Iterable[str], selection: Selection) -> dict[str, Any]:
        return self.engine.values(model, measures, *selection.dax())

    def indicators(self, model: str, selection: Selection) -> dict[str, Any]:
        values = self.values(model, INDICATORS.values(), selection)
        return {name: values[measure] for name, measure in INDICATORS.items()}


@pytest.fixture(scope="module")
def report(gold, tmp_path_factory):
    engine = dax.DaxEngine(tmp_path_factory.mktemp("dax"))
    try:
        yield Report(engine, gold)
    finally:
        engine.close()


def gold_indicators(project: Project, selection: Selection) -> dict[str, Any]:
    """The same indicators, straight from the Gold tables."""
    joins = " ".join(
        f"LEFT JOIN {project.relation(table)} AS {table} ON fact_orders.{key} = {table}.{key}"
        for key, table in dax.RELATIONSHIPS.items()
    )
    (row,) = project.engine.query(f"""
        SELECT SUM(net_sales_amount) AS net, COUNT(DISTINCT order_id) AS placed,
            COUNT(DISTINCT CASE WHEN net_sales_amount > 0 THEN order_id END) AS paid,
            SUM(CASE WHEN net_sales_amount > 0 THEN quantity ELSE 0 END) AS units,
            SUM(returned_amount) AS returned,
            COUNT(DISTINCT CASE WHEN net_sales_amount > 0 THEN fact_orders.customer_id END) AS buyers
        FROM {project.relation('fact_orders')} AS fact_orders {joins} WHERE {selection.sql()}""")
    if not row["placed"]:
        return dict.fromkeys(INDICATORS)
    total = row["net"] + row["returned"]
    return {
        **row, "basket": row["net"] / row["paid"] if row["paid"] else None,
        "rate": row["returned"] / total if total else None,
    }


def plain(value: Any) -> Any:
    """A sentence with ordinary spaces."""
    return re.sub(r"[\u00a0\u202f]", " ", value) if isinstance(value, str) else value


def differences(found: dict[str, Any], wanted: dict[str, Any]) -> dict[str, tuple[Any, Any]]:
    """Compared before any formatting; blank and zero are not the same thing."""
    def same(a: Any, b: Any) -> bool:
        if a is None or b is None or isinstance(a, str):
            return a == b
        return abs(float(a) - float(b)) < 1e-6

    return {name: (found[name], wanted[name]) for name in wanted if not same(found[name], wanted[name])}


# ---------------------------------------------------------------------------
# The indicators
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("name", SELECTIONS)
def test_indicators_match_the_source_lines(name, purchases, gold, report):
    selection = SELECTIONS[name]
    wanted = expected(purchases["monday"], selection)
    assert wanted["paid"] > 5 and wanted["returned"] > 0  # something to compare
    assert differences(gold_indicators(gold["monday"], selection), wanted) == {}
    assert differences(report.indicators("monday", selection), wanted) == {}


def test_a_table_by_store_shows_the_figures_of_each_store(purchases, report):
    columns = ", ".join(f'"{name}", [{measure}]' for name, measure in INDICATORS.items())
    rows = report.engine.query(
        "monday",
        f"EVALUATE CALCULATETABLE ( SUMMARIZECOLUMNS ( dim_store[store_name], {columns} ), "
        f"{SELECTIONS['network'].dax()[0]} )"
    )[0]
    shown = {row[0].removeprefix("Walmart Supercentre "): dict(zip(INDICATORS, row[1:])) for row in rows}
    cities = [city for group in STORES.values() for city in group]
    assert sorted(shown) == sorted(cities)
    for city in cities:
        assert differences(shown[city], expected(purchases["monday"], Selection(**PERIOD, store=city))) == {}


def test_orders_are_counted_once_even_when_categories_overlap(purchases, report):
    network = report.indicators("monday", SELECTIONS["network"])
    split = [report.indicators("monday", Selection(**PERIOD, category=name))
             for name in sorted({line.category for line in purchases["monday"]})]
    assert sum(part["net"] for part in split) == pytest.approx(network["net"])
    assert sum(part["paid"] for part in split) > network["paid"]


@pytest.mark.parametrize("name", [name for name in SELECTIONS if name not in ("all dates", "one week")])
def test_the_gap_is_split_between_orders_and_basket(name, purchases, report):
    selection = SELECTIONS[name]
    now = expected(purchases["monday"], selection)
    before = expected(purchases["monday"], replace(
        selection, start=PRIOR_START, end=START - dt.timedelta(days=1)))
    values = report.values(
        "monday", ["CA net période précédente", "Commandes payées période précédente", "Écart CA", "Écart CA %",
         "Effet volume", "Effet panier"], selection)
    gap = now["net"] - before["net"]
    volume = (now["paid"] - before["paid"]) * before["basket"]
    assert differences(values, {
        "CA net période précédente": before["net"], "Commandes payées période précédente": before["paid"],
        "Écart CA": gap, "Écart CA %": gap / before["net"], "Effet volume": volume, "Effet panier": gap - volume,
    }) == {}


# ---------------------------------------------------------------------------
# The 42 $ ticket
# ---------------------------------------------------------------------------

PAID = {"net": 42, "placed": 1, "paid": 1, "units": 4, "basket": 42, "returned": 0, "rate": 0, "buyers": 1}
NOT_PAID = {"net": 0, "placed": 1, "paid": 0, "units": 0, "basket": None, "returned": 0, "rate": None, "buyers": 0}
RETURNED = {**NOT_PAID, "returned": 42, "rate": 1}
TICKET_FIGURES = {
    4201: PAID,
    4202: RETURNED,
    4203: NOT_PAID,  # pending
    4204: NOT_PAID,  # cancelled
    4205: NOT_PAID,  # paid, but the order is inactive
    4206: {**PAID, "net": 29.06, "units": 2, "basket": 29.06},  # the first of the three lines is inactive
}


@pytest.mark.parametrize("order", TICKETS)
def test_the_three_lines_of_the_ticket(order, purchases, gold, report):
    selection, wanted = Selection(orders=(order,)), TICKET_FIGURES[order]
    assert differences(expected(purchases["monday"], selection), wanted) == {}
    assert differences(gold_indicators(gold["monday"], selection), wanted) == {}
    assert differences(report.indicators("monday", selection), wanted) == {}


def test_a_return_replaces_the_sale_on_the_day_of_purchase(report):
    ticket = Selection(start=MONDAY.date(), end=MONDAY.date(), orders=(4201,))
    next_day = replace(ticket, start=MONDAY.date() + dt.timedelta(days=1), end=MONDAY.date() + dt.timedelta(days=1))
    network = SELECTIONS["network"]
    before, after = report.indicators("monday", ticket), report.indicators("tuesday", ticket)
    before_network, after_network = report.indicators("monday", network), report.indicators("tuesday", network)

    assert (before["net"], before["returned"]) == (42, 0)
    assert (after["net"], after["returned"], after["placed"], after["paid"]) == (0, 42, 1, 0)
    # 42 $ leave the net once: they are not taken away again as a return.
    assert after_network["net"] == pytest.approx(before_network["net"] - 42)
    assert after_network["returned"] == pytest.approx(before_network["returned"] + 42)
    assert after_network["placed"] == before_network["placed"]
    assert after_network["paid"] == before_network["paid"] - 1
    # Nothing is dated from the day the return was seen.
    assert set(report.indicators("tuesday", next_day).values()) == {None}


# ---------------------------------------------------------------------------
# Missing values, dates and the list of measures
# ---------------------------------------------------------------------------

def order_of(purchases, status: str, start: dt.date, online: bool | None = None) -> int:
    """A plain order of the week that starts on ``start``, away from the 42 $ tickets."""
    week = Selection(start=start, end=start + dt.timedelta(days=6))
    orders: dict[int, list] = {}
    for line in purchases["monday"]:
        orders.setdefault(line.order_id, []).append(line)
    return next(
        number for number, lines in orders.items()
        if number not in TICKETS and week.keeps(lines[0]) and lines[0].status == status
        and all(line.order_active == line.line_active == "Y" for line in lines)
        and (online is None or (lines[0].payment == "Online") == online)
    )


WEEK, WEEK_BEFORE = dt.date(2026, 10, 5), dt.date(2026, 9, 28)
SITUATIONS = {
    # orders in the selection -> measure -> value or sentence
    "sales now, none before": ([("Completed", WEEK)], {
        "Évolution commandes": "▲ +1 commande",
        "Évolution panier": "Aucune vente avant",
        "Détail effet commandes": "Aucune vente avant",
        "Détail magasins en recul": "Aucune vente avant",
        "Message effets canal": "Aucun canal n’a de ventes sur les deux périodes",
        "Détail annulations en ligne": "Aucune commande en ligne",
    }),
    "sales before, none now": ([("Completed", WEEK_BEFORE)], {
        "Évolution commandes": "▼ −1 commande (−100,0 %)",
        "Détail effet commandes": "Aucune vente sur la période",
        "Détail effet panier": "Aucune vente sur la période",
        "Évolution part en ligne": "Aucune vente sur la période",
    }),
    "an order, never paid": ([("Returned", WEEK), ("Completed", WEEK_BEFORE)], {
        "CA net": 0,
        "Commandes passées": 1,
        "Commandes payées": 0,
        "Articles vendus": 0,
        "Clients acheteurs": 0,
        "Panier moyen": None,
        "Message fréquence": "Aucune vente pour cette sélection",
    }),
    "no order at all": ([], {
        "CA net": None,
        "Commandes payées": None,
        "Évolution commandes": "",
        "Portée comparaison": "Aucune vente pour cette sélection. Élargissez la période ou retirez un filtre.",
    }),
}


@pytest.mark.parametrize("name", SITUATIONS)
def test_a_sentence_says_why_a_value_is_missing(name, purchases, report):
    wanted, measures = SITUATIONS[name]
    orders = [order_of(purchases, status, start, online=False) for status, start in wanted] or [-1]
    selection = Selection(start=WEEK, end=END, orders=tuple(orders))
    shown = {key: plain(value) for key, value in report.values("monday", measures, selection).items()}
    assert shown == measures


def test_every_measure_is_written_once_and_runs_everywhere(report):
    """The three files hold the 235 measures between them. None fails on an everyday selection."""
    parts = [dax.read_measures(dax.BASE), dax.read_measures(dax.TEXTS), dax.alert_formulas()[0]]
    published = dax.published_measures()
    assert [len(part) for part in parts] == [66, 105, 64] and len(published) == 235
    for key, selection in SELECTIONS.items():
        values = report.values("monday", published, selection)
        assert len(values) == 235, key
        broken = {name: value for name, value in values.items()
                  if isinstance(value, str) and re.search(r"\b(nan|infinity|blank)\b|∞", value, re.I)}
        assert not broken, key


def test_the_dates_of_the_refresh_panel(purchases, report):
    """Three dates that no filter moves: Gold read by the report, last Gold batch, last order."""
    batch = max(row["processed_at"] for row in report.tables["monday"]["fact_orders"])
    order = max(line.when for line in purchases["monday"])
    wanted = {
        "Modèle actualisé": f"{dax.REFRESHED:%d/%m/%Y à %H:%M} UTC",
        "Dernier lot Gold": f"{batch:%d/%m/%Y à %H:%M} UTC",
        "Dernière commande reçue": f"{order:%d/%m/%Y à %H:%M}",
        "Fraîcheur accueil": f"Données actualisées le {dax.REFRESHED:%d/%m/%Y à %H:%M} UTC. "
                             f"Dernière commande : {order:%d/%m/%Y à %H:%M}.",
    }
    assert len(set(wanted.values())) == 4  # otherwise a mix-up would go unseen
    for selection in (SELECTIONS["network"], SELECTIONS["three filters"], Selection(orders=(-1,))):
        shown = report.values("monday", wanted, selection)
        assert {name: plain(value) for name, value in shown.items()} == wanted


# ---------------------------------------------------------------------------
# One registration and one sale, months after the others
# ---------------------------------------------------------------------------

LATE = dt.datetime(2026, 12, 28, 9, 30)
NEWCOMER = 9100  # registered, has not bought anything
WINDOWS = {
    "with earlier sales": Selection(start=dt.date(2026, 10, 12), end=dt.date(2026, 12, 31)),
    "without any other sale": Selection(start=dt.date(2026, 10, 19), end=dt.date(2026, 12, 31)),
}


@pytest.fixture(scope="module")
def late_sale(purchases, report, tmp_path_factory):
    """The network of Monday, then one client registers and Camille pays 42 $ in the store."""
    ticket = [line for line in purchases["monday"] if line.order_id == 4201]
    sale = [replace(line, order_item_id=90_001 + number, order_id=NEWCOMER, when=LATE, payment="Debit Card")
            for number, line in enumerate(ticket)]
    project = Project(DuckDBEngine())
    seed_shop(project, purchases["monday"] + sale, tmp_path_factory.mktemp("december"),
              registered={NEWCOMER: f"{LATE:%Y-%m-%d} 09:29:00"})
    project.build_silver()
    project.build_gold()
    tables = {name: project.engine.query(f"SELECT * FROM {project.relation(name)}") for name in dax.TABLES}
    project.engine.close()
    report.engine.load("december", tables, dax.published_measures(),
                       {"Region": 'dim_store[store_province] = "Québec"'})
    return purchases["monday"] + sale


@pytest.mark.parametrize("window", WINDOWS)
def test_a_sale_and_a_registration_move_each_card_by_one(window, purchases, report, late_sale):
    """Same dates and same filters before and after: the difference is the sale, to the cent."""
    selection = WINDOWS[window]
    before, after = (report.indicators(model, selection) for model in ("monday", "december"))
    for lines, found in ((purchases["monday"], before), (late_sale, after)):
        assert not differences(found, expected(lines, selection))
    gained = {name: round(float(after[name] or 0) - float(before[name] or 0), 2) for name in ("placed", "paid", "net")}
    assert gained == {"placed": 1, "paid": 1, "net": 42.00}
    registered = [report.values(model, ["Clients inscrits"], selection)["Clients inscrits"]
                  for model in ("monday", "december")]
    assert registered[1] - registered[0] == 1  # the newcomer, who is not among the buyers


def test_a_late_sale_leaves_the_reference_period_alone(report, late_sale):
    """Two months without a sale are not two complete months, and the opening figures stay the same."""
    names = [*INDICATORS.values(), "Clients inscrits", "Fin du dernier mois complet", "Titre dernier mois"]
    before, after = (report.values(model, names, SELECTIONS["network"]) for model in ("monday", "december"))
    assert before == after
    assert str(after["Fin du dernier mois complet"]).startswith("2026-09-30")


def test_registrations_are_shown_for_the_whole_network_only(report, late_sale):
    """A registration belongs to no store. A regional manager must not read the total of the network."""
    names = ["Clients inscrits", "Détail inscrits"]
    selection = WINDOWS["without any other sale"]
    total = report.values("december", names, selection)
    assert total["Clients inscrits"] > 1 and plain(total["Détail inscrits"]) == "+1 sur la période"
    filtered = report.values("december", names, replace(selection, store="Laval"))
    assert filtered == {"Clients inscrits": total["Clients inscrits"], "Détail inscrits": "Réseau entier, hors filtres"}
    ((shown, detail),) = report.engine.query("december", f"""EVALUATE CALCULATETABLE (
        ROW ( "a", [Clients inscrits], "b", [Détail inscrits] ), {", ".join(selection.dax())} )""",
        "Region", "personne@exemple.test")[0]
    assert shown is None and detail == "Réservé à la vue réseau"


# ---------------------------------------------------------------------------
# From the report to the web export
# ---------------------------------------------------------------------------

def test_the_web_export_reads_the_same_figures(purchases, report, tmp_path):
    """The real export script, on six of the 285 selections."""
    run = subprocess.run(
        ["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(EXPORT),
         "-Sortie", str(tmp_path), "-PidPbi", str(os.getpid()), "-Lots", "48", "-Lot", "0"],
        capture_output=True, timeout=120, creationflags=subprocess.CREATE_NO_WINDOW,
    )
    assert run.returncode == 0, run.stderr.decode("utf-8", "replace")
    names = json.loads(EXPORT.with_name("mesures.json").read_text(encoding="utf-8"))
    lines = (tmp_path / "export-0.jsonl").read_text(encoding="utf-8").splitlines()
    assert len(lines) == 6
    for line in map(json.loads, lines):
        kind, place, channel, category = line["t"]
        store = place.removeprefix("Walmart Supercentre ") if kind == "F" else None
        wanted = expected(purchases["monday"], Selection(
            **PERIOD, province=place if kind == "R" else None, store=store, channel=channel, category=category))
        shown = dict(zip(names["reseau" if kind == "R" else "fiche"], line["r"][0][0]))
        prefix = "" if kind == "R" else "Fiche "
        labels = {"net": "CA net", "basket": "Panier moyen", "rate": "Taux de retour en valeur", "paid": "Commandes payées"}
        if kind == "F":
            labels = {"net": "CA net", "basket": "panier moyen", "rate": "taux de retour", "paid": "commandes"}
        for name, label in labels.items():
            # The script rounds to five decimals: enough for cents, before any display rounding.
            assert shown[prefix + label] == pytest.approx(float(wanted[name]), abs=1e-5), (line["t"], label)


# ---------------------------------------------------------------------------
# The files of the Power BI project
# ---------------------------------------------------------------------------

def without_blanks(text: str) -> str:
    """The formula alone: no comment, no layout."""
    text = re.sub(r'("(?:[^"]|"")*")|//[^\n]*', lambda found: found[1] or "", text)
    return re.sub(r"\s+", "", text)


@needs_pbip
def test_the_model_holds_the_published_formulas():
    text = (MODEL / "fact_orders.tmdl").read_text(encoding="utf-8-sig")
    blocks = re.findall(
        r"^\tmeasure ('(?:[^']|'')+'|[^\s=]+) = ?(.*?)(?=^\t\t(?:formatString|displayFolder|lineageTag|description)|^\t\S|\Z)",
        text, re.M | re.S)
    model = {name.strip("'").replace("''", "'"): without_blanks(body.replace("```", "")) for name, body in blocks}
    published = {name: without_blanks(body) for name, body in dax.published_measures().items()}
    assert len(model) == 235
    assert model == published
    for name, table in dax.alert_formulas()[1].items():
        text = (MODEL / f"{name}.tmdl").read_text(encoding="utf-8-sig")
        (expression,) = re.findall(r"^\t\tsource = (.+)$", text, re.M)
        assert without_blanks(expression) == without_blanks(table["partitions"][0]["source"]["expression"]), name
    assert sorted(path.stem for path in MODEL.glob("*.tmdl")) == sorted([*dax.TABLES, *dax.alert_formulas()[1]])


@needs_pbip
def test_the_model_reads_the_columns_built_by_dbt(report):
    for name, rows in report.tables["monday"].items():
        text = (MODEL / f"{name}.tmdl").read_text(encoding="utf-8-sig")
        columns = {column.strip("'") for column in re.findall(r"^\tcolumn ('[^']+'|\S+)", text, re.M)}
        # Only the date of the refresh is added on the way. Unused columns are left in Gold.
        assert columns - set(rows[0]) == ({"actualise_le_utc"} if name == "fact_orders" else set()), name
        if name in ("dim_customer", "dim_employee"):
            assert not [column for column in columns if re.search("name|email|phone|salary", column)], name
        chosen = re.search(r"Table\.SelectColumns\(\w+, \{(.+?)\}\)", text)
        wanted = set(re.findall(r'"(\w+)"', chosen[1])) if chosen else set(rows[0])
        assert columns - {"actualise_le_utc"} == wanted, name


@needs_pbip
def test_the_model_keeps_its_seven_relationships():
    text = (MODEL.parent / "relationships.tmdl").read_text(encoding="utf-8-sig")
    links = re.findall(r"fromColumn: (\S+)\s+toColumn: (\S+)", text)
    assert sorted(links) == sorted(
        (f"fact_orders.{column}", f"{table}.{column}") for column, table in dax.RELATIONSHIPS.items())
    assert len(links) == 7 and "isActive: false" not in text and "bothDirections" not in text


@needs_pbip
def test_the_seven_pages_only_use_known_fields(report):
    order = json.loads((PAGES / "pages.json").read_text(encoding="utf-8-sig"))["pageOrder"]
    names, measures, columns = [], set(), set()

    def walk(node: Any) -> None:
        if isinstance(node, list):
            for item in node:
                walk(item)
        elif isinstance(node, dict):
            field = node.get("Column") or {}
            source = field.get("Expression", {}).get("SourceRef", {}).get("Entity", "")
            if source.startswith(("dim_", "fact_", "param_")):
                columns.add((source, field["Property"]))
            if "Property" in (node.get("Measure") or {}):
                measures.add(node["Measure"]["Property"])
            for item in node.values():
                walk(item)

    for page in order:
        names.append(json.loads((PAGES / page / "page.json").read_text(encoding="utf-8-sig"))["displayName"])
        for visual in sorted((PAGES / page / "visuals").glob("*/visual.json")):
            walk(json.loads(visual.read_text(encoding="utf-8-sig")))
    assert names == ["Accueil", "Ventes", "Écarts", "Magasins", "Produits", "Clients et horaires", "Alertes"]
    assert len(measures) > 150 and measures <= set(dax.published_measures())
    known = {(table, column) for table, rows in report.tables["monday"].items() for column in rows[0]}
    known |= {(name, column["name"]) for name, table in dax.alert_formulas()[1].items() for column in table["columns"]}
    assert columns <= known
    assert not {column for table, column in columns if table in ("dim_customer", "dim_employee")}


@needs_pbip
def test_the_shared_project_holds_no_real_account_server_or_data():
    """The project is public. The accounts, the workspace address and the data are not."""
    files = [path for path in PBIP.rglob("*") if path.is_file()]
    assert len(files) > 200
    assert not [path.name for path in files if path.suffix in (".abf", ".pbix") or path.name == "localSettings.json"]
    accounts, servers, warehouses = set(), set(), set()
    for path in files:
        if path.suffix in (".png", ".jpg"):
            continue
        text = path.read_text(encoding="utf-8-sig")
        accounts |= set(re.findall(r"[\w.+-]+@[\w-]+\.\w{2,}", text))
        servers |= set(re.findall(r"[\w.-]*databricks[\w.-]*\.(?:com|net|test)", text))
        warehouses |= set(re.findall(r"/warehouses/([\w-]+)", text))
    assert accounts == {"direction@exemple.test", "quebec@exemple.test", "lebourgneuf@exemple.test"}
    assert (servers, warehouses) == ({"hote-databricks.exemple.test"}, {"a-renseigner"})
