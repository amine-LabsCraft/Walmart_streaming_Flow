"""The real Alertmanager and Prometheus on this PC, facing a double mailbox.

Everything stays on 127.0.0.1. The delays are shortened; the rules, grouping,
routes, inhibitions and templates are the ones of the project.
"""

from __future__ import annotations

import json
import re
import socket
import subprocess
import time
import urllib.request
from datetime import datetime, timezone
from email import message_from_bytes, policy
from email.message import EmailMessage
from pathlib import Path
from typing import Callable

import yaml
from aiosmtpd.controller import Controller

from support.tools import MONITORING, load_script, tool

RULE_FILES = sorted((MONITORING / "prometheus" / "rules").glob("*.yml"))
RULES = {
    rule["alert"]: rule
    for file in RULE_FILES
    for group in yaml.safe_load(file.read_text(encoding="utf-8"))["groups"]
    for rule in group["rules"]
}
RECIPIENT = "destinataire@example.invalid"  # the project writes to one address
QUIET = 1.6  # seconds without a message: three group intervals
RETRIES = 10  # seconds during which Alertmanager insists before the next interval

render_config = load_script(MONITORING / "alertmanager" / "render_config.py")


def free_port() -> int:
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


def wait_until(condition: Callable[[], bool], seconds: float = 20) -> bool:
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        if condition():
            return True
        time.sleep(0.05)
    return condition()


class Mailbox:
    """A mail server of this PC that keeps what it receives."""

    def __init__(self) -> None:
        self.messages: list[tuple[str, EmailMessage]] = []  # (address, message)
        self.broken = False
        self.refused: set[str] = set()
        self.attempts = 0
        self._read = 0
        self.port = free_port()
        self._controller = Controller(self, hostname="127.0.0.1", port=self.port)
        self._controller.start()

    def close(self) -> None:
        self._controller.stop()

    async def handle_MAIL(self, server, session, envelope, address, options) -> str:
        self.attempts += 1
        if self.broken:
            return "451 Temporary failure"
        envelope.mail_from = address
        return "250 OK"

    async def handle_RCPT(self, server, session, envelope, address, options) -> str:
        if address in self.refused:
            return "550 Unknown mailbox"
        envelope.rcpt_tos.append(address)
        return "250 OK"

    async def handle_DATA(self, server, session, envelope) -> str:
        message = message_from_bytes(envelope.content, policy=policy.default)
        self.messages += [(address, message) for address in envelope.rcpt_tos]
        return "250 OK"

    def receive(self, count: int) -> list[tuple[str, EmailMessage]]:
        """Exactly ``count`` new messages: wait for them, then check that no other follows."""
        wait_until(lambda: len(self.messages) >= self._read + count)
        time.sleep(QUIET)
        received = self.messages[self._read:]
        self._read = len(self.messages)
        assert len(received) == count, [(address, message["Subject"]) for address, message in received]
        return received


def body(message: EmailMessage, kind: str = "plain") -> str:
    return message.get_body((kind,)).get_content().replace("\r\n", "\n")


def one_second(text: str) -> str:
    """The same rules, without their waiting times."""
    return re.sub(r"^(\s+for): \d+m$", r"\1: 1s", text, flags=re.MULTILINE)


class Server:
    """A program started for one test, on a free port of 127.0.0.1."""

    def __init__(self, folder: Path, name: str, *options: str) -> None:
        self._command = [tool(name), *options]
        self._folder = folder
        self._log = folder / f"{name}.log"
        self.start()

    def start(self) -> None:
        self.port = free_port()
        with self._log.open("ab") as log:
            self._process = subprocess.Popen([*self._command, f"--web.listen-address=127.0.0.1:{self.port}"],
                                             cwd=self._folder, stdout=log, stderr=log)
        assert wait_until(self._ready), self._log.read_text(encoding="utf-8")

    def _ready(self) -> bool:
        try:
            return bool(self.get("/-/ready"))
        except OSError:
            return False

    def stop(self) -> None:
        self._process.terminate()
        self._process.wait()

    def get(self, path: str) -> str:
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}", timeout=5) as answer:
            return answer.read().decode()


class Prometheus(Server):
    """The project's configuration, reduced to the exporter and to one second."""

    def __init__(self, folder: Path, exporter_port: int, alertmanager_port: int) -> None:
        rules = folder / "rules"
        rules.mkdir()
        for file in RULE_FILES:
            (rules / file.name).write_text(one_second(file.read_text(encoding="utf-8")), encoding="utf-8")
        config = yaml.safe_load((MONITORING / "prometheus" / "prometheus.yml").read_text(encoding="utf-8"))
        config["global"].update(scrape_interval="1s", evaluation_interval="1s")
        config["rule_files"] = ["rules/*.yml"]
        config["alerting"]["alertmanagers"][0]["static_configs"][0]["targets"] = [f"127.0.0.1:{alertmanager_port}"]
        exporter = next(job for job in config["scrape_configs"] if job["job_name"] == "walmart-exporter")
        exporter["static_configs"][0]["targets"] = [f"127.0.0.1:{exporter_port}"]
        config["scrape_configs"] = [exporter]
        (folder / "prometheus.yml").write_text(yaml.safe_dump(config), encoding="utf-8")
        super().__init__(folder, "prometheus", "--config.file=prometheus.yml", "--storage.tsdb.path=measures")


class Alertmanager(Server):
    def __init__(self, folder: Path, mailbox: Mailbox, env: dict[str, str] | None = None,
                 change: Callable[[str], str] = lambda text: text) -> None:
        settings = render_config.read_settings({
            "WALMART_ALERT_RECIPIENTS": RECIPIENT,
            "WALMART_ALERT_EMAIL_ENABLED": "true",
            "WALMART_ALERT_FROM": "expediteur@example.invalid",
            "WALMART_SMTP_HOST": f"127.0.0.1:{mailbox.port}",
            **(env or {}),
        })
        template = (MONITORING / "alertmanager" / "alertmanager.yml").read_text(encoding="utf-8")
        text = render_config.render(settings, template)
        for delay in ("group_wait: 30s", "group_interval: 5m"):
            assert text.count(delay) == 1
        text = change(text.replace("group_wait: 30s", "group_wait: 300ms").replace("group_interval: 5m", "group_interval: 500ms"))
        hosts = re.findall(r'"smtp_smarthost": "([^:"]+)', text)
        assert set(hosts) <= {"127.0.0.1"}, "the tests only talk to this PC"
        (folder / "alertmanager.yml").write_text(text, encoding="utf-8")
        self.started: dict[str, str] = {}
        super().__init__(folder, "alertmanager", "--config.file=alertmanager.yml", "--storage.path=data",
                         "--cluster.listen-address=",
                         # Save what was sent every second: Windows cannot ask politely for a stop.
                         "--data.maintenance-interval=1s")

    def _post(self, alerts: list[dict]) -> None:
        request = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/v2/alerts", json.dumps(alerts).encode(), {"Content-Type": "application/json"})
        urllib.request.urlopen(request, timeout=5).close()

    def _alert(self, name: str) -> dict:
        rule = RULES[name]
        # Prometheus replaces the measured values; an invented one is enough here.
        texts = {key: re.sub(r"\{\{.*?\}\}", "42", text) for key, text in rule["annotations"].items()}
        return {"labels": {"alertname": name, **rule["labels"]}, "annotations": texts, "startsAt": self.started[name]}

    def fire(self, *names: str, started: datetime | None = None) -> None:
        """Alerts that start, or that go on: Prometheus repeats them the same way."""
        moment = (started or datetime.now(timezone.utc)).isoformat()
        for name in names:
            self.started.setdefault(name, moment)
        self._post([self._alert(name) for name in names])

    def resolve(self, *names: str) -> None:
        now = datetime.now(timezone.utc).isoformat()
        self._post([{**self._alert(name), "endsAt": now} for name in names])
        for name in names:
            self.started.pop(name)
