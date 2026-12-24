[Projet](../../../README.md) / [Walmart Data Engineering](../..) / [Walmart dataset](..) / **docker-init**

# Premier démarrage de la base

![Premier démarrage de la base](../../../Docs/images/dossiers/docker-init.png)

PostgreSQL exécute [01_init_raw_source.sql](01_init_raw_source.sql) automatiquement, mais seulement si son volume Docker est vide.

Le script crée le schéma `raw`, puis les tables, copie les six CSV, active le suivi des changements et ajoute les index utiles à l'ingestion. Il s'arrête à la première erreur.

> Recréer le volume remet `change_version` à zéro, alors que Bronze garde les anciens numéros. L'ingestion s'arrête alors pour protéger les données. Suivez la procédure du [RUNBOOK](../../../Docs/RUNBOOK.md#réinitialiser-la-base-source).

Fichiers utilisés : [ddl](../ddl) et [data](../data)
