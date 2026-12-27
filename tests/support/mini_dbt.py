"""Run the project's dbt SQL on an in-memory engine, without Databricks.

The models, macros and tests are read from ``airflow/walmart_dbt`` as they are.
Jinja is rendered with the helpers the project uses (``ref``, ``source``,
``config``, ``var``, ``is_incremental``) and the four built-in generic tests
come from the installed dbt package. DuckDB runs the queries after sqlglot has
translated them from the Databricks dialect; a Spark session can run them
without translation.

It proves the logic of the queries on small datasets. It does not prove how
Databricks behaves: Delta tables, permissions, clones and real MERGE statements
still need a run on the warehouse.
"""

from __future__ import annotations

import os
import re
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path
from typing import Any, Callable

import jinja2
import yaml

ROOT = Path(__file__).resolve().parents[2]
PROJECT_DIR = ROOT / "airflow" / "walmart_dbt"
CURRENT_VERSION = "9999-12-31"


class Relation(str):
    """A table name that also carries its parts, like a dbt relation."""

    database: str
    schema: str
    identifier: str

    @classmethod
    def build(cls, engine: Any, database: str, schema: str, identifier: str) -> Relation:
        relation = cls(engine.name_of(database, schema, identifier))
        relation.database, relation.schema, relation.identifier = database, schema, identifier
        return relation


# ---------------------------------------------------------------------------
# Engines
# ---------------------------------------------------------------------------

class DuckDBEngine:
    """Databricks SQL translated to DuckDB by sqlglot."""

    label = "DuckDB"

    def __init__(self) -> None:
        import duckdb

        self.connection = duckdb.connect(":memory:")
        self.connection.execute("ATTACH ':memory:' AS walmart")
        self.connection.execute("SET TimeZone = 'UTC'")
        # Called with the table name after each write (see warehouse.py).
        self.on_write: Callable[[str], None] = lambda table: None

    @staticmethod
    def name_of(database: str, schema: str, identifier: str) -> str:
        return f"{database}.{schema}.{identifier}"

    @staticmethod
    @lru_cache(maxsize=None)
    def translate(statement: str) -> str:
        import sqlglot

        return ";\n".join(
            sqlglot.transpile(statement, read="databricks", write="duckdb")
        )

    def query(self, statement: str) -> list[dict[str, Any]]:
        cursor = self.connection.execute(self.translate(statement))
        names = [column[0] for column in cursor.description]
        return [dict(zip(names, row)) for row in cursor.fetchall()]

    def create_table(self, relation: Relation, statement: str) -> None:
        self.connection.execute(
            f"CREATE SCHEMA IF NOT EXISTS {relation.database}.{relation.schema}"
        )
        self.connection.execute(
            f"CREATE OR REPLACE TABLE {relation} AS {self.translate(statement)}"
        )
        self.on_write(str(relation))

    def merge(self, relation: Relation, statement: str, key: str) -> None:
        """Upsert on the unique key, as the dbt merge strategy does."""
        self.connection.execute(
            f"CREATE OR REPLACE TEMP TABLE staged AS {self.translate(statement)}"
        )
        self.connection.execute(
            f"DELETE FROM {relation} WHERE {key} IN (SELECT {key} FROM staged)"
        )
        self.connection.execute(f"INSERT INTO {relation} BY NAME SELECT * FROM staged")
        self.on_write(str(relation))

    def exists(self, relation: Relation) -> bool:
        return bool(self.connection.execute(
            "SELECT 1 FROM information_schema.tables WHERE table_catalog = ? "
            "AND table_schema = ? AND table_name = ?",
            [relation.database, relation.schema, relation.identifier],
        ).fetchall())

    def close(self) -> None:
        self.connection.close()


class SparkEngine:
    """The same SQL on a local Spark session, with no translation."""

    label = "Spark"

    def __init__(self, session: Any) -> None:
        self.session = session
        self.names: set[str] = set()

    @staticmethod
    def name_of(database: str, schema: str, identifier: str) -> str:
        return f"{database}__{schema}__{identifier}"

    def query(self, statement: str) -> list[dict[str, Any]]:
        return [row.asDict() for row in self.session.sql(statement).collect()]

    def create_table(self, relation: Relation, statement: str) -> None:
        # Computed now: the new version may read the one it replaces.
        frame = self.session.sql(statement).localCheckpoint(eager=True)
        frame.createOrReplaceTempView(relation)
        self.names.add(str(relation))

    def merge(self, relation: Relation, statement: str, key: str) -> None:
        self.session.sql(statement).createOrReplaceTempView("staged")
        self.create_table(relation, (
            f"SELECT * FROM {relation} WHERE {key} NOT IN (SELECT {key} FROM staged) "
            "UNION ALL SELECT * FROM staged"
        ))

    def exists(self, relation: Relation) -> bool:
        return str(relation) in self.names

    def close(self) -> None:
        for name in self.names:
            self.session.catalog.dropTempView(name)


# ---------------------------------------------------------------------------
# Project
# ---------------------------------------------------------------------------

@dataclass
class Model:
    name: str
    path: Path
    schema: str | None
    materialized: str
    config: dict[str, Any] = field(default_factory=dict)


@dataclass
class DataTest:
    name: str
    statement: str
    severity: str
    refs: set[str]


@dataclass
class Outcome:
    test: DataTest
    rows: list[dict[str, Any]]

    @property
    def failed(self) -> bool:
        return bool(self.rows)

    @property
    def blocking(self) -> bool:
        return self.failed and self.test.severity == "error"


class _This:
    """``{{ this }}``: read when it is printed, so macros loaded once follow it."""

    def __init__(self, project: Project) -> None:
        self.project = project

    def __str__(self) -> str:
        return str(self.project.this)


def _dbt_builtin_tests() -> str:
    """The four built-in generic tests, read from the installed dbt package."""
    from importlib.util import find_spec

    spec = find_spec("dbt.adapters")
    if spec is None or not spec.submodule_search_locations:
        raise RuntimeError("dbt is not installed: run `uv sync` first")
    for location in spec.submodule_search_locations:
        folder = Path(location).parent / "include/global_project/macros/generic_test_sql"
        if folder.is_dir():
            return "\n".join(
                (folder / f"{name}.sql").read_text(encoding="utf-8").replace(
                    f"default__test_{name}", f"test_{name}"
                )
                for name in ("not_null", "unique", "relationships", "accepted_values")
            )
    raise RuntimeError("dbt built-in generic tests were not found")


class Project:
    """The dbt project, bound to an engine."""

    def __init__(
        self,
        engine: Any,
        project_dir: Path = PROJECT_DIR,
        environment: dict[str, str] | None = None,
        variables: dict[str, Any] | None = None,
    ) -> None:
        self.engine = engine
        self.dir = project_dir
        self.environment = environment or {}
        self.settings = yaml.safe_load(self._read(project_dir / "dbt_project.yml"))
        self.variables = {**self.settings.get("vars", {}), **(variables or {})}
        self.refs: set[str] = set()
        self.incremental = False
        self.this: Relation | None = None
        self.captured: dict[str, Any] = {}

        self.jinja = jinja2.Environment(extensions=["jinja2.ext.do"])
        self.jinja.globals.update(
            this=_This(self),
            ref=self.ref,
            source=self.source,
            var=lambda name, default=None: self.variables.get(name, default),
            env_var=self.env_var,
            config=self._config,
            is_incremental=lambda: self.incremental,
            should_store_failures=lambda: False,
            log=lambda *args, **kwargs: "",
            target={"schema": "dbt_schema", "name": "hors_ligne", "database": "walmart"},
        )
        self._load_macros()
        self.models = self._load_models()
        self.sources = self._load_sources()

    @staticmethod
    def _read(path: Path) -> str:
        return path.read_text(encoding="utf-8-sig")

    # -- Jinja helpers ------------------------------------------------------

    def env_var(self, name: str, default: str | None = None) -> str:
        value = self.environment.get(name, os.environ.get(name, default))
        if value is None:
            raise KeyError(f"Environment variable {name} is not defined")
        return value

    def _config(self, *args: Any, **kwargs: Any) -> str:
        self.captured.update(kwargs)
        return ""

    def ref(self, name: str) -> Relation:
        self.refs.add(name)
        if name in self.models:
            return self.relation(name)
        # Snapshots: the project stores them all in one schema.
        return Relation.build(self.engine, "walmart", self.snapshot_schema(), name)

    def source(self, source_name: str, table: str) -> Relation:
        return self.sources[(source_name, table)]

    def _render_text(self, text: str, **context: Any) -> str:
        return self.jinja.from_string(text).render(**context)

    def _load_macros(self) -> None:
        texts = [_dbt_builtin_tests()]
        for folder in ("macros", "tests/generic"):
            for path in sorted((self.dir / folder).glob("*.sql")):
                texts.append(self._read(path))
        text = "\n".join(texts)
        text = re.sub(r"{%(-?)\s*test\s+(\w+)", r"{%\1 macro test_\2", text)
        text = re.sub(r"{%(-?)\s*endtest\s*(-?)%}", r"{%\1 endmacro \2%}", text)
        # dbt's return() hands a value back; none of the macros used here needs it.
        module = self.jinja.from_string(text).make_module()
        for name in dir(module):
            if not name.startswith("_"):
                self.jinja.globals.setdefault(name, getattr(module, name))

    # -- Project files ------------------------------------------------------

    def _folder_settings(self, kind: str, parts: tuple[str, ...]) -> dict[str, Any]:
        level = self.settings.get(kind, {}).get(self.settings["name"], {})
        merged = {k: v for k, v in level.items() if k.startswith("+")}
        for part in parts:
            level = level.get(part, {}) if isinstance(level, dict) else {}
            merged.update({k: v for k, v in level.items() if k.startswith("+")})
        return {key[1:]: value for key, value in merged.items()}

    def _schema_name(self, custom: Any) -> str:
        """The schema dbt would really use, through the project's own macro."""
        custom = self._render_text(str(custom)) if custom is not None else None
        return str(self.jinja.globals["generate_schema_name"](custom, None)).strip()

    def snapshot_schema(self) -> str:
        return self._schema_name(self._folder_settings("snapshots", ()).get("schema"))

    def _load_models(self) -> dict[str, Model]:
        models = {}
        for path in sorted((self.dir / "models").rglob("*.sql")):
            parts = path.relative_to(self.dir / "models").parts[:-1]
            settings = self._folder_settings("models", parts)
            text = self._read(path)
            inline = re.search(r"config\((.*?)\)\s*}}", text, re.S)
            if inline:
                settings.update({
                    key: value.strip("'\"")
                    for key, value in re.findall(
                        r"(\w+)\s*=\s*('[^']*'|\"[^\"]*\")", inline.group(1)
                    )
                })
            models[path.stem] = Model(
                name=path.stem,
                path=path,
                schema=settings.get("schema"),
                materialized=settings.get("materialized", "view"),
                config=settings,
            )
        return models

    def _load_sources(self) -> dict[tuple[str, str], Relation]:
        relations = {}
        for path in (self.dir / "models").rglob("*.yml"):
            for source in yaml.safe_load(self._read(path)).get("sources", []):
                schema = self._render_text(source["schema"])
                for table in source["tables"]:
                    relations[(source["name"], table["name"])] = Relation.build(
                        self.engine, source["database"], schema, table["name"]
                    )
        return relations

    def relation(self, name: str) -> Relation:
        model = self.models[name]
        schema = "ephemeral" if model.materialized == "ephemeral" else self._schema_name(model.schema)
        return Relation.build(self.engine, "walmart", schema, name)

    # -- Runs ---------------------------------------------------------------

    def compile(self, name: str, incremental: bool = False) -> str:
        self.incremental, self.this = incremental, self.relation(name)
        try:
            return self._render_text(self._read(self.models[name].path)).strip()
        finally:
            self.incremental = False

    def run(self, *names: str) -> None:
        for name in names:
            model, relation = self.models[name], self.relation(name)
            refresh = model.materialized == "incremental" and self.engine.exists(relation)
            statement = self.compile(name, incremental=refresh)
            if refresh:
                self.engine.merge(relation, statement, model.config["unique_key"])
            else:
                self.engine.create_table(relation, statement)

    def folder(self, folder: str) -> list[str]:
        """Models of a folder, parents first (one level is enough here)."""
        return [
            name for name, model in self.models.items()
            if model.path.relative_to(self.dir / "models").as_posix().startswith(folder + "/")
        ]

    def snapshot(self) -> None:
        """SCD2 history with the timestamp strategy declared by the project.

        A stand-in for the dbt snapshot materialization: one open version per
        key, closed when ``updated_at`` moves forward.
        """
        files = (self.dir / "snapshots").glob("*.yml")
        for snapshot in [s for f in files for s in yaml.safe_load(self._read(f))["snapshots"]]:
            parent = re.search(r"ref\('(\w+)'\)", snapshot["relation"]).group(1)
            key, updated = snapshot["config"]["unique_key"], snapshot["config"]["updated_at"]
            self.run(parent)
            source, target = self.relation(parent), self.ref(snapshot["name"])
            current = f"to_date('{CURRENT_VERSION}')"
            fresh = (
                f"SELECT src.*, CONCAT(CAST(src.{key} AS STRING), '|', CAST(src.{updated} AS STRING)) "
                f"AS dbt_scd_id, src.{updated} AS dbt_valid_from, "
                f"CAST({current} AS TIMESTAMP) AS dbt_valid_to FROM {source} AS src"
            )
            if self.engine.exists(target):
                columns = list(self.engine.query(f"SELECT * FROM {source} LIMIT 1")[0])
                listed = ", ".join(f"old.{column}" for column in columns)
                changed = (
                    f"SELECT src.{key} AS changed_key, src.{updated} AS changed_at FROM {source} AS src "
                    f"JOIN {target} AS cur ON cur.{key} = src.{key} "
                    f"WHERE cur.dbt_valid_to = {current} AND src.{updated} > cur.dbt_valid_from"
                )
                fresh = (
                    f"SELECT {listed}, old.dbt_scd_id, old.dbt_valid_from, "
                    f"CASE WHEN chg.changed_key IS NOT NULL AND old.dbt_valid_to = {current} "
                    f"THEN chg.changed_at ELSE old.dbt_valid_to END AS dbt_valid_to "
                    f"FROM {target} AS old LEFT JOIN ({changed}) AS chg ON chg.changed_key = old.{key} "
                    f"UNION ALL {fresh} LEFT JOIN {target} AS seen ON seen.{key} = src.{key} "
                    f"AND seen.dbt_valid_from >= src.{updated} WHERE seen.{key} IS NULL"
                )
            self.engine.create_table(target, fresh)

    def build_silver(self) -> None:
        self.run(*self.folder("silver_t"))
        self.run("obt_b")

    def build_gold(self) -> None:
        self.snapshot()
        self.run(*self.folder("gold/dim"))
        self.run(*self.folder("gold/fact"))

    # -- Tests --------------------------------------------------------------

    def tests(self) -> list[DataTest]:
        return [*self._declared_tests(), *self._singular_tests()]

    def _singular_tests(self) -> list[DataTest]:
        found = []
        for path in sorted((self.dir / "tests").glob("*.sql")):
            self.refs, self.captured = set(), {}
            statement = self._render_text(self._read(path)).strip()
            found.append(DataTest(
                path.stem, statement, self.captured.get("severity", "error"), self.refs
            ))
        return found

    def _declared_tests(self) -> list[DataTest]:
        found = []
        for path in sorted((self.dir / "models").rglob("*.yml")):
            for model in yaml.safe_load(self._read(path)).get("models", []):
                for declared in model.get("data_tests", []):
                    found.append(self._generic_test(model["name"], None, declared))
                for column in model.get("columns", []):
                    for declared in column.get("data_tests", []):
                        found.append(self._generic_test(model["name"], column["name"], declared))
        return found

    def _generic_test(self, model: str, column: str | None, declared: Any) -> DataTest:
        if isinstance(declared, str):
            kind, options = declared, {}
        else:
            (kind, options), = declared.items()
        arguments = dict(options.get("arguments", {}))
        self.refs = {model}
        if "to" in arguments:
            arguments["to"] = self.ref(re.search(r"ref\('(\w+)'\)", arguments["to"]).group(1))
        if column:
            arguments["column_name"] = column
        macro = self.jinja.globals[f"test_{kind}"]
        # The macro reads the relation when it runs, so late schema changes count.
        statement = str(macro(model=self.relation(model), **arguments)).strip()
        severity = options.get("config", {}).get("severity", "error")
        return DataTest(f"{kind}_{model}{'_' + column if column else ''}", statement, severity, self.refs)

    def parents(self, name: str) -> set[str]:
        """Every model a model reads, directly or not."""
        if name not in self.models:
            return set()
        self.refs = set()
        self.compile(name)
        direct = set(self.refs)
        return direct.union(*(self.parents(parent) for parent in direct)) if direct else set()

    def select(self, folder: str, indirect: str = "eager") -> list[DataTest]:
        """Tests picked by ``dbt test --select <folder>``.

        ``eager`` (dbt's default) keeps a test as soon as one parent is
        selected; ``buildable`` also requires the other parents to be selected
        or upstream of the selection.
        """
        selected = set(self.folder(folder))
        if indirect == "eager":
            return [test for test in self.tests() if test.refs & selected]
        available = selected.union(*(self.parents(name) for name in selected))
        return [t for t in self.tests() if t.refs & selected and t.refs <= available]

    def check(self, tests: list[DataTest]) -> list[Outcome]:
        return [Outcome(test, self.engine.query(test.statement)) for test in tests]
