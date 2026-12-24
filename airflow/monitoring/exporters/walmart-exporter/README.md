[Projet](../../../../README.md) / [airflow](../../..) / [monitoring](../..) / exporters / **walmart-exporter**

# Exporteur Walmart

![Exporteur Walmart](../../../../Docs/images/dossiers/walmart-exporter.png)

Ce petit service Python transforme l'état du pipeline en métriques pour Prometheus. Ses trois lectures sont en lecture seule.

| Fichier | Rôle |
|---|---|
| [app.py](app.py) | Lit les données et publie les métriques |
| [Dockerfile](Dockerfile) | Image Python 3.12, sans droits administrateur |
| `requirements.txt` | Dépendances |

## Métriques

| Préfixe | Exemples |
|---|---|
| `walmart_source_` | Nombre de commandes, dernière modification, commandes sans ligne |
| `walmart_airflow_` | Dernier succès, dernier échec, exécutions en cours |
| `walmart_gold_` | Nombre de lignes, dernière mise à jour, clés vides |

Les résultats sont gardés en mémoire 30 secondes, ou 15 minutes pour Gold. Ce délai évite de garder le SQL Warehouse Databricks allumé en permanence.

Activation du suivi de Gold : [supervision](../..)
