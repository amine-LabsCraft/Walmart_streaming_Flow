"""scripts/verifier-projet.ps1, played against simulated services.

The real script runs in a small copy of the project whose test files are
reduced to one line. Docker is a command that prints a saved answer; Airflow,
Prometheus, Grafana and Order Pulse are one HTTP server of the test. Nothing
of the real platform is started, stopped or read.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import socket
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "verifier-projet.ps1"
POWERSHELL = shutil.which("powershell.exe")
if not (POWERSHELL and shutil.which("node")):
    pytest.skip("needs Windows PowerShell and Node.js", allow_module_level=True)

TEXT = SCRIPT.read_text(encoding="utf-8-sig")
TEST_FILES = re.findall(r"Fichier = '(test_\w+\.py)'", TEXT)


def services(name: str) -> list[str]:
    return re.findall(r"'([\w-]+)'", re.search(rf"\${name} = ((?:.+,\s+)*.+)", TEXT)[1])


PLATFORM, OBSERVABILITY = services("ServicesPlateforme"), services("ServicesObservabilite")
HEALTHY = {name: {"status": "healthy"} for name in ("metadatabase", "scheduler", "dag_processor")}
IDLE = {"mode": "idle", "interval_seconds": 10.0, "last_error": None}


# -- Simulated services -----------------------------------------------------


class Services(ThreadingHTTPServer):
    """Answers like Airflow, Prometheus, Alertmanager, Grafana and Order Pulse."""

    # On Windows, "reuse" would let two servers share one port.
    allow_reuse_address = False

    def __init__(self, port: int, airflow: dict, generator: object) -> None:
        self.answers = {
            "/api/v2/monitor/health": airflow, "/-/ready": "OK",
            "/api/health": {"database": "ok"}, "/api/status": generator,
        }
        self.requests: list[str] = []
        super().__init__(("127.0.0.1", port), Handler)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        self.server.requests.append(f"{self.command} {self.path}")
        answer = self.server.answers.get(self.path)
        body = (answer if isinstance(answer, str) else json.dumps(answer)).encode()
        self.send_response(200 if answer is not None else 404)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    do_POST = do_GET

    def log_message(self, *_: object) -> None:
        return None


def on_free_port(occupy):
    """Occupy the first free port of the range Order Pulse uses."""
    for port in range(5051, 5100):
        try:
            return port, occupy(port)
        except OSError:
            continue
    pytest.skip("no free port between 5051 and 5099")


def closed_port(port: int) -> socket.socket:
    """A reserved port that refuses connections."""
    reserved = socket.socket()
    try:
        reserved.bind(("127.0.0.1", port))
    except OSError:
        reserved.close()
        raise
    return reserved


@dataclass
class Case:
    arguments: str = ""
    running: list[str] = field(default_factory=list)
    status: dict[str, str] = field(default_factory=dict)  # Docker status of one service
    docker_stopped: bool = False
    airflow: dict = field(default_factory=lambda: HEALTHY)
    generator: object = field(default_factory=lambda: IDLE)
    target: str | None = None  # port written in generator-targets.json
    tests: dict[str, str] = field(default_factory=dict)
    guides: str = "console.log('0 fichier')"
    python: str = "{tools}/python.cmd"  # see PYTHON_THAT_PASSES


@dataclass
class Outcome:
    code: int
    output: str
    docker: list[str]
    requests: list[str]

    def line(self, name: str) -> str:
        return next(line.strip() for line in self.output.splitlines() if f" {name}" in line)


# Stands for the project's Python where the local tests are not the subject:
# every package is there and each test file reports one test passed.
PYTHON_THAT_PASSES = """@echo off
:next
if "%~1"=="-c" exit /b 0
if "%~1"=="" exit /b 1
if "%~1"=="--junitxml" (copy /y "%~dp0report.xml" "%~2" >nul & exit /b 0)
shift /1
goto next
"""
REPORT = '<testsuites><testsuite><testcase name="test_something"/></testsuite></testsuites>'
REAL_PYTHON = sys.executable

FULL = [*PLATFORM, *OBSERVABILITY]
CASES = {
    "local": Case(python=REAL_PYTHON),
    "airflow alone": Case("-Mode Plateforme", PLATFORM),
    "observability": Case("-Mode Plateforme -AvecObservabilite", FULL),
    "observability missing": Case("-Mode Plateforme -AvecObservabilite", PLATFORM),
    "docker stopped": Case("-Mode Plateforme", docker_stopped=True),
    "sick services": Case("-Mode Plateforme", PLATFORM, {
        "redis": "Up 2 minutes (unhealthy)", "airflow-worker": "Exited (1) 3 minutes ago",
        "airflow-scheduler": "Up 5 seconds (health: starting)",
    }),
    "sick scheduler": Case(
        "-Mode Plateforme", PLATFORM, airflow={**HEALTHY, "scheduler": {"status": "unhealthy"}}
    ),
    "idle": Case("-Mode Session -PortGenerateur {port}", PLATFORM),
    "running": Case(
        "-Mode Session", PLATFORM, generator={"mode": "running", "interval_seconds": 30}, target="{port}"
    ),
    "generator error": Case("-Mode Session", PLATFORM, generator={
        "mode": "error", "interval_seconds": 10, "last_error": "server at 10.1.2.3 refused",
    }, target="{port}"),
    "stale target": Case("-Mode Session", PLATFORM, target="{closed}"),
    "no target": Case("-Mode Session", PLATFORM),
    "target out of range": Case("-Mode Session", PLATFORM, target="8080"),
    "port out of range": Case("-Mode Session -PortGenerateur 8080", PLATFORM),
    "another application": Case("-Mode Session", PLATFORM, generator={"hello": 1}, target="{port}"),
    "business check fails": Case(tests={
        "test_gold_reconciliation.py": "def test_ticket_total(): assert 41.98 == 42\ndef test_other(): pass"
    }, python=REAL_PYTHON),
    "check skipped": Case(tests={
        "test_ingestion.py": "import pytest\npytest.skip('PostgreSQL absent', allow_module_level=True)"
    }, python=REAL_PYTHON),
    "missing packages": Case(python="absent.exe"),
    "broken guide": Case(guides="throw new Error('ticket-42.md')"),
}


def play(case: Case, folder: Path, closed: int) -> Outcome:
    port, server = on_free_port(lambda port: Services(port, case.airflow, case.generator))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    for name in TEST_FILES:
        content = case.tests.get(name, "def test_something(): pass")
        path = folder / "tests" / name
        path.parent.mkdir(exist_ok=True)
        path.write_text(content, encoding="utf-8")
    (folder / "scripts").mkdir()
    shutil.copyfile(SCRIPT, folder / "scripts" / SCRIPT.name)
    (folder / "Docs").mkdir()
    (folder / "Docs" / "actualiser-visite.mjs").write_text(case.guides, encoding="utf-8")
    if case.target:
        target = folder / "airflow" / "monitoring" / "runtime" / "generator-targets.json"
        target.parent.mkdir(parents=True)
        address = "host.docker.internal:" + case.target.format(port=port, closed=closed)
        target.write_text(json.dumps([{"targets": [address], "labels": {}}]), encoding="utf-8")

    published = {"airflow-apiserver": 8080, "prometheus": 9090, "grafana": 3000, "alertmanager": 9093}
    containers = [
        json.dumps({
            "Labels": f"com.docker.compose.project=airflow,com.docker.compose.service={name},maintainer=x",
            "State": "exited" if "Exited" in case.status.get(name, "") else "running",
            "Status": case.status.get(name, "Up 2 minutes (healthy)"),
            "Ports": f"0.0.0.0:{port}->{published[name]}/tcp, [::]:{port}->{published[name]}/tcp"
            if name in published else "6379/tcp",
        }) for name in case.running
    ]
    tools = folder / "bin"
    tools.mkdir()
    (tools / "python.cmd").write_text(PYTHON_THAT_PASSES, encoding="ascii")
    (tools / "report.xml").write_text(REPORT, encoding="ascii")
    (tools / "answer.txt").write_text("\n".join(containers), encoding="utf-8")
    ending = "echo cannot connect 1>&2\nexit /b 1" if case.docker_stopped else 'type "%~dp0answer.txt"\nexit /b 0'
    (tools / "docker.cmd").write_text(f'@echo off\necho %*>>"%~dp0calls.txt"\n{ending}\n', encoding="ascii")

    result = subprocess.run(
        [POWERSHELL, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(folder / "scripts" / SCRIPT.name),
         *case.arguments.format(port=port).split(), "-Python", case.python.format(tools=tools)],
        env={**os.environ, "PATH": f"{tools}{os.pathsep}{os.environ['PATH']}"},
        capture_output=True, text=True, encoding="oem", errors="replace",
        # Its own console: the accents do not depend on the "chcp" of the caller.
        creationflags=subprocess.CREATE_NO_WINDOW,
    )
    server.shutdown()
    server.server_close()
    calls = tools / "calls.txt"
    docker = calls.read_text(encoding="oem").splitlines() if calls.exists() else []
    return Outcome(result.returncode, result.stdout + result.stderr, docker, server.requests)


@pytest.fixture(scope="module")
def outcomes(tmp_path_factory):
    folders = [tmp_path_factory.mktemp("project") for _ in CASES]
    closed, reserved = on_free_port(closed_port)
    with reserved, ThreadPoolExecutor(5) as pool:
        return dict(zip(CASES, pool.map(play, CASES.values(), folders, [closed] * len(CASES))))


# -- Local mode -------------------------------------------------------------


def test_local_mode_asks_nothing_to_any_service(outcomes):
    outcome = outcomes["local"]
    assert (outcome.code, outcome.docker, outcome.requests) == (0, [], [])
    assert outcome.output.count("non exécuté") == 4 + 1  # four lines and the total


def test_failed_business_check_is_named_and_stops_nothing_else(outcomes):
    outcome = outcomes["business check fails"]
    assert outcome.code == 1
    assert "échoué" in outcome.line("Ticket de 42") and "test_ticket_total" in outcome.output
    assert "réussi" in outcome.line("Graphe du DAG")


def test_skipped_check_is_never_reported_as_passed(outcomes):
    line = outcomes["check skipped"].line("Copie par lots")
    assert line.startswith("non exécuté") and "PostgreSQL absent" in line
    assert "réussi" not in line


def test_missing_packages_are_a_failure_with_the_command_to_run(outcomes):
    outcome = outcomes["missing packages"]
    assert outcome.code == 1
    assert "uv sync --group verification --inexact" in outcome.output
    assert outcome.line("Ticket de 42").startswith("non exécuté")


def test_broken_guide_is_named_without_a_stack_trace(outcomes):
    outcome = outcomes["broken guide"]
    assert outcome.code == 1
    assert outcome.line("[statique] Guides").endswith(": Error: ticket-42.md")
    assert "node:internal" not in outcome.output


# -- Platform mode ----------------------------------------------------------


def test_airflow_alone_is_a_normal_platform(outcomes):
    outcome = outcomes["airflow alone"]
    assert outcome.code == 0
    assert all(outcome.line(name).startswith("réussi") for name in [*PLATFORM, "Santé interne"])
    assert outcome.line("Prometheus, Grafana").startswith("non exécuté")
    assert outcome.line("Order Pulse").startswith("non exécuté")
    assert outcome.requests == ["GET /api/v2/monitor/health"]


def test_observability_is_checked_on_request(outcomes):
    present, missing = outcomes["observability"], outcomes["observability missing"]
    assert (present.code, missing.code) == (0, 1)
    assert present.requests == ["GET /api/v2/monitor/health", "GET /-/ready", "GET /api/health", "GET /-/ready"]
    assert all(present.line(f"{name} : répond").startswith("réussi") for name in ("Prometheus", "Grafana", "Alertmanager"))
    assert "conteneur absent" in missing.line("prometheus")
    assert missing.line("airflow-worker").startswith("réussi")


def test_stopped_docker_and_sick_services_fail(outcomes):
    assert outcomes["docker stopped"].code == 1
    assert "Docker Desktop est arrêté" in outcomes["docker stopped"].output
    sick = outcomes["sick services"]
    assert sick.code == 1
    assert "contrôle de santé échoue" in sick.line("redis")
    assert "arrêté (Exited (1)" in sick.line("airflow-worker")
    assert "relancez dans une minute" in sick.line("airflow-scheduler")
    assert "en défaut : scheduler" in outcomes["sick scheduler"].output
    assert outcomes["sick scheduler"].code == 1


# -- Session mode -----------------------------------------------------------


def test_paused_generation_is_a_normal_state(outcomes):
    outcome = outcomes["idle"]
    assert outcome.code == 0
    assert "génération en pause (état normal)" in outcome.output
    assert outcome.requests[-1] == "GET /api/status"


def test_saved_port_is_used(outcomes):
    assert outcomes["running"].code == 0
    assert "une commande toutes les 30 s" in outcomes["running"].output


@pytest.mark.parametrize("name, message", [
    ("stale target", "peut-être périmé"),
    ("no target", "pas encore enregistré son port"),
    ("target out of range", "hors de 5050 à 5099"),
    ("another application", "une autre application répond"),
], ids=["stale", "absent", "out of range", "another application"])
def test_unreachable_generator_explains_how_to_give_the_port(outcomes, name, message):
    outcome = outcomes[name]
    assert outcome.code == 1
    assert message in outcome.output and "-PortGenerateur" in outcome.output


def test_generator_error_is_told_apart_from_a_closed_application(outcomes):
    outcome = outcomes["generator error"]
    assert outcome.code == 1
    assert "arrêtée sur une erreur" in outcome.output
    assert "10.1.2.3" not in outcome.output  # raw message left in the application


def test_port_out_of_range_is_refused_before_any_check(outcomes):
    outcome = outcomes["port out of range"]
    assert outcome.code != 0
    assert (outcome.docker, outcome.requests) == ([], [])


# -- Every mode -------------------------------------------------------------


def test_services_are_only_read(outcomes):
    for outcome in outcomes.values():
        assert all(call.startswith("ps --all ") for call in outcome.docker)
        assert all(request.startswith("GET ") for request in outcome.requests)


def test_script_lists_the_services_of_the_compose_files():
    compose = [
        yaml.safe_load((ROOT / "airflow" / name).read_bytes())["services"]
        for name in ("docker-compose.yaml", "monitoring/docker-compose.monitoring.yml")
    ]
    lasting = lambda service: service.get("restart", "no") != "no"  # noqa: E731
    platform = {name for name, service in compose[0].items() if name != "airflow-init"}
    observability = {name for name, service in compose[1].items() if service.get("profiles") and lasting(service)}
    assert (set(PLATFORM), set(OBSERVABILITY)) == (platform, observability)
