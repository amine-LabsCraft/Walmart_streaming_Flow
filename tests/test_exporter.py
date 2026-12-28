"""Measures behind the alerts, on a real PostgreSQL.

The Airflow tables are created from the models of the installed version. Gold is
never queried: any request to Databricks makes the test fail.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path
from unittest import mock

import pytest

psycopg2 = pytest.importorskip("psycopg2")
pytest.importorskip("pgserver")

from support.dag_runner import load_orchestration  # noqa: E402
from support.source_db import SourceServer, run  # noqa: E402
from support.tools import MONITORING, load_script  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
UNREACHABLE = "postgresql://walmart:walmart@127.0.0.1:1/walmart?connect_timeout=2"
exporter = load_script(MONITORING / "exporters" / "walmart-exporter" / "app.py")


@pytest.fixture(scope="module")
def server(tmp_path_factory):
    server = SourceServer(tmp_path_factory.mktemp("postgres"))
    yield server
    server.close()


@pytest.fixture
def source(server):
    return server.new_source()


@pytest.fixture(scope="module")
def airflow_database(server) -> str:
    from airflow.models import import_all_models
    from airflow.models.base import Base
    from sqlalchemy import create_engine

    server._create("airflow")
    url = server.database_url("airflow")
    if os.name == "nt":  # Airflow locks files with a module that Windows lacks
        sys.modules["fcntl"] = mock.MagicMock()
    try:
        import_all_models()
    finally:
        if os.name == "nt":
            del sys.modules["fcntl"]
    engine = create_engine(url.replace("postgresql://", "postgresql+psycopg2://"))
    Base.metadata.create_all(engine)
    engine.dispose()
    return url


class Airflow:
    """History of the DAG, written as the scheduler does."""

    def __init__(self, url: str) -> None:
        self.url = url
        run(url, "TRUNCATE dag_run, dag, dag_bundle CASCADE")
        self.runs = 0

    def add_run(self, state: str, failed: tuple[str, ...] = (), others: str = "success",
                minutes: float = 10, ended: str = "now()", cleared: int = 0) -> None:
        """One run of three tasks, later than the previous ones."""
        self.runs += 1
        name = f"run {self.runs}"
        finished = state in ("success", "failed")
        run(self.url, f"""
            INSERT INTO dag_run (dag_id, run_id, run_type, run_after, state, start_date, end_date, clear_number)
            VALUES ('orchestrate', %s, 'scheduled', TIMESTAMPTZ '2026-10-12 00:00Z' + %s * INTERVAL '1 hour', %s,
                {ended} - %s * INTERVAL '1 minute', {ended if finished else 'NULL'}, %s)
            """, (name, self.runs, state, minutes, cleared))
        for task in ("ingest_cdc", "gold_facts", "gold_facts_tests"):
            run(self.url, """
                INSERT INTO task_instance (id, dag_id, run_id, task_id, state, pool, pool_slots, try_number)
                VALUES (gen_random_uuid(), 'orchestrate', %s, %s, %s, 'default_pool', 1, 1)
                """, (name, task, "failed" if task in failed else others))

    def set_paused(self, paused: bool) -> None:
        run(self.url, "INSERT INTO dag_bundle (name) VALUES ('dags') ON CONFLICT DO NOTHING")
        run(self.url, """
            INSERT INTO dag (dag_id, is_paused, is_stale, bundle_name, timetable_type, max_active_tasks,
                max_consecutive_failed_dag_runs, has_task_concurrency_limits)
            VALUES ('orchestrate', %s, FALSE, 'dags', '', 16, 0, FALSE)
            """, (paused,))


@pytest.fixture
def airflow(airflow_database):
    return Airflow(airflow_database)


def measures(source: str = "", airflow: str = "", **env: str) -> dict[str, float]:
    """What Prometheus would read; the failed tasks are keyed by their name."""
    settings = {
        "POSTGRES_CONNECTION": source, "AIRFLOW_DB_CONNECTION": airflow,
        "WALMART_SESSION_FILE": "absent.json", "WALMART_DATABRICKS_METRICS_ENABLED": "false", **env,
    }
    with mock.patch.dict(os.environ, settings), mock.patch.object(
        exporter.requests, "post", side_effect=AssertionError("Databricks must not be called")
    ):
        metrics = list(exporter.CachedCollector().collect())
    return {
        sample.labels.get("task_id", sample.name): sample.value for metric in metrics for sample in metric.samples
    }


def failed_tasks(airflow: Airflow) -> set[str] | None:
    """Tasks reported as failed, None when nothing is said about the last run."""
    values = {name: value for name, value in measures(airflow=airflow.url).items() if not name.startswith("walmart_")}
    return {name for name, value in values.items() if value} if values else None


# -- Not measured is not zero -----------------------------------------------


def test_source_is_measured(source):
    source.add_customers(3)
    source.add_orders(2, lines=3)
    source.run("INSERT INTO raw.orders (order_id, order_timestamp) VALUES (99, '2026-10-12 09:00')")

    values = measures(source=source.url)

    assert values["walmart_source_up"] == 1
    assert (values["walmart_source_orders"], values["walmart_source_order_items"]) == (3, 6)
    assert values["walmart_source_customers"] == 3
    assert values["walmart_source_orders_without_items"] == 1


def test_unreachable_databases_publish_no_figure():
    values = measures(source=UNREACHABLE, airflow=UNREACHABLE)

    published = {name for name in values if name.startswith(("walmart_source_", "walmart_airflow_"))}
    assert published == {"walmart_source_up", "walmart_source_collection_duration_seconds", "walmart_airflow_metadata_up"}
    assert values["walmart_source_up"] == values["walmart_airflow_metadata_up"] == 0


def test_gold_is_not_queried_by_default():
    assert {name: value for name, value in measures().items() if "gold" in name} == {"walmart_gold_monitoring_enabled": 0}


def test_failed_gold_query_publishes_no_figure():
    settings = {"DATABRICKS_HOST": "", "DATABRICKS_TOKEN": "", "DATABRICKS_HTTP_PATH": ""}
    values = measures(WALMART_DATABRICKS_METRICS_ENABLED="true", **settings)
    assert {name: value for name, value in values.items() if "gold" in name} == {
        "walmart_gold_monitoring_enabled": 1, "walmart_gold_up": 0,
    }


def gold_figures(collector) -> dict[str, float]:
    settings = {"POSTGRES_CONNECTION": "", "AIRFLOW_DB_CONNECTION": "", "WALMART_SESSION_FILE": "absent.json",
                "WALMART_DATABRICKS_METRICS_ENABLED": "true"}
    with mock.patch.dict(os.environ, settings), mock.patch.object(exporter, "GOLD_WAIT_SECONDS", 0.05):
        return {
            sample.name.removeprefix("walmart_gold_"): sample.value
            for metric in collector.collect() for sample in metric.samples if "_gold_" in sample.name
        }


def test_a_sleeping_warehouse_does_not_hold_the_scrape():
    """Databricks needs about 15 seconds to wake up and Prometheus gives up after 10."""
    awake, readings = threading.Event(), []

    def slow_reading():
        readings.append(len(readings) + 1)
        assert awake.wait(30)
        return {"enabled": 1.0, "up": 1.0, "rows": 30_485.0}

    collector = exporter.CachedCollector()
    with mock.patch.object(collector, "_gold_values", slow_reading):
        assert [gold_figures(collector) for _ in range(3)] == [{"monitoring_enabled": 1}] * 3
        awake.set()
        collector._gold_reading.join(30)
        assert gold_figures(collector) == {"monitoring_enabled": 1, "up": 1, "fact_rows": 30_485}
    assert readings == [1]  # one request at a time, then the cache


def test_previous_gold_figures_stay_until_the_new_ones_arrive():
    awake, answers = threading.Event(), iter([30_481.0, 30_485.0])

    def reading():
        rows = next(answers)
        assert rows == 30_481 or awake.wait(30)
        return {"enabled": 1.0, "up": 1.0, "rows": rows}

    with mock.patch.dict(os.environ, {"WALMART_GOLD_CACHE_SECONDS": "900"}):
        collector = exporter.CachedCollector()
    with mock.patch.object(collector, "_gold_values", reading):
        assert gold_figures(collector)["fact_rows"] == 30_481
        collector._cache["gold"].collected_at -= 901
        assert gold_figures(collector)["fact_rows"] == 30_481  # still being read
        awake.set()
        collector._gold_reading.join(30)
        assert gold_figures(collector)["fact_rows"] == 30_485


def test_order_pulse_counts_its_errors_from_zero():
    """A counter that appears with the first error hides that error from Prometheus."""
    dataset = ROOT / "Walmart Data Engineering" / "Walmart dataset"
    with mock.patch.object(sys, "path", [str(dataset), *sys.path]):
        order_pulse = load_script(dataset / "generator_web_app.py")
    page = order_pulse.app.test_client().get("/metrics").text
    for event in ("order", "customer_signup"):
        assert f'walmart_generator_errors_total{{event_type="{event}"}} 0.0' in page


# -- Final failure of a run -------------------------------------------------


def test_nothing_is_said_before_the_first_run(airflow):
    assert failed_tasks(airflow) is None
    assert measures(airflow=airflow.url)["walmart_airflow_last_success_timestamp_seconds"] == 0


def test_successful_run_has_no_failed_task(airflow):
    airflow.add_run("failed", failed=("ingest_cdc",))
    airflow.add_run("success")
    assert failed_tasks(airflow) == set()


def test_failed_run_names_the_task(airflow):
    airflow.add_run("success")
    airflow.add_run("failed", failed=("gold_facts_tests",))
    assert failed_tasks(airflow) == {"gold_facts_tests"}


def test_task_being_retried_is_not_a_failure(airflow):
    airflow.add_run("success")
    airflow.add_run("running", others="up_for_retry")
    assert failed_tasks(airflow) == set()


def test_attempts_recovered_by_a_retry_are_counted(airflow):
    """The counter of Airflow is born at 1 with the first failure: Prometheus would read 0."""
    airflow.add_run("success")
    assert measures(airflow=airflow.url)["walmart_airflow_failed_attempts_24h"] == 0

    for task, hours in (("ingest_cdc", 2), ("gold_facts", 30)):
        run(airflow.url, """
            INSERT INTO task_instance_history
                (task_instance_id, dag_id, run_id, task_id, state, pool, pool_slots, try_number, end_date, span_status)
            VALUES (gen_random_uuid(), 'orchestrate', 'run 1', %s, 'failed', 'default_pool', 1, 1,
                now() - %s * INTERVAL '1 hour', 'not_started')
            """, (task, hours))
    values = measures(airflow=airflow.url)
    assert values["walmart_airflow_failed_attempts_24h"] == 1  # the older one is left out
    assert failed_tasks(airflow) == set()  # and the run itself succeeded


def test_next_run_does_not_hide_the_failure_before_it_ends(airflow):
    airflow.add_run("failed", failed=("ingest_cdc",))
    airflow.add_run("running", others="running")
    assert failed_tasks(airflow) == {"ingest_cdc"}


def test_run_played_again_by_hand_says_nothing_until_it_ends(airflow):
    airflow.add_run("success")
    airflow.add_run("running", others="running", cleared=1)
    assert failed_tasks(airflow) is None


def test_run_stopped_by_its_time_limit(airflow):
    airflow.add_run("failed", others="skipped", minutes=55.3)
    assert failed_tasks(airflow) == {exporter.RUN_TIMEOUT}


def test_run_cut_by_a_night_off_is_not_a_failure(airflow):
    airflow.add_run("failed", others="skipped", minutes=12 * 60)
    assert failed_tasks(airflow) is None


def test_failure_of_an_earlier_session_waits_for_the_first_run(airflow):
    airflow.add_run("failed", failed=("ingest_cdc",), ended="pg_postmaster_start_time() - INTERVAL '1 hour'")
    assert failed_tasks(airflow) is None
    airflow.add_run("success")
    assert failed_tasks(airflow) == set()


def test_paused_dag_is_published(airflow):
    assert "walmart_airflow_dag_paused" not in measures(airflow=airflow.url)
    airflow.set_paused(True)
    assert measures(airflow=airflow.url)["walmart_airflow_dag_paused"] == 1


def test_names_and_limits_come_from_the_dag():
    """The exporter and the rules repeat them: a change of the DAG must not be missed."""
    dag = load_orchestration("publish").orchestrate_dag
    assert dag.dag_id == exporter.DAG_ID
    assert dag.dagrun_timeout < exporter.LONGEST_RUN <= dag.dagrun_timeout * 1.1
    rules = (MONITORING / "prometheus" / "rules" / "pipeline-alerts.yml").read_text(encoding="utf-8")
    assert all(f'task_id="{task}"' in rules and task in dag.task_ids for task in ("gold_facts_tests", "publish_gold"))


# -- Session declared by the user -------------------------------------------

POWERSHELL = shutil.which("powershell.exe")


class Session:
    """The real script, in an empty copy of the folders it uses."""

    def __init__(self, folder: Path) -> None:
        self.folder = folder
        self.script = folder / "scripts" / "session-alertes.ps1"
        self.file = folder / "airflow" / "monitoring" / "runtime" / "session.json"
        self.script.parent.mkdir()
        self.file.parent.mkdir(parents=True)
        shutil.copyfile(ROOT / "scripts" / self.script.name, self.script)

    def play(self, *commands: str) -> list[tuple[str, tuple[float | None, ...] | None]]:
        """Run commands one after the other; (text shown, session read by the exporter) for each.

        A single PowerShell runs them all, because it takes seconds to start.
        """
        lines = ["[Console]::OutputEncoding = New-Object Text.UTF8Encoding $false", "$ErrorActionPreference = 'Stop'"]
        for number, command in enumerate(commands):
            lines += [f"& '{self.script}' {command} 6>&1 | Out-File '{self.folder}\\{number}.txt' -Encoding utf8",
                      f"if (Test-Path '{self.file}') {{ Copy-Item '{self.file}' '{self.folder}\\{number}.json' }}"]
        playlist = self.folder / "playlist.ps1"
        playlist.write_text("\n".join(lines), encoding="utf-8-sig")
        result = subprocess.run(
            [POWERSHELL, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(playlist)],
            capture_output=True, text=True, encoding="utf-8", creationflags=subprocess.CREATE_NO_WINDOW,
        )
        assert result.returncode == 0, result.stderr
        return [((self.folder / f"{number}.txt").read_text(encoding="utf-8-sig"), self.published(number))
                for number in range(len(commands))]

    def published(self, number: int) -> tuple[float | None, ...] | None:
        """Expected since, expected until, paused until: seconds from now, None for "no"."""
        file = self.folder / f"{number}.json"
        if not file.exists():
            return None
        values = measures(WALMART_SESSION_FILE=str(file))
        return tuple(round(values[name] - time.time()) if values[name] else None for name, _, _ in exporter.SESSION_METRICS)


@pytest.fixture
def session(tmp_path):
    if not POWERSHELL:
        pytest.skip("needs Windows PowerShell")
    return Session(tmp_path)


def test_session_is_declared_paused_and_withdrawn(session):
    shown, declared, paused, released, resumed = session.play(
        "", "Attendre -Minutes 120", "Pause -Minutes 30", "Liberer", "Reprendre")

    assert "non attendu" in shown[0] and "actives" in shown[0]
    assert shown[1] is None  # showing the state writes nothing

    since, until, pause = declared[1]
    assert -60 < since <= 0 and 7100 < until <= 7200 and pause is None
    assert "attendu jusqu'au" in declared[0]

    assert paused[1][1] == pytest.approx(until, abs=60) and 1700 < paused[1][2] <= 1800
    assert "en pause jusqu'au" in paused[0]
    assert released[1][:2] == (None, None) and released[1][2]
    assert resumed[1] == (None, None, None)


def test_extending_a_session_does_not_restart_it(session):
    """Otherwise the starting period would hide a failure once more."""
    now = int(time.time())
    session.file.write_text(json.dumps(
        {"order_pulse_expected_since": now - 600, "order_pulse_expected_until": now + 600, "notifications_paused_until": 0}))
    extended, = session.play("Attendre")
    since, until, _ = extended[1]
    assert -700 < since <= -600 and 14300 < until <= 14400


def test_order_pulse_expected_again_after_the_end_gets_a_starting_period(session):
    now = int(time.time())
    session.file.write_text(json.dumps(
        {"order_pulse_expected_since": now - 9000, "order_pulse_expected_until": now - 600, "notifications_paused_until": 0}))
    declared, = session.play("Attendre")
    assert -60 < declared[1][0] <= 0


def test_damaged_session_file_is_written_again(session):
    session.file.write_text("{")
    repaired, = session.play("Pause")
    assert repaired[1][:2] == (None, None) and 3500 < repaired[1][2] <= 3600


@pytest.mark.parametrize("content", ["", "{", "[]", '{"order_pulse_expected_until": "demain"}'])
def test_unreadable_session_expects_nothing(tmp_path, content):
    file = tmp_path / "session.json"
    file.write_text(content)
    values = measures(WALMART_SESSION_FILE=str(file))
    assert [values[name] for name, _, _ in exporter.SESSION_METRICS] == [0, 0, 0]
