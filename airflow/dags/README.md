[Projet](../../README.md) / [airflow](..) / **dags**

# DAG et ingestion

![DAG et ingestion](../../Docs/images/airflow_dag.png)

| Fichier | Rôle |
|---|---|
| [orchestration.py](orchestration.py) | Définit le DAG `orchestrate` : 10 tâches en série, chaque heure |
| [walmart_ingestion.py](walmart_ingestion.py) | Copie les changements de PostgreSQL vers Bronze |

## L'ingestion pas à pas

![Étapes de la tâche ingest_cdc](../../Docs/images/dossiers/ingestion.png)

Le contrôle de l'étape 1 est fait une fois, avant toute écriture. Les étapes 2 à 5 se répètent pour chaque table décrite dans le dictionnaire `TABLES`.

## Les 10 tâches

| N° | Tâche | Effet |
|---:|---|---|
| 1 | `ingest_cdc` | Copie les lignes nouvelles ou modifiées |
| 2 | `clean_target` | Efface les fichiers temporaires de dbt |
| 3 | `source_freshness` | Avertit si les commandes datent de plus de 2 heures |
| 4 | `silver_technical` | Met à jour les 6 tables Silver |
| 5 | `silver_technical_tests` | Lance 107 tests |
| 6 | `silver_business` | Reconstruit `obt_b` |
| 7 | `silver_business_tests` | Lance 6 tests |
| 8 | `gold_dimensions` | Enregistre l'historique, puis construit les dimensions |
| 9 | `gold_facts` | Reconstruit `fact_orders` |
| 10 | `gold_facts_tests` | Lance 39 tests |

## Réglages de sécurité

| Réglage | Valeur |
|---|---|
| Nouvelles tentatives | 2 par tâche, après 2 minutes puis davantage |
| Durée maximale | 20 minutes par tâche, 55 minutes par exécution |
| Exécutions simultanées | 1 |
| Rattrapage des heures manquées | Désactivé : une seule exécution reprend tout |

Détails : [ARCHITECTURE.md](../../Docs/ARCHITECTURE.md#2-ingestion-vers-databricks-ingest_cdc)
