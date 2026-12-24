[Projet](../../../../README.md) / [airflow](../../..) / [walmart_dbt](../..) / [models](..) / **silver_t**

# Silver technique

![Silver technique](../../../../Docs/images/dossiers/silver-t.png)

Six modèles tiennent à jour une copie contrôlée de chaque table, avec une ligne par clé.

| Modèle | Clé | Repère |
|---|---|---|
| [orders_t](orders_t.sql) | `order_id` | `change_version` |
| [order_items_t](order_items_t.sql) | `order_item_id` | `change_version` |
| [customers_t](customers_t.sql) | `customer_id` | `updated_timestamp` |
| [products_t](products_t.sql) | `product_id` | `updated_timestamp` |
| [stores_t](stores_t.sql) | `store_id` | `updated_timestamp` |
| [employees_t](employees_t.sql) | `employee_id` | `updated_timestamp` |

- La première exécution charge tout. Les suivantes ne traitent que les lignes récentes.
- La colonne `processed_at` indique quand dbt a traité la ligne.
- Les tests sont décrits dans [silver_t.yml](silver_t.yml). Un test bloquant en échec arrête le DAG avant Gold.

Filtre commun : [macros](../../macros) · Étape suivante : [silver_b](../silver_b)
