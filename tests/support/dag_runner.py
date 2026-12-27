"""Run the real DAG object without Airflow services.

The tasks, their order, trigger rules, retries and commands come from
``orchestration.py``. dbt commands run through ``mini_dbt`` and Databricks is a
``LocalWarehouse``. Waiting times, workers and the scheduler are not simulated.
"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Callable
from unittest import mock

DAGS = Path(__file__).resolve().parents[2] / "airflow" / "dags"


class DbtTestFailure(RuntimeError):
    """A blocking dbt test returned rows."""


def load_orchestration(mode: str | None = None) -> Any:
    """Import orchestration.py as the DAG processor does, in the given mode."""
    environment = {} if mode is None else {"WALMART_GOLD_MODE": mode}
    with mock.patch.dict(os.environ, environment):
        if mode is None:
            os.environ.pop("WALMART_GOLD_MODE", None)
        spec = importlib.util.spec_from_file_location(
            f"orchestration_{mode or 'default'}", DAGS / "orchestration.py"
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return module


class DagRunner:
    def __init__(self, module: Any, project: Any, warehouse: Any) -> None:
        self.module = module
        self.dag = module.orchestrate_dag
        self.project = project
        self.warehouse = warehouse
        self.attempts: dict[str, int] = {}
        self.failed_tests: list[str] = []
        self.xcom: dict[str, Any] = {}
        # Hook called after each successful task (to inject a defect).
        self.after: Callable[[str], None] = lambda task_id: None

    # -- Commands -----------------------------------------------------------

    def _dbt(self, command: str) -> str:
        if command == "dbt snapshot":
            self.project.snapshot()
            return "Completed successfully"
        found = re.fullmatch(
            r"dbt (run|test) --select (?:path:models/)?([\w/]+)(?: --indirect-selection (\w+))?", command
        )
        if not found:
            raise ValueError(f"Command not supported by the runner: {command}")
        action, folder, indirect = found.groups()
        if action == "run":
            self.project.run(*self.project.folder(folder))
        else:
            outcomes = self.project.check(self.project.select(folder, indirect or "eager"))
            self.failed_tests = [o.test.name for o in outcomes if o.blocking]
            if self.failed_tests:
                raise DbtTestFailure(", ".join(self.failed_tests))
        return "Completed successfully"

    def _python(self, command: str) -> str:
        import gold_publication

        arguments = command.split("gold_publication.py ", 1)[1].split()
        output = io.StringIO()
        with (
            mock.patch.object(gold_publication, "connect_from_environment", lambda: self.warehouse),
            mock.patch.dict(os.environ, {"WALMART_GOLD_MODE": self.module.GOLD_MODE}),
            contextlib.redirect_stdout(output),
        ):
            if gold_publication.main(arguments) != 0:
                raise RuntimeError(f"{command} failed")
        return output.getvalue().strip().splitlines()[-1]

    def _bash(self, task: Any) -> str:
        """Run ``a && b``; the last line of the output becomes the XCom."""
        self.project.environment.update(task.env or {})
        last_line = ""
        for command in task.bash_command.split(" && "):
            last_line = self._python(command) if command.startswith("python") else self._dbt(command)
        return last_line

    def _publish(self, task: Any, run: Any) -> Any:
        upstream = task.op_args[0].operator.task_id
        with (
            mock.patch.object(self.module, "connect_from_environment", lambda: self.warehouse),
            mock.patch.object(self.module, "get_current_context", lambda: {"dag_run": run}),
            contextlib.redirect_stdout(io.StringIO()),
        ):
            return task.python_callable(self.xcom.get(upstream))

    # -- Scheduling ---------------------------------------------------------

    def run(self, run_id: str, hour: int, only: tuple[str, ...] = ()) -> dict[str, str]:
        """Play one hourly run and return the state of each task.

        ``only`` re-runs some tasks alone, as "clear task" does in Airflow.
        """
        from airflow.sdk.exceptions import AirflowFailException

        run = SimpleNamespace(
            run_id=run_id, run_after=datetime(2026, 10, 12, hour, tzinfo=timezone.utc)
        )
        states: dict[str, str] = {}
        if not only:
            self.xcom = {}
        for task in self.dag.topological_sort():
            if only and task.task_id not in only:
                states[task.task_id] = "success"
                continue
            assert task.trigger_rule.value == "all_success"
            if any(states[parent] != "success" for parent in task.upstream_task_ids):
                states[task.task_id] = "upstream_failed"
                continue
            for attempt in range(1, task.retries + 2):
                self.attempts[task.task_id] = attempt
                try:
                    if task.task_id == "publish_gold":
                        self.xcom[task.task_id] = self._publish(task, run)
                    elif task.task_id not in ("ingest_cdc", "clean_target", "source_freshness"):
                        self.xcom[task.task_id] = self._bash(task)
                    states[task.task_id] = "success"
                    self.after(task.task_id)
                    break
                except AirflowFailException:
                    states[task.task_id] = "failed"
                    break
                except Exception as error:  # Airflow retries any other failure
                    states[task.task_id] = "failed"
                    self.last_error = error
        return states
