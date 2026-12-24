[Projet](../README.md) / **airflow**

# Plateforme Airflow

![Plateforme Airflow](../Docs/images/dossiers/airflow.png)

Ce dossier fait avancer les données chaque heure, de PostgreSQL au modèle Gold.

## Contenu

| Élément | Rôle |
|---|---|
| [dags](dags) | Le DAG `orchestrate` et l'ingestion |
| [walmart_dbt](walmart_dbt) | Transformations, historique et tests |
| [monitoring](monitoring) | Supervision, facultative |
| [tools](tools) | Script qui garde le PC éveillé |
| [docker-compose.yaml](docker-compose.yaml) | Services Airflow, Redis et les deux bases PostgreSQL |
| [Dockerfile](Dockerfile) et [requirements.txt](requirements.txt) | Image Airflow 3.2.2 avec dbt, versions figées |

## Services Docker

| Service | Rôle |
|---|---|
| `airflow-apiserver` | Interface et API, port 8080 |
| `airflow-scheduler`, `airflow-dag-processor` | Planification et lecture des DAG |
| `airflow-worker`, `redis` | Exécution des tâches et file d'attente |
| `postgres` | Base interne d'Airflow |
| `walmart-source-db` | Base source des ventes, port 5433 |

## Démarrer Airflow seul

Créez d'abord `airflow/.env`, comme indiqué dans le [RUNBOOK](../Docs/RUNBOOK.md#0-prérequis-première-installation). Depuis la racine du projet :

```powershell
docker compose -f airflow/docker-compose.yaml up -d
```

N'ajoutez pas `-v` à `docker compose down` : cette option efface la base source et l'historique Airflow.
