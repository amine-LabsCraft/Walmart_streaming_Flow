"""The web version of the report: one fixed export, checked without Power BI.

``donnees.json`` holds the totals read in the report for every combination of
filters it offers: 210 for the network, 75 for the store sheets.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path
from typing import Any

import pytest

from support import dax
from support.mini_dbt import ROOT
from test_project_files import PUBLIC, files

REPORT = ROOT / "powerbi" / "rapport"
SITE = REPORT / "site"
PAGE = REPORT / "Walmart_Streaming_Flow.html"
SHARE = REPORT / "partage"
SECTIONS = ["Accueil", "Ventes", "Écarts", "Magasins", "Produits", "Clients et horaires", "Alertes"]
DATA = json.loads((SITE / "donnees.json").read_text(encoding="utf-8"))
NETWORK, STORES = DATA["R"], DATA["F"]
PROVINCES, CHANNELS, CATEGORIES = range(1, 10), (1, 2), range(1, 7)
IN_STORE, ONLINE = CHANNELS

# Selections whose sentence gave a wrong reason in the first export. The figures were
# right. They are corrected: the list says where such a sentence would come back.
ONCE_WRONG = {
    "Évolution commandes": "325 921 925",
    "Détail effet commandes": "121 221 321 325 421 523 525 911 921 925",
    "Message effets canal": "121 221 321 325 421 523 525 901 911 921 925",
    "Canal en ligne": "101 121 201 221 301 321 401 421 501 503 505 506 521 523 525 526 901 905 921 925",
    "Message catégorie contrastée": "323 821",
}


def key(province: int = 0, channel: int = 0, category: int = 0) -> str:
    return f"{province}{channel}{category}"


def shown(block: dict[str, Any], kind: str = "reseau") -> dict[str, Any]:
    """Value or sentence of each measure of a selection."""
    values = dict(zip(DATA["noms"][kind], block["t"]))
    if kind == "reseau":
        values.update(zip(DATA["noms"]["mensuel"], block["m"]))
    return {name: re.sub(r"[\u00a0\u202f]", " ", value) if isinstance(value, str) else value
            for name, value in values.items()}


VALUES = {selection: shown(block) for selection, block in NETWORK.items()}


# ---------------------------------------------------------------------------
# Totals
# ---------------------------------------------------------------------------

def test_every_combination_of_filters_is_there():
    assert (len(DATA["prov"]), len(DATA["canaux"]), len(DATA["cats"]), len(DATA["mag"])) == (9, 2, 6, 25)
    assert set(NETWORK) == {key(p, c, g) for p in range(10) for c in range(3) for g in range(7)}
    assert set(STORES) == {f"{store}-{channel}" for store in range(25) for channel in range(3)}


@pytest.mark.parametrize("measure", ["CA net", "CA net période précédente", "Écart CA", "Articles vendus"])
def test_amounts_add_up_whatever_the_filter(measure):
    def total(selections: list[str]) -> float:
        return sum(VALUES[selection][measure] or 0 for selection in selections)

    for p in range(10):
        for c in range(3):
            assert total([key(p, c, g) for g in CATEGORIES]) == pytest.approx(total([key(p, c)]), abs=1e-3)
        for g in range(7):
            assert total([key(p, c, g) for c in CHANNELS]) == pytest.approx(total([key(p, 0, g)]), abs=1e-3)
    for c in range(3):
        for g in range(7):
            assert total([key(p, c, g) for p in PROVINCES]) == pytest.approx(total([key(0, c, g)]), abs=1e-3)


def test_an_order_counts_once_for_the_network_and_once_per_category():
    for p in range(10):
        orders = {(c, g): VALUES[key(p, c, g)]["Commandes payées"] or 0 for c in range(3) for g in range(7)}
        for g in range(7):  # an order has one channel
            assert orders[1, g] + orders[2, g] == orders[0, g]
        for c in range(3):  # but often several categories
            split = [orders[c, g] for g in CATEGORIES]
            assert max(split) <= orders[c, 0] <= sum(split)
    assert sum(VALUES[key(p)]["Commandes payées"] for p in PROVINCES) == VALUES[key()]["Commandes payées"]
    assert sum(VALUES[key(0, 0, g)]["Commandes payées"] for g in CATEGORIES) > VALUES[key()]["Commandes payées"]


def test_ratios_come_from_the_totals_of_the_selection():
    for selection, values in VALUES.items():
        sales, orders, gap = values["CA net"], values["Commandes payées"], values["Écart CA"]
        if sales is None:
            assert (orders, values["Panier moyen"], values["Taux de retour en valeur"]) == (None, None, None)
            continue
        if not sales:  # orders, but none was paid: zero orders paid, and no basket
            assert (orders, values["Articles vendus"], values["Panier moyen"]) == (0, 0, None), selection
            continue
        assert values["Panier moyen"] == pytest.approx(sales / orders, abs=1e-4), selection
        assert values["Prix moyen vendu"] == pytest.approx(sales / values["Articles vendus"], abs=1e-4)
        assert gap == pytest.approx(sales - (values["CA net période précédente"] or 0), abs=1e-3)
        if values["Effet volume"] is not None:
            assert values["Effet volume"] + values["Effet panier"] == pytest.approx(gap, abs=1e-3)
        rate = values["Taux de retour en valeur"]
        returned = sales * rate / (1 - rate)
        if returned >= 1:  # the sentence rounds to the dollar, the rate to five decimals
            text = values["Détail retours"].split(" $ retournés")[0].replace(" ", "")
            assert float(text) == pytest.approx(returned, abs=0.5 + sales * 1e-5 + 0.05), selection
        else:
            assert values["Détail retours"].startswith("Aucun retour"), selection


def test_stores_weeks_and_hours_add_up_to_the_selection():
    for selection, block in NETWORK.items():
        values = VALUES[selection]
        sales = values["CA net"] or 0
        assert sum(row[1] or 0 for row in block["st"]) == pytest.approx(sales, abs=0.13), selection
        assert sum(week[0] for week in block["w"]) == pytest.approx(sales, abs=0.07), selection
        assert sum(block["h"]) == (values["Commandes payées"] or 0), selection
        if values["CA net période précédente"] is not None:
            assert sum(week[1] for week in block["w"]) == pytest.approx(
                values["CA net période précédente"], abs=0.07), selection


def test_the_store_sheets_match_the_network():
    sheets = {name: shown(block, "fiche") for name, block in STORES.items()}
    for channel in range(3):
        sales = {store: sheets[f"{store}-{channel}"]["Fiche CA net"] or 0 for store in range(25)}
        table = {row[0]: row[1] or 0 for row in NETWORK[key(0, channel)]["st"]}
        assert sales == pytest.approx({store: table.get(store, 0) for store in range(25)}, abs=0.006)
        for store, (city, province) in enumerate(DATA["mag"]):
            sheet = sheets[f"{store}-{channel}"]
            rank = 1 + sum(other > sales[store] for other in sales.values())
            place = f"{DATA['prov'][province]}, {rank}{'er' if rank == 1 else 'e'} CA sur 25"
            assert (sheet["Magasin choisi"], sheet["Fiche repère"]) == (city, place)
            assert sum(STORES[f"{store}-{channel}"]["h"]) == (sheet["Fiche commandes"] or 0)
            assert sum(row[1] or 0 for row in STORES[f"{store}-{channel}"]["ca"]) == pytest.approx(1, abs=1e-4)


# ---------------------------------------------------------------------------
# Sentences, blanks and dates
# ---------------------------------------------------------------------------

def test_sentences_repeat_the_figures_beside_them():
    for selection, values in VALUES.items():
        gap = values["Écart CA"]
        if gap is None:
            continue
        sign, amount = re.match(r"(▲ \+|▼ −|)([\d ]+) \$", values["Évolution CA"]).groups()
        assert sign == ("▲ +" if gap >= 0.5 else "▼ −" if gap <= -0.5 else ""), selection
        # Half a dollar goes either way: the model stores amounts as binary numbers.
        assert abs(int(amount.replace(" ", "")) - abs(gap)) <= 0.5 + 1e-4, selection
        change = re.match(r"(▲ \+|▼ −)([\d ]+) commande", values["Évolution commandes"])
        if change and values["Effet volume"] is not None:
            before, now = (int(text.replace(" ", "")) for text in re.match(
                r"De ([\d ]+) à ([\d ]+) commande", values["Détail effet commandes"]).groups())
            assert now == values["Commandes payées"]
            assert int(change[2].replace(" ", "")) == abs(now - before), selection


def test_an_empty_selection_stays_blank():
    """No order at all: blank, never 0. Orders without any sale: 0, never blank."""
    empty = {selection for selection, values in VALUES.items() if values["CA net"] is None}
    assert empty == set("121 221 321 421 521 523 525 526 911".split())
    for selection, values in VALUES.items():
        message = "Aucune vente pour cette sélection" in values["Portée comparaison"]
        assert message == (selection in empty) == (values["Clients acheteurs"] is None), selection


def wrong_sentences() -> dict[str, set[str]]:
    found: dict[str, set[str]] = {name: set() for name in ONCE_WRONG}
    for selection, values in VALUES.items():
        if values["Écart CA"] is not None:  # the previous period can be compared
            for name in ("Évolution commandes", "Détail effet commandes", "Message effets canal"):
                if "indisponible" in values[name]:
                    found[name].add(selection)
        if selection[1] != str(IN_STORE) and any(
            "retenu" in values[name]
            for name in ("Détail annulations en ligne", "Évolution part en ligne", "Sous-titre part en ligne")
        ):
            found["Canal en ligne"].add(selection)
        if re.search(r" (progresse|recule) de 0 \$", values["Message catégorie contrastée"]):
            found["Message catégorie contrastée"].add(selection)
    return found


def test_no_sentence_gives_a_wrong_reason():
    assert wrong_sentences() == {name: set() for name in ONCE_WRONG}


def test_the_dates_are_told_apart():
    """Period shown, last purchase, last Gold batch, refresh of the report, export: in this order.

    The last three can share a day, so they are compared to the minute. The purchase carries the
    local time of the store, which is always behind UTC in Canada.
    """
    meta = DATA["meta"]
    start, end = meta["periode"]
    assert all(re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", meta[key]) for key in ("derniere", "lot", "modele"))
    assert start < end < meta["derniere"][:10]
    assert meta["derniere"] < meta["lot"] < meta["modele"]
    assert meta["modele"][:10] <= meta["export"]
    script = (SITE / "app.js").read_text(encoding="utf-8")
    for text in ("Modèle actualisé", "Dernier lot Gold", "Dernière commande", "copie figée"):
        assert text in script, text


# ---------------------------------------------------------------------------
# Files
# ---------------------------------------------------------------------------

def test_the_export_only_asks_for_published_measures():
    published = set(dax.published_measures())
    names = json.loads((SITE / "mesures.json").read_text(encoding="utf-8"))
    script = (SITE / "exporter-donnees.ps1").read_text(encoding="utf-8-sig")
    used = {name for group in names.values() for name in group}
    used |= {name for name in re.findall(r'", \[([^\]]+)\]', script) if "$" not in name}
    assert names == DATA["noms"]
    assert len(used) > 100 and used <= published


def test_the_page_holds_this_export_and_nothing_private():
    text = PAGE.read_text(encoding="utf-8")
    embedded = re.search(r'<script type="application/json" id="donnees">(.*?)</script>', text, re.S)[1]
    assert json.loads(embedded) == DATA
    for pattern in (r"[\w.+-]+@[\w-]+\.\w{2,}", r"databricks\.(com|net)", r"/warehouses/", r"\bdapi[0-9a-f]{8}",
                    r"customer_|employee_|salary|salaire", r"[A-Z]:\\Users", r"\bfetch\(|XMLHttpRequest|sendBeacon"):
        assert not re.search(pattern, text, re.I), pattern
    assert not re.search(r"""(src|href)=["']https?:""", text)


def test_the_page_is_rebuilt_from_its_sources(tmp_path: Path):
    """Built in a copy: the published page is never overwritten by a test."""
    node = shutil.which("node")
    if not node:
        pytest.skip("Node.js absent")
    copy = tmp_path / "rapport"
    shutil.copytree(SITE, copy / "site")
    shutil.copytree(SITE.parent / "ressources" / "sources", copy / "ressources" / "sources")
    subprocess.run([node, "construire.mjs"], cwd=copy / "site", check=True, capture_output=True, timeout=60)
    built = [path for path in copy.rglob("*.html") if path.parent != copy / "site"]
    assert [path.name for path in built] == [PAGE.name]  # the copy for the team is only made on request
    assert built[0].read_bytes() == PAGE.read_bytes(), "reconstruire la page publiée"
    subprocess.run([node, "construire.mjs", "--avis"], cwd=copy / "site", check=True, capture_output=True, timeout=60)
    (team,) = (copy / "partage").glob("*.html")
    assert built[0].read_bytes() == PAGE.read_bytes()
    assert "Donner mon avis" in team.read_text(encoding="utf-8")


def test_the_page_for_the_jury_has_seven_sections_and_no_team_tool():
    text = PAGE.read_text(encoding="utf-8")
    pages = re.search(r"^const PAGES = \{(.+?)^\};", text, re.S | re.M)[1]
    assert re.findall(r"(\w+): \['([^']+)'", pages) == list(zip(
        ["accueil", "ventes", "ecarts", "magasins", "produits", "clients", "alertes"], SECTIONS))
    for forbidden in ("Donner mon avis", "contenteditable", "mailto:", "designMode"):
        assert forbidden not in text, forbidden


def test_the_archive_holds_the_published_files():
    """What the jury receives is what the project shows, down to the byte."""
    files = {path.name: path.read_bytes() for path in (PAGE, SHARE / PAGE.with_suffix(".pdf").name, SHARE / "LISEZ-MOI.txt")}
    with zipfile.ZipFile(SHARE / PAGE.with_suffix(".zip").name) as archive:
        assert archive.testzip() is None
        assert {name: archive.read(name) for name in archive.namelist()} == files, "refaire l'archive"
    guide = files["LISEZ-MOI.txt"].decode("utf-8-sig")
    listed = re.search(r"Les sept pages : (.+?)\.", guide, re.S)[1]
    assert re.split(r",\s+", listed) == SECTIONS


@pytest.fixture(scope="module")
def public_site(tmp_path_factory) -> Path:
    """The public site, built in an empty folder like GitHub Pages does."""
    site = tmp_path_factory.mktemp("pages") / "site"
    subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "Docs" / "preparer-pages.py"), str(site)],
                   check=True, capture_output=True, timeout=120)
    return site


@pytest.mark.parametrize("former, anchor", [
    ("Walmart_Streaming_Flow_V2.html", ""),
    ("sept-pages/Walmart_Streaming_Flow_sept_pages.html", ""),
    ("v2/maquette-alertes/Alertes.html", "alertes"),
])
def test_a_former_address_leads_to_the_report(public_site, former, anchor):
    """Shared links keep working. Their pages exist on the site only, never in the project."""
    page = public_site / "powerbi" / "rapport" / former
    text = page.read_text(encoding="utf-8")
    (link,) = re.findall(r'<a id="lien" href="([^"]+)"', text)
    path, _, found = link.partition("#")
    assert page.parent.joinpath(path).resolve() == (public_site / "powerbi" / "rapport" / PAGE.name).resolve()
    assert found == anchor and "location.replace(" in text
    assert len(text) < 3000  # a signpost, not a second report
    assert not (REPORT / former).exists()


def test_the_public_site_serves_the_current_report(public_site):
    report = public_site / "powerbi" / "rapport"
    assert (report / PAGE.name).read_bytes() == PAGE.read_bytes()
    for name in ("Walmart_Streaming_Flow.pdf", "Walmart_Streaming_Flow.zip"):
        assert (report / "partage" / name).read_bytes() == (SHARE / name).read_bytes()
    assert {path.name for path in (report / "captures").glob("*.png")} == {path.name for path in (REPORT / "captures").glob("*.png")}
    assert not list(public_site.rglob("*.pbix")) and not list(public_site.rglob("*.abf"))
    # Every public address written in the guides is served, the reports in PDF included.
    addresses = {found for name in files(".md") for found in re.findall(
        re.escape(PUBLIC) + r'([^)"\s#?]*)', (ROOT / name).read_text(encoding="utf-8-sig"))}
    assert "Docs/Rapport/Professionnel/a-remettre/rapport.pdf" in addresses
    unserved = [found for found in addresses
                if not (public_site / found).is_file() and not (public_site / found / "index.html").is_file()]
    assert unserved == []
    # A picture moved with its folder is found again from its former address.
    missing = (public_site / "404.html").read_text(encoding="utf-8")
    assert "'/rapport/v2/','/rapport/'" in missing and "'Flow_V2.','Flow.'" in missing
