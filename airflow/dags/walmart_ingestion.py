"""Incremental push of the local Walmart source into Databricks bronze.

Databricks cannot reach the PostgreSQL container running on the local machine,
so the Airflow worker reads the source and writes the changed rows itself.

Each table is synchronised with a watermark read from its bronze copy:
orders and order_items use the monotonic ``change_version`` cursor, the other
tables use ``updated_timestamp``. Rows are upserted on their primary key, so a
retried run is idempotent.

The watermark is read back with a small overlap: a source transaction gets its
cursor value before COMMIT, so it can become visible after a newer one. The
overlap re-reads those late rows instead of skipping them for ever.

Limits of this method (Docs/RUNBOOK.md, "Limites de la copie"):
- a transaction still open while more than CHANGE_VERSION_OVERLAP versions, or
  TIMESTAMP_OVERLAP, go by is committed too late to be re-read;
- a row physically deleted from the source stays in bronze. Its absence from a
  batch proves nothing: a batch only holds the rows that changed.
"""

from __future__ import annotations

from datetime import date, datetime, timedelta
from decimal import Decimal
from typing import Any

import psycopg2

from databricks_client import connect


# table -> (primary key, cursor column, bronze column definitions)
TABLES: dict[str, tuple[str, str, str]] = {
    "customers": (
        "customer_id",
        "updated_timestamp",
        "customer_id BIGINT, first_name VARCHAR(100), last_name VARCHAR(100), "
        "email VARCHAR(255), phone VARCHAR(50), city VARCHAR(100), "
        "province VARCHAR(100), country VARCHAR(100), "
        "created_timestamp TIMESTAMP, updated_timestamp TIMESTAMP, "
        "is_active CHAR(1)",
    ),
    "stores": (
        "store_id",
        "updated_timestamp",
        "store_id BIGINT, store_name VARCHAR(255), city VARCHAR(100), "
        "province VARCHAR(100), country VARCHAR(100), "
        "created_timestamp TIMESTAMP, updated_timestamp TIMESTAMP, "
        "is_active CHAR(1)",
    ),
    "products": (
        "product_id",
        "updated_timestamp",
        "product_id BIGINT, product_name VARCHAR(255), category VARCHAR(100), "
        "brand VARCHAR(100), price DECIMAL(10,2), "
        "created_timestamp TIMESTAMP, updated_timestamp TIMESTAMP, "
        "is_active CHAR(1)",
    ),
    "employees": (
        "employee_id",
        "updated_timestamp",
        "employee_id BIGINT, store_id BIGINT, first_name VARCHAR(100), "
        "last_name VARCHAR(100), email VARCHAR(255), job_title VARCHAR(100), "
        "salary DECIMAL(10,2), created_timestamp TIMESTAMP, "
        "updated_timestamp TIMESTAMP, is_active CHAR(1)",
    ),
    "orders": (
        "order_id",
        "change_version",
        "order_id BIGINT, customer_id BIGINT, store_id BIGINT, "
        "order_timestamp TIMESTAMP, payment_method VARCHAR(50), "
        "order_status VARCHAR(50), total_amount DECIMAL(12,2), "
        "created_timestamp TIMESTAMP, updated_timestamp TIMESTAMP, "
        "is_active CHAR(1), employee_id BIGINT, change_version BIGINT",
    ),
    "order_items": (
        "order_item_id",
        "change_version",
        "order_item_id BIGINT, order_id BIGINT, product_id BIGINT, "
        "quantity INT, unit_price DECIMAL(10,2), line_amount DECIMAL(12,2), "
        "created_timestamp TIMESTAMP, updated_timestamp TIMESTAMP, "
        "is_active CHAR(1), change_version BIGINT",
    ),
}
BATCH_SIZE = 1000
# Keep in line with the dbt vars cdc_overlap_versions / cdc_overlap_minutes.
CHANGE_VERSION_OVERLAP = 1000
TIMESTAMP_OVERLAP = timedelta(minutes=10)


class SourceResetError(RuntimeError):
    """The source holds fewer changes than bronze: it was re-created."""


def sql_literal(value: Any) -> str:
    """Render a PostgreSQL value as a Databricks SQL literal."""
    if value is None:
        return "NULL"
    if isinstance(value, bool):
        return "TRUE" if value else "FALSE"
    if isinstance(value, (int, Decimal)):
        return str(value)
    if isinstance(value, datetime):
        return f"TIMESTAMP '{value.replace(tzinfo=None).isoformat(sep=' ')}'"
    if isinstance(value, date):
        return f"DATE '{value.isoformat()}'"
    if isinstance(value, str):
        escaped = value.replace("\\", "\\\\").replace("'", "\\'")
        return f"'{escaped}'"
    raise TypeError(f"Unsupported source value type: {type(value).__name__}")


def column_casts(definition: str) -> list[tuple[str, str]]:
    """Return (column, cast type) pairs; CHAR/VARCHAR are cast to STRING."""
    pairs = []
    for column_definition in definition.split(", "):
        name, column_type = column_definition.split(" ", 1)
        if column_type.startswith(("VARCHAR", "CHAR")):
            column_type = "STRING"
        pairs.append((name, column_type))
    return pairs


def source_query(table: str, watermark: Any) -> tuple[str, tuple]:
    """Query that reads the rows changed since the bronze watermark."""
    key, cursor_column, definition = TABLES[table]
    columns = ", ".join(name for name, _ in column_casts(definition))
    query = f"SELECT {columns} FROM raw.{table}"
    parameters: tuple = ()
    if watermark is not None:
        # Timestamps use >= so rows sharing the watermark are not lost; the
        # MERGE makes the overlap harmless.
        if cursor_column == "change_version":
            query += " WHERE change_version > %s"
            parameters = (watermark - CHANGE_VERSION_OVERLAP,)
        else:
            query += f" WHERE {cursor_column} >= %s"
            parameters = (watermark.replace(tzinfo=None) - TIMESTAMP_OVERLAP,)
    # The key gives rows with the same timestamp one order, on every run.
    return f"{query} ORDER BY {cursor_column}, {key}", parameters


def merge_statement(target: str, table: str, rows: list[tuple]) -> str:
    """Upsert one batch. Rows re-read by the overlap without any change are left
    untouched: Delta does not rewrite them, and the counts stay meaningful.

    The first load uses the same statement: a batch sent twice adds nothing.
    """
    key, _, definition = TABLES[table]
    casts = column_casts(definition)
    select_list = ", ".join(f"CAST({name} AS {cast}) AS {name}" for name, cast in casts)
    values = ",\n".join(
        "(" + ", ".join(sql_literal(value) for value in row) + ")" for row in rows
    )
    unchanged = " AND ".join(
        f"target.{name} <=> source.{name}" for name, _ in casts if name != key
    )
    return (
        f"MERGE INTO {target} AS target "
        f"USING (SELECT {select_list} FROM VALUES {values} "
        f"AS source({', '.join(name for name, _ in casts)})) AS source "
        f"ON target.{key} = source.{key} "
        f"WHEN MATCHED AND NOT ({unchanged}) THEN UPDATE SET * "
        "WHEN NOT MATCHED THEN INSERT *"
    )


def merge_counts(target_cursor) -> dict[str, int]:
    """Rows the last MERGE really inserted and updated, when it reports them."""
    names = [column[0] for column in target_cursor.description or ()]
    if "num_inserted_rows" not in names:
        return {}
    row = target_cursor.fetchone()
    return {
        "inserted": int(row[names.index("num_inserted_rows")]),
        "updated": int(row[names.index("num_updated_rows")]),
    }


def check_source_not_reset(source, watermarks: dict[str, Any]) -> None:
    """Raise SourceResetError if a change_version table restarted below bronze.

    A re-created source restarts its sequence below the bronze watermark: new
    orders would be skipped and reused order_ids would overwrite old ones.
    """
    for table, watermark in watermarks.items():
        if TABLES[table][1] != "change_version" or watermark is None:
            continue
        with source.cursor() as source_cursor:
            source_cursor.execute(
                f"SELECT COALESCE(MAX(change_version), 0) FROM raw.{table}"
            )
            source_max = source_cursor.fetchone()[0]
        if source_max < watermark:
            raise SourceResetError(
                f"raw.{table} max change_version {source_max} is below bronze "
                f"watermark {watermark}: the source database was reset. Restore "
                "it with walmart_dbt/tools/restore_source_from_bronze.py "
                "(see Docs/RUNBOOK.md)."
            )


def open_source_cursors(source, watermarks: dict[str, Any]) -> dict[str, Any]:
    """Freeze the changed rows of every table, then end the source transaction.

    REPEATABLE READ shows the six tables at the same instant: a line cannot
    arrive without its order while the generator keeps writing. WITH HOLD keeps
    the results in PostgreSQL after COMMIT: rows are then fetched batch by batch,
    with no transaction left open on the source during the remote writes.
    """
    source.set_session(isolation_level="REPEATABLE READ", readonly=True)
    check_source_not_reset(source, watermarks)
    cursors = {}
    for table, watermark in watermarks.items():
        cursors[table] = source.cursor(name=f"changed_{table}", withhold=True)
        cursors[table].execute(*source_query(table, watermark))
    source.commit()
    return cursors


def copy_batches(source_cursor, target_cursor, target: str, table: str) -> dict[str, int]:
    """Write one table without ever holding more than a batch or two in memory.

    Batches follow the cursor order: after a failure, everything still missing
    is above the new watermark, so the next run resumes where this one stopped.
    """
    counts = {"read": 0}
    while rows := source_cursor.fetchmany(BATCH_SIZE):
        target_cursor.execute(merge_statement(target, table, rows))
        counts["read"] += len(rows)
        for name, value in merge_counts(target_cursor).items():
            counts[name] = counts.get(name, 0) + value
    source_cursor.close()
    return counts


def sync_source_to_bronze(
    source_url: str,
    server_hostname: str,
    http_path: str,
    access_token: str,
    catalog: str = "walmart",
    schema: str = "bronze_local",
) -> dict[str, dict[str, int]]:
    """Copy new or changed source rows into ``catalog.schema``.

    Returns, for each table, the rows read (overlap included) and the rows
    really inserted or updated.
    """
    targets = {table: f"{catalog}.{schema}.{table}" for table in TABLES}
    synced: dict[str, dict[str, int]] = {}
    # The source comes first: when it is down, the SQL Warehouse stays asleep.
    source = psycopg2.connect(
        source_url,
        connect_timeout=15,
        application_name="walmart-ingestion",
        options="-c statement_timeout=120000",
    )
    try:
        with connect(server_hostname, http_path, access_token) as databricks:
            target_cursor = databricks.cursor()
            target_cursor.execute(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{schema}")

            watermarks = {}
            for table, (_, cursor_column, definition) in TABLES.items():
                target_cursor.execute(
                    f"CREATE TABLE IF NOT EXISTS {targets[table]} ({definition})"
                )
                target_cursor.execute(f"SELECT MAX({cursor_column}) FROM {targets[table]}")
                watermarks[table] = target_cursor.fetchone()[0]

            # Every table is checked before the first write, so a reset source
            # leaves bronze untouched.
            for table, source_cursor in open_source_cursors(source, watermarks).items():
                synced[table] = copy_batches(
                    source_cursor, target_cursor, targets[table], table
                )
                counts = ", ".join(f"{value} {name}" for name, value in synced[table].items())
                print(f"{targets[table]}: {counts}")
    finally:
        # Closing the connection also drops the cursors left open by an error.
        source.close()

    return synced
