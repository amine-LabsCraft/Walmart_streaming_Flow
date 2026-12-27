"""Mission 01: Gold must hold every Silver order and line, with exact amounts.

The queries are the project's own dbt tests. Each defect starts again from a
valid 42 $ ticket, so a test that fails names the only thing that changed.
"""

from __future__ import annotations

from decimal import Decimal

import pytest

from support.defects import DEFECTS, inject
from support.mini_dbt import Relation
from support.ticket import CONTROL, TICKET, seed

TOTALS = "assert_fact_order_totals"
LINES = "assert_fact_lines_match_silver"
AMOUNTS = "assert_fact_amounts_match_silver"
RECONCILIATIONS = {TOTALS, LINES, AMOUNTS}

# case -> Bronze changes, then gross, net and returned amounts of the ticket
STATUS_CASES = {
    "completed": ({}, "42.00", "42.00", "0"),
    "returned": ({"status": "Returned"}, "42.00", "0", "42.00"),
    "pending": ({"status": "Pending"}, "42.00", "0", "0"),
    "cancelled": ({"status": "Cancelled"}, "42.00", "0", "0"),
    "inactive first line": ({"first_line_active": "N"}, "42.00", "29.06", "0"),
    "inactive order": ({"order_active": "N"}, "42.00", "0", "0"),
}

# defect -> tests that must fail, with the keys each reconciliation reports
EXPECTED = {
    "commande entierement disparue": {TOTALS: {TICKET}, LINES: {1, 2, 3}, AMOUNTS: {1, 2, 3}},
    "commande orpheline": {TOTALS: {9999}, LINES: {900}, AMOUNTS: {900}},
    "ligne manquante": {TOTALS: {TICKET}, LINES: {2}, AMOUNTS: {2}},
    "doublon": {TOTALS: {TICKET}, LINES: {3}, AMOUNTS: {3}, "unique_fact_orders_order_item_id": {3}},
    "substitution a total egal": {LINES: {2, 902}, AMOUNTS: {2, 902}},
    "lignes echangees entre deux tickets": {LINES: {2, 4}},
    "montant brut NULL": {TOTALS: {TICKET}, AMOUNTS: {3}, "not_null_fact_orders_sales_amount": {None}},
    "tous les montants bruts NULL": {
        TOTALS: {TICKET}, AMOUNTS: {1, 2, 3}, "not_null_fact_orders_sales_amount": {None},
    },
    "identifiant de ligne NULL": {
        LINES: {3, None}, AMOUNTS: {3, None}, "not_null_fact_orders_order_item_id": {None},
    },
    "faux net": {AMOUNTS: {1}},
    "faux retour": {AMOUNTS: {1}},
    "net compense entre deux lignes": {AMOUNTS: {1, 2}},
    "date d'achat deplacee": {LINES: {1, 2, 3}},
    "statut different de la source": {LINES: {1, 2, 3}},
    "quantite modifiee": {LINES: {1}},
    "table de faits vide": {
        TOTALS: {TICKET, CONTROL}, LINES: {1, 2, 3, 4, 5}, AMOUNTS: {1, 2, 3, 4, 5},
    },
}


def failures(project, tests) -> dict[str, set]:
    """Failed test -> keys it reports."""
    found = {}
    for outcome in project.check(tests):
        if outcome.failed:
            column = {TOTALS: "order_id", LINES: "order_item_id", AMOUNTS: "order_item_id"}.get(
                outcome.test.name, next(iter(outcome.rows[0]))
            )
            found[outcome.test.name] = {row[column] for row in outcome.rows}
    return found


def build(make_project, **case):
    project = make_project()
    seed(project, **case)
    project.build_silver()
    project.build_gold()
    return project


@pytest.fixture(scope="module")
def valid(make_project):
    """A valid Gold layer, with a copy of the fact table to start again from."""
    project = build(make_project)
    fact = project.relation("fact_orders")
    copy = Relation.build(project.engine, fact.database, fact.schema, "fact_orders_valid")
    project.engine.create_table(copy, f"SELECT * FROM {fact}")
    return project, fact, copy, project.select("gold")


@pytest.mark.parametrize("name", STATUS_CASES)
def test_ticket_amounts_follow_status_and_activity(make_project, name):
    case, gross, net, returned = STATUS_CASES[name]
    project = build(make_project, **case)

    (ticket,) = project.engine.query(
        "SELECT COUNT(DISTINCT order_id) AS orders, COUNT(*) AS lines, SUM(quantity) AS units, "
        "SUM(sales_amount) AS gross, SUM(net_sales_amount) AS net, SUM(returned_amount) AS returned, "
        "MIN(date_key) AS first_day, MAX(date_key) AS last_day, MIN(time_key) AS hour "
        f"FROM {project.relation('fact_orders')} WHERE order_id = {TICKET}"
    )

    assert (ticket["orders"], ticket["lines"], ticket["units"]) == (1, 3, 4)
    assert (ticket["gross"], ticket["net"], ticket["returned"]) == (
        Decimal(gross), Decimal(net), Decimal(returned)
    )
    # A return keeps the purchase date: Monday 12 October, 14 h.
    assert (ticket["first_day"], ticket["last_day"], ticket["hour"]) == (20261012, 20261012, 14)
    assert failures(project, project.tests()) == {}


@pytest.mark.parametrize("name", DEFECTS)
def test_defect_is_reported_with_its_keys(valid, name):
    project, fact, copy, tests = valid
    inject(project.engine, copy, fact, DEFECTS[name])

    assert failures(project, tests) == EXPECTED[name]


@pytest.mark.parametrize(("total", "accepted"), [
    ("41.98", False), ("41.99", True), ("42.00", True), ("42.01", True), ("42.02", False),
])
def test_order_total_tolerance_is_one_cent_included(make_project, total, accepted):
    project = build(make_project, ticket_total=total)

    assert failures(project, project.select("gold")) == ({} if accepted else {TOTALS: {TICKET}})
