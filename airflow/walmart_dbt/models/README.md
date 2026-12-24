[Projet](../../../README.md) / [airflow](../..) / [walmart_dbt](..) / **models**

# Modèles dbt

![Modèles dbt](../../../Docs/images/dossiers/models.png)

| Dossier | Schéma Databricks | Modèles | Construction |
|---|---|---:|---|
| [sources](sources) | `bronze_local` | 6 sources | Remplies par Airflow |
| [silver_t](silver_t) | `silver_t` | 6 | Incrémentale |
| [silver_b](silver_b) | `silver_b` | 1 | Reconstruite |
| [gold](gold) | `gold` | 8 tables et 5 requêtes éphémères | Reconstruite |

Le schéma montre l'ordre d'exécution. Les [snapshots](../snapshots) sont dans leur propre dossier : ils lisent `silver_t` et alimentent quatre dimensions.

Vue complète des dépendances : [projet dbt](..)
