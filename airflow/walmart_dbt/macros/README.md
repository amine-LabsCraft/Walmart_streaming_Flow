[Projet](../../../README.md) / [airflow](../..) / [walmart_dbt](..) / **macros**

# Macros dbt

![Macros dbt](../../../Docs/images/dossiers/macros.png)

Une macro est un morceau de SQL que plusieurs modèles peuvent réutiliser.

| Macro | Rôle | Utilisation |
|---|---|---|
| [incremental_cdc_filter](incremental_cdc_filter.sql) | Garde les lignes récentes, avec une marge de 1 000 versions ou 10 minutes | Les 6 modèles Silver |
| [generate_schema_name](generate_schema_name.sql) | Donne aux schémas leur nom exact, comme `gold` | Automatique |
| [drop_legacy_gold_tables](drop_legacy_gold_tables.sql) | Liste les anciennes tables Gold, et les supprime sur demande | Manuelle |
| [drop_dbt_schema](drop_dbt_schema.sql) | Supprime le schéma `walmart.dbt_schema` | Manuelle |

> `drop_dbt_schema` supprime immédiatement, sans confirmation. `drop_legacy_gold_tables` ne supprime rien sans `apply: true`.

La marge doit rester identique dans [dbt_project.yml](../dbt_project.yml) et dans [walmart_ingestion.py](../../dags/walmart_ingestion.py).
