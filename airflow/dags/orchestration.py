
import os
from datetime import datetime, timedelta

from airflow.sdk.exceptions import AirflowFailException
from airflow.sdk import dag, get_current_context, task
from airflow.providers.standard.operators.bash import BashOperator

from databricks_client import connect_from_environment
from gold_publication import (
    CANDIDATE_SCHEMA,
    PUBLICATION_TARGETS,
    GoldPublisher,
    PublicationError,
    gold_mode,
    parse_versions,
)
from walmart_ingestion import SourceResetError, sync_source_to_bronze


# Resilience for a pipeline that talks to a remote SQL warehouse:
# - a task that loses its network connection or its worker is retried
#   automatically instead of failing the whole run;
# - every task has a time limit, so a stalled call ends instead of hanging
#   (normal durations: 30 s to 5 min).
DEFAULT_ARGS = {
    "retries": 2,
    "retry_delay": timedelta(minutes=2),
    "retry_exponential_backoff": True,
    "execution_timeout": timedelta(minutes=20),
}

# Where dbt builds the star schema (WALMART_GOLD_MODE, see Docs/RUNBOOK.md):
# - direct (default): in gold, which readers see before the tests have run;
# - rehearsal, publish: in gold_candidate. An eleventh task, publish_gold, then
#   copies the tested version to gold_rehearsal (nobody reads it) or to gold.
GOLD_MODE = gold_mode()
GOLD_TARGET = PUBLICATION_TARGETS[GOLD_MODE]
PUBLICATION_COMMAND = "python /opt/airflow/dags/gold_publication.py"

DBT_TASK = {
    "cwd": "/opt/airflow/walmart_dbt",
    "env": {"WALMART_GOLD_SCHEMA": CANDIDATE_SCHEMA if GOLD_TARGET else "gold"},
    "append_env": True,
}


@dag(
    dag_id="orchestrate",
    schedule="@hourly",
    start_date=datetime(2026, 8, 17),
    catchup=False,
    # One run at a time: a manual trigger waits for the scheduled run
    # instead of writing the same tables and dbt target folder in parallel.
    max_active_runs=1,
    # A run that cannot finish within the hour is stopped before the next one.
    dagrun_timeout=timedelta(minutes=55),
    default_args=DEFAULT_ARGS,
    tags=["walmart", "dbt", "databricks"],
)
def orchestrate():

    @task
    def ingest_cdc():
        """
        Push new and changed rows from the local Walmart source
        PostgreSQL into the Databricks bronze schema.
        """

        # Credentials come from .env and must NOT be committed to Git.
        try:
            synced = sync_source_to_bronze(
                source_url=os.environ["WALMART_SOURCE_DB_URL"],
                server_hostname=os.environ["DATABRICKS_HOST"],
                http_path=os.environ["DATABRICKS_HTTP_PATH"],
                access_token=os.environ["DATABRICKS_TOKEN"],
                catalog=os.environ.get("DBT_CATALOG", "walmart"),
                schema=os.environ.get("WALMART_BRONZE_SCHEMA", "bronze_local"),
            )
        except SourceResetError as error:
            # Retrying cannot fix a reset source: fail at once, untouched bronze.
            raise AirflowFailException(str(error)) from error

        return synced

    @task.bash
    def clean_target():
        """
        Remove dbt generated target and logs directories.
        """
        return (
            "rm -rf /opt/airflow/walmart_dbt/target "
            "&& "
            "rm -rf /opt/airflow/walmart_dbt/logs"
        )

    @task.bash
    def source_freshness():
        """
        Check dbt source freshness.
        """
        return (
            "cd /opt/airflow/walmart_dbt "
            "&& "
            "dbt source freshness"
        )

    # ============================================================
    # SILVER - TECHNICAL
    # ============================================================

    silver_technical = BashOperator(
        task_id="silver_technical",
        **DBT_TASK,
        bash_command="dbt run --select silver_t",
    )

    # By default dbt also runs every test that reads a selected model, even when
    # the test needs Gold as well. Gold is not rebuilt yet at this point: the
    # Silver-to-Gold reconciliations would compare new orders with the fact table
    # of the previous run. "buildable" leaves them to gold_facts_tests.
    silver_technical_tests = BashOperator(
        task_id="silver_technical_tests",
        **DBT_TASK,
        bash_command="dbt test --select silver_t --indirect-selection buildable",
    )

    # ============================================================
    # SILVER - BUSINESS
    # ============================================================

    silver_business = BashOperator(
        task_id="silver_business",
        **DBT_TASK,
        bash_command="dbt run --select silver_b",
    )

    silver_business_tests = BashOperator(
        task_id="silver_business_tests",
        **DBT_TASK,
        bash_command="dbt test --select silver_b --indirect-selection buildable",
    )

    # ============================================================
    # GOLD - DIMENSIONS
    # 1. dbt snapshot records the SCD2 history (walmart.snapshots),
    #    compiling the ephemeral models inline.
    #    The history is shared by every mode: it only depends on the
    #    Silver data tested above, and a retry adds nothing to it.
    # 2. The star-schema dimensions read the current version of
    #    each snapshot, plus the date, time and order-profile dims.
    # With a candidate, a copy interrupted during an earlier run is
    # repaired first, so readers do not wait for the next success.
    # ============================================================

    gold_dimensions = BashOperator(
        task_id="gold_dimensions",
        **DBT_TASK,
        bash_command=(
            (f"{PUBLICATION_COMMAND} repair && " if GOLD_TARGET else "")
            + "dbt snapshot && dbt run --select path:models/gold/dim"
        ),
    )

    # ============================================================
    # GOLD - FACTS
    # ============================================================

    gold_facts = BashOperator(
        task_id="gold_facts",
        **DBT_TASK,
        bash_command="dbt run --select path:models/gold/fact",
    )

    # The versions are printed only when every blocking test has passed. They
    # are the last line of the output, which Airflow hands to publish_gold.
    gold_facts_tests = BashOperator(
        task_id="gold_facts_tests",
        **DBT_TASK,
        bash_command=(
            "dbt test --select path:models/gold"
            + (f" && {PUBLICATION_COMMAND} versions" if GOLD_TARGET else "")
        ),
    )

    # ============================================================
    # GOLD - PUBLICATION
    # ============================================================

    @task
    def publish_gold(tested_versions: str):
        """
        Copy the tested candidate to the schema the readers use.
        """
        try:
            versions = parse_versions(tested_versions)
        except PublicationError as error:
            # A retry would find the same missing proof: publish nothing.
            raise AirflowFailException(str(error)) from error

        dag_run = get_current_context()["dag_run"]
        with connect_from_environment() as connection:
            publisher = GoldPublisher(
                connection.cursor(), GOLD_TARGET, os.environ.get("DBT_CATALOG", "walmart")
            )
            message = publisher.publish(dag_run.run_id, dag_run.run_after, versions)
        print(message)
        return message

    # ============================================================
    # DAG DEPENDENCIES
    # ============================================================

    (
        ingest_cdc()
        >> clean_target()
        >> source_freshness()
        >> silver_technical
        >> silver_technical_tests
        >> silver_business
        >> silver_business_tests
        >> gold_dimensions
        >> gold_facts
        >> gold_facts_tests
    )

    if GOLD_TARGET:
        publish_gold(gold_facts_tests.output)


# Instantiate DAG
orchestrate_dag = orchestrate()
