"""The real dbt reads the project offline: no connection, no SQL is run.

It checks which tests each Airflow task selects and where Gold is built.
"""

from __future__ import annotations

import json
import os
import shlex
import subprocess
import sys
from collections import Counter

import pytest

pytest.importorskip("dbt.adapters.databricks")

from support.dag_runner import load_orchestration

PROFILE = """
walmart_dbt:
  target: offline
  outputs:
    offline:
      type: databricks
      catalog: walmart
      schema: default
      host: offline.invalid
      http_path: /none
      token: none
"""


TEST_TASKS = ("silver_technical_tests", "silver_business_tests", "gold_facts_tests")


@pytest.fixture(scope="module")
def listed(tmp_path_factory, request):
    """Results of six ``dbt ls``, run side by side in separate processes."""
    folder = tmp_path_factory.mktemp("dbt")
    (folder / "profiles.yml").write_text(PROFILE, encoding="utf-8")
    dag = load_orchestration().orchestrate_dag

    def start(name: str, arguments: str, gold_schema: str = "gold") -> subprocess.Popen:
        command = [
            sys.executable, "-c", "from dbt.cli.main import cli; cli()", "--quiet", "ls",
            "--output", "json", "--output-keys", "name schema",
            "--profiles-dir", str(folder), "--target-path", str(folder / name),
            *shlex.split(arguments),
        ]
        environment = {
            **os.environ, "DBT_SEND_ANONYMOUS_USAGE_STATS": "false",
            "DBT_LOG_PATH": str(folder / name), "WALMART_GOLD_SCHEMA": gold_schema,
        }
        return subprocess.Popen(
            command, cwd=request.config.getoption("--dbt-project"), env=environment,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8",
        )

    models = "--resource-type model --resource-type snapshot"
    running = {
        "all tests": start("all", "--resource-type test"),
        "direct": start("direct", models),
        "candidate": start("candidate", models, "gold_candidate"),
    }
    for task_id in TEST_TASKS:
        command = dag.get_task(task_id).bash_command
        assert command.startswith("dbt test ")
        running[task_id] = start(task_id, "--resource-type test " + command[len("dbt test "):])

    results = {}
    for name, process in running.items():
        output = process.communicate()[0]
        assert process.returncode == 0, output
        results[name] = [json.loads(line) for line in output.splitlines() if line.startswith("{")]
    return results


def test_every_dbt_test_runs_exactly_once(listed):
    everything = {row["name"] for row in listed["all tests"]}
    selected = Counter(row["name"] for task_id in TEST_TASKS for row in listed[task_id])

    assert everything
    assert {name: count for name, count in selected.items() if count != 1} == {}
    assert set(selected) == everything


def test_candidate_mode_moves_gold_and_nothing_else(listed):
    direct, candidate = (
        {row["name"]: row["schema"] for row in listed[mode]} for mode in ("direct", "candidate")
    )
    moved = {name for name, schema in direct.items() if schema == "gold"}

    assert "fact_orders" in moved
    assert candidate == {**direct, **dict.fromkeys(moved, "gold_candidate")}
