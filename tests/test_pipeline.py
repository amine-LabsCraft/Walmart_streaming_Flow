"""The hourly DAG, played on local doubles (see support/dag_runner.py)."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

pytest.importorskip("airflow.sdk", reason="the project environment is required")

from support.dag_runner import DagRunner, load_orchestration
from support.defects import DEFECTS, inject
from support.mini_dbt import Relation
from support.ticket import NEW_ORDER, TICKET, seed
from support.warehouse import LocalWarehouse

ROOT = Path(__file__).resolve().parents[1]
RECONCILIATIONS = {
    "assert_fact_order_totals", "assert_fact_lines_match_silver", "assert_fact_amounts_match_silver",
}
TASKS = [
    "ingest_cdc", "clean_target", "source_freshness",
    "silver_technical", "silver_technical_tests",
    "silver_business", "silver_business_tests",
    "gold_dimensions", "gold_facts", "gold_facts_tests",
]
WITH_PUBLICATION = [*TASKS, "publish_gold"]
GOLD = ("dim_date", "dim_time", "dim_store", "dim_product", "dim_customer",
        "dim_employee", "dim_order_profile", "fact_orders")


@pytest.fixture
def play(make_project):
    """Build a runner for one mode, with the 42 $ ticket in Bronze."""
    def start(mode=None):
        project = make_project()
        warehouse = LocalWarehouse(project.engine)
        seed(project)
        return DagRunner(load_orchestration(mode), project, warehouse)
    return start


def next_hour(runner, mode=None, **case):
    """The source moves on; same warehouse, possibly another mode."""
    seed(runner.project, next_hour=True, **case)
    if mode:
        runner.module = load_orchestration(mode)
        runner.dag = runner.module.orchestrate_dag
    return runner


def orders(runner, schema="gold"):
    return {row[0]: row[1:] for row in runner.warehouse.sql.execute(
        "SELECT order_id, COUNT(*), SUM(net_sales_amount), SUM(returned_amount) "
        f"FROM walmart.{schema}.fact_orders GROUP BY order_id"
    ).fetchall()}


# -- Structure ---------------------------------------------------------------

@pytest.mark.parametrize("mode", [None, "direct", "rehearsal", "publish"])
def test_schedule_and_order_are_unchanged(mode):
    dag = load_orchestration(mode).orchestrate_dag

    expected = WITH_PUBLICATION if mode in ("rehearsal", "publish") else TASKS
    assert [task.task_id for task in dag.topological_sort()] == expected
    assert (dag.dag_id, dag.schedule, dag.max_active_runs, dag.catchup) == ("orchestrate", "@hourly", 1, False)
    assert dag.dagrun_timeout.total_seconds() == 55 * 60
    for before, task in zip([None, *dag.topological_sort()], dag.topological_sort()):
        assert task.upstream_task_ids == ({before.task_id} if before else set())
        assert (task.trigger_rule.value, task.retries) == ("all_success", 2)


def test_usual_commands_are_kept_by_default():
    dag = load_orchestration().orchestrate_dag
    commands = {t.task_id: t.bash_command for t in dag.tasks if t.task_id.startswith(("silver", "gold"))}

    assert commands == {
        "silver_technical": "dbt run --select silver_t",
        "silver_technical_tests": "dbt test --select silver_t --indirect-selection buildable",
        "silver_business": "dbt run --select silver_b",
        "silver_business_tests": "dbt test --select silver_b --indirect-selection buildable",
        "gold_dimensions": "dbt snapshot && dbt run --select path:models/gold/dim",
        "gold_facts": "dbt run --select path:models/gold/fact",
        "gold_facts_tests": "dbt test --select path:models/gold",
    }


def test_unknown_mode_is_refused():
    with pytest.raises(ValueError, match="WALMART_GOLD_MODE='publier'"):
        load_orchestration("publier")


def test_every_reconciliation_runs_once_after_gold(make_project):
    project = make_project()
    silver = {test.name for test in project.select("silver_t", "buildable")}
    gold = {test.name for test in project.select("gold")}

    assert not RECONCILIATIONS & silver
    assert RECONCILIATIONS <= gold
    # dbt's default selection would run them before Gold is rebuilt.
    assert {test.name for test in project.select("silver_t")} - silver == RECONCILIATIONS


# -- Runs --------------------------------------------------------------------

@pytest.mark.parametrize("mode", ["direct", "publish"])
def test_two_hours_with_a_return_and_a_new_order(play, mode):
    runner = play(mode)
    all_green = dict.fromkeys(TASKS if mode == "direct" else WITH_PUBLICATION, "success")

    assert runner.run("run-14", 14) == all_green
    assert orders(runner)[TICKET] == (3, 42, 0)

    # Silver now holds an order that Gold does not have yet: the Silver tests
    # must not compare it with the fact table of the previous hour.
    next_hour(runner, status="Returned")
    assert runner.run("run-15", 15) == all_green
    assert orders(runner)[TICKET] == (3, 0, 42)
    assert NEW_ORDER in orders(runner)


def test_first_batch_on_an_empty_warehouse(play):
    runner = play("publish")

    assert runner.run("run-14", 14)["publish_gold"] == "success"
    assert set(GOLD) <= {row[0] for row in runner.warehouse.sql.execute(
        "SELECT table_name FROM information_schema.tables WHERE table_schema = 'gold'"
    ).fetchall()}


def test_direct_mode_exposes_the_defect_before_the_tests(play):
    """Behaviour kept by default, and the reason for the other modes."""
    runner = play("direct")
    runner.run("run-14", 14)
    next_hour(runner)
    break_facts(runner)

    assert runner.run("run-15", 15)["gold_facts_tests"] == "failed"
    assert TICKET not in orders(runner)


def break_facts(runner, defect="commande entierement disparue"):
    """Inject a defect each time the DAG has built the fact table."""
    def after(task_id):
        if task_id == "gold_facts":
            fact = runner.project.relation("fact_orders")
            copy = Relation.build(runner.project.engine, "walmart", "delta_log", "valid_facts")
            runner.project.engine.create_table(copy, f"SELECT * FROM {fact}")
            inject(runner.project.engine, copy, fact, DEFECTS[defect])
    runner.after = after


@pytest.mark.parametrize("defect", ["commande entierement disparue", "substitution a total egal", "doublon"])
def test_rejected_candidate_is_never_published(play, defect):
    runner = play("publish")
    runner.run("run-14", 14)
    readers = {table: runner.warehouse.content(f"walmart.gold.{table}") for table in GOLD}
    next_hour(runner, status="Returned")
    break_facts(runner, defect)
    sent = len(runner.warehouse.statements)

    states = runner.run("run-15", 15)

    assert (states["gold_facts_tests"], states["publish_gold"]) == ("failed", "upstream_failed")
    assert runner.attempts["gold_facts_tests"] == 3
    # Nothing was sent for a copy: no clone, no journal event.
    later = runner.warehouse.statements[sent:]
    assert not [s for s in later if "DEEP CLONE" in s or "INSERT INTO" in s]
    assert {table: runner.warehouse.content(f"walmart.gold.{table}") for table in GOLD} == readers

    # The next healthy batch publishes the return and the new order.
    runner.after = lambda task_id: None
    assert runner.run("run-16", 16)["publish_gold"] == "success"
    assert orders(runner)[TICKET] == (3, 0, 42)


def test_failed_tests_marked_as_success_publish_nothing(play):
    """Someone forces the test task to green in Airflow: there is no proof."""
    runner = play("publish")
    runner.run("run-14", 14)
    next_hour(runner)
    break_facts(runner)
    runner.run("run-15", 15)

    states = runner.run("run-15", 15, only=("publish_gold",))

    assert states["publish_gold"] == "failed"
    assert runner.attempts["publish_gold"] == 1  # a retry cannot create the proof
    assert NEW_ORDER not in orders(runner)


def test_network_loss_during_the_copy_is_retried(play):
    runner = play("publish")
    runner.run("run-14", 14)
    next_hour(runner, status="Returned")
    failures = iter([True])

    def before(statement):
        if "walmart.gold.dim_customer DEEP CLONE walmart.gold_candidate" in statement and next(failures, False):
            raise ConnectionError("simulated network loss")

    runner.warehouse.before = before
    states = runner.run("run-15", 15)

    assert states["publish_gold"] == "success"
    assert runner.attempts["publish_gold"] == 2
    assert orders(runner)[TICKET] == (3, 0, 42)
    assert orders(runner, "gold_previous")[TICKET] == (3, 42, 0)


def test_candidate_build_does_not_touch_the_readers(play):
    runner = play("publish")
    runner.run("run-14", 14)
    versions = dict(runner.warehouse.versions)
    next_hour(runner)
    seen = {}
    runner.after = lambda task_id: seen.setdefault(task_id, dict(runner.warehouse.versions))

    runner.run("run-15", 15)

    for table in GOLD:
        assert seen["gold_facts_tests"][f"walmart.gold.{table}"] == versions[f"walmart.gold.{table}"]
        assert seen["gold_facts_tests"][f"walmart.gold_candidate.{table}"] > versions[f"walmart.gold_candidate.{table}"]


def test_rehearsal_plays_the_circuit_without_touching_gold(play):
    runner = play("direct")
    runner.run("run-14", 14)
    readers = {table: runner.warehouse.content(f"walmart.gold.{table}") for table in GOLD}

    next_hour(runner, "rehearsal", status="Returned")
    states = runner.run("run-15", 15)

    assert set(states.values()) == {"success"}
    assert orders(runner, "gold_rehearsal")[TICKET] == (3, 0, 42)
    assert {table: runner.warehouse.content(f"walmart.gold.{table}") for table in GOLD} == readers
    assert not runner.warehouse.written("gold") and not runner.warehouse.written("gold_previous")

    # Activation: the version built without the circuit becomes the previous one.
    next_hour(runner, "publish", status="Returned")
    assert runner.run("run-16", 16)["publish_gold"] == "success"
    assert orders(runner)[TICKET] == (3, 0, 42)
    assert orders(runner, "gold_previous")[TICKET] == (3, 42, 0)


def test_published_tables_keep_the_power_bi_contract(play):
    """Same table names, and every column the semantic model reads."""
    model = ROOT / "powerbi/rapport/v2/projet/Walmart_Streaming_Flow_V2.SemanticModel/definition/tables"
    if not model.is_dir():
        pytest.skip("the Power BI project is absent from this copy")
    runner = play("publish")
    runner.run("run-14", 14)

    read = {}
    for path in model.glob("*.tmdl"):
        text = path.read_text(encoding="utf-8-sig")
        source = re.search(r'Name="gold",Kind="Schema".*?Name="(\w+)",Kind="Table"', text, re.S)
        if source:
            added = set(re.findall(r'Table\.AddColumn\(\w+, "(\w+)"', text))  # by the report itself, at refresh
            read[source[1]] = set(re.findall(r"^\s*sourceColumn: (\w+)\s*$", text, re.M)) - added

    assert set(read) == set(GOLD)
    for table, columns in read.items():
        published = {row[0] for row in runner.warehouse.sql.execute(
            f"SELECT column_name FROM (DESCRIBE walmart.gold.{table})"
        ).fetchall()}
        assert columns and columns <= published, (table, columns - published)
