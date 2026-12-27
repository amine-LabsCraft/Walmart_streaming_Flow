"""SQL Warehouse connection shared by the tasks that write to Databricks."""

from __future__ import annotations

import os

from databricks import sql


def connect(server_hostname: str, http_path: str, access_token: str):
    """Open a connection that fails fast on a stall; Airflow retries the task."""
    return sql.connect(
        server_hostname=server_hostname.removeprefix("https://"),
        http_path=http_path,
        access_token=access_token,
        _socket_timeout=120,
        _retry_stop_after_attempts_count=5,
        _retry_stop_after_attempts_duration=300,
    )


def connect_from_environment():
    """Same connection, with the credentials the containers read from .env."""
    return connect(
        server_hostname=os.environ["DATABRICKS_HOST"],
        http_path=os.environ["DATABRICKS_HTTP_PATH"],
        access_token=os.environ["DATABRICKS_TOKEN"],
    )
