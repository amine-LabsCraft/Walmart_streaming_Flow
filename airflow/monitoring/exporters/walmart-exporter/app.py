"""Read-only Prometheus exporter for Walmart pipeline freshness and quality.

A value that could not be measured is left out instead of being published as 0.
A zero would read as "no anomaly" and close an alert that is still true.
"""

from __future__ import annotations

import json
import logging
import os
import threading
import time
from contextlib import closing
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Iterator

import psycopg2
import requests
from prometheus_client import REGISTRY, start_http_server
from prometheus_client.core import GaugeMetricFamily

LOGGER = logging.getLogger("walmart-exporter")
logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO"),
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)


DAG_ID = "orchestrate"
# Longest possible run: dagrun_timeout in dags/orchestration.py, plus the time
# the scheduler needs to notice it. A failed run that lasted longer was cut by
# a stopped platform or a sleeping PC: the stop is not an incident.
LONGEST_RUN = timedelta(minutes=57)
# Task name published when a run fails without any failed task.
RUN_TIMEOUT = "dagrun_timeout"
# A sleeping SQL warehouse needs about 15 seconds to answer, more than a scrape
# may last. Past this delay the scrape leaves with the previous Gold figures.
GOLD_WAIT_SECONDS = 2.0

# (metric, key of the collected value, help text)
SOURCE_METRICS = (
    ("walmart_source_up", "up", "Source PostgreSQL connection status."),
    ("walmart_source_orders", "orders", "Rows in raw.orders."),
    ("walmart_source_order_items", "order_items", "Rows in raw.order_items."),
    ("walmart_source_customers", "customers", "Rows in raw.customers."),
    ("walmart_source_max_order_id", "max_order_id", "Highest source order identifier."),
    ("walmart_source_last_order_timestamp_seconds", "last_order", "Newest source order timestamp."),
    ("walmart_source_last_change_timestamp_seconds", "last_source_change", "Newest source insert or update timestamp."),
    ("walmart_source_future_orders", "future_orders", "Source orders whose business timestamp is in the future."),
    ("walmart_source_orders_without_items", "orders_without_items", "Orders without matching order items."),
    ("walmart_source_collection_duration_seconds", "duration", "Source collection duration."),
)
AIRFLOW_METRICS = (
    ("walmart_airflow_metadata_up", "up", "Airflow metadata connection status."),
    ("walmart_airflow_last_success_timestamp_seconds", "last_success", "Last successful orchestrate DAG run (0: none yet)."),
    ("walmart_airflow_last_failure_timestamp_seconds", "last_failure", "Last failed orchestrate DAG run (0: none yet)."),
    ("walmart_airflow_running_dag_runs", "running", "Currently running orchestrate DAG runs."),
    ("walmart_airflow_failed_attempts_24h", "failed_attempts", "Failed orchestrate task attempts over 24 hours, recovered ones included."),
    ("walmart_airflow_dag_paused", "paused", "Whether the orchestrate DAG is paused in Airflow."),
)
GOLD_METRICS = (
    ("walmart_gold_monitoring_enabled", "enabled", "Whether Databricks SQL monitoring is enabled."),
    ("walmart_gold_up", "up", "Databricks Gold query status."),
    ("walmart_gold_fact_rows", "rows", "Rows in the monitored Gold fact."),
    ("walmart_gold_last_order_timestamp_seconds", "last_order", "Newest business event in Gold."),
    ("walmart_gold_last_processed_timestamp_seconds", "last_processed", "Newest Gold processing timestamp."),
    ("walmart_gold_null_order_item_rows", "null_order_items", "Gold rows with null order_item_id."),
    ("walmart_gold_collection_duration_seconds", "duration", "Databricks collection duration."),
)
# Written by scripts/session-alertes.ps1; the keys are those of the file.
SESSION_METRICS = (
    ("walmart_session_order_pulse_expected_since_timestamp_seconds", "order_pulse_expected_since", "When Order Pulse was declared expected (0: it is not)."),
    ("walmart_session_order_pulse_expected_until_timestamp_seconds", "order_pulse_expected_until", "Until when Order Pulse is expected (0: it is not)."),
    ("walmart_notifications_paused_until_timestamp_seconds", "notifications_paused_until", "Until when notifications are paused (0: they are not)."),
)


def as_epoch(value: Any) -> float:
    if value is None:
        return 0.0
    if isinstance(value, datetime):
        if value.tzinfo is None:
            value = value.replace(tzinfo=timezone.utc)
        return value.timestamp()
    return float(value)


def enabled(name: str, default: bool = False) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


@dataclass
class CacheEntry:
    collected_at: float
    values: dict[str, float]


class CachedCollector:
    def __init__(self) -> None:
        self._cache_seconds = float(
            os.getenv("WALMART_EXPORTER_CACHE_SECONDS", "30")
        )
        # Gold is rebuilt once an hour. Querying it on every scrape would keep
        # the Databricks SQL warehouse awake (and billed) around the clock.
        self._gold_cache_seconds = float(
            os.getenv("WALMART_GOLD_CACHE_SECONDS", "900")
        )
        self._lock = threading.Lock()
        self._cache: dict[str, CacheEntry] = {}
        self._gold_reading: threading.Thread | None = None

    def _cached(
        self,
        name: str,
        loader: Callable[[], dict[str, float]],
        max_age: float | None = None,
    ) -> dict[str, float]:
        if max_age is None:
            max_age = self._cache_seconds
        with self._lock:
            cached = self._cache.get(name)
            now = time.monotonic()
            if cached and now - cached.collected_at < max_age:
                return cached.values

        values = loader()
        with self._lock:
            self._cache[name] = CacheEntry(time.monotonic(), values)
        return values

    def _gold_in_time(self) -> dict[str, float]:
        """Gold figures, renewed in a thread: the other figures never wait for Databricks."""
        with self._lock:
            cached = self._cache.get("gold")
            if cached and time.monotonic() - cached.collected_at < self._gold_cache_seconds:
                return cached.values
            if self._gold_reading is None or not self._gold_reading.is_alive():
                self._gold_reading = threading.Thread(target=self._read_gold, daemon=True)
                self._gold_reading.start()
            reading = self._gold_reading

        reading.join(GOLD_WAIT_SECONDS)
        with self._lock:
            cached = self._cache.get("gold")
        if cached:
            return cached.values
        return {"enabled": float(enabled("WALMART_DATABRICKS_METRICS_ENABLED"))}

    def _read_gold(self) -> None:
        values = self._gold_values()
        with self._lock:
            self._cache["gold"] = CacheEntry(time.monotonic(), values)

    def _source_values(self) -> dict[str, float]:
        dsn = os.getenv("POSTGRES_CONNECTION")
        if not dsn:
            return {"up": 0.0}

        started = time.monotonic()
        try:
            with closing(psycopg2.connect(dsn, connect_timeout=5)) as connection:
                connection.set_session(readonly=True, autocommit=True)
                with connection.cursor() as cursor:
                    cursor.execute(
                        """
                        SELECT
                            COUNT(*)::bigint,
                            MAX(orders.order_id)::bigint,
                            MAX(orders.order_timestamp),
                            GREATEST(
                                MAX(GREATEST(
                                    orders.created_timestamp,
                                    orders.updated_timestamp
                                )),
                                (SELECT MAX(GREATEST(
                                    items.created_timestamp,
                                    items.updated_timestamp
                                )) FROM raw.order_items AS items),
                                (SELECT MAX(GREATEST(
                                    customers.created_timestamp,
                                    customers.updated_timestamp
                                )) FROM raw.customers AS customers)
                            ) AS last_source_change,
                            COUNT(*) FILTER (
                                WHERE orders.order_timestamp > CURRENT_TIMESTAMP
                            )::bigint AS future_orders
                        FROM raw.orders AS orders
                        """
                    )
                    (
                        order_count,
                        max_order_id,
                        last_order,
                        last_source_change,
                        future_orders,
                    ) = cursor.fetchone()

                    cursor.execute("SELECT COUNT(*)::bigint FROM raw.order_items")
                    order_item_count = cursor.fetchone()[0]

                    cursor.execute("SELECT COUNT(*)::bigint FROM raw.customers")
                    customer_count = cursor.fetchone()[0]

                    cursor.execute(
                        """
                        SELECT COUNT(*)::bigint
                        FROM raw.orders AS orders
                        WHERE NOT EXISTS (
                            SELECT 1
                            FROM raw.order_items AS items
                            WHERE items.order_id = orders.order_id
                        )
                        """
                    )
                    orders_without_items = cursor.fetchone()[0]

            return {
                "up": 1.0,
                "orders": float(order_count or 0),
                "order_items": float(order_item_count or 0),
                "customers": float(customer_count or 0),
                "max_order_id": float(max_order_id or 0),
                "last_order": as_epoch(last_order),
                "last_source_change": as_epoch(last_source_change),
                "future_orders": float(future_orders or 0),
                "orders_without_items": float(orders_without_items or 0),
                "duration": time.monotonic() - started,
            }
        except Exception:
            LOGGER.exception("Source PostgreSQL metrics collection failed")
            return {"up": 0.0, "duration": time.monotonic() - started}

    def _airflow_values(self) -> dict[str, float]:
        dsn = os.getenv("AIRFLOW_DB_CONNECTION")
        if not dsn:
            return {"up": 0.0}

        try:
            with closing(psycopg2.connect(dsn, connect_timeout=5)) as connection:
                connection.set_session(readonly=True, autocommit=True)
                with connection.cursor() as cursor:
                    cursor.execute(
                        """
                        SELECT
                            MAX(end_date) FILTER (WHERE state = 'success'),
                            MAX(end_date) FILTER (WHERE state = 'failed'),
                            COUNT(*) FILTER (WHERE state = 'running'),
                            (SELECT is_paused FROM dag WHERE dag_id = %(dag)s)
                        FROM dag_run
                        WHERE dag_id = %(dag)s
                        """,
                        {"dag": DAG_ID},
                    )
                    last_success, last_failure, running, paused = cursor.fetchone()
                    failed_tasks = self._failed_tasks(cursor)
                    failed_attempts = self._failed_attempts(cursor)
            values = {
                "up": 1.0,
                "last_success": as_epoch(last_success),
                "last_failure": as_epoch(last_failure),
                "running": float(running or 0),
                "failed_tasks": failed_tasks,
                "failed_attempts": failed_attempts,
            }
            if paused is not None:
                values["paused"] = float(paused)
            return values
        except Exception:
            LOGGER.exception("Airflow metadata metrics collection failed")
            return {"up": 0.0}

    @staticmethod
    def _failed_attempts(cursor: Any) -> float:
        """Attempts that failed over 24 hours, even when a retry then succeeded.

        Airflow moves an attempt to the history when it plays the task again.
        Its own failure counter is born with the first failure, already at 1:
        Prometheus sees no increase and would report 0.
        """
        cursor.execute(
            """
            SELECT COUNT(*)
            FROM (
                SELECT dag_id, state, end_date FROM task_instance
                UNION ALL
                SELECT dag_id, state, end_date FROM task_instance_history
            ) AS attempts
            WHERE dag_id = %s AND state = 'failed' AND end_date > NOW() - INTERVAL '24 hours'
            """,
            (DAG_ID,),
        )
        return float(cursor.fetchone()[0])

    @staticmethod
    def _failed_tasks(cursor: Any) -> dict[str, float]:
        """1 for each task that made the latest run fail, 0 for the others.

        Airflow keeps a run "running" while a task is being retried, so a failed
        run is final. Empty when nothing can be said: no run yet, a run that is
        being played again by hand, a run cut by a stop of the platform, or a
        failure of an earlier session while the first run of this one goes on.
        """
        cursor.execute(
            """
            SELECT run_id, state, end_date - start_date, end_date < pg_postmaster_start_time()
            FROM dag_run
            WHERE dag_id = %s AND (state IN ('success', 'failed') OR clear_number > 0)
            ORDER BY run_after DESC, id DESC
            LIMIT 1
            """,
            (DAG_ID,),
        )
        run_id, state, duration, before_this_session = cursor.fetchone() or (None,) * 4
        if state not in ("success", "failed"):
            return {}
        run_failed = state == "failed"
        if run_failed and (before_this_session or (duration and duration > LONGEST_RUN)):
            return {}
        cursor.execute(
            "SELECT task_id, state = 'failed' FROM task_instance WHERE dag_id = %s AND run_id = %s",
            (DAG_ID, run_id),
        )
        tasks = {task: float(run_failed and bool(failed)) for task, failed in cursor.fetchall()}
        tasks[RUN_TIMEOUT] = float(run_failed and not any(tasks.values()))
        return tasks

    @staticmethod
    def _session_values() -> dict[str, float]:
        """What the user declared for this session; by default nothing is expected."""
        path = Path(os.getenv("WALMART_SESSION_FILE", "/app/runtime/session.json"))
        nothing = {key: 0.0 for _, key, _ in SESSION_METRICS}
        if not path.exists():
            return nothing
        try:
            saved = json.loads(path.read_text(encoding="utf-8-sig"))
            return {key: float(saved.get(key) or 0) for key in nothing}
        except (OSError, ValueError, TypeError, AttributeError):
            LOGGER.warning("%s cannot be read: nothing is expected, nothing is paused", path)
            return nothing

    def _gold_values(self) -> dict[str, float]:
        if not enabled("WALMART_DATABRICKS_METRICS_ENABLED"):
            return {"enabled": 0.0}

        host = os.getenv("DATABRICKS_HOST", "")
        token = os.getenv("DATABRICKS_TOKEN")
        http_path = os.getenv("DATABRICKS_HTTP_PATH")
        table = os.getenv("WALMART_GOLD_TABLE", "walmart.gold.fact_orders")
        if not host or not token or not http_path:
            return {"enabled": 1.0, "up": 0.0}

        allowed = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_.$")
        if not table or any(character not in allowed for character in table):
            LOGGER.error("WALMART_GOLD_TABLE contains unsupported characters")
            return {"enabled": 1.0, "up": 0.0}

        started = time.monotonic()
        try:
            warehouse_marker = "/warehouses/"
            if warehouse_marker not in http_path:
                raise ValueError(
                    "DATABRICKS_HTTP_PATH must reference a SQL warehouse"
                )
            warehouse_id = http_path.rsplit(warehouse_marker, 1)[1].strip("/")
            base_url = host.rstrip("/")
            if not base_url.startswith(("http://", "https://")):
                base_url = f"https://{base_url}"

            statement = f"""
                SELECT
                    COUNT(*) AS row_count,
                    unix_timestamp(MAX(order_timestamp)) AS last_order,
                    unix_timestamp(MAX(processed_at)) AS last_processed,
                    SUM(CASE WHEN order_item_id IS NULL THEN 1 ELSE 0 END)
                        AS null_order_items
                FROM {table}
            """
            headers = {
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "User-Agent": "walmart-observability-exporter/1.0",
            }
            response = requests.post(
                f"{base_url}/api/2.0/sql/statements/",
                headers=headers,
                json={
                    "warehouse_id": warehouse_id,
                    "statement": statement,
                    "wait_timeout": "10s",
                    "on_wait_timeout": "CONTINUE",
                    "disposition": "INLINE",
                    "format": "JSON_ARRAY",
                },
                timeout=20,
            )
            response.raise_for_status()
            payload = response.json()
            statement_id = payload.get("statement_id")
            deadline = time.monotonic() + float(
                os.getenv("DATABRICKS_QUERY_TIMEOUT_SECONDS", "45")
            )

            state = payload.get("status", {}).get("state")
            while state in {"PENDING", "RUNNING"}:
                if time.monotonic() >= deadline:
                    if statement_id:
                        requests.post(
                            f"{base_url}/api/2.0/sql/statements/{statement_id}/cancel",
                            headers=headers,
                            timeout=10,
                        )
                    raise TimeoutError("Databricks monitoring query timed out")
                time.sleep(2)
                response = requests.get(
                    f"{base_url}/api/2.0/sql/statements/{statement_id}",
                    headers=headers,
                    timeout=15,
                )
                response.raise_for_status()
                payload = response.json()
                state = payload.get("status", {}).get("state")

            if state != "SUCCEEDED":
                error = payload.get("status", {}).get("error", {})
                raise RuntimeError(
                    f"Databricks statement ended in {state}: "
                    f"{error.get('message', 'unknown error')}"
                )

            rows = payload.get("result", {}).get("data_array", [])
            if not rows:
                raise RuntimeError("Databricks Gold query returned no row")
            row_count, last_order, last_processed, null_items = rows[0]
            return {
                "enabled": 1.0,
                "up": 1.0,
                "rows": float(row_count or 0),
                "last_order": float(last_order or 0),
                "last_processed": float(last_processed or 0),
                "null_order_items": float(null_items or 0),
                "duration": time.monotonic() - started,
            }
        except Exception:
            LOGGER.exception("Databricks Gold metrics collection failed")
            return {
                "enabled": 1.0,
                "up": 0.0,
                "duration": time.monotonic() - started,
            }

    @staticmethod
    def gauges(values: dict[str, Any], metrics: tuple) -> Iterator[GaugeMetricFamily]:
        for name, key, help_text in metrics:
            if key in values:
                yield GaugeMetricFamily(name, help_text, value=values[key])

    def collect(self) -> Iterator[GaugeMetricFamily]:
        yield from self.gauges(self._cached("source", self._source_values), SOURCE_METRICS)

        airflow = self._cached("airflow", self._airflow_values)
        yield from self.gauges(airflow, AIRFLOW_METRICS)
        failed_tasks = GaugeMetricFamily(
            "walmart_airflow_last_run_failed",
            "Tasks that made the latest orchestrate run fail, all retries included.",
            labels=("task_id",),
        )
        for task, failed in sorted(airflow.get("failed_tasks", {}).items()):
            failed_tasks.add_metric([task], failed)
        yield failed_tasks

        yield from self.gauges(self._gold_in_time(), GOLD_METRICS)
        yield from self.gauges(self._session_values(), SESSION_METRICS)


def main() -> None:
    port = int(os.getenv("WALMART_EXPORTER_PORT", "9105"))
    REGISTRY.register(CachedCollector())
    start_http_server(port)
    LOGGER.info("Walmart exporter listening on port %s", port)
    while True:
        time.sleep(3600)


if __name__ == "__main__":
    main()
