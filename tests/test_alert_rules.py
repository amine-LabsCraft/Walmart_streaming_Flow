"""Alert rules, evaluated by the real promtool on invented measures.

Each scenario starts from a healthy platform, changes a few series, then says
which alerts are firing at given minutes. What Alertmanager holds back or sends
afterwards is tested in test_alert_emails.py.
"""

from __future__ import annotations

import json
import re
import subprocess
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

import pytest
import yaml

from support.tools import tool

ROOT = Path(__file__).resolve().parents[1]
MONITORING = ROOT / "airflow" / "monitoring"
RULE_FILES = sorted((MONITORING / "prometheus" / "rules").glob("*.yml"))
RULES = {
    rule["alert"]: rule
    for file in RULE_FILES
    for group in yaml.safe_load(file.read_text(encoding="utf-8"))["groups"]
    for rule in group["rules"]
}
TASKS = (
    "ingest_cdc", "clean_target", "source_freshness", "silver_technical", "silver_technical_tests",
    "silver_business", "silver_business_tests", "gold_dimensions", "gold_facts", "gold_facts_tests",
    "publish_gold", "dagrun_timeout",
)
PER_MINUTE = 4  # one sample every 15 seconds, as in prometheus.yml
GONE = None  # no sample: value not measured, Prometheus stopped
CLOSED = "stale"  # what Prometheus writes when a target or a series disappears
WORKERS = 6


def closed_after(minutes: float, series: dict[str, list]) -> dict[str, list]:
    """The same application, closed at a given minute."""
    return {name: values[: round(minutes * PER_MINUTE)] + [CLOSED, GONE] for name, values in series.items()}


def steps(*parts: tuple[float, float | None]) -> list[float | None]:
    """[(minutes, value), ...] as one sample every 15 seconds."""
    return [value for minutes, value in parts for _ in range(round(minutes * PER_MINUTE))]


def per_minute(minutes: int, value) -> list[float | None]:
    """value(minute) as one sample every 15 seconds."""
    return [value(n / PER_MINUTE) for n in range(minutes * PER_MINUTE)]


@dataclass
class Scenario:
    minutes: int
    firing: dict[float, set[str]]  # minute -> alerts firing at that time
    changes: dict[str, list[float | None]] = field(default_factory=dict)
    off: list[tuple[int, int]] = field(default_factory=list)  # platform stopped, from minute to minute

    def series(self) -> dict[str, list[float | None]]:
        length = self.minutes * PER_MINUTE
        series = {name: [value] * length for name, value in HEALTHY.items()} | self.changes
        restarted = max((end for _, end in self.off), default=0)
        for name, values in series.items():
            values = (values + [values[-1]] * length)[:length]
            for start, end in self.off:
                values[start * PER_MINUTE : end * PER_MINUTE] = [GONE] * ((end - start) * PER_MINUTE)
            series[name] = values
        started = series['process_start_time_seconds{job="prometheus"}']
        started[restarted * PER_MINUTE :] = [restarted * 60] * (length - restarted * PER_MINUTE)
        return series


def failed(*tasks: str) -> dict[str, float]:
    return {f'walmart_airflow_last_run_failed{{task_id="{task}"}}': float(task in tasks) for task in TASKS}


def failing(task: str, *parts: tuple[float, float | None]) -> dict[str, list[float | None]]:
    """The whole series of one task; the others follow its missing samples."""
    values = steps(*parts)
    others = [GONE if value is GONE else 0 for value in values]
    return {name: values if f'"{task}"' in name else others for name in failed()}


def probe(service: str) -> str:
    return f'probe_success{{job="blackbox-http",service="{service}"}}'


def generator(name: str, port: int = 5050, **labels: str) -> str:
    text = "".join(f',{key}="{value}"' for key, value in labels.items())
    return f'{name}{{job="walmart-generator",instance="host.docker.internal:{port}"{text}}}'


def order_pulse(minutes: int, mode: str, last_order=None, interval: float = 10, port: int = 5050) -> dict:
    """Series of an application that answers, in one mode."""
    length = minutes * PER_MINUTE
    series = {generator("up", port): [1.0] * length}
    for known in ("idle", "starting", "running", "stopping", "error"):
        series[generator("walmart_generator_mode", port, mode=known)] = [float(known == mode)] * length
    series[generator("walmart_generator_interval_seconds", port)] = [interval] * length
    series[generator("walmart_generator_last_order_timestamp_seconds", port)] = (
        per_minute(minutes, last_order) if last_order else [0.0] * length
    )
    for event in ("order", "customer_signup"):
        series[generator("walmart_generator_errors_total", port, event_type=event)] = [0.0] * length
    return series


SINCE = "walmart_session_order_pulse_expected_since_timestamp_seconds"
UNTIL = "walmart_session_order_pulse_expected_until_timestamp_seconds"
PAUSED = "walmart_notifications_paused_until_timestamp_seconds"
SUCCESS = "walmart_airflow_last_success_timestamp_seconds"
CHANGE = "walmart_source_last_change_timestamp_seconds"
PROCESSED = "walmart_gold_last_processed_timestamp_seconds"
MONITORED = "walmart_gold_monitoring_enabled"
WITHOUT_ITEMS = "walmart_source_orders_without_items"
EXPORTER = 'up{job="walmart-exporter"}'

HEALTHY: dict[str, float] = {
    'process_start_time_seconds{job="prometheus"}': 0,
    'pg_up{job="airflow-postgres"}': 1,
    **{f'up{{job="{job}"}}': 1 for job in ("prometheus", "walmart-exporter", "airflow-postgres", "blackbox-exporter", "alertmanager")},
    **{probe(service): 1 for service in ("airflow-api", "airflow-scheduler", "grafana", "loki")},
    "walmart_source_up": 1, WITHOUT_ITEMS: 0, CHANGE: 0,
    SUCCESS: 1e9,  # always recent, unless the scenario says otherwise
    "walmart_airflow_dag_paused": 0, MONITORED: 0, SINCE: 0, UNTIL: 0, PAUSED: 0,
    'alertmanager_notifications_failed_total{integration="email"}': 0,
    **failed(),
}
EXPECTED = {SINCE: steps((1, 0), (239, 60)), UNTIL: steps((1, 0), (239, 240 * 60))}
NONE: set[str] = set()


def hourly(minutes: int, delay: float, skip: tuple[int, ...] = ()) -> list[float]:
    """Time of the last run that ended ``delay`` minutes after each hour."""
    ends = [hour * 60 + delay for hour in range(minutes // 60 + 1) if hour not in skip]
    return per_minute(minutes, lambda t: max((end * 60 for end in ends if end <= t), default=0))


def read_every(values: list[float], minutes: int) -> list[float]:
    """The same series seen through a cache."""
    size = minutes * PER_MINUTE
    return [values[n - n % size] for n in range(len(values))]


# Two hours of work, then a stop. Four hours already exceed every window of the
# rules (90 minutes at most): a whole night would only be slower to compute.
NIGHT = [(120, 360)]

SCENARIOS = {
    # -- Offline, platform alone, session with Order Pulse
    "healthy platform": Scenario(180, {5: NONE, 90: NONE, 179: NONE}),
    "order pulse closed, stale discovery file": Scenario(
        60, {10: NONE, 59: NONE}, {generator("up"): steps((60, 0))}),
    "order pulse closed during the day": Scenario(
        60, {40: NONE, 59: NONE}, closed_after(20, order_pulse(60, "idle"))),
    "expected order pulse, stale discovery file": Scenario(
        30, {4: NONE, 7: {"WalmartGeneratorUnavailable"}}, EXPECTED | {generator("up"): steps((30, 0))}),
    "expected order pulse that never answered": Scenario(
        30, {4: NONE, 7: {"WalmartGeneratorUnavailable"}}, EXPECTED),
    "expected order pulse that disappears": Scenario(
        60, {20: NONE, 21: NONE, 24: {"WalmartGeneratorUnavailable"}},
        EXPECTED | closed_after(20, order_pulse(60, "idle"))),
    "expected order pulse, exporter stopped": Scenario(
        60, {40: {"WalmartGeneratorUnavailable", "WalmartExporterUnavailable"}},
        EXPECTED | {generator("up"): steps((60, 0)), EXPORTER: steps((20, 1), (40, 0)),
                    SINCE: steps((20, 60), (40, GONE)), UNTIL: steps((20, 14400), (40, GONE))}),
    "expected order pulse on another port": Scenario(
        60, {10: NONE, 30: NONE, 59: NONE},
        EXPECTED | closed_after(20, {generator("up"): steps((60, 1))}) | {generator("up", 5051): steps((21, GONE), (39, 1))}),
    "expectation withdrawn": Scenario(
        60, {10: {"WalmartGeneratorUnavailable"}, 32: NONE},
        {SINCE: steps((1, 0), (30, 60), (29, 0)), UNTIL: steps((1, 0), (30, 14400), (29, 0))}),
    "expectation that ends by itself": Scenario(
        60, {29: {"WalmartGeneratorUnavailable"}, 32: NONE}, {SINCE: steps((60, 60)), UNTIL: steps((60, 1800))}),
    **{f"expected order pulse, {mode}": Scenario(60, {10: NONE, 59: NONE}, EXPECTED | order_pulse(60, mode, lambda t: 60))
       for mode in ("idle", "starting", "stopping")},
    "generation in progress": Scenario(
        60, {10: NONE, 59: NONE}, order_pulse(60, "running", lambda t: 60 * t)),
    "generation blocked": Scenario(
        60, {20: NONE, 23: NONE, 25: {"WalmartGeneratorStalled"}},
        order_pulse(60, "running", lambda t: 60 * min(t, 20))),
    "slow generation, one order every 20 minutes": Scenario(
        90, {30: NONE, 89: NONE}, order_pulse(90, "running", lambda t: 1200 * (t // 20), interval=1200)),
    "generation stopped by an error": Scenario(
        60, {2: NONE, 5: {"WalmartGeneratorFailed"}}, order_pulse(60, "error")),
    "first signup error": Scenario(
        60, {9: NONE, 15: {"WalmartGeneratorErrors"}, 30: NONE}, order_pulse(60, "idle") | {
            generator("walmart_generator_errors_total", event_type="customer_signup"): steps((10, 0), (50, 1))}),
    "pc back from sleep during a generation": Scenario(
        280, {59: NONE, 241: NONE, 244: NONE, 279: NONE},
        order_pulse(280, "running", lambda t: 60 * (t if t < 60 or t > 241 else 60)) | {SUCCESS: hourly(280, 10, (1, 2, 3))},
        off=[(60, 240)]),

    # -- Source
    "source unavailable for one minute": Scenario(
        30, {11.5: NONE, 14: NONE}, {"walmart_source_up": steps((10, 1), (1, 0), (19, 1))}),
    "source unavailable": Scenario(
        30, {11: NONE, 13: {"WalmartSourceUnavailable"}, 26: NONE},
        {"walmart_source_up": steps((10, 1), (15, 0), (5, 1)), WITHOUT_ITEMS: steps((10, 0), (15, GONE), (5, 0))}),
    "orders without items": Scenario(
        60, {13: NONE, 16: {"WalmartOrdersWithoutItems"}, 41: NONE}, {WITHOUT_ITEMS: steps((10, 0), (30, 3), (20, 0))}),
    "source lost while orders have no items": Scenario(
        90, {30: {"WalmartOrdersWithoutItems"}, 60: {"WalmartOrdersWithoutItems", "WalmartSourceUnavailable"}},
        {WITHOUT_ITEMS: steps((10, 0), (30, 3), (50, GONE)), "walmart_source_up": steps((40, 1), (50, 0))}),
    "exporter lost while the source is unavailable": Scenario(
        90, {20: {"WalmartSourceUnavailable"}, 60: {"WalmartSourceUnavailable", "WalmartExporterUnavailable"}},
        {"walmart_source_up": steps((10, 1), (20, 0), (60, GONE)), EXPORTER: steps((30, 1), (60, 0))}),

    # -- Pipeline
    "task being retried": Scenario(120, {70: NONE, 85: NONE}, {SUCCESS: hourly(120, 10, (1,))}),
    "run failed for good, then a success": Scenario(
        120, {10: {"WalmartPipelineFailed"}, 59: {"WalmartPipelineFailed"}, 71: NONE},
        failing("ingest_cdc", (5, 0), (65, 1), (50, 0))),
    "failed run played again by hand": Scenario(
        90, {20: {"WalmartPipelineFailed"}, 35: {"WalmartPipelineFailed"}, 51: NONE},
        failing("silver_business", (5, 0), (20, 1), (25, GONE), (40, 0))),
    "run stopped after 55 minutes": Scenario(
        60, {10: {"WalmartPipelineFailed"}}, failing("dagrun_timeout", (5, 0), (55, 1))),
    "gold rejected by its tests": Scenario(
        60, {4: NONE, 10: {"WalmartGoldRejected"}}, failing("gold_facts_tests", (5, 0), (55, 1))),
    "publication of gold interrupted": Scenario(
        60, {10: {"WalmartGoldPublicationFailed"}}, failing("publish_gold", (5, 0), (55, 1))),
    "hourly runs that succeed": Scenario(300, {t: NONE for t in range(20, 300, 20)}, {SUCCESS: hourly(300, 12)}),
    "no more run": Scenario(
        240, {95: NONE, 100: NONE, 115: {"WalmartHourlyPipelineLate"}}, {SUCCESS: hourly(240, 12, (1, 2, 3))}),
    "dag paused on purpose": Scenario(
        240, {115: NONE, 239: NONE}, {SUCCESS: hourly(240, 12, (1, 2, 3)), "walmart_airflow_dag_paused": steps((20, 0), (220, 1))}),
    "no success since the installation": Scenario(180, {60: NONE, 110: {"WalmartHourlyPipelineLate"}}, {SUCCESS: steps((180, 0))}),
    "night off, first run after the restart": Scenario(
        480, {119: NONE, 361: NONE, 371.5: NONE, 374: NONE, 380: NONE, 420: NONE, 479: NONE},
        {SUCCESS: hourly(480, 12, (2, 3, 4, 5)), CHANGE: hourly(480, 1), MONITORED: steps((480, 1)),
         PROCESSED: read_every(hourly(480, 11, (2, 3, 4, 5)), 15)}, off=NIGHT),
    "night off, no run after the restart": Scenario(
        480, {390: NONE, 435: NONE, 455: {"WalmartHourlyPipelineLate"}},
        {SUCCESS: hourly(480, 12, (2, 3, 4, 5, 6, 7, 8))}, off=NIGHT),

    # -- Freshness and quality of Gold
    "gold follows the source, seen through its cache": Scenario(
        300, {t: NONE for t in range(10, 300, 10)},
        {CHANGE: per_minute(300, lambda t: 60 * t), MONITORED: steps((300, 1)), PROCESSED: read_every(hourly(300, 12), 15)}),
    "gold late": Scenario(
        300, {150: NONE, 190: {"WalmartSourceToGoldLag"}},
        {CHANGE: per_minute(300, lambda t: 60 * t), MONITORED: steps((300, 1)), PROCESSED: hourly(300, 12, (2, 3, 4))}),
    "first sale after a quiet period": Scenario(
        400, {t: NONE for t in (100, 200, 301, 311, 325, 399)},
        {CHANGE: steps((300, 0), (100, 300 * 60)), MONITORED: steps((400, 1)), PROCESSED: read_every(hourly(400, 12), 15)}),
    "gold not monitored": Scenario(
        300, {299: NONE}, {CHANGE: per_minute(300, lambda t: 60 * t)}),
    "gold rows without identifier": Scenario(
        60, {14: NONE, 16: {"WalmartGoldOrderItemNull"}},
        {MONITORED: steps((60, 1)), PROCESSED: steps((60, 1e9)), "walmart_gold_null_order_item_rows": steps((10, 0), (50, 2))}),

    # -- Platform
    "containers still starting": Scenario(
        30, {3: NONE, 5: NONE, 8: NONE, 29: NONE},
        {probe("airflow-api"): steps((5, 0), (25, 1)), EXPORTER: steps((4, 0), (26, 1)), "walmart_source_up": steps((4, 0), (26, 1))}),
    "scheduler stopped": Scenario(
        30, {12: NONE, 14: {"WalmartEndpointUnavailable"}}, {probe("airflow-scheduler"): steps((10, 1), (20, 0))}),
    "airflow database stopped": Scenario(
        30, {12.5: {"AirflowMetadataDatabaseUnavailable"}, 14: {"AirflowMetadataDatabaseUnavailable", "WalmartEndpointUnavailable"}},
        {'pg_up{job="airflow-postgres"}': steps((10, 1), (20, 0)), probe("airflow-api"): steps((10, 1), (20, 0))}),
    "exporter stopped": Scenario(30, {11: NONE, 13: {"WalmartExporterUnavailable"}}, {EXPORTER: steps((10, 1), (20, 0))}),
    "grafana stopped": Scenario(30, {14: NONE, 16: {"WalmartMonitoringIncomplete"}}, {probe("grafana"): steps((10, 1), (20, 0))}),
    "smtp refuses the messages": Scenario(
        30, {9: NONE, 11: {"WalmartEmailDeliveryFailed"}, 29: NONE},
        {'alertmanager_notifications_failed_total{integration="email"}': steps((10, 0), (20, 3))}),
    "pause that ends by itself, exporter stopped meanwhile": Scenario(
        90, {4: NONE, 6: {"WalmartNotificationsPaused"}, 40: {"WalmartNotificationsPaused", "WalmartExporterUnavailable"},
             64: {"WalmartExporterUnavailable"}},
        {PAUSED: steps((5, 0), (25, 3780), (60, GONE)), EXPORTER: steps((30, 1), (60, 0))}),
    "pause ended by hand": Scenario(30, {10: {"WalmartNotificationsPaused"}, 21: NONE}, {PAUSED: steps((5, 0), (15, 7200), (10, 0))}),
}


def notation(values: list[float | None]) -> str:
    """Compact form of promtool: "1x3" is four times 1, "_x4" is four gaps."""
    parts, start = [], 0
    for end in range(1, len(values) + 1):
        if end == len(values) or values[end] != values[start]:
            value, count = values[start], end - start
            if value is GONE:
                parts.append(f"_x{count}")
            elif value == CLOSED:
                parts += [CLOSED] * count
            else:
                parts.append(f"{value:.0f}" + (f"x{count - 1}" if count > 1 else ""))
            start = end
    return " ".join(parts)


def promtool_test(name: str, scenario: Scenario) -> dict:
    return {
        "name": name,
        "interval": "15s",
        "input_series": [{"series": key, "values": notation(values)} for key, values in scenario.series().items()],
        "promql_expr_test": [
            {
                "expr": 'count by (alertname) (ALERTS{alertstate="firing"})',
                "eval_time": f"{round(minute * 60)}s",
                "exp_samples": [{"labels": f'{{alertname="{alert}"}}', "value": 1} for alert in sorted(alerts)],
            }
            for minute, alerts in scenario.firing.items()
        ],
    }


def run_promtool(folder: Path, names: list[str], rule_files: list[Path] = RULE_FILES) -> dict[str, str]:
    """Run some scenarios; an empty message means that the scenario passed."""
    folder.mkdir()
    tests = [promtool_test(name, SCENARIOS[name]) for name in names]
    file, report = folder / "scenarios.yml", folder / "report.xml"
    content = {"rule_files": [str(path) for path in rule_files], "evaluation_interval": "15s", "tests": tests}
    file.write_text(json.dumps(content))
    result = subprocess.run([tool("promtool"), "test", "rules", f"--junit={report}", str(file)],
                            capture_output=True, text=True, encoding="utf-8")
    assert report.exists(), result.stderr
    return {
        case.get("name"): "\n".join(failure.get("message", "") + (failure.text or "") for failure in case.iter("failure"))
        for case in ET.parse(report).iter("testcase")
    }


@pytest.fixture(scope="module")
def failures(tmp_path_factory) -> dict[str, str]:
    """Every scenario, shared between a few promtool processes."""
    tool("promtool")
    folder = tmp_path_factory.mktemp("rules")
    longest_first = sorted(SCENARIOS, key=lambda name: -SCENARIOS[name].minutes)
    with ThreadPoolExecutor(WORKERS) as pool:
        parts = pool.map(lambda n: run_promtool(folder / str(n), longest_first[n::WORKERS]), range(WORKERS))
        messages = {name: message for part in parts for name, message in part.items()}
    assert set(messages) == set(SCENARIOS)
    return messages


@pytest.mark.parametrize("name", SCENARIOS)
def test_scenario(failures, name):
    assert not failures[name]


# -- Texts ------------------------------------------------------------------

NEVER_SENT = {name for name, rule in RULES.items() if rule["labels"]["severity"] == "none"}
SENT = sorted(set(RULES) - NEVER_SENT)


def test_every_alert_is_covered_by_a_scenario():
    assert set().union(*(alerts for scenario in SCENARIOS.values() for alerts in scenario.firing.values())) == set(RULES)
    assert NEVER_SENT == {"WalmartNotificationsPaused", "WalmartEmailDeliveryFailed"}


@pytest.mark.parametrize("name", SENT)
def test_message_says_what_the_reader_needs(name):
    labels, texts = RULES[name]["labels"], RULES[name]["annotations"]
    assert labels["severity"] in ("critical", "warning")
    assert labels["component"] in ("source", "airflow", "gold", "order-pulse", "supervision")
    assert set(texts) - {"value"} == {
        "summary", "description", "threshold", "impact", "action", "diagnostic", "resolution", "runbook"
    }
    # Only counts and durations: no identifier of an order or a customer.
    assert not re.search(r"\$labels\.\w*(order|customer|store|employee)", json.dumps(texts))
    headings = re.findall(r"^#+ (.+)$", (ROOT / "Docs" / "RUNBOOK.md").read_text(encoding="utf-8"), re.MULTILINE)
    assert texts["runbook"] in headings


def test_measures_used_by_the_rules_and_dashboards_exist():
    """A renamed measure would leave an alert silent for ever."""
    published = (MONITORING / "exporters" / "walmart-exporter" / "app.py").read_text(encoding="utf-8")
    published += (ROOT / "Walmart Data Engineering" / "Walmart dataset" / "generator_web_app.py").read_text(encoding="utf-8")
    known = set(re.findall(r'"(walmart_\w+)"', published))
    known |= {f"{name}{suffix}" for name in known for suffix in ("_sum", "_count", "_bucket")}
    readers = [*RULE_FILES, *(MONITORING / "grafana" / "dashboards").glob("*.json")]
    for reader in readers:
        used = set(re.findall(r"\bwalmart_\w+", reader.read_text(encoding="utf-8")))
        assert used <= known, f"{reader.name}: {sorted(used - known)}"
