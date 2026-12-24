[Projet](../../../../README.md) / [airflow](../../..) / [monitoring](../..) / [prometheus](..) / **rules**

# Règles d'alerte

![Règles d'alerte](../../../../Docs/images/dossiers/rules.png)

| Alerte | Se déclenche quand |
|---|---|
| **[generator-alerts.yml](generator-alerts.yml)** | |
| `WalmartGeneratorUnavailable` | Order Pulse ne répond plus depuis 2 minutes |
| `WalmartGeneratorStalled` | Il est actif, mais ne crée plus de commandes |
| `WalmartGeneratorErrors` | Une erreur est survenue dans les 5 dernières minutes |
| **[pipeline-alerts.yml](pipeline-alerts.yml)** | |
| `WalmartSourceUnavailable` | La base source ne répond plus |
| `WalmartHourlyPipelineLate` | Aucun succès du DAG depuis plus de 90 minutes |
| `WalmartOrdersWithoutItems` | Une commande n'a aucune ligne |
| `WalmartSourceToGoldLag` | Gold a plus de 90 minutes de retard |
| `WalmartGoldOrderItemNull` | Une ligne Gold n'a pas d'identifiant |
| **[platform-alerts.yml](platform-alerts.yml)** | |
| `WalmartEndpointUnavailable` | Un service ne répond plus |
| `WalmartExporterUnavailable` | L'exporteur est arrêté |
| `AirflowMetadataDatabaseUnavailable` | La base interne d'Airflow est arrêtée |

Les deux alertes Gold demandent que le suivi de Gold soit activé.

Les alertes sont visibles sur <http://127.0.0.1:9090/alerts>. Aucun e-mail ni message n'est envoyé.
