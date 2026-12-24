[Projet](../../../README.md) / [airflow](../..) / [walmart_dbt](..) / **tools**

# Restauration de la source

![Restauration de la source](../../../Docs/images/dossiers/dbt-tools.png)

[restore_source_from_bronze.py](restore_source_from_bronze.py) remplit la base PostgreSQL locale à partir de la copie Bronze.

## Quand l'utiliser

La tâche `ingest_cdc` échoue avec `SourceResetError`. Cela signifie que la base source a été recréée et que ses numéros sont repartis en arrière.

## Ce qu'il fait

1. Il lit les 6 tables Bronze et affiche leur nombre de lignes.
2. Sans `--apply`, il s'arrête là.
3. Avec `--apply`, il **vide** les tables `raw`, puis les remplit dans une seule transaction.
4. Il replace la séquence `change_version` au bon numéro.

> Avec `--apply`, toute commande créée depuis la recréation de la base est perdue. Arrêtez Order Pulse avant de commencer.

Suivez la procédure complète du [RUNBOOK](../../../Docs/RUNBOOK.md#réinitialiser-la-base-source).
