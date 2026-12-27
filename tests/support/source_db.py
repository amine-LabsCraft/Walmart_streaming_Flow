"""A real PostgreSQL 16 for the tests, with the project's own DDL.

The server starts in a temporary folder, on a free port of 127.0.0.1. The
project's container and its volume are never opened.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import psycopg2

DATASET = Path(__file__).resolve().parents[2] / "Walmart Data Engineering" / "Walmart dataset"
TEMPLATE = "walmart_template"


def run(url: str, statement: str, parameters: tuple = ()) -> list[tuple]:
    """Execute and commit; return the rows, if any."""
    connection = psycopg2.connect(url)
    try:
        with connection, connection.cursor() as cursor:
            cursor.execute(statement, parameters or None)
            return cursor.fetchall() if cursor.description else []
    finally:
        connection.close()


class SourceServer:
    def __init__(self, folder: Path) -> None:
        import pgserver

        self._pg_ctl = pgserver.pg_ctl
        self._server = pgserver.get_server(folder, cleanup_mode="delete")
        self.url = self._server.get_uri()
        # Throwaway data: do not wait for the disk.
        self._admin("ALTER SYSTEM SET fsync = off")
        self._admin("ALTER SYSTEM SET full_page_writes = off")
        self._admin("SELECT pg_reload_conf()")
        self._databases = 0
        self._create(TEMPLATE)
        template = self.database_url(TEMPLATE)
        run(template, "CREATE SCHEMA raw")
        schema = (DATASET / "ddl" / "walmart_schema.sql").read_text(encoding="utf-8-sig")
        run(template, "SET search_path TO raw;" + schema)
        upgrade = (DATASET / "ddl" / "001_streaming_source_upgrade.sql").read_text(encoding="utf-8-sig")
        run(template, upgrade)

    def _admin(self, statement: str) -> None:
        connection = psycopg2.connect(self.url)
        connection.autocommit = True
        try:
            with connection.cursor() as cursor:
                cursor.execute(statement)
        finally:
            connection.close()

    def _create(self, name: str, template: str = "template1") -> None:
        self._admin(f"CREATE DATABASE {name} TEMPLATE {template}")

    def database_url(self, name: str) -> str:
        return self.url.rsplit("/", 1)[0] + f"/{name}"

    def new_source(self) -> Source:
        """An empty source, as after the first start of the container."""
        self._databases += 1
        name = f"walmart_{self._databases}"
        self._create(name, TEMPLATE)
        return Source(self.database_url(name))

    def close(self) -> None:
        self._pg_ctl(["-w", "-m", "immediate", "stop"], pgdata=self._server.pgdata)
        self._server.cleanup()


class Source:
    """One source database, filled with invented rows."""

    def __init__(self, url: str) -> None:
        self.url = url

    def run(self, statement: str, *parameters: Any) -> list[tuple]:
        return run(self.url, statement, parameters)

    def connect(self):
        """A connection the test keeps open, to hold a transaction."""
        return psycopg2.connect(self.url)

    def add_customers(self, count: int, updated: str = "2026-10-12 14:00:00", first: int = 1) -> None:
        """Customers that all share one updated_timestamp, inserted backwards."""
        self.run(
            """
            INSERT INTO raw.customers
            SELECT id, 'Prenom ' || id, 'Nom ' || id, NULL, NULL, 'Casablanca', 'Quebec', 'Canada',
                   %s::timestamp, %s::timestamp, 'Y'
            FROM generate_series(%s, %s, -1) AS id
            """,
            updated, updated, first + count - 1, first,
        )

    def add_orders(self, count: int, first: int = 1, lines: int = 1) -> None:
        """Orders of (id % 90) + 0.42 dollars per line, with their lines."""
        if count:
            self.run(add_orders_sql(count, first, lines))

    def reverse_cursors(self) -> None:
        """Store the most recent changes first, as reused disk pages can do."""
        self.run(
            """
            SET session_replication_role = replica;
            UPDATE raw.orders SET change_version = 100000 - order_id;
            UPDATE raw.order_items SET change_version = 300000 - order_item_id;
            UPDATE raw.customers SET updated_timestamp =
                TIMESTAMP '2026-10-20 12:00:00' + customer_id * INTERVAL '1 minute'
            """
        )

    def content(self, table: str, columns: str) -> list[tuple]:
        return self.run(f"SELECT {columns} FROM raw.{table} ORDER BY 1")

    def ingestion_sessions(self) -> list[tuple]:
        """State of the connections opened by the copy, seen from outside."""
        return self.run(
            "SELECT state, xact_start FROM pg_stat_activity "
            "WHERE application_name = 'walmart-ingestion' AND datname = current_database()"
        )


def add_orders_sql(count: int, first: int = 1, lines: int = 1) -> str:
    last = first + count - 1
    return f"""
        INSERT INTO raw.orders (order_id, customer_id, store_id, order_timestamp, payment_method,
            order_status, total_amount, created_timestamp, updated_timestamp, is_active)
        SELECT id, 7, 3, TIMESTAMP '2026-10-12 09:05:00', 'Credit Card', 'Completed',
            {lines} * ((id %% 90) + 0.42), TIMESTAMP '2026-10-12 13:05:00',
            TIMESTAMP '2026-10-12 13:05:00', 'Y'
        FROM generate_series({first}, {last}) AS id;
        INSERT INTO raw.order_items (order_item_id, order_id, product_id, quantity, unit_price,
            line_amount, created_timestamp, updated_timestamp, is_active)
        SELECT id * 10 + line, id, 5, 1, (id %% 90) + 0.42, (id %% 90) + 0.42,
            TIMESTAMP '2026-10-12 13:05:00', TIMESTAMP '2026-10-12 13:05:00', 'Y'
        FROM generate_series({first}, {last}) AS id, generate_series(1, {lines}) AS line
    """.replace("%%", "%")
