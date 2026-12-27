[Magasin](../README.md) / **airflow**

# Le quai de livraison

Le planificateur lance le parcours horaire. Le worker copie les changements, exécute les modèles dbt et vérifie le résultat.

[![Allée 5 · Orchestrer — Heure pleine → 10 tâches → Tables Gold](../Docs/images/dossiers/visite-airflow.svg)](../README.md#5-orchestrer-avec-airflow)

<!-- visite:airflow -->

**[▶ Film · 1 min 34 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#airflow)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#airflow) · [Dossier suivant →](config/README.md)

> **[Chapitre 2 · La livraison de 15 h](../Docs/README.md#chapitre-2)** · Étape 1 sur 6
>
> Lundi, 15 h. En mode direct, Airflow enchaîne les dix tâches du lot. Le premier travail consiste à retrouver les changements survenus depuis la livraison précédente.

### Préparer les services

Docker Compose relie les services Airflow, Redis et les bases PostgreSQL. Le fichier de construction et la liste des dépendances définissent les outils que les tâches pourront utiliser.

<details>
<summary><b>Planifier une livraison</b></summary>

Le dossier des DAG fixe l’ordre des opérations. Un DAG est le plan des tâches et de leurs dépendances. Le dossier dbt contient les transformations. La supervision observe leur exécution.

</details>

<details>
<summary><b>Deux bases, deux missions</b></summary>

La base métier contient les paniers. La base interne d’Airflow conserve les informations sur les exécutions. Pour expliquer un retard, on regarde la seconde avant de suspecter les chiffres de la première.

</details>

<details>
<summary>Explorer les 6 sous-dossiers</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [config](config/README.md) | La configuration locale |
| [plugins](plugins/README.md) | Les extensions Airflow |
| [tools](tools/README.md) | Un poste disponible pour Airflow |
| [dags](dags/README.md) | La livraison des changements |
| [walmart_dbt](walmart_dbt/README.md) | L’entrepôt dbt |
| [monitoring](monitoring/README.md) | Le poste de surveillance |

</details>

[Ouvrir `docker-compose.yaml`](docker-compose.yaml) · [Surveiller les exécutions](monitoring/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Pourquoi deux bases PostgreSQL tournent-elles dans le même projet ?</b></summary>

`walmart-source-db` conserve les achats. Le service `postgres` mémorise les exécutions et l’état des tâches Airflow. Une base peut répondre alors que l’autre est indisponible.

[Consulter `docker-compose.yaml`](docker-compose.yaml)

</details>

<details>
<summary><b>Voir la carte des dix tâches</b></summary>

![Carte à tamponner au fil des dix tâches du DAG](../Docs/images/accueil/carte_dag.svg)

Si le contrôle de Silver métier échoue, la carte s’arrête avant le huitième tampon. Les dimensions et le fait Gold gardent alors leur état de la livraison précédente.

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Plateforme Airflow](../Docs/images/dossiers/airflow.png)

</details>

Ce dossier fait avancer les données chaque heure, de PostgreSQL au modèle Gold.

## Contenu

| Élément | Rôle |
|---|---|
| [dags](dags) | Le DAG `orchestrate` et l'ingestion |
| [walmart_dbt](walmart_dbt) | Transformations, historique et tests |
| [monitoring](monitoring) | Supervision, facultative |
| [config](config/README.md) et [plugins](plugins/README.md) | Configuration locale et extensions |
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

---

[Plan des allées](../Docs/README.md#visiter-les-dossiers) · Voir aussi [La livraison des changements](dags/README.md)

<!-- histoire -->

## La suite du ticket

Où vérifier le chemin de configuration sans partager le fichier local ?

**[Suite · La configuration locale →](config/README.md)**

[← La trace d’un changement](../Walmart%20Data%20Engineering/Walmart%20dataset/ddl/README.md) · [Sommaire du chapitre](../Docs/README.md#chapitre-2) · [Racine](../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../Docs/films/README.md)

</details>

<!-- /histoire -->
