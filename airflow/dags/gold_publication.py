"""Publish a tested Gold candidate (Docs/RUNBOOK.md, "Publier Gold après validation").

The star schema is built and tested in ``gold_candidate``. This module copies
the tested version to the schema the readers use: same tables, same columns.

What it guarantees:
- only the Delta versions recorded after the tests are copied;
- the version being replaced is first kept in ``<target>_previous``;
- a copy that fails puts the previous version back. If that fails too, the
  journal still says ``replacing`` and the next attempt repairs the target;
- running the same batch again changes nothing.

What it does not guarantee: the eight tables do not switch in one transaction.
Each one is replaced by its own Delta commit, dimensions first, facts last.
Until the last commit, a reader can see new dimensions with the previous facts.
Every amount lives in fact_orders, so amounts always come from one version.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime

from databricks_client import connect_from_environment
from walmart_ingestion import sql_literal


# Copied in this order; put back in the reverse order. Either way, no fact is
# exposed before the dimension rows it points to.
GOLD_TABLES = (
    "dim_date", "dim_time", "dim_store", "dim_product",
    "dim_customer", "dim_employee", "dim_order_profile",
    "fact_orders",
)
CANDIDATE_SCHEMA = "gold_candidate"

# WALMART_GOLD_MODE -> schema that receives the tested version
PUBLICATION_TARGETS = {
    "direct": None,                 # dbt builds gold itself; the tests come after
    "rehearsal": "gold_rehearsal",  # full circuit, in a schema nobody reads
    "publish": "gold",
}


class PublicationError(RuntimeError):
    """The candidate cannot be published, or the target cannot be restored."""


def gold_mode() -> str:
    mode = os.environ.get("WALMART_GOLD_MODE", "").strip() or "direct"
    if mode not in PUBLICATION_TARGETS:
        raise ValueError(
            f"WALMART_GOLD_MODE={mode!r}: expected {', '.join(PUBLICATION_TARGETS)}"
        )
    return mode


def parse_versions(text: str | None) -> dict[str, int]:
    """Read the versions printed by ``versions`` after the tests have passed."""
    try:
        versions = json.loads(text or "")
    except ValueError:
        versions = None
    if not isinstance(versions, dict) or set(versions) != set(GOLD_TABLES):
        raise PublicationError("No tested version was recorded for this run")
    return {table: int(versions[table]) for table in GOLD_TABLES}


class GoldPublisher:
    """Copies the candidate to ``target`` and keeps a journal of what it did.

    Journal events, in order: ``saving`` (the previous version is being
    rewritten), ``replacing`` (the target is), then ``published``, or
    ``restored`` after a failure. ``rolled_back`` is an operator's decision.
    """

    def __init__(self, cursor, target: str = "gold", catalog: str = "walmart") -> None:
        self.cursor = cursor
        self.candidate = f"{catalog}.{CANDIDATE_SCHEMA}"
        self.target = f"{catalog}.{target}"
        self.previous = f"{catalog}.{target}_previous"
        self.control = f"{catalog}.{target}_control"
        self.journal = f"{self.control}.publications"

    # -- Statements ---------------------------------------------------------

    def _prepare(self) -> None:
        for schema in (self.target, self.previous, self.control):
            self.cursor.execute(f"CREATE SCHEMA IF NOT EXISTS {schema}")
        self.cursor.execute(
            f"CREATE TABLE IF NOT EXISTS {self.journal} (run_id STRING, run_after TIMESTAMP, "
            "event STRING, candidate_versions STRING, recorded_at TIMESTAMP)"
        )

    def _record(
        self,
        event: str,
        run_id: str | None = None,
        run_after: datetime | None = None,
        versions: dict[str, int] | None = None,
    ) -> None:
        details = json.dumps(versions) if versions else None
        self.cursor.execute(
            f"INSERT INTO {self.journal} SELECT {sql_literal(run_id)}, {sql_literal(run_after)}, "
            f"{sql_literal(event)}, {sql_literal(details)}, current_timestamp()"
        )

    def _clone(self, source: str, target: str) -> None:
        self.cursor.execute(f"CREATE OR REPLACE TABLE {target} DEEP CLONE {source}")

    def _is_complete(self, schema: str) -> bool:
        self.cursor.execute(f"SHOW TABLES IN {schema}")
        return set(GOLD_TABLES) <= {row[1] for row in self.cursor.fetchall()}

    def _last_event(self) -> tuple[str | None, bool]:
        """Last journal event, and whether it is recent enough to be running."""
        self.cursor.execute(
            f"SELECT event, recorded_at > current_timestamp() - INTERVAL 20 MINUTES "
            f"FROM {self.journal} ORDER BY recorded_at DESC LIMIT 1"
        )
        return self.cursor.fetchone() or (None, False)

    def _published_since(self, run_after: datetime) -> str | None:
        """Run already online that is as recent as this one, rollbacks aside."""
        self.cursor.execute(
            f"SELECT run_id FROM {self.journal} WHERE event = 'published' "
            f"AND run_after >= {sql_literal(run_after)} AND recorded_at > COALESCE("
            f"(SELECT MAX(recorded_at) FROM {self.journal} WHERE event = 'rolled_back'), "
            "TIMESTAMP '1970-01-01') ORDER BY recorded_at DESC LIMIT 1"
        )
        row = self.cursor.fetchone()
        return row[0] if row else None

    def _check_row_counts(self, versions: dict[str, int]) -> None:
        self.cursor.execute(" UNION ALL ".join(
            f"SELECT '{table}' AS table_name, "
            f"(SELECT COUNT(*) FROM {self.candidate}.{table} VERSION AS OF {version}) AS tested, "
            f"(SELECT COUNT(*) FROM {self.target}.{table}) AS published"
            for table, version in versions.items()
        ))
        different = [row[0] for row in self.cursor.fetchall() if row[1] != row[2]]
        if different:
            raise PublicationError(f"Row counts differ after the copy: {', '.join(different)}")

    # -- Operations ---------------------------------------------------------

    def tested_versions(self) -> dict[str, int]:
        """Current Delta version of each candidate table (latest commit first)."""
        versions = {}
        for table in GOLD_TABLES:
            self.cursor.execute(f"DESCRIBE HISTORY {self.candidate}.{table} LIMIT 1")
            versions[table] = int(self.cursor.fetchone()[0])
        return versions

    def publish(self, run_id: str, run_after: datetime, versions: dict[str, int]) -> str:
        """Copy the tested versions to the target and return what was done."""
        self._prepare()
        interrupted = self._last_event()[0] == "replacing"
        online = self._published_since(run_after)
        if online and not interrupted:
            return f"Nothing to copy: {online} is already online"

        batch = (run_id, run_after, versions)
        # After an interrupted copy the target may mix two versions: keep the
        # previous version saved before it instead of overwriting it.
        if not interrupted and self._is_complete(self.target):
            self._record("saving", *batch)
            for table in GOLD_TABLES:
                self._clone(f"{self.target}.{table}", f"{self.previous}.{table}")

        self._record("replacing", *batch)
        try:
            for table in GOLD_TABLES:
                self._clone(
                    f"{self.candidate}.{table} VERSION AS OF {versions[table]}",
                    f"{self.target}.{table}",
                )
            self._check_row_counts(versions)
        except BaseException:  # a stopped worker must restore the target as well
            try:
                self._put_previous_back("restored", *batch)
                print(f"Copy failed: {self.target} is back to its previous version")
            except Exception as error:
                print(
                    f"Copy failed and {self.target} could not be restored ({error}). "
                    "It may mix two versions until the next attempt."
                )
            raise
        self._record("published", *batch)
        return f"{run_id} published to {self.target}"

    def _put_previous_back(self, event: str, *batch) -> None:
        if not self._is_complete(self.previous):
            raise PublicationError(f"{self.previous} holds no complete version")
        for table in reversed(GOLD_TABLES):
            self._clone(f"{self.previous}.{table}", f"{self.target}.{table}")
        self._record(event, *batch)

    def repair(self) -> str:
        """Put the previous version back if the last copy never finished."""
        self._prepare()
        if self._last_event()[0] != "replacing":
            return "Nothing to repair"
        if not self._is_complete(self.previous):
            return f"First copy interrupted: the next publication completes {self.target}"
        self._put_previous_back("restored")
        return f"Interrupted copy: {self.target} is back to its previous version"

    def rollback(self, force: bool = False) -> str:
        """Put the previous version back on an operator's request."""
        self._prepare()
        event, recent = self._last_event()
        if event is None:
            raise PublicationError(f"Nothing was published to {self.target} yet")
        if event in ("saving", "replacing") and recent and not force:
            raise PublicationError(
                "A copy started less than 20 minutes ago. Pause the DAG, wait for the "
                "end of the task, then try again (--force if it was stopped)."
            )
        if event == "saving":
            raise PublicationError(
                f"{self.previous} was being rewritten and is not reliable; "
                f"{self.target} still holds the last published version"
            )
        if event in ("restored", "rolled_back"):
            return f"{self.target} already holds the previous version"
        self._put_previous_back("rolled_back")
        return f"{self.target} is back to its previous version"

    def status(self) -> str:
        self._prepare()
        self.cursor.execute(
            f"SELECT recorded_at, event, run_id FROM {self.journal} "
            "ORDER BY recorded_at DESC LIMIT 10"
        )
        rows = self.cursor.fetchall()
        return "\n".join(f"{row[0]}  {row[1]:<11}  {row[2] or '-'}" for row in rows) or "Empty journal"


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Publish, restore or inspect Gold")
    parser.add_argument("command", choices=("versions", "status", "repair", "rollback"))
    parser.add_argument("--target", choices=("gold", "gold_rehearsal"),
                        help="default: the target of WALMART_GOLD_MODE")
    parser.add_argument("--force", action="store_true",
                        help="roll back even if a copy started recently")
    options = parser.parse_args(arguments)
    target = options.target or PUBLICATION_TARGETS[gold_mode()]
    if target is None and options.command != "versions":
        parser.error("WALMART_GOLD_MODE=direct: name the schema with --target")

    with connect_from_environment() as connection:
        publisher = GoldPublisher(
            connection.cursor(), target or "gold", os.environ.get("DBT_CATALOG", "walmart")
        )
        try:
            if options.command == "versions":
                message = json.dumps(publisher.tested_versions())
            elif options.command == "rollback":
                message = publisher.rollback(force=options.force)
            else:
                message = getattr(publisher, options.command)()
        except PublicationError as error:
            print(error, file=sys.stderr)
            return 1
    # Printed once the connection is closed: the DAG reads the last line.
    print(message)
    return 0


if __name__ == "__main__":
    sys.exit(main())
