"""Shared fixtures. Nothing here opens a connection to a shared service."""

from __future__ import annotations

import os
import shutil
import socket
import sys
import tempfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
# The containers put airflow/dags on the path too: same import names.
sys.path[:0] = [str(ROOT / "tests"), str(ROOT / "airflow" / "dags")]

# Airflow writes its configuration when it is imported: keep it out of the
# user's folder and of the repository.
os.environ["AIRFLOW_HOME"] = tempfile.mkdtemp(prefix="walmart-airflow-")
os.environ["AIRFLOW__CORE__LOAD_EXAMPLES"] = "False"


def refuse_the_network() -> None:
    """Tests only talk to servers they start on this computer."""
    connect = socket.socket.connect

    def connect_locally(self: socket.socket, address: object) -> None:
        host = address[0] if isinstance(address, tuple) else "127.0.0.1"
        if host not in ("127.0.0.1", "::1", "localhost"):
            raise PermissionError(f"The tests must not reach {host}")
        return connect(self, address)

    socket.socket.connect = connect_locally


refuse_the_network()


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--sql-engine", choices=("duckdb", "spark"), default="duckdb",
        help="engine that runs the dbt SQL: duckdb (default) or a local Spark",
    )
    parser.addoption(
        "--dbt-project", type=Path, default=ROOT / "airflow" / "walmart_dbt",
        help="dbt project to test (another copy proves that the tests can fail)",
    )


def pytest_sessionfinish() -> None:
    shutil.rmtree(os.environ["AIRFLOW_HOME"], ignore_errors=True)


@pytest.fixture(scope="session")
def spark_session(request: pytest.FixtureRequest):
    if request.config.getoption("--sql-engine") != "spark":
        yield None
        return
    from pyspark.sql import SparkSession

    session = (
        SparkSession.builder.master("local[4]").appName("walmart-tests")
        .config("spark.ui.enabled", "false")
        .config("spark.sql.session.timeZone", "UTC")
        .config("spark.sql.shuffle.partitions", "4")
        .getOrCreate()
    )
    session.sparkContext.setLogLevel("ERROR")
    yield session
    session.stop()


@pytest.fixture(scope="session")
def make_project(request: pytest.FixtureRequest, spark_session):
    """Factory of dbt projects bound to a fresh engine."""
    from support.mini_dbt import DuckDBEngine, Project, SparkEngine

    opened = []

    def make(**options):
        engine = SparkEngine(spark_session) if spark_session else DuckDBEngine()
        opened.append(engine)
        options.setdefault("project_dir", request.config.getoption("--dbt-project"))
        return Project(engine, **options)

    yield make
    for engine in opened:
        engine.close()
