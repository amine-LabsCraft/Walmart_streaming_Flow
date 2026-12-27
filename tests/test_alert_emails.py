"""E-mails, from the settings to the mailbox. Nothing leaves this PC.

The addresses belong to example.invalid, a domain that cannot exist. Which
situations raise an alert is tested in test_alert_rules.py.
"""

from __future__ import annotations

import html
import json
import re
import subprocess
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
import yaml
from prometheus_client import CollectorRegistry, start_http_server

from support.alerting import (
    RECIPIENT, RETRIES, RULES, Alertmanager, Mailbox, Prometheus, body, free_port, render_config, wait_until,
)
from support.tools import MONITORING, load_script, tool

TEMPLATE = (MONITORING / "alertmanager" / "alertmanager.yml").read_text(encoding="utf-8")
OLD_LIST = ",".join(f"personne{n}@example.invalid" for n in (1, 2, 3))
SENT = sorted(name for name, rule in RULES.items() if rule["labels"]["severity"] != "none")

# -- Settings ---------------------------------------------------------------

COMPLETE = {
    "WALMART_ALERT_RECIPIENTS": RECIPIENT,
    "WALMART_ALERT_EMAIL_ENABLED": "true",
    "WALMART_ALERT_FROM": "expediteur@example.invalid",
    "WALMART_SMTP_HOST": "smtp.example.invalid:587",
    "WALMART_SMTP_USER": "compte@example.invalid",
}


@pytest.fixture
def password(tmp_path) -> Path:
    file = tmp_path / "smtp-password"
    file.write_text("mot-de-passe-invente")
    return file


def configuration(env: dict[str, str], password: Path) -> dict:
    return yaml.safe_load(render_config.render(render_config.read_settings(env, password), TEMPLATE))


def recipients(config: dict) -> list[str]:
    team, nobody = config["receivers"]
    assert "email_configs" not in nobody
    return [email["to"] for email in team["email_configs"]]


def test_complete_settings_reach_the_configuration(password):
    config = configuration({**COMPLETE, "WALMART_ALERT_REPEAT_INTERVAL": "2h"}, password)

    assert recipients(config) == [RECIPIENT]
    assert config["route"]["repeat_interval"] == "2h"
    assert config["global"] == {
        "smtp_smarthost": "smtp.example.invalid:587",
        "smtp_from": "Walmart Streaming Flow <expediteur@example.invalid>",
        "smtp_require_tls": True,
        "smtp_auth_username": "compte@example.invalid",
        "smtp_auth_password_file": str(password),
    }
    assert password.read_text() not in str(config)


def test_an_address_written_twice_counts_once(password):
    text = f" {RECIPIENT} ,, {RECIPIENT.upper()} , {RECIPIENT},"
    assert recipients(configuration({**COMPLETE, "WALMART_ALERT_RECIPIENTS": text}, password)) == [RECIPIENT]


def test_there_is_no_other_way_out(password):
    """One address in the whole configuration: no copy, no second receiver, no fallback route."""
    config = configuration(COMPLETE, password)
    assert set(re.findall(r"[\w.+-]+@[\w.-]+", json.dumps(config))) == {
        RECIPIENT, COMPLETE["WALMART_ALERT_FROM"], COMPLETE["WALMART_SMTP_USER"]}

    team, nobody = config["receivers"]
    assert set(team) == {"name", "email_configs"} and set(nobody) == {"name"}
    email, = team["email_configs"]
    assert email["to"] == RECIPIENT and set(email["headers"]) == {"Subject"}  # neither Cc nor Bcc
    assert email["send_resolved"] is True  # the end of an incident follows the same way

    def receivers(route: dict) -> set[str]:
        return {route.get("receiver", "team")}.union(*(receivers(child) for child in route.get("routes", [])))

    assert receivers(config["route"]) == {"team", "nobody"}


@pytest.mark.parametrize("setting, value", [
    ("WALMART_ALERT_RECIPIENTS", ""),
    ("WALMART_ALERT_RECIPIENTS", OLD_LIST),
    ("WALMART_ALERT_RECIPIENTS", f"{RECIPIENT},autre@example.invalid"),
    ("WALMART_ALERT_RECIPIENTS", f"{RECIPIENT},autre example.invalid"),
    ("WALMART_ALERT_RECIPIENTS", "destinataire example.invalid"),
    ("WALMART_ALERT_RECIPIENTS", "{{ .x }}@example.invalid"),
    ("WALMART_ALERT_RECIPIENTS_EXPECTED", "2"),
    ("WALMART_ALERT_RECIPIENTS_EXPECTED", "0"),
    ("WALMART_ALERT_RECIPIENTS_EXPECTED", "un"),
    ("WALMART_ALERT_REPEAT_INTERVAL", "4 heures"),
    ("WALMART_ALERT_EMAIL_ENABLED", ""),
    ("WALMART_ALERT_EMAIL_ENABLED", "false"),
    ("WALMART_ALERT_FROM", ""),
    ("WALMART_SMTP_HOST", ""),
    ("WALMART_SMTP_HOST", "smtp.example.invalid"),
    ("WALMART_SMTP_USER", ""),
])
def test_doubt_disables_the_sending(password, setting, value):
    env = {**COMPLETE, setting: value}
    settings = render_config.read_settings(env, password)

    assert setting.removesuffix("_EXPECTED") in " ".join(settings.problems)
    assert "@" not in " ".join([*settings.problems, settings.recipients_status])
    config = configuration(env, password)
    assert recipients(config) == [] and config["global"] == {}


@pytest.mark.parametrize("content", [None, ""])
def test_missing_password_disables_the_sending(tmp_path, content):
    file = tmp_path / "smtp-password"
    if content is not None:
        file.write_text(content)
    settings = render_config.read_settings(COMPLETE, file)
    assert settings.problems == ["mot de passe SMTP absent : alertmanager/secrets/smtp-password"]


def test_platform_starts_without_settings(tmp_path, monkeypatch, capsys):
    """The usual command must keep working: a valid file, and no error."""
    for name in COMPLETE:
        monkeypatch.delenv(name, raising=False)
    output = tmp_path / "alertmanager.yml"
    render_config.main(["--output", str(output)])

    assert recipients(yaml.safe_load(output.read_text(encoding="utf-8"))) == []
    assert "Envoi des e-mails désactivé" in capsys.readouterr().out


def test_check_never_shows_an_address(tmp_path, capsys):
    file = tmp_path / "alertes"
    file.write_text("# commentaire\nWALMART_ALERT_RECIPIENTS=" + f"{RECIPIENT},faux\nWALMART_ALERT_FROM=\n")
    render_config.main(["--check", "--env-file", str(file)])
    shown = capsys.readouterr().out
    assert "1 destinataire(s) distinct(s) sur 1" in shown and "position 2" in shown
    assert "@" not in shown and "faux" not in shown


def test_example_lists_every_setting():
    example = render_config.read_env_file(MONITORING / ".env.alertes.example")
    used = set(re.findall(r'value\("(\w+)"', (MONITORING / "alertmanager" / "render_config.py").read_text(encoding="utf-8")))
    assert set(example) == used
    assert example["WALMART_ALERT_RECIPIENTS_EXPECTED"] == "1"
    assert example["WALMART_ALERT_EMAIL_ENABLED"] == "false"
    addresses = re.findall(r"[\w.+-]+@([\w.-]+)", " ".join(example.values()))
    assert len(addresses) == 3 and set(addresses) == {"example.invalid"}


def test_private_settings_reach_one_container_only():
    services = yaml.safe_load((MONITORING / "docker-compose.monitoring.yml").read_text(encoding="utf-8"))["services"]
    assert [name for name, service in services.items() if ".env.alertes" in json.dumps(service)] == ["alertmanager-config"]
    writer, reader = services["alertmanager-config"], services["alertmanager"]
    assert writer["env_file"] == [{"path": "./monitoring/.env.alertes.local", "required": False}]
    assert (writer["restart"], writer["network_mode"]) == ("no", "none")
    assert f"--config.file={writer['command'][-1]}" in reader["command"] and writer["command"][-2] == "--output"
    assert reader["depends_on"] == {"alertmanager-config": {"condition": "service_completed_successfully"}}
    assert all(port.startswith("127.0.0.1:") for port in reader["ports"])


# -- From the alert to the mailbox ------------------------------------------


@pytest.fixture
def mailbox():
    mailbox = Mailbox()
    yield mailbox
    mailbox.close()


@pytest.fixture
def start(tmp_path, mailbox):
    """Starts Alertmanager with the project's configuration, plus some changes."""
    started = []

    def start(**options) -> Alertmanager:
        started.append(Alertmanager(tmp_path, mailbox, **options))
        return started[-1]

    yield start
    for alertmanager in started:
        alertmanager.stop()


@pytest.mark.parametrize("enabled", ["true", "false"])
def test_configuration_is_accepted_by_alertmanager(tmp_path, password, enabled):
    file = tmp_path / "alertmanager.yml"
    env = {**COMPLETE, "WALMART_ALERT_EMAIL_ENABLED": enabled}
    file.write_text(render_config.render(render_config.read_settings(env, password), TEMPLATE), encoding="utf-8")
    result = subprocess.run([tool("amtool"), "check-config", str(file)], capture_output=True, text=True, encoding="utf-8")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "1 templates" in result.stdout and "SUCCESS" in result.stdout


def test_life_of_an_incident(start, mailbox):
    """One message when it starts, one when it ends, whatever is repeated."""
    alertmanager = start(env={"WALMART_ALERT_RECIPIENTS": f"{RECIPIENT}, {RECIPIENT}"})
    for _ in range(3):
        alertmanager.fire("WalmartSourceUnavailable")
        time.sleep(0.3)
    opened = mailbox.receive(1)
    for _ in range(3):
        alertmanager.fire("WalmartSourceUnavailable")
        time.sleep(0.3)
    mailbox.receive(0)
    alertmanager.resolve("WalmartSourceUnavailable")
    closed = mailbox.receive(1)

    for messages, state in ((opened, "incident en cours"), (closed, "retour à la normale")):
        for address, message in messages:
            assert address == message["To"] == RECIPIENT
            assert message["Cc"] is None and message["Bcc"] is None
            assert message["Subject"] == f"[Walmart Streaming Flow] Critique : Base source PostgreSQL, {state}"

    alertmanager.fire("WalmartSourceUnavailable")  # the same failure again: a new incident
    assert all("incident en cours" in message["Subject"] for _, message in mailbox.receive(1))


def test_reminder_after_the_chosen_delay(start, mailbox):
    alertmanager = start(change=lambda text: text.replace("repeat_interval: 4h", "repeat_interval: 3s"))
    alertmanager.fire("WalmartSourceUnavailable")
    mailbox.receive(1)
    assert wait_until(lambda: len(mailbox.messages) == 2, 6)


def test_pause_then_end_of_the_pause(start, mailbox):
    alertmanager = start()
    alertmanager.fire("WalmartNotificationsPaused")
    alertmanager.fire("WalmartSourceUnavailable", "WalmartGoldRejected")
    mailbox.receive(0)
    assert mailbox.attempts == 0

    alertmanager.resolve("WalmartNotificationsPaused")  # both incidents are still there
    subjects = {message["Subject"].split(" : ")[1] for _, message in mailbox.receive(2)}
    assert subjects == {"Base source PostgreSQL, incident en cours", "Gold, incident en cours"}


@pytest.mark.parametrize("cause, effects", [
    ("WalmartSourceUnavailable", ["WalmartOrdersWithoutItems", "WalmartGeneratorFailed", "WalmartGeneratorStalled",
                                  "WalmartPipelineFailed", "WalmartHourlyPipelineLate", "WalmartSourceToGoldLag"]),
    ("WalmartGoldRejected", ["WalmartHourlyPipelineLate", "WalmartSourceToGoldLag"]),
    ("WalmartExporterUnavailable", ["WalmartSourceUnavailable", "WalmartPipelineFailed", "WalmartGoldRejected",
                                    "WalmartGeneratorUnavailable"]),
])
def test_effects_are_held_back_by_their_cause(start, mailbox, cause, effects):
    alertmanager = start()
    alertmanager.fire(cause, *effects)
    summary = RULES[cause]["annotations"]["summary"]
    for _, message in mailbox.receive(1):
        assert body(message).count("À faire :") == 1 and summary in body(message)


def test_related_alerts_travel_together(start, mailbox):
    alertmanager = start()
    alertmanager.fire("WalmartGeneratorErrors", "WalmartGeneratorFailed")
    for _, message in mailbox.receive(1):
        assert "Critique : Order Pulse" in message["Subject"] or "Avertissement : Order Pulse" in message["Subject"]
        for name in ("WalmartGeneratorErrors", "WalmartGeneratorFailed"):
            assert RULES[name]["annotations"]["summary"] in body(message)


def test_message_delayed_by_the_mail_server_still_comes_first(start, mailbox):
    mailbox.broken = True
    alertmanager = start()
    alertmanager.fire("WalmartSourceUnavailable")
    assert wait_until(lambda: mailbox.attempts >= 2) and not mailbox.messages
    alertmanager.resolve("WalmartSourceUnavailable")
    mailbox.broken = False
    opened, closed = [message["Subject"] for _, message in mailbox.receive(2)]
    assert "incident en cours" in opened and "retour à la normale" in closed


def test_incident_that_nobody_saw_is_not_announced_as_solved(start, mailbox):
    """Known limit, written in MONITORING.md: a long failure of the mail server hides it."""
    mailbox.broken = True
    alertmanager = start()
    alertmanager.fire("WalmartSourceUnavailable")
    assert wait_until(lambda: mailbox.attempts >= 1)
    alertmanager.resolve("WalmartSourceUnavailable")
    time.sleep(RETRIES + 0.5)
    mailbox.broken = False
    mailbox.receive(0)


def test_refused_address_is_not_replaced_by_another(start, mailbox):
    mailbox.refused = {RECIPIENT}
    alertmanager = start()
    alertmanager.fire("WalmartSourceUnavailable")
    assert wait_until(lambda: mailbox.attempts >= 1)
    mailbox.receive(0)
    assert "WalmartSourceUnavailable" in alertmanager.get("/api/v2/alerts")


def test_restart_does_not_repeat_the_message(start, mailbox):
    alertmanager = start()
    alertmanager.fire("WalmartSourceUnavailable")
    mailbox.receive(1)
    alertmanager.stop()
    alertmanager.start()
    alertmanager.fire("WalmartSourceUnavailable")
    mailbox.receive(0)
    alertmanager.resolve("WalmartSourceUnavailable")
    mailbox.receive(1)


@pytest.mark.parametrize("addresses", ["", OLD_LIST, f"{RECIPIENT},autre@example.invalid"])
def test_unexpected_list_keeps_the_alerts_on_screen_only(start, mailbox, addresses):
    alertmanager = start(env={"WALMART_ALERT_RECIPIENTS": addresses})
    alertmanager.fire("WalmartSourceUnavailable")
    mailbox.receive(0)
    assert mailbox.attempts == 0
    assert "WalmartSourceUnavailable" in alertmanager.get("/api/v2/alerts")


# -- Content ----------------------------------------------------------------


def one_message_per_alert(text: str) -> str:
    """No group, no inhibition: every message can be read on its own."""
    config = yaml.safe_load(text)
    config["route"]["group_by"] = ["alertname", "component"]
    config["inhibit_rules"] = []
    return yaml.safe_dump(config, allow_unicode=True)


def instants(text: str) -> list[datetime]:
    """Times written in a message, with the time zone shown next to them."""
    found = re.findall(r"(\d\d/\d\d/\d{4}) à (\d\d:\d\d) \(UTC([+-]\d\d:\d\d)\)", text)
    return [datetime.strptime(" ".join(parts), "%d/%m/%Y %H:%M %z") for parts in found]


def visible(message, kind: str) -> str:
    """The words of a message, without its layout."""
    text = body(message, kind)
    if kind == "html":
        text = html.unescape(re.sub(r"<(style|title)>.*?</\1>|<[^>]+>", " ", text, flags=re.DOTALL))
    return " ".join(text.split())


@pytest.mark.parametrize("kind", ["plain", "html"])
def test_every_alert_gives_a_complete_message(start, mailbox, kind):
    alertmanager = start(change=one_message_per_alert)
    started = datetime.now(timezone.utc) - timedelta(hours=1, minutes=5)
    alertmanager.fire(*SENT, started=started)
    opened = [visible(message, kind) for _, message in mailbox.receive(len(SENT))]
    alertmanager.resolve(*SENT)
    closed = [visible(message, kind) for _, message in mailbox.receive(len(SENT))]

    for name in SENT:
        severity = "Critique" if RULES[name]["labels"]["severity"] == "critical" else "Avertissement"
        notes = {key: " ".join(re.sub(r"\{\{.*?\}\}", "42", text).split()) for key, text in RULES[name]["annotations"].items()}
        text, = [text for text in opened if notes["summary"] in text]
        assert f"Gravité{' :' if kind == 'plain' else ''} {severity}" in text
        assert [key for key in notes if key != "resolution" and notes[key] not in text] == []
        assert abs(instants(text)[0] - started) <= timedelta(minutes=1)
        text, = [text for text in closed if notes["summary"] in text]
        assert notes["resolution"] in text and "1 h 5 min" in text
        begin, end = sorted(instants(text))
        assert timedelta(minutes=64) <= end - begin <= timedelta(minutes=67)
    for text in opened + closed:
        assert not re.search(r"\{\{|no value|nil>", text)
        assert "uniquement sur le PC du projet" in text


# -- The whole way ----------------------------------------------------------


def test_from_the_measures_to_the_mailbox(start, mailbox, tmp_path, monkeypatch):
    """Exporter, Prometheus, rules, Alertmanager and templates, as in the containers."""
    exporter = load_script(MONITORING / "exporters" / "walmart-exporter" / "app.py")
    monkeypatch.setenv("WALMART_EXPORTER_CACHE_SECONDS", "0")
    tasks = {"ingest_cdc": 0.0, "gold_facts_tests": 0.0}
    collector = exporter.CachedCollector()
    monkeypatch.setattr(collector, "_airflow_values", lambda: {"up": 1.0, "failed_tasks": dict(tasks)})
    registry = CollectorRegistry()
    registry.register(collector)
    port = free_port()
    page, _ = start_http_server(port, addr="127.0.0.1", registry=registry)
    alertmanager = start()
    prometheus = Prometheus(tmp_path, port, alertmanager.port)
    try:
        assert wait_until(lambda: "ingest_cdc" in prometheus.get("/api/v1/query?query=walmart_airflow_last_run_failed"))
        mailbox.receive(0)

        tasks["ingest_cdc"] = 1.0
        for _, message in mailbox.receive(1):
            assert message["Subject"] == "[Walmart Streaming Flow] Critique : Airflow, incident en cours"
            assert "Valeur mesurée : Tâche en échec : ingest_cdc\n" in body(message)

        tasks["ingest_cdc"] = 0.0
        for _, message in mailbox.receive(1):
            assert message["Subject"] == "[Walmart Streaming Flow] Critique : Airflow, retour à la normale"
            assert re.search(r"Durée de l'incident : \d+ s\n", body(message))
    finally:
        prometheus.stop()
        page.shutdown()
        page.server_close()
