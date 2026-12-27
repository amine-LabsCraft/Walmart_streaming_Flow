"""Mission 02: readers only see a Gold version that passed its tests.

``LocalWarehouse`` runs the statements of the publisher; versions, clones and
history are imitated. Databricks itself still has to be checked with the
rehearsal described in Docs/RUNBOOK.md.
"""

from __future__ import annotations

import io
import json
from contextlib import redirect_stdout
from datetime import datetime, timedelta, timezone

import pytest

import gold_publication as publication
from gold_publication import GOLD_TABLES, GoldPublisher, PublicationError
from support.mini_dbt import DuckDBEngine
from support.warehouse import LocalWarehouse

FIRST = datetime(2026, 10, 12, 14, tzinfo=timezone.utc)


class Bench:
    """Eight tables of one row holding the batch number they come from."""

    def __init__(self, existing_gold: bool = True) -> None:
        self.warehouse = LocalWarehouse(DuckDBEngine())
        self.publisher = GoldPublisher(self.warehouse)
        self.warehouse.sql.execute("CREATE SCHEMA walmart.gold_candidate")
        if existing_gold:
            self.warehouse.sql.execute("CREATE SCHEMA walmart.gold")
            self.write("gold", 0)

    def write(self, schema: str, batch: int) -> None:
        for table in GOLD_TABLES:
            name = f"walmart.{schema}.{table}"
            self.warehouse.sql.execute(f"CREATE OR REPLACE TABLE {name} AS SELECT {batch} AS batch")
            self.warehouse.commit(name)

    def publish(self, batch: int, build: bool = True) -> str:
        if build:
            self.write("gold_candidate", batch)
            self.tested = self.publisher.tested_versions()
        return self.publisher.publish(f"run-{batch}", FIRST + timedelta(hours=batch), self.tested)

    def online(self, schema: str = "gold") -> set[int]:
        """Batches visible in a schema: more than one means a mixed state."""
        return {self.warehouse.content(f"walmart.{schema}.{table}")[0][0] for table in GOLD_TABLES}

    def events(self) -> list[str]:
        return [event for (event,) in self.warehouse.sql.execute(
            "SELECT event FROM walmart.gold_control.publications ORDER BY recorded_at"
        ).fetchall()]

    def fail_on(self, fragment: str, position: int = 1, times: int = 1,
                error: BaseException | None = None) -> None:
        """Fail on the n-th statement holding ``fragment``, ``times`` in a row."""
        seen = 0

        def before(statement: str) -> None:
            nonlocal seen
            if fragment in statement:
                seen += 1
                if position <= seen < position + times:
                    raise error or ConnectionError("simulated network loss")

        self.warehouse.before = before

    def heal(self) -> None:
        self.warehouse.before = lambda statement: None


COPY = "DEEP CLONE walmart.gold_candidate."     # candidate -> gold
SAVE = "DEEP CLONE walmart.gold."               # gold -> previous
RESTORE = "DEEP CLONE walmart.gold_previous."   # previous -> gold


def test_first_publication_keeps_the_version_built_without_the_circuit():
    bench = Bench()

    bench.publish(1)

    assert bench.online() == {1}
    assert bench.online("gold_previous") == {0}
    assert bench.events() == ["saving", "replacing", "published"]


def test_first_installation_has_nothing_to_keep():
    bench = Bench(existing_gold=False)

    bench.publish(1)

    assert bench.online() == {1}
    assert bench.events() == ["replacing", "published"]
    with pytest.raises(PublicationError, match="no complete version"):
        bench.publisher.rollback()
    assert bench.online() == {1}


def test_dimensions_are_copied_before_the_fact_table():
    bench = Bench()
    bench.publish(1)

    copied = [s.split()[4].rsplit(".", 1)[1] for s in bench.warehouse.statements if COPY in s]
    assert copied == list(GOLD_TABLES)
    assert copied[-1] == "fact_orders"


@pytest.mark.parametrize("position", range(1, 9))
def test_failed_copy_puts_the_previous_version_back(position):
    bench = Bench()
    bench.publish(1)
    bench.fail_on(COPY, position)

    with pytest.raises(ConnectionError):
        bench.publish(2)

    assert bench.online() == {1}
    assert bench.events()[-1] == "restored"

    # Airflow retries the same task: the batch goes through.
    bench.heal()
    bench.publish(2, build=False)
    assert bench.online() == {2}
    assert bench.online("gold_previous") == {1}


@pytest.mark.parametrize("position", range(1, 9))
def test_retry_never_saves_a_mixed_version(position):
    """The copy fails, then the restore too: the retry must not trust gold."""
    bench = Bench()
    bench.publish(1)
    bench.fail_on(COPY, position)
    previous = bench.warehouse.before

    def before(statement):
        previous(statement)
        if RESTORE in statement:
            raise ConnectionError("simulated network loss")

    bench.warehouse.before = before
    with pytest.raises(ConnectionError):
        bench.publish(2)
    assert bench.online() == ({1, 2} if position > 1 else {1})
    assert bench.events()[-1] == "replacing"

    bench.heal()
    bench.publish(2, build=False)
    assert bench.online() == {2}
    assert bench.online("gold_previous") == {1}
    bench.publisher.rollback()
    assert bench.online() == {1}


@pytest.mark.parametrize("position", range(1, 9))
def test_failure_while_saving_leaves_gold_untouched(position):
    bench = Bench()
    bench.publish(1)
    bench.fail_on(SAVE, position)

    with pytest.raises(ConnectionError):
        bench.publish(2)

    assert bench.online() == {1}
    # gold_previous may be half rewritten: a rollback must refuse it.
    bench.heal()
    with pytest.raises(PublicationError, match="not reliable"):
        bench.publisher.rollback(force=True)
    bench.publish(2, build=False)
    assert (bench.online(), bench.online("gold_previous")) == ({2}, {1})


def test_stopped_worker_restores_the_previous_version():
    class Terminated(BaseException):
        """Airflow stops a task with an exception outside Exception."""

    bench = Bench()
    bench.publish(1)
    bench.fail_on(COPY, 5, error=Terminated())

    with pytest.raises(Terminated):
        bench.publish(2)

    assert bench.online() == {1}


def test_interrupted_copy_is_repaired_before_the_next_batch():
    """Docker stopped during the copy: no handler ran, two versions are mixed."""
    bench = Bench()
    bench.publish(1)
    bench.fail_on(COPY, 4)
    bench.publisher._put_previous_back = lambda *_: (_ for _ in ()).throw(ConnectionError())
    with pytest.raises(ConnectionError):
        bench.publish(2)
    assert bench.online() == {1, 2}

    bench.heal()
    next_run = GoldPublisher(bench.warehouse)
    assert "previous version" in next_run.repair()
    assert bench.online() == {1}
    assert next_run.repair() == "Nothing to repair"


def test_repair_does_not_block_a_first_installation():
    bench = Bench(existing_gold=False)
    bench.fail_on(COPY, 3)
    with pytest.raises(ConnectionError):
        bench.publish(1)

    bench.heal()
    assert "next publication" in bench.publisher.repair()
    bench.publish(1, build=False)
    assert bench.online() == {1}


def test_same_batch_twice_changes_nothing():
    bench = Bench()
    bench.publish(1)
    bench.publish(2)
    writes = len(bench.warehouse.written("gold")) + len(bench.warehouse.written("gold_previous"))

    assert "already online" in bench.publish(2, build=False)

    after = len(bench.warehouse.written("gold")) + len(bench.warehouse.written("gold_previous"))
    # Only the CREATE SCHEMA IF NOT EXISTS of each schema ran again.
    assert after - writes == 2
    assert (bench.online(), bench.online("gold_previous")) == ({2}, {1})


def test_old_run_cleared_later_cannot_replace_a_newer_version():
    bench = Bench()
    bench.publish(1)
    old = bench.tested
    bench.publish(2)

    bench.tested = old
    assert "run-2 is already online" in bench.publish(1, build=False)
    assert bench.online() == {2}


def test_only_the_tested_versions_are_copied():
    """The candidate was rebuilt after the tests: that content is not copied."""
    bench = Bench()
    bench.write("gold_candidate", 1)
    bench.tested = bench.publisher.tested_versions()
    bench.write("gold_candidate", 99)

    bench.publish(1, build=False)

    assert bench.online() == {1}


def test_rollback_returns_to_the_previous_version():
    bench = Bench()
    bench.publish(1)
    bench.publish(2)

    bench.publisher.rollback()

    assert bench.online() == {1}
    assert bench.events()[-1] == "rolled_back"
    assert "already holds" in bench.publisher.rollback()
    # The next batch goes on normally, and so does the one rolled back.
    bench.publish(2, build=False)
    assert bench.online() == {2}
    bench.publish(3)
    assert (bench.online(), bench.online("gold_previous")) == ({3}, {2})


def test_rollback_waits_for_a_running_copy():
    bench = Bench()
    bench.publish(1)
    bench.publisher._record("replacing")

    with pytest.raises(PublicationError, match="less than 20 minutes"):
        bench.publisher.rollback()

    bench.publisher.rollback(force=True)
    assert bench.online() == {0}


def test_copy_with_other_row_counts_is_refused():
    bench = Bench()
    bench.publish(1)
    clone = bench.publisher._clone

    def clone_then_lose_a_row(source, target):
        clone(source, target)
        if target == "walmart.gold.fact_orders" and "candidate" in source:
            bench.warehouse.sql.execute(f"DELETE FROM {target}")

    bench.publisher._clone = clone_then_lose_a_row
    with pytest.raises(PublicationError, match="fact_orders"):
        bench.publish(2)
    assert bench.online() == {1}


@pytest.mark.parametrize("text", [None, "", "Done. PASS=41 WARN=0", "{}", '{"fact_orders": 3}', "[1, 2]"])
def test_missing_proof_is_refused(text):
    with pytest.raises(PublicationError, match="No tested version"):
        publication.parse_versions(text)


def test_command_line_prints_the_versions_last(monkeypatch):
    bench = Bench()
    bench.write("gold_candidate", 1)
    monkeypatch.setattr(publication, "connect_from_environment", lambda: bench.warehouse)
    output = io.StringIO()
    with redirect_stdout(output):
        assert publication.main(["versions"]) == 0

    last_line = output.getvalue().strip().splitlines()[-1]
    assert publication.parse_versions(last_line) == json.loads(last_line)


def test_command_line_asks_for_a_target_in_direct_mode(monkeypatch, capsys):
    monkeypatch.delenv("WALMART_GOLD_MODE", raising=False)
    with pytest.raises(SystemExit):
        publication.main(["rollback"])
    assert "--target" in capsys.readouterr().err
