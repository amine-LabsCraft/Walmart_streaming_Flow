[Projet](../../README.md) / [Docs](../README.md) / **images**

# Images du projet

Chaque schéma existe en deux formats : SVG pour le modifier, PNG pour l'afficher. Exceptions : Order Pulse est une capture d'écran, et les images de la page d'accueil existent seulement en SVG.

## Schémas principaux

### Pipeline animé

![Pipeline animé](pipeline_anime.svg)

### Vue d'ensemble des technologies

![Vue d'ensemble des technologies](overview.png)

### Architecture

![Architecture](architecture.png)

### DAG Airflow

![DAG Airflow](airflow_dag.png)

### Lignage dbt

![Lignage dbt](dbt_lineage.png)

### Schéma en étoile Gold

![Schéma en étoile Gold](star_schema.png)

### Interface Order Pulse

![Interface Order Pulse](order_pulse.png)

## Visuels de la page d'accueil

Ces images illustrent le [README du projet](../../README.md). La plupart sont animées ; elles restent fixes si l'ordinateur est réglé pour réduire les animations.

| Visuel | Ce qu'il montre |
|---|---|
| [Le magasin](accueil/magasin.svg) | Toute la plateforme, de la caisse à Gold |
| [Le rayon des outils](accueil/rayon_outils.svg) | Les dix outils du projet |
| [Le tapis roulant](pipeline_anime.svg) | Le pipeline et ses deux rythmes |
| [La journée des magasins](accueil/journee.svg) | Les 25 magasins et leurs heures d'ouverture |
| [Le distributeur de numéros](accueil/numeros.svg) | Le point de reprise de `ingest_cdc` et le `MERGE` |
| [Le palettier](accueil/palettier.svg) | Les 26 tables, couche par couche |
| [Les étiquettes de prix](accueil/etiquettes.svg) | L'historique SCD2 d'un produit |
| [Le ticket en étoile](accueil/ticket_etoile.svg) | `fact_orders` et ses sept dimensions |
| [Le code-barres](accueil/code_barres.svg) | Les 152 tests exécutés à chaque passage |
| [La carte de fidélité](accueil/carte_dag.svg) | Les dix tâches du DAG |
| [Le poste de surveillance](accueil/poste.svg) | Les quatre tableaux de bord et les onze alertes |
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
| [Onze règles d'alerte](dossiers/rules.png) | [rules.svg](dossiers/rules.svg) |
| [Trouver le port d'Order Pulse](dossiers/runtime.png) | [runtime.svg](dossiers/runtime.svg) |

Pour régénérer un PNG après une modification, suivez la commande donnée dans [Docs/README.md](../README.md#schémas).
