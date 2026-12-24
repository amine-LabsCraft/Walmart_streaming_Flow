[Projet](../../../../README.md) / [airflow](../../..) / [monitoring](../..) / [grafana](..) / **dashboards**

# Tableaux de bord

![Tableaux de bord](../../../../Docs/images/dossiers/dashboards.png)

| Fichier | Panneaux | Question |
|---|---:|---|
| [platform-overview.json](platform-overview.json) | 6 | Les services répondent-ils ? |
| [airflow-pipeline.json](airflow-pipeline.json) | 5 | Le DAG réussit-il, et en combien de temps ? |
| [generator-source.json](generator-source.json) | 9 | Les ventes arrivent-elles dans PostgreSQL ? |
| [data-freshness-quality.json](data-freshness-quality.json) | 8 | Les données sont-elles récentes et complètes ? |

## Par où commencer en cas de problème

1. **Platform Overview** : un service est-il arrêté ?
2. **Generator & Source** : la source reçoit-elle des ventes ?
3. **Airflow Pipeline** : quelle tâche a échoué ? Les journaux sont en bas de la page.
4. **Data Freshness & Quality** : quel est le retard ?

Les panneaux Gold restent vides tant que le suivi de Gold n'est pas activé. Voir [supervision](../..).
