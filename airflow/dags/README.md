[Magasin](../../README.md) / [airflow](../README.md) / **dags**

# La livraison des changements

La première tâche lit le dernier repère connu de chaque table. Elle relit une petite plage autour de ce repère et fusionne les lignes dans Bronze.

[![Allée 2 · Copier — Repère Bronze → Relecture → Fusion par clé](../../Docs/images/dossiers/visite-dag.svg)](../../README.md#2-copier-les-changements)

<!-- visite:dag -->

**[▶ Film · 2 min 24 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#dag)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#dag) · [Dossier suivant →](../walmart_dbt/tools/README.md)

> **[Chapitre 2 · La livraison de 15 h](../../Docs/README.md#chapitre-2)** · Étape 5 sur 6
>
> La copie relit une marge de 1 000 versions. Si elle rencontre deux fois le ticket de Camille au fil des livraisons, sa clé lui permet de retrouver la même commande dans Bronze.

### Tâches 1 à 3 · Livrer

Le programme d’ingestion compare les repères de la source et de Bronze. Il relit une marge, puis fusionne selon la clé. Les tâches suivantes nettoient les fichiers temporaires de dbt et examinent la fraîcheur des commandes.

<details>
<summary><b>Pourquoi relire 1 000 versions ?</b></summary>

Deux modifications peuvent devenir visibles dans un ordre différent de celui de leurs numéros. La marge donne une seconde chance à une ligne arrivée tard. La fusion retrouve sa clé si elle est déjà présente.

</details>

<details>
<summary><b>Tâches 4 à 7 · Contrôler</b></summary>

Les six tables Silver sont mises à jour puis testées. Ensuite une grande table réunit les articles et leur contexte. De nouveaux contrôles vérifient que les rapprochements ont fonctionné.

</details>

<details>
<summary><b>Tâches 8 à 10 · Construire et contrôler</b></summary>

Après les versions historiques et les dimensions, le traitement reconstruit les faits. Les 41 tests Gold rapprochent notamment les lignes et les montants avec Silver.

</details>

<details>
<summary><b>Quand les lecteurs voient-ils Gold ?</b></summary>

En mode direct, les tables sont visibles avant la fin des contrôles. Avec un schéma candidat, une onzième tâche intervient après validation. Elle vise une zone de répétition ou les tables des lecteurs, selon le mode choisi.

</details>

[Ouvrir `walmart_ingestion.py`](walmart_ingestion.py) · [Comparer la reprise côté Silver](../walmart_dbt/macros/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Deux exécutions relisent la même commande. Faut-il compter deux ventes ?</b></summary>

Le `MERGE` retrouve la ligne par sa clé. Cette relecture couvre notamment une transaction validée tardivement dans la fenêtre de recouvrement. Une nouvelle version du ticket reste la même commande.

[Consulter `walmart_ingestion.py`](walmart_ingestion.py)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![DAG et ingestion](../../Docs/images/airflow_dag.png)

</details>

| Fichier | Rôle |
|---|---|
| [orchestration.py](orchestration.py) | Définit le DAG `orchestrate` : 10 tâches en mode direct, 11 avec une version candidate |
| [walmart_ingestion.py](walmart_ingestion.py) | Copie les changements de PostgreSQL vers Bronze |

## L'ingestion pas à pas

![Étapes de la tâche ingest_cdc](../../Docs/images/dossiers/ingestion.png)

Le contrôle de l'étape 1 est fait une fois, avant toute écriture. Les étapes 2 à 5 se répètent pour chaque table décrite dans le dictionnaire `TABLES`.

## Les 10 tâches

Ces dix tâches composent le mode direct. Les deux modes avec une version candidate ajoutent une étape après les tests.

| N° | Tâche | Effet |
|---:|---|---|
| 1 | `ingest_cdc` | Copie les lignes nouvelles ou modifiées |
| 2 | `clean_target` | Efface les fichiers temporaires de dbt |
| 3 | `source_freshness` | Avertit si les commandes datent de plus de 2 heures |
| 4 | `silver_technical` | Met à jour les 6 tables Silver |
| 5 | `silver_technical_tests` | Sélectionne 106 tests |
| 6 | `silver_business` | Reconstruit `obt_b` |
| 7 | `silver_business_tests` | Lance 6 tests |
| 8 | `gold_dimensions` | Enregistre l'historique, puis construit les dimensions |
| 9 | `gold_facts` | Reconstruit `fact_orders` |
| 10 | `gold_facts_tests` | Sélectionne 41 tests, dont les rapprochements avec Silver |

[![Les dix tâches réussies du lot du 28 décembre 2026, avec leur durée](../../Docs/images/essai-airflow.png)](../../Docs/images/essai-airflow.png)

Ce lot du 28 décembre 2026 a duré 9 min 42 s, sans nouvelle tentative. L’étape la plus longue est `silver_technical_tests`, avec 3 min 16 s. Les 153 contrôles ont réussi.

La tâche supplémentaire `publish_gold` copie la version validée vers `gold_rehearsal` en répétition ou vers `gold` en publication. Une erreur bloquante empêche la copie. En mode direct, les tables peuvent déjà être visibles pendant les contrôles. [Choisir le bon mode](../../Docs/RUNBOOK.md#publier-gold-après-validation-facultatif)

## Réglages de sécurité

| Réglage | Valeur |
|---|---|
| Nouvelles tentatives | 2 par tâche, après 2 minutes puis davantage |
| Durée maximale | 20 minutes par tâche, 55 minutes par exécution |
| Exécutions simultanées | 1 |
| Rattrapage des heures manquées | Désactivé. La prochaine ingestion repart des repères enregistrés |

Détails : [ARCHITECTURE.md](../../Docs/ARCHITECTURE.md#2-ingestion-vers-databricks-ingest_cdc)

---

[Plan des allées](../../Docs/README.md#visiter-les-dossiers) · Voir aussi [La porte d’entrée de dbt](../walmart_dbt/models/sources/README.md)

<!-- histoire -->

## La suite du ticket

Quel est le premier contrôle avant de restaurer ?

**[Suite · La reprise après réinitialisation →](../walmart_dbt/tools/README.md)**

[← Un poste disponible pour Airflow](../tools/README.md) · [Sommaire du chapitre](../../Docs/README.md#chapitre-2) · [Racine](../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../Docs/films/README.md)

</details>

<!-- /histoire -->
