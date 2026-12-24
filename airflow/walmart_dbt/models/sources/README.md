[Projet](../../../../README.md) / [airflow](../../..) / [walmart_dbt](../..) / [models](..) / **sources**

# Sources dbt

![Sources dbt](../../../../Docs/images/dossiers/sources.png)

[sources.yml](sources.yml) déclare les 6 tables Bronze que dbt a le droit de lire.

| Table | Repère de changement |
|---|---|
| `orders`, `order_items` | `change_version` |
| `customers`, `products`, `stores`, `employees` | `updated_timestamp` |

La fraîcheur n'est contrôlée que sur `orders`. Au-delà de 2 heures, dbt avertit sans arrêter le DAG, car le générateur ne tourne pas en permanence.

Le schéma lu est `bronze_local`. La variable `WALMART_BRONZE_SCHEMA` permet d'en choisir un autre.

Étape suivante : [silver_t](../silver_t)
