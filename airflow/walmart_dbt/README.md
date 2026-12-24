[Projet](../../README.md) / [airflow](..) / **walmart_dbt**

# Projet dbt

![Projet dbt](../../Docs/images/dbt_lineage.png)

dbt transforme les tables Bronze en modèle Gold directement dans Databricks, puis contrôle le résultat.

## Contenu

| Élément | Rôle |
|---|---|
| [models](models) | 20 modèles SQL |
| [snapshots](snapshots) | 5 historiques SCD2 |
| [tests](tests) | Règles de qualité propres au projet |
| [macros](macros) | SQL réutilisable |
| [tools](tools) | Restauration de la base source |
| [dbt_project.yml](dbt_project.yml) | Schémas, types de tables et marge de relecture |
| [profiles.example.yml](profiles.example.yml) | Modèle de connexion, sans secret |
| `analyses/`, `seeds/` | Dossiers standards de dbt, vides ici |

## Exécuter dbt à la main

Airflow lance dbt chaque heure. Pour un essai, utilisez le conteneur déjà configuré :

```powershell
docker compose -f airflow/docker-compose.yaml exec -w /opt/airflow/walmart_dbt airflow-worker dbt test --select silver_t
```

Cette commande démarre le SQL Warehouse Databricks, qui est facturé. Évitez de la lancer pendant une exécution du DAG.

Le fichier `profiles.yml` est local et ne doit jamais être commité.

Détails : [DATA_MODEL.md](../../Docs/DATA_MODEL.md)
