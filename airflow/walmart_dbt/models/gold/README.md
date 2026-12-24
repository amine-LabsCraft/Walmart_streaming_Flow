[Projet](../../../../README.md) / [airflow](../../..) / [walmart_dbt](../..) / [models](..) / **gold**

# Modèle Gold

![Modèle Gold](../../../../Docs/images/star_schema.png)

Gold est la couche lue par Power BI : une table de faits entourée de sept dimensions.

| Dossier | Contenu |
|---|---|
| [fact](fact) | `fact_orders`, les ventes |
| [dim](dim) | 7 dimensions, le contexte des ventes |
| [ephemeral](ephemeral) | 5 requêtes qui préparent l'historique |

## Répondre à une question

| Question | Mesure | Dimension |
|---|---|---|
| Quel revenu par mois ? | `SUM(net_sales_amount)` | `dim_date` |
| Combien de commandes en ligne ? | `COUNT(DISTINCT order_id)` | `dim_order_profile` |
| Quelle catégorie se vend le mieux ? | `SUM(quantity)` | `dim_product` |

`SUM(quantity)` compte aussi les commandes annulées ou retournées. Filtrez sur `is_net_sale` pour ne garder que les ventes payées.

Rapport : [POWER_BI.md](../../../../Docs/POWER_BI.md) · Détails : [DATA_MODEL.md](../../../../Docs/DATA_MODEL.md)
