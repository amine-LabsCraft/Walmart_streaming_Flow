"""Copy from PostgreSQL to bronze: bounded reads, resume, consistency.

The source is a real PostgreSQL started for the tests. Databricks is a
``LocalWarehouse``: DuckDB runs the MERGE statements written by the project.
"""

from __future__ import annotations

import re
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import pytest

psycopg2 = pytest.importorskip("psycopg2")
pytest.importorskip("pgserver")

from measure_ingestion import python_peak  # noqa: E402
from support.mini_dbt import DuckDBEngine  # noqa: E402
from support.source_db import SourceServer, add_orders_sql  # noqa: E402
from support.warehouse import LocalWarehouse  # noqa: E402

import walmart_ingestion as ingestion  # noqa: E402

BATCH = ingestion.BATCH_SIZE
INGESTION = Path(ingestion.__file__)


@pytest.fixture(scope="module")
def server(tmp_path_factory):
    server = SourceServer(tmp_path_factory.mktemp("postgres"))
    yield server
    server.close()


@pytest.fixture
def source(server):
    return server.new_source()


@pytest.fixture
def warehouse():
    engine = DuckDBEngine()
    yield LocalWarehouse(engine)
    engine.close()


def copy(source, warehouse) -> dict[str, dict[str, int]]:
    with mock.patch.object(ingestion, "connect", lambda *_: warehouse):
        return ingestion.sync_source_to_bronze(source.url, "host", "path", "token")


def columns(table: str) -> str:
    return ", ".join(name for name, _ in ingestion.column_casts(ingestion.TABLES[table][2]))


def bronze(warehouse, table: str) -> list[tuple]:
    """Rows of a bronze table; its timestamps are in UTC, like the session."""
    key = ingestion.TABLES[table][0]
    rows = warehouse.sql.execute(
        f"SELECT {columns(table)} FROM walmart.bronze_local.{table} ORDER BY {key}"
    ).fetchall()
    return [
        tuple(v.replace(tzinfo=None) if isinstance(v, datetime) else v for v in row) for row in rows
    ]


def assert_same_as_source(source, warehouse) -> None:
    for table in ingestion.TABLES:
        assert bronze(warehouse, table) == source.content(table, columns(table)), table


def merges(warehouse, table: str) -> list[str]:
    return [s for s in warehouse.statements if s.startswith(f"MERGE INTO walmart.bronze_local.{table} ")]


def keys(statement: str) -> list[int]:
    return [int(key) for key in re.findall(r"^(?:.*FROM VALUES )?\((\d+),", statement, re.MULTILINE)]


def on_merge(table: str, number: int, action):
    """Hook that runs once, just before the nth MERGE into a table."""
    seen = SimpleNamespace(count=0)

    def before(statement: str) -> None:
        if statement.startswith(f"MERGE INTO walmart.bronze_local.{table} "):
            seen.count += 1
            if seen.count == number:
                action(statement)

    return before


def fail(_statement: str) -> None:
    raise ConnectionError("network lost")


# -- Volumes and order ------------------------------------------------------


@pytest.mark.parametrize("count", [0, 1, 999, 1000, 1001, 2501])
def test_every_row_is_copied_once(source, warehouse, count):
    source.add_orders(count)

    report = copy(source, warehouse)

    expected = {"read": count, "inserted": count, "updated": 0} if count else {"read": 0}
    assert (report["orders"], report["order_items"]) == (expected, expected)
    assert len(merges(warehouse, "orders")) == -(-count // BATCH)
    assert_same_as_source(source, warehouse)


def test_rows_with_the_same_timestamp_across_a_batch_boundary(source, warehouse):
    source.add_customers(1500)

    copy(source, warehouse)

    first, second = (keys(statement) for statement in merges(warehouse, "customers"))
    assert (first, second) == (list(range(1, 1001)), list(range(1001, 1501)))
    assert_same_as_source(source, warehouse)


def test_values_keep_their_type_and_their_characters(source, warehouse):
    source.run(
        "INSERT INTO raw.customers VALUES (%s, %s, %s, %s, NULL, %s, NULL, NULL, %s, %s, 'N')",
        9007199254740993, "O'Brien \\ C:\\temp\\", "Zoé 日本 %s {x}", "a@example.invalid",
        "ligne 1\nligne 2", datetime(2026, 3, 29, 2, 30), datetime(2026, 10, 12, 14, 5, 6, 123456),
    )
    source.run(
        "INSERT INTO raw.products VALUES (1, 'Lait 2 %%', 'Epicerie', NULL, 0.10, NULL, "
        "TIMESTAMP '2026-10-12 14:00:00', 'Y'), (2, '', 'Epicerie', '-- x', 99999999.99, NULL, "
        "TIMESTAMP '2026-10-12 14:00:00', 'Y')".replace("%%", "%")
    )

    copy(source, warehouse)

    assert_same_as_source(source, warehouse)
    assert bronze(warehouse, "products")[0][4] == Decimal("0.10")


# -- Resume -----------------------------------------------------------------


@pytest.mark.parametrize("load", ["initial load", "incremental"])
@pytest.mark.parametrize("table", ["customers", "orders", "order_items"])
def test_interrupted_copy_resumes_to_the_same_result(server, source, warehouse, table, load):
    if load == "incremental":
        source.add_customers(3, updated="2026-10-12 09:00:00")
        source.add_orders(3)
        copy(source, warehouse)
    source.add_customers(1500, first=10)
    source.add_orders(1200, first=10)
    source.reverse_cursors()

    warehouse.before = on_merge(table, 2, fail)
    with pytest.raises(ConnectionError):
        copy(source, warehouse)
    partial = len(bronze(warehouse, table))
    assert partial < len(source.content(table, "1"))

    copy(source, warehouse)

    assert partial >= BATCH
    assert_same_as_source(source, warehouse)
    total = "SELECT SUM(line_amount), COUNT(*) FROM "
    assert warehouse.sql.execute(total + "walmart.bronze_local.order_items").fetchall() == [
        (amount, count) for amount, count in source.run(total + "raw.order_items")
    ]


def test_batch_applied_but_answer_lost_adds_nothing(source, warehouse):
    """The server committed the first batch; the client only saw an error."""
    source.add_orders(1200)

    def applied_then_lost(statement: str) -> None:
        warehouse.sql.execute(warehouse.engine.translate(statement))
        raise ConnectionError("network lost")

    warehouse.before = on_merge("orders", 1, applied_then_lost)
    with pytest.raises(ConnectionError):
        copy(source, warehouse)

    report = copy(source, warehouse)

    assert report["orders"] == {"read": 1200, "inserted": 200, "updated": 0}
    assert_same_as_source(source, warehouse)


@pytest.mark.parametrize("late", ["orders", "customers"])
def test_transaction_committed_late_is_read_by_the_next_run(source, warehouse, late):
    source.add_orders(1)
    source.add_customers(1, updated="2026-10-12 13:00:00")
    slow = source.connect()
    with slow.cursor() as cursor:
        if late == "orders":
            cursor.execute(add_orders_sql(1, first=2))
        else:
            cursor.execute(
                "INSERT INTO raw.customers (customer_id, updated_timestamp) "
                "VALUES (2, TIMESTAMP '2026-10-12 13:55:00')"
            )
    # A newer transaction ends first: bronze goes past the late row.
    source.add_orders(20, first=3)
    source.add_customers(1, first=3, updated="2026-10-12 14:00:00")
    copy(source, warehouse)
    assert [row[0] for row in bronze(warehouse, late)][:2] == [1, 3]

    slow.commit()
    slow.close()
    report = copy(source, warehouse)

    assert report[late]["inserted"] == 1
    assert_same_as_source(source, warehouse)


def test_silver_reads_the_same_overlap_as_bronze():
    """A late row accepted in bronze must also reach silver_t."""
    settings = (INGESTION.parents[1] / "walmart_dbt" / "dbt_project.yml").read_text(encoding="utf-8")
    versions, minutes = (
        int(re.search(rf"{name}: (\d+)", settings)[1])
        for name in ("cdc_overlap_versions", "cdc_overlap_minutes")
    )
    assert versions == ingestion.CHANGE_VERSION_OVERLAP
    assert minutes * 60 == ingestion.TIMESTAMP_OVERLAP.total_seconds()


def test_known_limit_transaction_later_than_the_overlap_is_missed(source, warehouse):
    """Documented in Docs/RUNBOOK.md. If this test fails, update the page."""
    source.add_orders(1)
    slow = source.connect()
    with slow.cursor() as cursor:
        cursor.execute("UPDATE raw.orders SET order_status = 'Returned' WHERE order_id = 1")
    source.add_orders(BATCH + 1, first=2)
    copy(source, warehouse)
    slow.commit()
    slow.close()

    copy(source, warehouse)

    assert (bronze(warehouse, "orders")[0][5], source.content("orders", columns("orders"))[0][5]) == (
        "Completed", "Returned",
    )


# -- Reset source and deletions ---------------------------------------------


def test_reset_source_leaves_bronze_untouched(server, source, warehouse):
    source.add_customers(2)
    source.add_orders(10)
    copy(source, warehouse)
    before = {table: bronze(warehouse, table) for table in ingestion.TABLES}
    versions = dict(warehouse.versions)
    warehouse.statements.clear()

    recreated = server.new_source()
    recreated.add_customers(5)
    recreated.add_orders(3)
    with pytest.raises(ingestion.SourceResetError, match="restore_source_from_bronze"):
        copy(recreated, warehouse)

    assert {table: bronze(warehouse, table) for table in ingestion.TABLES} == before
    assert (warehouse.versions, merges(warehouse, "customers")) == (versions, [])


def test_row_deleted_from_the_source_is_kept(source, warehouse):
    """A batch holds the changed rows only: an absent key proves nothing."""
    source.add_orders(5)
    copy(source, warehouse)
    source.run("DELETE FROM raw.order_items WHERE order_id = 2")
    source.run("DELETE FROM raw.orders WHERE order_id = 2")

    report = copy(source, warehouse)

    assert [row[0] for row in bronze(warehouse, "orders")] == [1, 2, 3, 4, 5]
    assert report["orders"] == {"read": 4, "inserted": 0, "updated": 0}


def test_deleting_the_latest_order_stops_the_copy(source, warehouse):
    """The counter goes back, as with a reset source: a person has to decide."""
    source.add_orders(5)
    copy(source, warehouse)
    source.run("DELETE FROM raw.order_items WHERE order_id = 5")
    source.run("DELETE FROM raw.orders WHERE order_id = 5")

    with pytest.raises(ingestion.SourceResetError):
        copy(source, warehouse)

    assert len(bronze(warehouse, "orders")) == 5


# -- Rows re-read or really changed -----------------------------------------


def test_overlap_is_told_apart_from_real_changes(source, warehouse):
    source.add_customers(3)
    source.add_orders(10)
    copy(source, warehouse)

    assert copy(source, warehouse)["orders"] == {"read": 10, "inserted": 0, "updated": 0}

    source.run("UPDATE raw.orders SET order_status = 'Returned' WHERE order_id = 4")
    source.add_orders(1, first=11)
    # Same updated_timestamp: only the comparison of every column sees it.
    source.run("UPDATE raw.customers SET city = 'Rabat' WHERE customer_id = 2")
    report = copy(source, warehouse)

    assert report["orders"] == {"read": 11, "inserted": 1, "updated": 1}
    assert report["customers"] == {"read": 3, "inserted": 0, "updated": 1}
    assert_same_as_source(source, warehouse)


# -- The source keeps moving ------------------------------------------------


@pytest.mark.parametrize("moment", ["between two reads", "during a remote write"])
def test_lines_never_arrive_without_their_order(source, warehouse, monkeypatch, moment):
    """The generator sells a basket while the copy is running."""
    source.add_orders(20)

    def sell(*_):
        source.add_orders(1, first=21, lines=3)

    if moment == "during a remote write":
        warehouse.before = on_merge("orders", 1, sell)
    else:
        query, sold = ingestion.source_query, []

        def query_after_a_sale(table, watermark):
            if table == "order_items" and not sold:
                sold.append(sell())
            return query(table, watermark)

        monkeypatch.setattr(ingestion, "source_query", query_after_a_sale)
    without_order = (
        "SELECT COUNT(*) FROM walmart.bronze_local.order_items AS items "
        "ANTI JOIN walmart.bronze_local.orders AS orders USING (order_id)"
    )

    copy(source, warehouse)
    assert warehouse.sql.execute(without_order).fetchone() == (0,)
    assert (len(bronze(warehouse, "orders")), len(bronze(warehouse, "order_items"))) == (20, 20)

    copy(source, warehouse)
    assert (len(bronze(warehouse, "orders")), len(bronze(warehouse, "order_items"))) == (21, 23)


def test_no_source_transaction_stays_open_during_remote_writes(source, warehouse):
    source.add_orders(1200)
    seen = []
    warehouse.before = lambda statement: statement.startswith("MERGE") and seen.append(
        source.ingestion_sessions()
    )

    copy(source, warehouse)

    assert seen == [[("idle", None)]] * 4


def test_source_connection_is_closed_after_a_failure(source, warehouse, monkeypatch):
    source.add_orders(1200)
    warehouse.before = on_merge("orders", 2, fail)
    opened, connect = [], psycopg2.connect

    def remember(*arguments, **options):
        opened.append(connect(*arguments, **options))
        return opened[-1]

    monkeypatch.setattr(ingestion.psycopg2, "connect", remember)
    with pytest.raises(ConnectionError):
        copy(source, warehouse)

    assert [connection.closed for connection in opened] == [1]


def test_source_is_read_only(source):
    connection = source.connect()
    try:
        ingestion.open_source_cursors(connection, dict.fromkeys(ingestion.TABLES))
        with connection.cursor() as cursor, pytest.raises(psycopg2.errors.ReadOnlySqlTransaction):
            cursor.execute("DELETE FROM raw.customers")
    finally:
        connection.close()


def test_memory_does_not_grow_with_the_volume():
    """Eight times more rows, made on demand: same peak of Python objects."""
    small, large = (python_peak(INGESTION, count)["python_mb"] for count in (5_000, 40_000))
    assert large < 1.2 * small


def test_warehouse_is_not_woken_when_the_source_is_down():
    opened = []
    with mock.patch.object(ingestion, "connect", lambda *_: opened.append(1)):
        with pytest.raises(psycopg2.OperationalError):
            ingestion.sync_source_to_bronze("postgresql://x@127.0.0.1:1/none", "host", "path", "token")
    assert opened == []
