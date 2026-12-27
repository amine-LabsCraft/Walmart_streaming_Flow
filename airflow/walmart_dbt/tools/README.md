[Magasin](../../../README.md) / [airflow](../../README.md) / [walmart_dbt](../README.md) / **tools**

# La reprise après réinitialisation

Si la source a perdu ses anciens numéros de version, l’ingestion bloque. Cet outil permet de comparer la copie Bronze et la base locale avant de décider d’une restauration.

[![Allée 2 · Copier — Alerte de reprise → Lecture Bronze → Décision manuelle](../../../Docs/images/dossiers/visite-restore.svg)](../../../README.md#2-copier-les-changements)

<!-- visite:restore -->

**[▶ Film · 1 min 49 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#restore)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#restore) · [Dossier suivant →](../README.md)

> **[Chapitre 2 · La livraison de 15 h](../../../Docs/README.md#chapitre-2)** · Étape 6 sur 6
>
> Une précaution avant d’aller plus loin. Si les numéros de la source repartaient de zéro, le chargement serait bloqué. Ici, les repères sont cohérents. La commande peut entrer dans Silver.

### Reconnaître une rupture

Supposons que Bronze ait déjà vu la version 50 000 et que le maximum de la source tombe à 200. L’erreur SourceResetError interrompt la copie pour éviter de prendre une base réinitialisée pour une livraison normale.

<details>
<summary><b>Comprendre la reprise</b></summary>

Le script de restauration commence par inventorier les six tables Bronze. Son mode de lecture permet d’examiner les volumes. Une restauration effective remplace les tables locales et recale la séquence. Elle exige une décision séparée.

</details>

<details>
<summary><b>Revenir à Camille</b></summary>

Notre scénario ne nécessite aucune restauration. Les numéros se suivent normalement. Passons à la préparation des calculs.

</details>

[Ouvrir `restore_source_from_bronze.py`](restore_source_from_bronze.py) · [Comprendre le blocage de la copie](../../dags/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Quel est le premier contrôle avant de restaurer ?</b></summary>

Vérifiez les volumes de Bronze et recherchez d’éventuelles nouvelles commandes locales à conserver. La restauration avec `--apply` remplace le contenu de la source et exige une sauvegarde adaptée.

[Consulter `restore_source_from_bronze.py`](restore_source_from_bronze.py)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Restauration de la source](../../../Docs/images/dossiers/dbt-tools.png)

</details>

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

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Le guide du magasin](../../../Docs/README.md)

<!-- histoire -->

## Chapitre 3 · Un ticket, plusieurs lignes

Pourquoi trois lignes valent-elles 42 $ et non 126 $ ?

**[Suite · L’entrepôt dbt →](../README.md)**

[← La livraison des changements](../../dags/README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-2) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
