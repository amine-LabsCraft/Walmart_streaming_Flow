[Magasin](../../README.md) / [Docs](../README.md) / **images**

# Les illustrations du projet

La visite du magasin donne une vue d’ensemble. Les schémas techniques permettent ensuite de vérifier un branchement, une clé ou l’ordre des tâches.

[![Allée 8 · Démarrer — Vue générale → Zoom technique → Source SVG](dossiers/visite-images.svg)](../../README.md#démarrer)

<!-- visite:images -->

**[▶ Film · 1 min 29 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#images)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#images) · [Dossier suivant →](dossiers/README.md)

> **[Chapitre 7 · Les preuves derrière le ticket](../README.md#chapitre-7)** · Étape 6 sur 16
>
> Une image du pipeline montre pourquoi la caisse et le rapport n’avancent pas au même rythme. Pour comprendre ce qui reste après un retour, il faut se rapprocher du ticket.

### Une carte pour chaque échelle

L’architecture montre les services. Le schéma Airflow montre les tâches. Le dessin des dépendances de dbt relie les tables. L’étoile montre comment les faits rencontrent leurs dimensions.

<details>
<summary><b>Une capture ou un dessin ?</b></summary>

Une capture représente un état de l’interface à un instant donné. Un schéma explique le mécanisme. Les fichiers SVG gardent les formes et les animations. Les images PNG facilitent la consultation d’un état fixe.

</details>

<details>
<summary>Explorer les 2 sous-dossiers</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [accueil](accueil/README.md) | Les panneaux de la visite |
| [dossiers](dossiers/README.md) | Les schémas des dossiers |

</details>

[Ouvrir `star_schema.svg`](star_schema.svg) · [Explorer les animations](accueil/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Quel dessin ouvrir pour savoir pourquoi une commande peut avoir plusieurs lignes ?</b></summary>

Le schéma en étoile place le fait au centre des dimensions. Le schéma du dossier fact détaille les champs du ticket. Les deux répondent à des niveaux de lecture différents.

[Consulter `star_schema.svg`](star_schema.svg)

</details>

**Dans ce dossier** · [Les panneaux de la visite](accueil/README.md) · [Les schémas des dossiers](dossiers/README.md)

Les schémas techniques sont disponibles en SVG et en PNG. Les animations et les bandeaux des guides utilisent directement le SVG. Order Pulse, Airflow, Databricks et Grafana apparaissent sous forme de captures.

[Feuilleter la galerie locale](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/index.html#images) · [Retrouver les vidéos et leur transcription](../films/README.md)

## Schémas principaux

<details>
<summary><b>Pipeline animé</b></summary>

![Pipeline animé](pipeline_anime.svg)

</details>

<details>
<summary><b>Vue d&#x27;ensemble des technologies</b></summary>

![Vue d'ensemble des technologies](overview.png)

</details>

<details>
<summary><b>Architecture</b></summary>

![Architecture](architecture.png)

</details>

<details>
<summary><b>DAG Airflow</b></summary>

![DAG Airflow](airflow_dag.png)

</details>

<details>
<summary><b>Lignage dbt</b></summary>

![Lignage dbt](dbt_lineage.png)

</details>

<details>
<summary><b>Schéma en étoile Gold</b></summary>

![Schéma en étoile Gold](star_schema.png)

</details>

<details>
<summary><b>Interface Order Pulse</b></summary>

![Interface Order Pulse](order_pulse.png)

</details>

## Captures de l’essai du 28 décembre 2026

Une commande de 96,95 $ a traversé toute la plateforme. Chaque capture est expliquée dans le guide de son étape. Les noms et les coordonnées sont masqués.

| Capture | Où la lire |
|---|---|
| [Order Pulse, la commande et l’inscription](order_pulse.png) | [Le générateur](../../Walmart%20Data%20Engineering/Walmart%20dataset/README.md) |
| [Airflow, les dix tâches](essai-airflow.png) | [Le DAG](../../airflow/dags/README.md) |
| [Databricks, les quatre couches](essai-databricks.png) | [Les modèles dbt](../../airflow/walmart_dbt/models/README.md) |
| [Loki, les 153 contrôles](essai-journal-dbt.png) | [Les journaux](../../airflow/monitoring/loki/README.md) |
| Grafana : [services](essai-grafana-1-plateforme.png), [pipeline](essai-grafana-2-pipeline.png), [source](essai-grafana-3-generateur.png), [fraîcheur](essai-grafana-4-fraicheur.png) | [Les quatre tableaux](../../airflow/monitoring/grafana/dashboards/README.md) |
| [Power BI, avant et après](essai-avant-apres.png) | [Les contrôles du rapport](../../powerbi/rapport/controles.md) |

## Visuels de la page d'accueil

Ces images illustrent le [README du projet](../../README.md). La plupart sont animées ; elles restent fixes si l'ordinateur est réglé pour réduire les animations.

| Visuel | Ce qu'il montre |
|---|---|
| Les trois actions : [enquête](accueil/action_1_enquete.svg), [parcours](accueil/action_2_parcours.svg), [rapport](accueil/action_3_rapport.svg) | Par où commencer, avec la durée de chaque format |
| [Le magasin](accueil/magasin.svg) | Toute la plateforme, de la caisse à Gold |
| [Le rayon des outils](accueil/rayon_outils.svg) | Les dix outils du projet |
| [Le tapis roulant](pipeline_anime.svg) | Les ventes en continu, un lot par heure, le rapport actualisé sur demande |
| [La journée des magasins](accueil/journee.svg) | Les 25 magasins et leurs heures d'ouverture |
| [Le distributeur de numéros](accueil/numeros.svg) | Le point de reprise de `ingest_cdc` et le `MERGE` |
| [Le palettier](accueil/palettier.svg) | Les 26 tables, couche par couche |
| [Les étiquettes de prix](accueil/etiquettes.svg) | L'historique SCD2 d'un produit |
| [Le ticket en étoile](accueil/ticket_etoile.svg) | `fact_orders` et ses sept dimensions |
| [Le code-barres](accueil/code_barres.svg) | Les 153 tests dbt déclarés |
| [La carte de fidélité](accueil/carte_dag.svg) | Les dix tâches du mode direct |
| [Le poste de surveillance](accueil/poste.svg) | Les quatre tableaux de bord et les dix-huit règles |
| [La vie d'une commande](accueil/vie_commande.svg) | Une commande en ligne, puis son retour |
| [Le plan du magasin](accueil/plan_depot.svg) | Les dossiers du dépôt |
| [Le ticket de caisse final](signature.svg) | La signature de l'auteur |

Le dossier [accueil/](accueil) contient aussi les huit panneaux d'allée et les deux panneaux de liens.

## Schémas des dossiers

| Schéma | Fichier modifiable |
|---|---|
| [Côté source](dossiers/walmart-data-engineering.png) | [walmart-data-engineering.svg](dossiers/walmart-data-engineering.svg) |
| [Un intervalle du générateur](dossiers/walmart-dataset.png) | [walmart-dataset.svg](dossiers/walmart-dataset.svg) |
| [Données de départ](dossiers/data.png) | [data.svg](dossiers/data.svg) |
| [Numéroter chaque changement](dossiers/ddl.png) | [ddl.svg](dossiers/ddl.svg) |
| [Premier démarrage de la base](dossiers/docker-init.png) | [docker-init.svg](dossiers/docker-init.svg) |
| [L'interface Order Pulse](dossiers/static.png) | [static.svg](dossiers/static.svg) |
| [Le dossier airflow](dossiers/airflow.png) | [airflow.svg](dossiers/airflow.svg) |
| [La tâche ingest_cdc](dossiers/ingestion.png) | [ingestion.svg](dossiers/ingestion.svg) |
| [Garder le PC éveillé](dossiers/airflow-tools.png) | [airflow-tools.svg](dossiers/airflow-tools.svg) |
| [Les couches dbt](dossiers/models.png) | [models.svg](dossiers/models.svg) |
| [La porte d'entrée de dbt](dossiers/sources.png) | [sources.svg](dossiers/sources.svg) |
| [Silver technique](dossiers/silver-t.png) | [silver-t.svg](dossiers/silver-t.svg) |
| [Silver métier : obt_b](dossiers/silver-b.png) | [silver-b.svg](dossiers/silver-b.svg) |
| [Les sept dimensions](dossiers/gold-dim.png) | [gold-dim.svg](dossiers/gold-dim.svg) |
| [La table de faits](dossiers/gold-fact.png) | [gold-fact.svg](dossiers/gold-fact.svg) |
| [Des requêtes sans table](dossiers/gold-ephemeral.png) | [gold-ephemeral.svg](dossiers/gold-ephemeral.svg) |
| [Garder chaque version](dossiers/snapshots.png) | [snapshots.svg](dossiers/snapshots.svg) |
| [Du SQL réutilisable](dossiers/macros.png) | [macros.svg](dossiers/macros.svg) |
| [Comment un test décide](dossiers/tests.png) | [tests.svg](dossiers/tests.svg) |
| [Trois tests réutilisables](dossiers/tests-generic.png) | [tests-generic.svg](dossiers/tests-generic.svg) |
| [Restaurer la base source](dossiers/dbt-tools.png) | [dbt-tools.svg](dossiers/dbt-tools.svg) |
| [Qui surveille quoi](dossiers/monitoring.png) | [monitoring.svg](dossiers/monitoring.svg) |
| [Le collecteur Alloy](dossiers/alloy.png) | [alloy.svg](dossiers/alloy.svg) |
| [Tester les services de l'extérieur](dossiers/blackbox.png) | [blackbox.svg](dossiers/blackbox.svg) |
| [L'exporteur Walmart](dossiers/walmart-exporter.png) | [walmart-exporter.svg](dossiers/walmart-exporter.svg) |
| [Grafana prêt au démarrage](dossiers/grafana.png) | [grafana.svg](dossiers/grafana.svg) |
| [Quatre tableaux de bord](dossiers/dashboards.png) | [dashboards.svg](dossiers/dashboards.svg) |
| [Le stockage des journaux](dossiers/loki.png) | [loki.svg](dossiers/loki.svg) |
| [La collecte des métriques](dossiers/prometheus.png) | [prometheus.svg](dossiers/prometheus.svg) |
| [Les dix-huit règles techniques](dossiers/rules.png) | [rules.svg](dossiers/rules.svg) |
| [Trouver le port d'Order Pulse](dossiers/runtime.png) | [runtime.svg](dossiers/runtime.svg) |

Pour régénérer un PNG après une modification, suivez la commande donnée dans [Docs/README.md](../README.md#schémas).

---

[Plan des allées](../README.md#visiter-les-dossiers)

<!-- histoire -->

## La suite du ticket

Un PNG et un SVG du même nom se contredisent. Que vérifier ?

**[Suite · Les schémas des dossiers →](dossiers/README.md)**

[← Les panneaux de la visite](accueil/README.md) · [Sommaire du chapitre](../README.md#chapitre-7) · [Racine](../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../films/README.md)

</details>

<!-- /histoire -->
