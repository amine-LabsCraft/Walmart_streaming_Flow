[Projet](../../../README.md) / [Walmart Data Engineering](../..) / [Walmart dataset](..) / **ddl**

# Schéma de la base source

![Schéma de la base source](../../../Docs/images/dossiers/ddl.png)

Ces scripts SQL créent les tables et ajoutent le suivi des changements.

| Fichier | Rôle |
|---|---|
| [walmart_schema.sql](walmart_schema.sql) | Crée les 6 tables et leurs clés primaires |
| [001_streaming_source_upgrade.sql](001_streaming_source_upgrade.sql) | Ajoute `employee_id`, `change_version`, la séquence et les déclencheurs |

## Pourquoi `change_version` ?

Chaque ajout ou modification dans `orders` et `order_items` reçoit le numéro suivant d'une séquence. L'ingestion peut ainsi demander « tout ce qui a changé depuis le numéro N ».

Les quatre autres tables utilisent `updated_timestamp`. Une suppression ne laisse aucune trace : elle n'est donc pas détectée.

Le second script peut être relancé sans risque : il n'efface aucune ligne et n'ajoute que ce qui manque.

Lecture des changements : [walmart_ingestion.py](../../../airflow/dags/walmart_ingestion.py)
