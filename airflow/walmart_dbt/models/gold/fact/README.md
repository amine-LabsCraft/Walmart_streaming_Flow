[Projet](../../../../../README.md) / [airflow](../../../..) / [walmart_dbt](../../..) / [models](../..) / [gold](..) / **fact**

# Table de faits

![Table de faits](../../../../../Docs/images/dossiers/gold-fact.png)

[fact_orders.sql](fact_orders.sql) contient une ligne par produit commandé.

## Colonnes

| Type | Colonnes |
|---|---|
| Identifiants | `order_item_id`, `order_id` |
| Clés des dimensions | `date_key`, `time_key`, `customer_id`, `product_id`, `store_id`, `employee_id`, `order_profile_key` |
| Mesures | `quantity`, `unit_price`, `sales_amount`, `net_sales_amount`, `returned_amount` |
| Horodatages | `order_timestamp`, `processed_at` |

## Quel montant utiliser ?

| Statut | `sales_amount` | `net_sales_amount` | `returned_amount` |
|---|---:|---:|---:|
| Payée | 42 | 42 | 0 |
| En attente ou annulée | 42 | 0 | 0 |
| Retournée | 42 | 0 | 42 |

Le revenu se calcule avec `net_sales_amount`. Une commande peut occuper plusieurs lignes : comptez donc les `order_id` distincts. Le prix unitaire ne s'additionne pas.

Tests : [fact_orders.yml](fact_orders.yml)
