"""Evaluate the report's own DAX measures, without Power BI Desktop.

The engine is ``msmdsrv.exe``, installed with SQL Server Analysis Services. The
tests start their own process: temporary folder, loopback address, free port,
ended with the test. It never opens a PBIX, never reaches Power BI Desktop,
Databricks or the Analysis Services service of the computer.

Tables come from the project's dbt SQL, measures from the three published ``.dax``
files. This proves the logic of the formulas. Power BI Desktop embeds a more
recent engine: what the visuals show still has to be checked there.
"""

from __future__ import annotations

import base64
import datetime as dt
import json
import os
import re
import shutil
import socket
import subprocess
import time
from decimal import Decimal
from pathlib import Path
from typing import Any, Iterable

import pytest

from support.mini_dbt import ROOT

REPORT = ROOT / "powerbi" / "rapport"
BASE = REPORT / "mesures-ajoutees.dax"
TEXTS = REPORT / "v2" / "mesures-v2.dax"
ALERTS = REPORT / "sept-pages" / "mesures-alertes.dax"
PROGRAMS = Path(os.environ.get("ProgramFiles", "C:/Program Files"))
ENGINES = "Microsoft SQL Server/MSAS*/OLAP/bin/msmdsrv.exe"
CLIENTS = (
    "Microsoft SQL Server Management Studio*/Release/Common7/IDE/Microsoft.AnalysisServices.AdomdClient.dll",
    "Microsoft.NET/ADOMD.NET/*/Microsoft.AnalysisServices.AdomdClient.dll",
)
# Same tables and relationships as the semantic model of the report.
RELATIONSHIPS = {
    "customer_id": "dim_customer", "date_key": "dim_date", "employee_id": "dim_employee",
    "order_profile_key": "dim_order_profile", "product_id": "dim_product",
    "store_id": "dim_store", "time_key": "dim_time",
}
TABLES = ["fact_orders", *RELATIONSHIPS.values()]
# Power Query writes on each sale the moment it read Gold, in UTC.
REFRESHED = dt.datetime(2026, 10, 12, 14, 5)


def read_measures(source: Path | str) -> dict[str, str]:
    """Measure name -> expression, from a file or a text made of ``Name =`` blocks."""
    text = source.read_text(encoding="utf-8-sig") if isinstance(source, Path) else source
    measures: dict[str, list[str]] = {}
    current = None
    for line in text.splitlines():
        if line.startswith("//"):
            continue
        title = re.match(r"^(?!VAR\b|RETURN\b)([^\s=(){}\"][^=\n]*?) =$", line)
        if title:
            current = title[1]
            if current in measures:
                raise ValueError(f"measure defined twice: {current}")
            measures[current] = []
        elif current:
            measures[current].append(line)
    return {name: "\n".join(lines).strip() for name, lines in measures.items()}


def published_measures() -> dict[str, str]:
    """Every measure of the report. Each one is written in a single file."""
    measures: dict[str, str] = {}
    for part in (read_measures(BASE), read_measures(TEXTS), alert_formulas()[0]):
        if repeated := measures.keys() & part.keys():
            raise ValueError(f"measures written in two files: {sorted(repeated)}")
        measures |= part
    return measures


def alert_formulas() -> tuple[dict[str, str], dict[str, dict[str, Any]]]:
    """Measures of the Alertes page, and the four tables that hold its settings."""
    text = ALERTS.read_text(encoding="utf-8")
    formulas = read_measures(text)
    tables = {}
    for name in [name for name in formulas if name.startswith("param_")]:
        (columns,) = re.findall(rf"^// Colonnes? : (.+)\.\n{name} =$", text, re.M)
        columns, expression = columns.split(", "), formulas.pop(name)
        series = expression.startswith("GENERATESERIES")
        tables[name] = {
            "name": name,
            "columns": [
                {"type": "calculatedTableColumn", "name": column, "sourceColumn": "[Value]" if series else f"[{column}]",
                 "dataType": ("double" if "0.5" in expression else "int64") if series or column == "ordre" else "string"}
                for column in columns
            ],
            "partitions": [{"name": name, "source": {"type": "calculated", "expression": expression}}],
        }
    return formulas, tables


def literal(value: Any) -> str:
    """A DATATABLE constant."""
    if value is None:
        return "BLANK()"
    if isinstance(value, bool):
        return str(value).upper()
    if isinstance(value, (int, float, Decimal)):
        return format(value, "f") if isinstance(value, Decimal) else repr(value)
    if isinstance(value, (dt.datetime, dt.date)):
        return f'"{value:%Y-%m-%d %H:%M:%S}"'
    return '"' + str(value).replace('"', '""') + '"'


def kind(values: Iterable[Any]) -> tuple[str, str]:
    """DATATABLE type and model type of a column."""
    sample = next((value for value in values if value is not None), "")
    if isinstance(sample, bool):
        return "BOOLEAN", "boolean"
    if isinstance(sample, int):
        return "INTEGER", "int64"
    if isinstance(sample, (float, Decimal)):
        return "DOUBLE", "double"
    if isinstance(sample, (dt.datetime, dt.date)):
        return "DATETIME", "dateTime"
    return "STRING", "string"


def table_definition(name: str, rows: list[dict[str, Any]], measures: dict[str, str]) -> dict[str, Any]:
    columns = list(rows[0])
    kinds = {column: kind(row[column] for row in rows) for column in columns}
    header = ", ".join(f'"{column}", {kinds[column][0]}' for column in columns)
    body = ",\n".join("{" + ", ".join(literal(row[column]) for column in columns) + "}" for row in rows)
    return {
        "name": name,
        "columns": [
            {"type": "calculatedTableColumn", "name": column, "sourceColumn": f"[{column}]",
             "dataType": kinds[column][1]}
            for column in columns
        ],
        "partitions": [{
            "name": name,
            "source": {"type": "calculated", "expression": f"DATATABLE ( {header}, {{\n{body}\n}} )"},
        }],
        "measures": [{"name": measure, "expression": text} for measure, text in measures.items()],
    }


class DaxError(Exception):
    """The engine refused a command or a query."""


class DaxEngine:
    """A private Analysis Services process and the client that talks to it."""

    def __init__(self, folder: Path) -> None:
        engine = self._locate("WALMART_TEST_DAX_ENGINE", [ENGINES])
        client = self._locate("WALMART_TEST_ADOMD", CLIENTS)
        self.folder = folder
        folder.mkdir(parents=True, exist_ok=True)
        with socket.socket() as probe:
            probe.bind(("127.0.0.1", 0))
            self.port = probe.getsockname()[1]
        (folder / "msmdsrv.ini").write_text(self._settings(), encoding="utf-8")
        self.process = subprocess.Popen(
            [str(engine), "-c", "-s", str(folder)], stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            creationflags=subprocess.CREATE_NO_WINDOW,
        )
        self.client = None
        try:
            self._wait()
            self.client = subprocess.Popen(
                ["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
                 str(Path(__file__).with_name("dax_client.ps1")), "-Dll", str(client), "-Port", str(self.port)],
                stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                creationflags=subprocess.CREATE_NO_WINDOW,
            )
        except BaseException:
            self.close()
            raise

    @staticmethod
    def _locate(variable: str, patterns: Iterable[str]) -> Path:
        chosen = os.environ.get(variable)
        found = [Path(chosen)] if chosen else [
            path for pattern in patterns for path in sorted(PROGRAMS.glob(pattern), reverse=True)
        ]
        for path in found:
            if path.is_file():
                return path
        pytest.skip("moteur DAX absent (voir tests/README.md)")

    def _settings(self) -> str:
        """Loopback only, bounded memory, no trace, no crash report, ends with this process."""
        here = str(self.folder)
        return f"""<ConfigurationSettings>
<DataDir>{here}</DataDir><TempDir>{here}</TempDir><LogDir>{here}</LogDir><BackupDir>{here}</BackupDir>
<DeploymentMode>2</DeploymentMode><RecoveryModel>1</RecoveryModel><Port>{self.port}</Port>
<PrivateProcess>{os.getpid()}</PrivateProcess><InstanceVisible>0</InstanceVisible><Language>1033</Language>
<Network><ListenOnlyOnLocalConnections>1</ListenOnlyOnLocalConnections></Network>
<Log><File>msmdsrv.log</File><MessageLogs>File</MessageLogs>
<Exception><CreateAndSendCrashReports>0</CreateAndSendCrashReports><CrashReportsFolder>{here}</CrashReportsFolder></Exception>
<FlightRecorder><Enabled>0</Enabled></FlightRecorder></Log>
<Memory><LowMemoryLimit>10</LowMemoryLimit><VertiPaqMemoryLimit>10</VertiPaqMemoryLimit>
<TotalMemoryLimit>15</TotalMemoryLimit></Memory>
</ConfigurationSettings>"""

    def _wait(self) -> None:
        limit = time.monotonic() + 40
        while time.monotonic() < limit:
            if self.process.poll() is not None:
                break
            try:
                socket.create_connection(("127.0.0.1", self.port), 0.5).close()
                return
            except OSError:
                time.sleep(0.1)
        log = self.folder / "msmdsrv.log"
        raise DaxError(f"the engine did not start: {log.read_text('utf-16', 'replace')[-600:] if log.exists() else ''}")

    def _send(self, text: str) -> Any:
        self.client.stdin.write(base64.b64encode(text.encode("utf-8")) + b"\n")
        self.client.stdin.flush()
        answer = self.client.stdout.readline()
        if not answer:
            raise DaxError("the client stopped")
        answer = json.loads(base64.b64decode(answer))
        if not answer["ok"]:
            state = "running" if self.process.poll() is None else f"stopped, code {self.process.returncode}"
            raise DaxError(f"{answer['error']} (engine {state})")
        return answer.get("tables")

    def load(self, name: str, tables: dict[str, list[dict[str, Any]]], measures: dict[str, str],
             roles: dict[str, str] | None = None) -> None:
        """Create or replace a model on invented data, as a refresh of the report would.

        ``roles`` gives, for each role, the stores it may see: a DAX condition on dim_store.
        """
        tables = {**tables, "fact_orders": [{**row, "actualise_le_utc": REFRESHED} for row in tables["fact_orders"]]}
        model = {
            "culture": "en-US",
            "tables": [
                table_definition(table, rows, measures if table == "fact_orders" else {})
                for table, rows in tables.items()
            ] + list(alert_formulas()[1].values()),
            "roles": [
                {"name": role, "modelPermission": "read",
                 "tablePermissions": [{"name": "dim_store", "filterExpression": condition}]}
                for role, condition in (roles or {}).items()
            ],
            "relationships": [
                {"name": column, "fromTable": "fact_orders", "fromColumn": column, "toTable": table,
                 "toColumn": column}
                for column, table in RELATIONSHIPS.items()
            ],
        }
        self._send("!" + json.dumps({"createOrReplace": {
            "object": {"database": name},
            "database": {"name": name, "compatibilityLevel": 1600, "model": model},
        }}, ensure_ascii=False))
        self._send("!" + json.dumps({"refresh": {"type": "full", "objects": [{"database": name}]}}))

    def query(self, model: str, text: str, role: str = "", account: str = "") -> list[list[list[Any]]]:
        """One list of rows per EVALUATE statement, as the author or as an account under a role."""
        return self._send(f"@{model}" + (f"\t{role}\t{account}" if role else "") + f"\n{text}")

    def values(self, model: str, measures: Iterable[str], *filters: str) -> dict[str, Any]:
        """Unformatted values of measures under filters. BLANK is None, never 0."""
        names = list(measures)
        row = "ROW ( " + ", ".join(f'"v{i}", [{name}]' for i, name in enumerate(names)) + " )"
        text = f"EVALUATE CALCULATETABLE ( {row}, {', '.join(filters)} )" if filters else f"EVALUATE {row}"
        return dict(zip(names, self.query(model, text)[0][0]))

    def close(self) -> None:
        if self.client:
            self.client.stdin.close()
            try:
                self.client.wait(10)
            except subprocess.TimeoutExpired:
                self.client.kill()
            self.client.stdout.close()
        if self.process.poll() is None:
            self.process.terminate()
            self.process.wait(20)
        shutil.rmtree(self.folder, ignore_errors=True)
