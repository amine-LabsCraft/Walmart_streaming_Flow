"""The Alertes page: its rule, its settings, and what each reader may see.

The rule exists twice. The DAX formulas of ``sept-pages/mesures-alertes.dax`` run
here on invented purchases, the script of the web page on its own export. Both are
compared with a third version, written below in plain Python.

Roles and accounts are invented, except for the three rules written in the shared
Power BI project, whose accounts are fictitious too. The real accounts stay in a
private copy of the report. They were simulated in Power BI Desktop, not here.
"""

from __future__ import annotations

import datetime as dt
import json
import re
import shutil
import subprocess
from pathlib import Path
from typing import Any

import pytest

from support import dax
from support.mini_dbt import ROOT, DuckDBEngine, Project
from support.shop import END, PRIOR_START, START, STORES, Selection, expected, seed_shop, shop_lines
from test_web_report import DATA, NETWORK, ONCE_WRONG, PAGE, REPORT, SITE, shown

PROJECT = REPORT / "v2" / "projet" / "Walmart_Streaming_Flow_V2.SemanticModel" / "definition"
DEFAULT = (30, 20, 5)
SETTINGS = [DEFAULT, (45, 20, 5), (25, 10, 3), (50, 5, 10.5), (99, 98, 0)]
CRITICAL, WATCH, CALM, UNKNOWN = 1, 2, 3, 4
CITIES = [city for group in STORES.values() for city in group]
PERIOD = Selection(start=START, end=END)

# now, before, return rate -> status with the default settings
LIMITS = [
    (699, 1000, 0.06, CRITICAL), (700, 1000, 0.05, WATCH), (800, 1000, 0, WATCH), (801, 1000, 0.05, CALM),
    (1125, 1000, 0.056, WATCH), (500, None, 0.06, WATCH), (500, None, 0.02, UNKNOWN), (500, 0, 0, UNKNOWN),
    (None, 1000, None, CRITICAL), (None, None, None, UNKNOWN), (2.87, 4.10, 0, WATCH), (2.96, 3.70, 0, WATCH),
    (690, 1000, 0.09, CRITICAL), (1000, 1000, 0.1 + 0.2 - 0.25, CALM), (2000, 1000, 0, CALM),
]


def status(now: Any, before: Any, rate: Any, settings: tuple[float, float, float] = DEFAULT) -> int | None:
    """Critical above the first limit, to watch from the second one, or when returns exceed the third."""
    critical, watch, returns = settings
    if critical <= watch:
        return None
    change = round((float(now or 0) - float(before)) / float(before), 10) if before and before > 0 else None
    if change is not None and change < -critical / 100:
        return CRITICAL
    if change is not None and change <= -watch / 100:
        return WATCH
    if rate is not None and round(float(rate), 10) > returns / 100:
        return WATCH
    return UNKNOWN if change is None else CALM


# ---------------------------------------------------------------------------
# DAX formulas, invented network
# ---------------------------------------------------------------------------

HOLDERS = {"Region": "quebec@exemple.test", "Store": "laval@exemple.test", "Network": "direction@exemple.test"}
SEES = {"Region": '[store_province] = "Québec"', "Store": '[store_name] = "Walmart Supercentre Laval"',
        "Network": "[store_id] > 0"}
# The rules as they are written in the project, with the account each one expects.
PUBLISHED = {
    path.stem: re.search(r"^\ttablePermission dim_store = (.+)$", path.read_text(encoding="utf-8-sig"), re.M)[1]
    for path in PROJECT.glob("roles/*.tmdl")
}


@pytest.fixture(scope="module")
def purchases():
    return shop_lines()


@pytest.fixture(scope="module")
def engine(purchases, tmp_path_factory):
    project = Project(DuckDBEngine())
    seed_shop(project, purchases, tmp_path_factory.mktemp("bronze"))
    project.build_silver()
    project.build_gold()
    tables = {name: project.engine.query(f"SELECT * FROM {project.relation(name)}") for name in dax.TABLES}
    project.engine.close()
    roles = {
        role: f'VAR Holder = "{account}" RETURN LOWER ( TRIM ( USERPRINCIPALNAME () ) ) = Holder && dim_store{SEES[role]}'
        for role, account in HOLDERS.items()
    }
    running = dax.DaxEngine(tmp_path_factory.mktemp("dax"))
    try:
        running.load("alerts", tables, dax.published_measures(), {**roles, **PUBLISHED})
        yield running
    finally:
        running.close()


def limits(settings: tuple[float, float, float]) -> list[str]:
    columns = ("param_seuil_critique[baisse_critique]", "param_seuil_surveillance[baisse_surveillance]",
               "param_seuil_retours[taux_retours]")
    return [f"TREATAS ( {{ {value} }}, {column} )" for value, column in zip(settings, columns)]


def test_the_file_describes_the_whole_page():
    formulas, settings = dax.alert_formulas()
    elsewhere = {**dax.read_measures(dax.BASE), **dax.read_measures(dax.TEXTS)}
    assert len(formulas) == 63 and not formulas.keys() & elsewhere.keys()
    # The rest of the report uses the page, and the page uses the rest: nothing is left undefined.
    known = formulas.keys() | elsewhere.keys()
    for name, text in {**elsewhere, **formulas}.items():
        code = re.sub(r"//[^\n]*|\"[^\"]*\"", "", text)
        used = {used for used in re.findall(r"(?<![\w'\])])\[([^\]\[]+)\]", code) if not used.startswith("@")}
        assert used - known <= {"Value"}, name  # "@..." and "Value" are columns a formula makes for itself
    assert sorted(settings) == ["param_affichage", "param_seuil_critique", "param_seuil_retours",
                                "param_seuil_surveillance"]


def test_every_formula_runs(engine):
    formulas, _ = dax.alert_formulas()
    for filters in (PERIOD.dax(), Selection(start=START, end=END, store="Laval").dax(), ["dim_store[store_id] = -1"]):
        assert len(engine.values("alerts", formulas, *filters)) == len(formulas)


@pytest.mark.parametrize("settings", SETTINGS, ids=str)
def test_each_store_gets_the_status_of_the_rule(settings, purchases, engine):
    wanted, falls = {}, {}
    for city in CITIES:
        now = expected(purchases, Selection(start=START, end=END, store=city))
        before = expected(purchases, Selection(start=PRIOR_START, end=START - dt.timedelta(days=1), store=city))["net"]
        wanted[city] = status(now["net"], before, now["rate"], settings)
        falls[city] = max(0.0, float(before - now["net"]))
    filters = ", ".join([*PERIOD.dax(), *limits(settings)])
    rows, (totals,) = engine.query("alerts", f"""
        EVALUATE CALCULATETABLE ( ADDCOLUMNS ( VALUES ( dim_store[store_name] ), "n", [Alerte niveau], "r", [Alerte rang] ), {filters} )
        EVALUATE CALCULATETABLE ( ROW ( "c", [Alertes critiques], "w", [Alertes à surveiller], "s", [Alertes sans alerte],
            "n", [Alertes non comparables], "f", [Baisses de CA cumulées] ), {filters} )""")
    found = {name.removeprefix("Walmart Supercentre "): level for name, level, _ in rows}
    assert found == wanted
    counts = [sum(level == kind for level in wanted.values()) for kind in (CRITICAL, WATCH, CALM, UNKNOWN)]
    assert [value or 0 for value in totals[:4]] == counts and sum(counts) == 25
    alerts = [city for city in CITIES if wanted[city] in (CRITICAL, WATCH)]
    assert float(totals[4] or 0) == pytest.approx(sum(falls[city] for city in alerts), abs=0.01)
    ranks = {name.removeprefix("Walmart Supercentre "): rank for name, _, rank in rows if rank}
    order = sorted(alerts, key=lambda city: (wanted[city], -falls[city]))
    leading = [city for city in order if falls[city]]
    assert [ranks[city] for city in leading] == sorted(ranks[city] for city in leading)
    if settings == DEFAULT:  # otherwise the comparison above would prove little
        assert min(counts[:3]) > 0


def test_the_status_changes_exactly_at_the_limits(engine):
    """The published formula on chosen amounts. Overridden in the query only."""
    formulas, _ = dax.alert_formulas()
    columns = zip(*LIMITS)
    given = {
        name: "SWITCH ( SELECTEDVALUE ( dim_store[store_id] ), "
              + ", ".join(f"{store}, {dax.literal(value)}" for store, value in enumerate(values, start=1)) + " )"
        for name, values in zip(("CA net", "CA net période précédente", "Taux de retour en valeur"), columns)
    }
    names = ("Seuil critique", "Seuil surveillance", "Seuil retours", "Seuils valides", "Alerte niveau")
    define = "\n".join(f"MEASURE fact_orders[{name}] = {text}"
                       for name, text in {**given, **{name: formulas[name] for name in names}}.items())
    (rows,) = engine.query("alerts", f"DEFINE\n{define}\nEVALUATE CALCULATETABLE ( ADDCOLUMNS ( VALUES ( "
                                     f"dim_store[store_id] ), \"n\", [Alerte niveau] ), dim_store[store_id] <= {len(LIMITS)} )")
    assert dict(rows) == {store: wanted for store, (*_, wanted) in enumerate(LIMITS, start=1)}
    assert [status(*case) for *case, _ in LIMITS] == [wanted for *_, wanted in LIMITS]


@pytest.mark.parametrize("settings", [(20, 20, 5), (15, 20, 5)], ids=str)
def test_settings_that_contradict_each_other_are_refused(settings, engine):
    values = engine.values("alerts", ["Seuils message", "Alertes critiques", "Magasins en alerte", "Titre liste alertes"],
                           *PERIOD.dax(), *limits(settings))
    assert values["Seuils message"].startswith("Réglage impossible")
    assert (values["Alertes critiques"], values["Magasins en alerte"]) == (None, None)
    assert "magasins à examiner" not in values["Titre liste alertes"]


# ---------------------------------------------------------------------------
# Roles, invented accounts
# ---------------------------------------------------------------------------

def seen(engine: dax.DaxEngine, role: str = "", account: str = "") -> dict[str, Any]:
    """What a reader gets, then what the same reader gets while removing every filter."""
    period = PERIOD.dax()[0]
    names = ["Magasins visibles", "Alertes magasins suivis", "CA net", "Titre liste alertes", "Alerte détail magasin"]
    row = ", ".join(f'"v{i}", [{name}]' for i, name in enumerate(names))
    (values,), (escape,) = engine.query("alerts", f"""
        EVALUATE CALCULATETABLE ( ROW ( {row} ), {period} )
        EVALUATE ROW (
            "stores", COUNTROWS ( ALL ( dim_store ) ),
            "in sales", COUNTROWS ( CALCULATETABLE ( VALUES ( fact_orders[store_id] ), REMOVEFILTERS () ) ),
            "Toronto", CALCULATE ( [CA net], REMOVEFILTERS (), TREATAS ( {{ "Walmart Supercentre Toronto" }}, dim_store[store_name] ) )
        )""", role, account)
    return {**dict(zip(names, values)), "stores": escape[0] or 0, "in sales": escape[1] or 0, "Toronto": escape[2]}


def test_each_holder_sees_the_stores_of_the_role(purchases, engine):
    author = seen(engine)
    assert (author["Magasins visibles"], author["stores"]) == (25, 25)
    assert seen(engine, "Network", HOLDERS["Network"]) == author
    for role, cities in {"Region": STORES["Québec"], "Store": ["Laval"]}.items():
        reader = seen(engine, role, HOLDERS[role])
        net = sum(expected(purchases, Selection(start=START, end=END, store=city))["net"] for city in cities)
        assert reader["Magasins visibles"] == reader["Alertes magasins suivis"] == len(cities)
        assert float(reader["CA net"]) == pytest.approx(float(net), abs=0.01)
        assert (reader["stores"], reader["in sales"], reader["Toronto"]) == (len(cities), len(cities), None)
        assert seen(engine, role, HOLDERS[role].upper()) == reader  # accounts ignore the case


def test_a_role_shows_nothing_to_another_account(engine):
    for role in HOLDERS:
        others = [account for name, account in HOLDERS.items() if name != role] + ["personne@exemple.test"]
        for account in others:
            reader = seen(engine, role, account)
            assert reader == {
                "Magasins visibles": None, "Alertes magasins suivis": None, "CA net": None,
                "Titre liste alertes": "Aucun magasin visible", "Alerte détail magasin": "Aucun magasin à détailler",
                "stores": 0, "in sales": 0, "Toronto": None,
            }, (role, account)


def test_the_rules_of_the_project_filter_the_stores(engine):
    """Read in the shared project: the account and the place must both match."""
    accounts = {"Direction_Reseau": "direction@exemple.test", "Responsable_Quebec": "quebec@exemple.test",
                "Responsable_Lebourgneuf": "lebourgneuf@exemple.test"}
    assert PUBLISHED.keys() == accounts.keys()
    author = seen(engine)
    assert seen(engine, "Direction_Reseau", accounts["Direction_Reseau"]) == author
    assert seen(engine, "Responsable_Quebec", accounts["Responsable_Quebec"]) == seen(engine, "Region", HOLDERS["Region"])
    # The invented store number 4 is not in Québec: the number alone gives nothing.
    assert "[store_id] = 4 &&" in PUBLISHED["Responsable_Lebourgneuf"]
    assert seen(engine, "Responsable_Lebourgneuf", accounts["Responsable_Lebourgneuf"])["stores"] == 0
    for role, holder in accounts.items():
        for account in {*accounts.values(), "personne@exemple.test"} - {holder}:
            assert seen(engine, role, account)["stores"] == 0, (role, account)


# ---------------------------------------------------------------------------
# Web page
# ---------------------------------------------------------------------------

RUNNER = r"""
const fs = require('fs'), vm = require('vm'), [, , file] = process.argv, asked = JSON.parse(fs.readFileSync(0, 'utf8'));
const html = fs.readFileSync(file, 'utf8'), start = 'E = lireAdresse(); rendre(false);';
const data = html.match(/<script type="application\/json" id="donnees">([\s\S]*?)<\/script>/)[1];
const script = html.match(/<script>\n([\s\S]*)<\/script>/)[1].split(start);
if (script.length !== 2) throw new Error('first display of the page not found');
// The rule needs the data and the functions, not the display: stop just before the first drawing.
const none = { addEventListener() {}, getContext: () => ({}) }, document = { ...none, getElementById: () => ({ textContent: data }), querySelector: () => none, querySelectorAll: () => [], createElement: () => none };
const page = vm.createContext({ document, innerWidth: 1440, addEventListener() {} });
vm.runInContext(script[0] + `
;globalThis.read = (key, [critique, surveillance, retours], rows) => { seuils = { critique, surveillance, retours };
  return alMagasins(rows ? { st: rows, sw: rows.map(() => []) } : D.R[key]).map(x => [x.m, x.niveau, x.baisse]); };`, page, { timeout: 20000 });
process.stdout.write(JSON.stringify(asked.map(([key, limits, rows]) => page.read(key, limits, rows))));
"""


def run_page(tmp_path: Path, asked: list[Any]) -> list[list[list[Any]]]:
    """Run the script of the delivered page, without a browser."""
    node = shutil.which("node")
    if not node:
        pytest.skip("Node.js absent")
    runner = tmp_path / "run.cjs"
    runner.write_text(RUNNER, encoding="utf-8")
    result = subprocess.run([node, str(runner), str(PAGE)], input=json.dumps(asked).encode(), capture_output=True, timeout=30)
    assert result.returncode == 0, result.stderr.decode("utf-8", "replace")[-800:]
    return json.loads(result.stdout)


def web_status(row: list[Any], settings: tuple[float, float, float]) -> int:
    _, now, gap, _, _, _, rate = row
    return status(now, None if gap is None else round((now or 0) - gap, 2), rate, settings) or 0


def test_the_web_page_applies_the_same_rule(tmp_path):
    asked = [[f"{p}{c}0", settings] for p in range(10) for c in range(3) for settings in [*SETTINGS, (20, 20, 5)]]
    for (key, settings), stores in zip(asked, run_page(tmp_path, asked)):
        rows = {row[0]: row for row in NETWORK[key]["st"]}
        assert {store: level for store, level, _ in stores} == {m: web_status(row, settings) for m, row in rows.items()}
        order = [(level, -fall) for _, level, fall in stores]
        assert order == sorted(order), (key, settings)


def test_the_web_page_changes_status_exactly_at_the_limits(tmp_path):
    rows = [[store, now, None if before is None else (now or 0) - before, None, 1, 1, rate]
            for store, (now, before, rate, _) in enumerate(LIMITS)]
    (stores,) = run_page(tmp_path, [["000", DEFAULT, rows]])
    assert {store: level for store, level, _ in stores} == {i: case[-1] for i, case in enumerate(LIMITS)}


def test_the_reference_figures_of_the_presentation(tmp_path):
    network, quebec = run_page(tmp_path, [["000", DEFAULT], ["700", DEFAULT]])
    for stores, counts, fall in ((network, (4, 5, 16), 15916.93), (quebec, (1, 1, 5), 4748.10)):
        assert tuple(sum(level == kind for _, level, _ in stores) for kind in (1, 2, 3)) == counts
        assert sum(x for _, level, x in stores if level < 3) == pytest.approx(fall, abs=0.01)
    assert [DATA["mag"][store][0] for store, *_ in network[:2]] == ["Québec Lebourgneuf", "Ottawa Merivale"]


def test_the_24_selections_once_wrong_now_give_the_right_reason():
    selections = sorted(set(" ".join(ONCE_WRONG.values()).split()))
    assert len(selections) == 24
    for selection in selections:
        now = shown(NETWORK[selection])
        assert "indisponible" not in now["Évolution commandes"] + now["Détail effet commandes"] + now["Message effets canal"]
        assert not re.search(r"de 0.\$", now["Message catégorie contrastée"])
        if selection[1] != "1":  # "in store" really leaves the online channel out
            assert "retenu" not in now["Détail annulations en ligne"] + now["Évolution part en ligne"]


def test_the_page_holds_the_export_and_nothing_private():
    text = PAGE.read_text(encoding="utf-8")
    assert json.loads(re.search(r'<script type="application/json" id="donnees">(.*?)</script>', text, re.S)[1]) == DATA
    for pattern in (r"[\w.+-]+@[\w-]+\.\w{2,}", r"databricks\.(com|net)", r"/warehouses/", r"USERPRINCIPALNAME",
                    r"customer_|employee_|salary|salaire", r"[A-Z]:\\Users", r"\bfetch\(|XMLHttpRequest|sendBeacon"):
        assert not re.search(pattern, text, re.I), pattern
    assert not re.search(r"""(src|href)=["']https?:""", text)
    assert "sans contrôle d’accès" in text  # the page says it is not protected


def test_no_file_of_the_report_names_an_account_or_a_server():
    """Every text file under powerbi. Invented accounts end with exemple.test."""
    scanned: set[Path] = set()
    for path in (ROOT / "powerbi").rglob("*"):
        if not path.is_file() or path.suffix in (".png", ".jpg", ".pdf", ".zip", ".pbix", ".abf"):
            continue
        text = path.read_text(encoding="utf-8-sig")
        scanned.add(path)
        for account in re.findall(r"[\w.+-]+@[\w-]+\.\w{2,}", text):
            assert account.endswith("@exemple.test"), path.name
        assert not re.search(r"databricks\.(com|net)|/warehouses/(?!a-renseigner)", text), path.name
    # Check the actual delivery, independently of how many design drafts exist.
    report = ROOT / "powerbi" / "rapport"
    project = report / "v2" / "projet"
    pages = project / "Walmart_Streaming_Flow_V2.Report" / "definition" / "pages"
    model = project / "Walmart_Streaming_Flow_V2.SemanticModel" / "definition"
    order = json.loads((pages / "pages.json").read_text(encoding="utf-8-sig"))["pageOrder"]
    assert len(order) == len(set(order)) == 7
    required = {
        report / "Walmart_Streaming_Flow_V2.html",
        report / "sept-pages" / "mesures-alertes.dax",
        project / "Walmart_Streaming_Flow_V2.pbip",
        model / "model.tmdl", model / "tables" / "fact_orders.tmdl",
        pages.parent / "report.json", pages / "pages.json",
        *(pages / name / "page.json" for name in order),
        *(model / "roles" / f"{role}.tmdl" for role in (
            "Direction_Reseau", "Responsable_Quebec", "Responsable_Lebourgneuf"
        )),
    }
    assert required <= scanned, required - scanned
    for name in order:
        assert any(path.parent.parent.parent == pages / name and path.name == "visual.json"
                   for path in scanned), name


def test_an_incomplete_export_is_refused(tmp_path):
    """One missing selection is enough: the published data stays as it was."""
    node = shutil.which("node")
    if not node:
        pytest.skip("Node.js absent")
    copy = tmp_path / "rapport" / "v2"
    shutil.copytree(SITE, copy / "site")
    shutil.copytree(SITE.parent / "ressources" / "sources", copy / "ressources" / "sources")
    export = tmp_path / "export"
    export.mkdir()
    block = [["x"] * 3]
    rows = [[["Québec", 1, 1, 1]], [["Walmart Supercentre Laval", "Québec", 1, 1, 1, 1, 1, 1]]]
    result = [block, block, [["2026-10-05", 1, 1]], *rows, [], [], [], [], [], [["Jouets", 1, 1]], [["Jouets", "2026-09", 1]], [], []]
    (export / "meta.json").write_text("{}", encoding="utf-8")
    (export / "export-0.jsonl").write_text(json.dumps({"t": ["R", None, None, None], "r": result}) + "\n", encoding="utf-8")
    refused = subprocess.run([node, "construire.mjs", str(export)], cwd=copy / "site", capture_output=True, timeout=60)
    assert refused.returncode != 0 and "Export incomplet" in refused.stderr.decode("utf-8")
    assert (copy / "site" / "donnees.json").read_bytes() == (SITE / "donnees.json").read_bytes()
    assert not (tmp_path / "rapport" / PAGE.name).exists()
