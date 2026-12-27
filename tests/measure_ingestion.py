"""Memory and time of the PostgreSQL to bronze copy, on two volumes.

    python tests/measure_ingestion.py
    python tests/measure_ingestion.py --module previous_walmart_ingestion.py

The rows are invented. Nothing is sent: the SQL Warehouse is replaced by a sink
that drops each statement. Two measures, each in a new process:

- Python objects: rows made on demand by a generator, traced by tracemalloc.
  The PostgreSQL driver is not involved.
- Whole process: a real, throwaway PostgreSQL read through psycopg2. The buffers
  of the driver are outside Python; only the process size shows them.
"""

from __future__ import annotations

import argparse
import gc
import importlib.util
import json
import subprocess
import sys
import tempfile
import threading
import time
import tracemalloc
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Iterator

ROOT = Path(__file__).resolve().parents[1]
DAGS = ROOT / "airflow" / "dags"
sys.path[:0] = [str(ROOT / "tests"), str(DAGS)]
VOLUMES = (20_000, 100_000)


class Sink:
    """SQL Warehouse that reads nothing back and keeps nothing."""

    description = None

    def __enter__(self) -> Sink:
        return self

    def __exit__(self, *_: Any) -> None:
        return None

    def cursor(self) -> Sink:
        return self

    def execute(self, _statement: str) -> None:
        return None

    def fetchone(self) -> tuple:
        return (None,)


def load(path: Path) -> Any:
    """Import a version of the copy and unplug it from Databricks."""
    spec = importlib.util.spec_from_file_location("measured_ingestion", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if hasattr(module, "connect"):
        module.connect = lambda *_: Sink()
    else:  # version of 24 December 2026 and before
        module.sql = SimpleNamespace(connect=lambda **_: Sink())
    return module


# -- Python objects ---------------------------------------------------------


def lazy_rows(definition: str, count: int) -> Iterator[tuple]:
    start = datetime(2026, 1, 1)
    makers = {
        "BIGINT": lambda i: i,
        "INT": lambda i: i % 9,
        "TIMESTAMP": lambda i: start + timedelta(seconds=i),
        "DECIMAL": lambda i: Decimal(i) / 100,
        "NUMERIC": lambda i: Decimal(i) / 100,
        "VARCHAR": lambda i: f"valeur {i}",
        "CHAR": lambda i: "Y",
    }
    kinds = [part.split(" ", 1)[1].split("(")[0] for part in definition.split(", ")]
    return (tuple(makers[kind](i) for kind in kinds) for i in range(1, count + 1))


class LazySource:
    """psycopg2 connection whose rows exist only once they are fetched."""

    def __init__(self, tables: dict, count: int) -> None:
        self.tables, self.count = tables, count

    def cursor(self, **_: Any) -> LazyCursor:
        return LazyCursor(self)

    def set_session(self, **_: Any) -> None:
        return None

    commit = rollback = close = lambda self: None


class LazyCursor:
    def __init__(self, source: LazySource) -> None:
        self.source, self.rows = source, iter(())

    def __enter__(self) -> LazyCursor:
        return self

    def __exit__(self, *_: Any) -> None:
        return None

    def execute(self, statement: str, _parameters: tuple = ()) -> None:
        table = statement.split("FROM raw.")[1].split()[0]
        if table in ("orders", "order_items"):
            self.rows = lazy_rows(self.source.tables[table][2], self.source.count)

    def fetchone(self) -> tuple:
        return next(self.rows)

    def fetchmany(self, size: int) -> list[tuple]:
        return [row for _, row in zip(range(size), self.rows)]

    def fetchall(self) -> list[tuple]:
        return list(self.rows)

    def close(self) -> None:
        return None


def python_peak(path: Path, count: int) -> dict[str, float]:
    module = load(path)
    module.psycopg2 = SimpleNamespace(connect=lambda *_, **__: LazySource(module.TABLES, count))
    gc.collect()  # empties the tuples Python keeps in reserve: reused, they would not be counted
    tracemalloc.start()
    try:
        module.sync_source_to_bronze("source", "host", "path", "token")
        return {"python_mb": tracemalloc.get_traced_memory()[1] / 2**20}
    finally:
        tracemalloc.stop()


# -- Whole process ----------------------------------------------------------


def process_peak(path: Path, url: str) -> dict[str, float]:
    import psutil

    module = load(path)
    module.psycopg2.connect(url).close()  # the driver's libraries are loaded once
    process, peak, running = psutil.Process(), [0], True

    def watch() -> None:
        while running:
            peak[0] = max(peak[0], process.memory_info().rss)
            time.sleep(0.002)

    before = process.memory_info().rss
    watcher = threading.Thread(target=watch)
    watcher.start()
    started = time.perf_counter()
    module.sync_source_to_bronze(url, "host", "path", "token")
    seconds = time.perf_counter() - started
    running = False
    watcher.join()
    return {"process_mb": (peak[0] - before) / 2**20, "seconds": seconds}


def driver_buffer(url: str, named: bool) -> dict[str, float]:
    """Size of what psycopg2 receives before Python builds a single row."""
    import psutil
    import psycopg2

    connection = psycopg2.connect(url)
    cursor = connection.cursor(name="measured") if named else connection.cursor()
    before = psutil.Process().memory_info().rss
    cursor.execute("SELECT * FROM raw.order_items ORDER BY change_version")
    if named:
        cursor.fetchmany(1000)
    return {"driver_mb": (psutil.Process().memory_info().rss - before) / 2**20}


# -- Report -----------------------------------------------------------------


def temporary_mb(source: Any) -> float:
    """Disk space PostgreSQL has used so far to sort and keep results."""
    statement = "SELECT temp_bytes FROM pg_stat_database WHERE datname = current_database()"
    return float(source.run(statement)[0][0]) / 2**20


def worker(*arguments: str) -> dict[str, float]:
    output = subprocess.run(
        [sys.executable, __file__, "--worker", *arguments],
        check=True, capture_output=True, text=True, encoding="utf-8",
    ).stdout
    return json.loads(output.splitlines()[-1])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--module", type=Path, action="append", help="version to measure (repeatable)")
    parser.add_argument("--worker", nargs="+", help=argparse.SUPPRESS)
    options = parser.parse_args()
    if options.worker:
        kind, *rest = options.worker
        result = {
            "python": lambda: python_peak(Path(rest[0]), int(rest[1])),
            "process": lambda: process_peak(Path(rest[0]), rest[1]),
            "driver": lambda: driver_buffer(rest[0], rest[1] == "named"),
        }[kind]()
        print(json.dumps(result))
        return

    from support.source_db import SourceServer

    server = SourceServer(Path(tempfile.mkdtemp(prefix="walmart-measure-")))
    try:
        sources = {}
        for count in VOLUMES:
            sources[count] = server.new_source()
            sources[count].add_orders(count)
        print("| Version | Lignes par table | Objets Python (Mo) | Processus (Mo) "
              "| Fichiers temporaires de PostgreSQL (Mo) | Copie (s) |")
        print("|---|--:|--:|--:|--:|--:|")
        for module in options.module or [DAGS / "walmart_ingestion.py"]:
            path = str(module.resolve())
            for count, source in sources.items():
                python = worker("python", path, str(count))
                temporary = temporary_mb(source)
                process = worker("process", path, source.url)
                temporary = temporary_mb(source) - temporary
                print(f"| {module.name} | {count} | {python['python_mb']:.1f} "
                      f"| {process['process_mb']:.1f} | {temporary:.1f} "
                      f"| {process['seconds']:.1f} |", flush=True)
        print("\n| Lecture de order_items | Lignes | Reçu par le pilote (Mo) |\n|---|--:|--:|")
        for kind, label in (("client", "requête simple"), ("named", "curseur nommé, 1 000 lignes")):
            for count, source in sources.items():
                driver = worker("driver", source.url, kind)
                print(f"| {label} | {count} | {driver['driver_mb']:.1f} |", flush=True)
    finally:
        server.close()


if __name__ == "__main__":
    main()
