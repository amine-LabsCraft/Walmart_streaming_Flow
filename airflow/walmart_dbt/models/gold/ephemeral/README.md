[Projet](../../../../../README.md) / [airflow](../../../..) / [walmart_dbt](../../..) / [models](../..) / [gold](..) / **ephemeral**

# Requêtes éphémères

![Requêtes éphémères](../../../../../Docs/images/dossiers/gold-ephemeral.png)

Un modèle éphémère ne crée aucune table dans Databricks. dbt insère son code dans la requête qui l'utilise.

| Modèle | Lit | Alimente |
|---|---|---|
| [eph_customers](eph_customers.sql) | `customers_t` | `customers_snapshot` |
| [eph_products](eph_products.sql) | `products_t` | `products_snapshot` |
| [eph_stores](eph_stores.sql) | `stores_t` | `stores_snapshot` |
| [eph_employees](eph_employees.sql) | `employees_t` | `employees_snapshot` |
| [eph_orders](eph_orders.sql) | `orders_t` | `orders_snapshot` |

Ces requêtes lisent `silver_t`, et non `obt_b`. Un client ou un produit sans aucune commande est ainsi conservé.

Étape suivante : [snapshots](../../../snapshots)
