[Magasin](../../README.md) / [airflow](../README.md) / **walmart_dbt**

# L’entrepôt dbt

Suivez une commande à travers les modèles SQL. Silver conserve les clés et les jointures, puis Gold sépare les ventes de leur contexte.

[![Allée 3 · Transformer — Bronze → Silver → Gold](../../Docs/images/dossiers/visite-dbt.svg)](../../README.md#3-transformer-avec-dbt)

<!-- visite:dbt -->

**[▶ Film · 1 min 18 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#dbt)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#dbt) · [Dossier suivant →](models/sources/README.md)

> **[Chapitre 3 · Un ticket, plusieurs lignes](../../Docs/README.md#chapitre-3)** · Étape 1 sur 14
>
> Dans Bronze, la commande et ses articles occupent encore des tables séparées. Il faut les relier avant d’additionner les montants.

### Le rôle de dbt

Airflow déclenche le traitement. Le projet dbt décrit les requêtes et leurs dépendances. Databricks exécute le calcul au plus près des tables déjà chargées dans Bronze.

<details>
<summary><b>Le plan du dossier</b></summary>

Les modèles décrivent les résultats. Les macros partagent du code, les tests cherchent des anomalies et les snapshots conservent les versions observées. Le fichier de projet rassemble les réglages.

</details>

<details>
<summary>Explorer les 7 sous-dossiers</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [tools](tools/README.md) | La reprise après réinitialisation |
| [macros](macros/README.md) | Les règles SQL partagées |
| [seeds](seeds/README.md) | Les référentiels dbt |
| [models](models/README.md) | Le parcours des modèles |
| [tests](tests/README.md) | Le contrôle des tickets |
| [snapshots](snapshots/README.md) | L’historique des versions |
| [analyses](analyses/README.md) | Les questions ponctuelles |

</details>

[Ouvrir `dbt_project.yml`](dbt_project.yml) · [Explorer les historiques](snapshots/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Comment 20 modèles SQL peuvent-ils produire moins de 20 tables ?</b></summary>

Cinq modèles éphémères sont intégrés à d’autres requêtes. Les six modèles Silver techniques, la table métier et les huit tables Gold représentent les quinze autres modèles.

[Consulter `dbt_project.yml`](dbt_project.yml)

</details>

<details>
<summary><b>Repérer les tables dans l’entrepôt</b></summary>

![Les étages Bronze, Silver, historique et Gold](../../Docs/images/accueil/palettier.svg)

Le palettier compte 26 tables. Six sont alimentées par l’ingestion. Les autres correspondent aux quinze modèles matérialisés et aux cinq historiques. Les cinq modèles éphémères ne prennent aucune place sur les rayons.

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Projet dbt](../../Docs/images/dbt_lineage.png)

</details>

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
| [analyses](analyses/README.md), [seeds](seeds/README.md) | Emplacements réservés, sans requête ni CSV |

## Exécuter dbt à la main

Airflow lance dbt chaque heure. Pour un essai, utilisez le conteneur déjà configuré :

```powershell
docker compose -f airflow/docker-compose.yaml exec -w /opt/airflow/walmart_dbt airflow-worker dbt test --select silver_t
```

Cette commande démarre le SQL Warehouse Databricks, qui est facturé. Évitez de la lancer pendant une exécution du DAG.

Le fichier `profiles.yml` est local et ne doit jamais être commité.

Détails : [DATA_MODEL.md](../../Docs/DATA_MODEL.md)

---

[Plan des allées](../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Le parcours des modèles](models/README.md)

<!-- histoire -->

## La suite du ticket

Deux heures sans commande suffisent-elles à arrêter le DAG ?

**[Suite · La porte d’entrée de dbt →](models/sources/README.md)**

[← La reprise après réinitialisation](tools/README.md) · [Sommaire du chapitre](../../Docs/README.md#chapitre-3) · [Racine](../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../Docs/films/README.md)

</details>

<!-- /histoire -->
