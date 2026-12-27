"""Write the Alertmanager configuration, with or without e-mail delivery.

Alertmanager does not read environment variables. This script completes
alertmanager.yml with the private settings of ``.env.alertes.local``. When a
setting is missing or wrong, it writes a valid configuration that sends nothing
and says why: the rest of the platform starts as usual.

No address is ever printed. The password stays in its own file: only its path
is written. Standard library only, so it runs in a plain Python image.

    python render_config.py --check --env-file ../.env.alertes.local
    python render_config.py --output /etc/alertmanager/generated/alertmanager.yml
"""

from __future__ import annotations

import argparse
import json
import os
import re
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
PASSWORD_FILE = HERE / "secrets" / "smtp-password"
# Stricter than the standard: no quote, brace or space can reach the template
# language of Alertmanager or a mail header.
ADDRESS = re.compile(r"[A-Za-z0-9._%+'-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+")
SMTP_HOST = re.compile(r"([A-Za-z0-9.-]+):(\d{2,5})")
DURATION = re.compile(r"[1-9]\d*[mhd]")
LOCAL_HOSTS = {"127.0.0.1", "localhost"}


@dataclass
class Settings:
    recipients: list[str]
    recipients_status: str
    repeat_interval: str
    smtp: dict[str, Any] = field(default_factory=dict)
    problems: list[str] = field(default_factory=list)  # reasons for not sending

    @property
    def sends(self) -> bool:
        return not self.problems


def read_recipients(text: str, expected: int) -> tuple[list[str], str, str | None]:
    """Distinct valid addresses in their order, a status, and the problem if any."""
    recipients: dict[str, str] = {}
    invalid = []
    entries = [entry.strip() for entry in text.split(",")]
    for position, entry in enumerate(entries, start=1):
        if ADDRESS.fullmatch(entry):
            recipients.setdefault(entry.casefold(), entry)
        elif entry:
            invalid.append(position)
    status = f"{len(recipients)} destinataire(s) distinct(s) sur {expected} attendu(s)"
    if invalid:
        status += f", entrée(s) illisible(s) en position {', '.join(map(str, invalid))}"
    complete = len(recipients) == expected and not invalid
    return list(recipients.values()), status, None if complete else f"WALMART_ALERT_RECIPIENTS : {status}"


def read_settings(env: Mapping[str, str], password_file: Path = PASSWORD_FILE) -> Settings:
    def value(name: str, default: str = "") -> str:
        return env.get(name, "").strip() or default

    problems = []
    # One address by default: an extra one, an old list or a typing error stops every e-mail.
    expected = value("WALMART_ALERT_RECIPIENTS_EXPECTED", "1")
    if not re.fullmatch(r"[1-9]\d?", expected):
        problems.append("WALMART_ALERT_RECIPIENTS_EXPECTED : nombre de 1 à 99 attendu")
        expected = "1"
    recipients, status, problem = read_recipients(value("WALMART_ALERT_RECIPIENTS"), int(expected))
    if problem:
        problems.append(problem)

    repeat_interval = value("WALMART_ALERT_REPEAT_INTERVAL", "4h")
    if not DURATION.fullmatch(repeat_interval):
        problems.append("WALMART_ALERT_REPEAT_INTERVAL : durée attendue, par exemple 4h")
        repeat_interval = "4h"

    if value("WALMART_ALERT_EMAIL_ENABLED").lower() != "true":
        problems.append("WALMART_ALERT_EMAIL_ENABLED n'est pas à true")

    sender = value("WALMART_ALERT_FROM")
    if not ADDRESS.fullmatch(sender):
        problems.append("WALMART_ALERT_FROM : adresse d'expédition absente ou illisible")
    host = SMTP_HOST.fullmatch(value("WALMART_SMTP_HOST"))
    if not host:
        problems.append("WALMART_SMTP_HOST : serveur:port attendu, par exemple smtp.gmail.com:587")
    # A server of this PC (tests) needs neither account nor encryption.
    local = bool(host) and host[1] in LOCAL_HOSTS
    smtp: dict[str, Any] = {
        "smtp_smarthost": value("WALMART_SMTP_HOST"),
        "smtp_from": f"Walmart Streaming Flow <{sender}>",
        "smtp_require_tls": not local,
    }
    if not local:
        smtp["smtp_auth_username"] = value("WALMART_SMTP_USER")
        smtp["smtp_auth_password_file"] = str(password_file)
        if not smtp["smtp_auth_username"]:
            problems.append("WALMART_SMTP_USER : compte d'expédition absent")
        if not (password_file.is_file() and password_file.stat().st_size):
            problems.append("mot de passe SMTP absent : alertmanager/secrets/smtp-password")
    return Settings(recipients, status, repeat_interval, smtp, problems)


def render(settings: Settings, template: str) -> str:
    """The YAML of alertmanager.yml plus two sections in JSON, which is valid YAML."""
    message = {
        "send_resolved": True,
        "headers": {"Subject": '{{ template "walmart.subject" . }}'},
        "html": '{{ template "walmart.html" . }}',
        "text": '{{ template "walmart.text" . }}',
    }
    # One entry per person: each one gets a copy that names nobody else, and a
    # refused address does not stop the others.
    emails = [{"to": address, **message} for address in settings.recipients] if settings.sends else []
    sections = {
        "global": settings.smtp if settings.sends else {},
        "receivers": [{"name": "team", "email_configs": emails}, {"name": "nobody"}],
    }
    text = template.replace("REPEAT_INTERVAL", settings.repeat_interval)
    text = text.replace("- TEMPLATES", f"- {json.dumps(str(HERE / 'templates' / '*.tmpl'))}")
    return text + "".join(f"\n{name}: {json.dumps(section)}\n" for name, section in sections.items())


def read_env_file(path: Path) -> dict[str, str]:
    """The NAME=value lines that Docker Compose would read."""
    values = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        name, separator, text = line.strip().partition("=")
        if separator and not name.startswith("#"):
            values[name.strip()] = text.split(" #")[0].strip().strip("\"'")
    return values


def main(arguments: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    target = parser.add_mutually_exclusive_group(required=True)
    target.add_argument("--output", type=Path, help="configuration to write")
    target.add_argument("--check", action="store_true", help="only say whether e-mails would be sent")
    parser.add_argument("--env-file", type=Path, help="read the settings from this file")
    options = parser.parse_args(arguments)

    env: Mapping[str, str] = os.environ
    if options.env_file:
        env = read_env_file(options.env_file) if options.env_file.is_file() else {}
    settings = read_settings(env)
    if options.output:
        content = render(settings, (HERE / "alertmanager.yml").read_text(encoding="utf-8"))
        options.output.write_text(content, encoding="utf-8")
        if hasattr(os, "geteuid") and os.geteuid() == 0:
            # The addresses are private: readable by Alertmanager (nobody) only.
            os.chown(options.output, 65534, 65534)
            options.output.chmod(0o400)

    print(f"Destinataires : {settings.recipients_status}.")
    if settings.sends:
        print(f"Envoi des e-mails activé, rappel toutes les {settings.repeat_interval}.")
    else:
        print("Envoi des e-mails désactivé :")
        print("\n".join(f"- {problem}" for problem in settings.problems))
        print("Les alertes restent visibles sur http://127.0.0.1:9093.")


if __name__ == "__main__":
    main()
