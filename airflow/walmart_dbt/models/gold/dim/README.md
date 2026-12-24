[Projet](../../../../../README.md) / [airflow](../../../..) / [walmart_dbt](../../..) / [models](../..) / [gold](..) / **dim**

# Dimensions Gold

![Dimensions Gold](../../../../../Docs/images/dossiers/gold-dim.png)

| Dimension | Une ligne par | Origine |
|---|---|---|
| [dim_date](dim_date.sql) | Jour, de 2024 à la fin de l'année suivante | Calculée |
| [dim_time](dim_time.sql) | Heure de la journée, 24 lignes | Calculée |
| [dim_order_profile](dim_order_profile.sql) | Paiement et statut, 20 lignes | Calculée |
| [dim_customer](dim_customer.sql) | Client | `customers_snapshot` |
| [dim_product](dim_product.sql) | Produit | `products_snapshot` |
| [dim_store](dim_store.sql) | Magasin | `stores_snapshot` |
| [dim_employee](dim_employee.sql) | Employé | `employees_snapshot` |

Les quatre dernières ne gardent que la version courante. Les anciennes versions restent dans les [snapshots](../../../snapshots).

`dim_order_profile` regroupe le canal, le moyen de paiement et le statut. Elle évite de répéter ces textes sur chaque ligne de vente.

Chaque clé est testée unique et non vide dans [dims.yml](dims.yml).
