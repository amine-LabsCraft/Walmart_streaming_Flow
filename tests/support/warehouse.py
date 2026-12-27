"""Local stand-in for the SQL Warehouse.

DuckDB runs the statements the DAG sends to Databricks, so MERGE, casts and
row counts are really executed. Only what Delta adds is imitated: a numbered
version after each write, DESCRIBE HISTORY, VERSION AS OF and DEEP CLONE.

It checks the logic of the project. It cannot prove that Databricks accepts
the syntax, grants the rights, or commits the way this class does.
"""

from __future__ import annotations

import re
from typing import Any, Callable

NAME = r"[\w.]+"


class LocalWarehouse:
    """Behaves like a databricks-sql connection over a ``DuckDBEngine``."""

    def __init__(self, engine: Any) -> None:
        self.engine = engine
        self.sql = engine.connection
        self.versions: dict[str, int] = {}
        self.statements: list[str] = []
        # Called before each statement; raises to simulate a failure.
        self.before: Callable[[str], None] = lambda statement: None
        self.rows: list[tuple] = []
        self.description: list[tuple] | None = None
        self.sql.execute("CREATE SCHEMA IF NOT EXISTS walmart.delta_log")
        engine.on_write = self.commit

    # -- Delta history ------------------------------------------------------

    @staticmethod
    def _saved(table: str, version: int) -> str:
        return f"walmart.delta_log.{table.replace('.', '__')}__v{version}"

    def commit(self, table: str) -> None:
        """Give the table a new version and keep its content."""
        version = self.versions.get(table, -1) + 1
        self.versions[table] = version
        self.sql.execute(f"CREATE TABLE {self._saved(table, version)} AS SELECT * FROM {table}")

    def content(self, table: str) -> list[tuple]:
        return sorted(self.sql.execute(f"SELECT * FROM {table}").fetchall(), key=repr)

    def written(self, schema: str) -> list[str]:
        """Statements that wrote to one schema."""
        pattern = re.compile(rf"(TABLE|INTO|SCHEMA IF NOT EXISTS) (IF NOT EXISTS )?walmart\.{schema}\b")
        return [statement for statement in self.statements if pattern.search(statement)]

    # -- Connection and cursor ----------------------------------------------

    def __enter__(self) -> LocalWarehouse:
        return self

    def __exit__(self, *_: Any) -> None:
        return None

    def cursor(self) -> LocalWarehouse:
        return self

    def close(self) -> None:
        return None

    def fetchone(self) -> tuple | None:
        return self.rows.pop(0) if self.rows else None

    def fetchall(self) -> list[tuple]:
        rows, self.rows = self.rows, []
        return rows

    def execute(self, statement: str) -> None:
        self.before(statement)
        self.statements.append(statement)
        self.rows, self.description = [], None

        if found := re.fullmatch(rf"DESCRIBE HISTORY ({NAME}) LIMIT 1", statement):
            self.rows = [(self.versions[found[1]], None, None, None, "WRITE")]
        elif found := re.fullmatch(rf"SHOW TABLES IN (\w+)\.(\w+)", statement):
            self.rows = [(found[2], name, False) for (name,) in self.sql.execute(
                "SELECT table_name FROM information_schema.tables "
                "WHERE table_catalog = ? AND table_schema = ?", [found[1], found[2]]
            ).fetchall()]
        elif found := re.fullmatch(
            rf"CREATE OR REPLACE TABLE ({NAME}) DEEP CLONE ({NAME})(?: VERSION AS OF (\d+))?",
            statement,
        ):
            target, source, version = found.groups()
            origin = self._saved(source, int(version)) if version else source
            self.sql.execute(f"CREATE OR REPLACE TABLE {target} AS SELECT * FROM {origin}")
            self.commit(target)
        elif statement.startswith("MERGE INTO "):
            merged = self.engine.translate(statement) + " RETURNING merge_action"
            actions = [action for (action,) in self.sql.execute(merged).fetchall()]
            counts = [len(actions), *map(actions.count, ("UPDATE", "DELETE", "INSERT"))]
            # The four columns a Databricks MERGE returns.
            names = ("num_affected_rows", "num_updated_rows", "num_deleted_rows", "num_inserted_rows")
            self.rows, self.description = [tuple(counts)], [(name,) for name in names]
        else:
            pinned = re.sub(
                rf"({NAME}) VERSION AS OF (\d+)",
                lambda match: self._saved(match[1], int(match[2])),
                statement,
            )
            result = self.sql.execute(self.engine.translate(pinned))
            if re.match(r"\s*(SELECT|WITH)\b", statement):
                self.rows = result.fetchall()
