<h1 align="center">
  <img src="Docs/images/accueil/magasin.svg" alt="Walmart Streaming Flow : des ventes en continu, une livraison chaque heure, des données prêtes à analyser">
</h1>

<p align="center">
  <a href="#1-générer-les-ventes"><img src="Docs/images/accueil/allee_1_generer.svg" width="158" alt="Allée 1 : générer les ventes avec Order Pulse"></a>
  <a href="#2-copier-les-changements"><img src="Docs/images/accueil/allee_2_copier.svg" width="158" alt="Allée 2 : copier les changements"></a>
  <a href="#3-transformer-avec-dbt"><img src="Docs/images/accueil/allee_3_transformer.svg" width="158" alt="Allée 3 : transformer avec dbt"></a>
  <a href="#4-contrôler-la-qualité"><img src="Docs/images/accueil/allee_4_controler.svg" width="158" alt="Allée 4 : contrôler la qualité avec 151 tests"></a>
  <br>
  <a href="#5-orchestrer-avec-airflow"><img src="Docs/images/accueil/allee_5_orchestrer.svg" width="158" alt="Allée 5 : orchestrer avec Airflow"></a>
  <a href="#6-superviser-la-plateforme"><img src="Docs/images/accueil/allee_6_superviser.svg" width="158" alt="Allée 6 : superviser avec Grafana"></a>
  <a href="#7-analyser-dans-power-bi"><img src="Docs/images/accueil/allee_7_analyser.svg" width="158" alt="Allée 7 : analyser dans Power BI"></a>
  <a href="#démarrer"><img src="Docs/images/accueil/allee_8_demarrer.svg" width="158" alt="Démarrer le projet en 4 commandes"></a>
</p>

Un générateur simule les ventes de 25 supercentres canadiens, sans s'arrêter. Chaque heure, un pipeline copie les changements dans Databricks, les contrôle et les range dans un schéma en étoile, prêt pour Power BI.

**Suivez les panneaux :** les allées 1 à 7 refont le trajet d'une vente, de la caisse au rapport.

Projet pédagogique, sans lien avec Walmart Inc. Toutes les données sont synthétiques.

## L'objectif

Amener une vente de la caisse jusqu'à l'analyse sans la perdre, la dupliquer ni la déformer, même quand elle change de statut ou qu'une tâche est interrompue.

Deux rythmes indépendants font tourner le projet :

| Rythme | Fréquence | Rôle |
|---|---|---|
| Opérationnel | Une commande toutes les 10 secondes par défaut (réglable) | Order Pulse écrit les ventes dans PostgreSQL |
| Analytique | Une fois par heure | Airflow copie les changements et met à jour Gold |

La **génération** est donc continue, mais l'**analyse** n'est pas en temps réel : une vente met jusqu'à environ 70 minutes à atteindre Gold.

## Les outils

![Le rayon des outils : Python, Flask, PostgreSQL, Docker, Airflow, Databricks, dbt, Prometheus, Grafana, et une place réservée pour Power BI](Docs/images/accueil/rayon_outils.svg)

<details>
<summary><b>Le rôle et la version de chaque outil</b></summary>

| Outil | Version | Rôle dans le projet |
|---|---|---|
| [Python](https://www.python.org/) | 3.11 à 3.13 | Générateur de ventes, ingestion et exporteur de métriques |
| [Flask](https://flask.palletsprojects.com/) | 3.1 | Interface Order Pulse |
| [PostgreSQL](https://www.postgresql.org/) | 16 | Base source des ventes |
| [Docker](https://www.docker.com/) | Compose | Services locaux : base source, Airflow, supervision |
| [Airflow](https://airflow.apache.org/) | 3.2 | Exécution horaire des 10 tâches |
| [Databricks](https://www.databricks.com/) | Delta Lake | Stockage et calcul des couches Bronze, Silver et Gold |
| [dbt](https://www.getdbt.com/) | 1.11 | Transformations SQL, historique et tests |
| [Prometheus](https://prometheus.io/) | 3.13 | Métriques et règles d'alerte |
| [Grafana](https://grafana.com/) | 13.1 | Tableaux de bord ; Loki et Alloy fournissent les journaux |
| [Power BI](https://powerbi.microsoft.com/) | À construire | Rapport sur le schéma en étoile |

</details>

<details>
<summary><b>Comment les outils s'enchaînent</b></summary>

![Vue d'ensemble des technologies](Docs/images/overview.png)

</details>

## Le trajet d'une vente

![Un tapis roulant relie Order Pulse, PostgreSQL, Bronze, Silver, Gold et Power BI : les ventes en continu, puis un lot chaque heure](Docs/images/pipeline_anime.svg)

La base PostgreSQL n'écoute que sur le poste local. Databricks ne peut pas la lire : c'est Airflow qui lui envoie les changements.

| Allée | Ce qu'elle produit | Outils | État |
|---|---|---|---|
| 1. Générer | Commandes, clients et changements de statut | Python, Flask, PostgreSQL | Fait |
| 2. Copier | Tables `bronze_local` | Python, Databricks | Fait |
| 3.&nbsp;Transformer | Tables Silver, historique et Gold | dbt | Fait |
| 4. Contrôler | 151 tests de données | dbt | Fait |
| 5.&nbsp;Orchestrer | Un DAG horaire de 10 tâches | Airflow | Fait |
| 6.&nbsp;Superviser | 4 tableaux de bord et 11 règles d'alerte | Prometheus, Grafana, Loki | Fait |
| 7. Analyser | Un rapport de 6 pages | Power BI | Maquettes prêtes, rapport à construire |

<details>
<summary><b>Le schéma d'architecture complet</b></summary>

![Architecture](Docs/images/architecture.png)

Détails : [Docs/ARCHITECTURE.md](Docs/ARCHITECTURE.md)

</details>

> **À essayer :** [la page interactive](Docs/pipeline_interactif.html) fait passer une commande dans le pipeline, étape par étape. GitHub n'affiche que son code : ouvrez le fichier dans un navigateur, depuis votre copie du projet.

## 1. Générer les ventes

**Order Pulse** est une interface web qui crée une commande à chaque intervalle. Elle choisit un magasin ouvert, un client, un employé, un panier et un paiement, selon des règles proches d'un vrai supermarché.

![Carte du Canada en points : 25 magasins s'allument à l'ouverture et s'éteignent à la fermeture, avec l'affluence de chaque fuseau horaire](Docs/images/accueil/journee.svg)

Chaque magasin ouvre de 7 h à 23 h, heure locale. Quand tous sont fermés, les ventes continuent en ligne.

<details>
<summary><b>L'interface Order Pulse</b></summary>

![Interface Order Pulse](Docs/images/order_pulse.png)

</details>

<details>
<summary><b>Ce que le générateur écrit à chaque intervalle</b></summary>

À chaque intervalle, Order Pulse exécute deux fonctions : `create_order` ajoute une commande, puis `advance_lifecycle` fait évoluer ce qui existe déjà.

| Événement | Quand | Écriture dans PostgreSQL |
|---|---|---|
| Nouvelle commande | À chaque intervalle | `INSERT` d'une commande et de ses 1 à 7 lignes |
| Commande en ligne traitée | Après 3 minutes d'attente | `UPDATE` : 95 % payées, 5 % annulées |
| Retour d'un achat | 3 % des intervalles, sur une vente de 1 à 30 jours | `UPDATE` du statut |
| Changement de prix | 0,4 % des intervalles | `UPDATE` d'un produit |
| Nouveau client | À la demande, depuis l'interface | `INSERT` d'un client |

- Une commande et ses lignes sont écrites dans une seule transaction.
- Un achat en magasin est payé tout de suite. Un achat en ligne est d'abord en attente.
- L'heure locale détermine les magasins ouverts, et l'affluence de chaque magasin pondère le tirage.
- Un déclencheur PostgreSQL donne un numéro croissant, `change_version`, à chaque commande ou ligne créée ou modifiée.

</details>

Code : [`continuous_order_generator.py`](Walmart%20Data%20Engineering/Walmart%20dataset/continuous_order_generator.py) et [`business_rules.py`](Walmart%20Data%20Engineering/Walmart%20dataset/business_rules.py) · Détails : [Docs/BUSINESS_RULES.md](Docs/BUSINESS_RULES.md)

## 2. Copier les changements

Au comptoir d'un supermarché, on prend un numéro. Ici, PostgreSQL en donne un à chaque changement. La tâche `ingest_cdc` regarde le dernier numéro livré à Bronze, puis demande la suite. Ce point de reprise s'appelle un **watermark**.

![Un distributeur de numéros : PostgreSQL numérote chaque changement, la copie relit les 1 000 derniers numéros puis prend les nouveaux](Docs/images/accueil/numeros.svg)

Pourquoi relire des numéros déjà livrés ? Une transaction reçoit son numéro avant d'être validée. Elle peut donc apparaître après une transaction au numéro plus grand. Sans cette marge, elle serait ignorée définitivement.

<details>
<summary><b>Le repère de chaque table</b></summary>

Aucune date n'est écrite en dur : à chaque exécution, `ingest_cdc` demande à Bronze jusqu'où il est allé.

| Tables | Repère | Lignes relues à chaque exécution |
|---|---|---|
| `orders`, `order_items` | `change_version` | `change_version > maximum − 1 000` |
| `customers`, `products`, `stores`, `employees` | `updated_timestamp` | `updated_timestamp >= maximum − 10 minutes` |

Les modèles Silver appliquent la même règle, grâce à une macro dbt commune : [`incremental_cdc_filter.sql`](airflow/walmart_dbt/macros/incremental_cdc_filter.sql).

</details>

<details>
<summary><b>Ce qui évite les doublons</b></summary>

Relire une ligne ne crée pas de doublon, car le `MERGE` compare les clés primaires :

- la clé existe : la ligne est mise à jour ;
- la clé n'existe pas : la ligne est ajoutée.

Une relance après une panne donne donc le même résultat. La tâche s'arrête aussi avant d'écrire si la base source a été recréée.

</details>

Code : [`walmart_ingestion.py`](airflow/dags/walmart_ingestion.py)

## 3. Transformer avec dbt

dbt fait monter les données d'étage en étage. Chaque caisse porte le nom d'une vraie table du projet.

![Un palettier à cinq étages, de Bronze en bas à Gold en haut, avec les 26 tables du projet](Docs/images/accueil/palettier.svg)

<details>
<summary><b>Le contenu et la construction de chaque couche</b></summary>

| Couche | Schéma | Contenu | Construction |
|---|---|---|---|
| Bronze | `bronze_local` | Copie des 6 tables sources | `MERGE` par Airflow |
| Silver technique | `silver_t` | Les 6 tables, contrôlées et horodatées | Incrémentale |
| Silver métier | `silver_b` | `obt_b`, une ligne par produit commandé | Reconstruite |
| Historique | `snapshots` | Versions passées des référentiels et des commandes (SCD2) | Snapshots dbt |
| Gold | `gold` | `fact_orders` et 7 dimensions | Reconstruite |

</details>

<details>
<summary><b>Le lignage dbt</b></summary>

![Lignage dbt](Docs/images/dbt_lineage.png)

</details>

### Garder les anciens prix

Quand un prix change, la version précédente est fermée, pas effacée. Les ventes passées gardent le prix payé. Cette méthode, appelée **SCD2**, suit aussi les clients, les magasins, les employés et les commandes.

![Trois étiquettes d'un même produit : deux prix archivés et le prix en cours, chacun avec ses dates de validité](Docs/images/accueil/etiquettes.svg)

### Lire un ticket comme un schéma en étoile

Un ticket de caisse répond à sept questions. Chaque réponse est une dimension, et chaque ligne du ticket devient une ligne de `fact_orders`.

![Un ticket de caisse relié à fact_orders et aux sept dimensions du schéma en étoile](Docs/images/accueil/ticket_etoile.svg)

Ce ticket date du 14 novembre. Le lait y reste à 6,47 $, même si l'étiquette en cours affiche maintenant 5,47 $.

Deux calculs à retenir :

- nombre de commandes : `COUNT(DISTINCT order_id)` ;
- revenu : `SUM(net_sales_amount)`, qui ne compte que les commandes payées.

<details>
<summary><b>Le schéma en étoile détaillé</b></summary>

![Schéma en étoile](Docs/images/star_schema.png)

</details>

Code : [`airflow/walmart_dbt/`](airflow/walmart_dbt) · Détails : [Docs/DATA_MODEL.md](Docs/DATA_MODEL.md)

## 4. Contrôler la qualité

Chaque livraison passe au lecteur. Les tests vérifient les clés, les relations, les montants, les dates, les statuts et les règles métier.

![Un code-barres de 152 barres, une par contrôle : 107 sur Silver technique, 6 sur Silver métier et 39 sur Gold](Docs/images/accueil/code_barres.svg)

| Contrôle | Tests exécutés | Si un test bloquant échoue |
|---|---:|---|
| Silver technique | 107 | Le DAG s'arrête, Gold n'est pas modifié |
| Silver métier | 6 | Le DAG s'arrête, Gold n'est pas modifié |
| Gold | 39 | L'erreur est signalée, mais les tables sont déjà publiées |

Le projet compte 151 tests. Le total est de 152 exécutions, car un test est lancé à deux étapes. Six tests signalent un problème sans arrêter le pipeline.

Code : [`tests/`](airflow/walmart_dbt/tests) · Détails : [Tests de qualité](Docs/DATA_MODEL.md#tests-de-qualité)

## 5. Orchestrer avec Airflow

Chaque heure, Airflow remplit une carte de 10 tampons. Gold n'est mis à jour que si les contrôles Silver sont passés.

![Une carte de fidélité de dix tampons, un par tâche du DAG orchestrate, avec un contrôle avant Gold](Docs/images/accueil/carte_dag.svg)

- Les 10 tâches s'enchaînent en série, une seule exécution à la fois.
- Chaque tâche est limitée à 20 minutes et relancée deux fois en cas d'échec.
- Une exécution complète dure environ 11 minutes.

<details>
<summary><b>Le schéma du DAG</b></summary>

![DAG Airflow](Docs/images/airflow_dag.png)

</details>

Code : [`orchestration.py`](airflow/dags/orchestration.py)

## 6. Superviser la plateforme

Quatre tableaux de bord et onze règles d'alerte suivent le générateur, le pipeline, la fraîcheur des données et l'état des services.

![Un poste de surveillance avec quatre écrans Grafana et onze voyants d'alerte](Docs/images/accueil/poste.svg)

Prometheus collecte les métriques, Loki les journaux, et Grafana les affiche. Cette partie est facultative : le pipeline tourne aussi sans elle.

<details>
<summary><b>Ce que surveille chaque voyant</b></summary>

| Voyant | Il s'allume quand | Gravité |
|---|---|---|
| Générateur injoignable | Ses métriques manquent depuis 2 minutes | Avertissement |
| Générateur à l'arrêt | Il est en marche, mais ne crée plus de commandes | Avertissement |
| Générateur en erreur | Une erreur est apparue dans les 5 dernières minutes | Avertissement |
| Source en panne | PostgreSQL ne répond plus depuis 2 minutes | Critique |
| DAG en retard | Aucune exécution réussie depuis plus de 90 minutes | Avertissement |
| Commande sans ligne | Une commande n'a aucun produit dans la source | Critique |
| Gold en retard | Gold a plus de 90 minutes de retard sur la source | Avertissement |
| Ligne sans identifiant | Une ligne de Gold n'a pas de `order_item_id` | Critique |
| Service injoignable | Une interface web ne répond plus depuis 2 minutes | Critique |
| Exporteur injoignable | Les métriques du projet ne sont plus collectées | Critique |
| Base Airflow en panne | La base interne d'Airflow ne répond plus | Critique |

Les alertes se lisent à l'écran : aucune notification n'est encore envoyée.

</details>

Code : [`airflow/monitoring/`](airflow/monitoring) · Détails : [Docs/MONITORING.md](Docs/MONITORING.md)

## 7. Analyser dans Power BI

Les tables Gold sont prêtes à être chargées. Le rapport reste à construire : ces maquettes montrent ses six pages, sans données.

<table>
  <tr>
    <td width="50%"><a href="powerbi/exploration/maquettes/1-synthese.svg"><img src="powerbi/exploration/maquettes/1-synthese.svg" alt="Maquette de la page Synthèse"></a><br><b>Synthèse</b><br>Les ventes vont-elles bien, et où regarder ?</td>
    <td width="50%"><a href="powerbi/exploration/maquettes/2-comprendre-l-ecart.svg"><img src="powerbi/exploration/maquettes/2-comprendre-l-ecart.svg" alt="Maquette de la page Comprendre l'écart"></a><br><b>Comprendre l'écart</b><br>Pourquoi le chiffre d'affaires a-t-il changé ?</td>
  </tr>
  <tr>
    <td width="50%"><a href="powerbi/exploration/maquettes/3-magasins.svg"><img src="powerbi/exploration/maquettes/3-magasins.svg" alt="Maquette de la page Magasins"></a><br><b>Magasins</b><br>Quels magasins portent les ventes, et lesquels sont différents ?</td>
    <td width="50%"><a href="powerbi/exploration/maquettes/4-produits.svg"><img src="powerbi/exploration/maquettes/4-produits.svg" alt="Maquette de la page Produits"></a><br><b>Produits</b><br>Quels produits et quelles marques font les ventes ?</td>
  </tr>
  <tr>
    <td width="50%"><a href="powerbi/exploration/maquettes/5-clients-et-horaires.svg"><img src="powerbi/exploration/maquettes/5-clients-et-horaires.svg" alt="Maquette de la page Clients et horaires"></a><br><b>Clients et horaires</b><br>Qui achète, quand, et par quel canal ?</td>
    <td width="50%"><a href="powerbi/exploration/maquettes/6-fiche-magasin.svg"><img src="powerbi/exploration/maquettes/6-fiche-magasin.svg" alt="Maquette de la page Fiche magasin"></a><br><b>Fiche magasin</b><br>Que doit vérifier le responsable de ce magasin ?</td>
  </tr>
</table>

Le guide [Docs/POWER_BI.md](Docs/POWER_BI.md) décrit les 7 relations, les mesures DAX et une première version du rapport en neuf pages. Le fichier `.pbix` n'est pas dans le dépôt.

## Le pipeline dynamique

Le pipeline est dit dynamique parce que les données bougent sans cesse et qu'il s'y adapte seul. La source évolue en continu, chaque exécution trouve elle-même ce qui a changé, puis Gold est mis à jour.

![Une commande en ligne de 42 dollars : en attente et payée le lundi, retournée le mardi, avec l'état de Gold après chaque livraison](Docs/images/accueil/vie_commande.svg)

- La commande est comptée une seule fois, quel que soit son statut.
- Le retour garde la date de la vente : le revenu de lundi baisse après coup.
- L'historique enregistre l'état vu à chaque exécution. Ici, le statut « En attente » n'y figure pas, car il a changé avant 15 h.

<details>
<summary><b>Ce que chaque changement produit dans Gold</b></summary>

| Ce qui change | Dans l'historique `snapshots` | Dans Gold |
|---|---|---|
| Nouvelle commande | Première version de la commande | Nouvelles lignes dans `fact_orders` |
| Statut d'une commande | Nouvelle version | Mêmes lignes, revenu recalculé |
| Prix d'un produit | Nouvelle version, l'ancienne est fermée | Nouveau prix courant ; les ventes passées gardent leur prix |
| Nouveau client | Première version du client | Visible dans `dim_customer`, même sans commande |

La commande de 42 $, exécution par exécution :

| Moment | Statut dans la source | Après l'exécution suivante | Nombre de commandes | Revenu | Montant retourné |
|---|---|---|---:|---:|---:|
| Lundi 14&nbsp;h&nbsp;05 | En attente | Pas encore d'exécution | – | – | – |
| Lundi 14&nbsp;h&nbsp;09 | Payée | Exécution de 15 h | 1 | 42 $ | 0 $ |
| Mardi 10&nbsp;h&nbsp;20 | Retournée | Exécution de 11 h | 1 | 0 $ | 42 $ |

Code : [`history_snapshots.yml`](airflow/walmart_dbt/snapshots/history_snapshots.yml) et [`fact_orders.sql`](airflow/walmart_dbt/models/gold/fact/fact_orders.sql)

</details>

<details>
<summary><b>Du code qui s'adapte</b></summary>

| Mécanisme | Ce qu'il évite | Fichier |
|---|---|---|
| Un dictionnaire `TABLES` décrit les 6 tables, une seule boucle les traite | Écrire un script d'ingestion par table | [`walmart_ingestion.py`](airflow/dags/walmart_ingestion.py) |
| Le schéma et les tables Bronze sont créés s'ils n'existent pas | Préparer Databricks à la main | [`walmart_ingestion.py`](airflow/dags/walmart_ingestion.py) |
| `is_incremental()` : chargement complet la première fois, puis changements seuls | Maintenir deux versions de chaque modèle | [`models/silver_t/`](airflow/walmart_dbt/models/silver_t) |
| Une boucle Jinja génère les jointures de `obt_b` à partir d'une liste | Réécrire la requête à chaque ajout | [`obt_b.sql`](airflow/walmart_dbt/models/silver_b/obt_b.sql) |
| Le calendrier va toujours jusqu'à la fin de l'année suivante | Prolonger `dim_date` à la main | [`dim_date.sql`](airflow/walmart_dbt/models/gold/dim/dim_date.sql) |
| Order Pulse prend un port libre et l'indique à Prometheus | Modifier la configuration de supervision | [`generator_web_app.py`](Walmart%20Data%20Engineering/Walmart%20dataset/generator_web_app.py) |

</details>

<details>
<summary><b>La réaction aux incidents</b></summary>

| Situation | Réaction du pipeline |
|---|---|
| Coupure réseau ou tâche interrompue | Jusqu'à 2 nouvelles tentatives, sans doublon |
| Ordinateur éteint pendant plusieurs heures | L'exécution suivante rattrape tout depuis le dernier repère |
| Deux exécutions demandées en même temps | La seconde attend la fin de la première |
| Test bloquant en échec dans Silver | Arrêt avant Gold, qui garde sa dernière version |
| Base source recréée | Arrêt immédiat, sans écriture dans Bronze |
| Erreur dans Order Pulse | La génération s'arrête et l'erreur s'affiche ; il faut la relancer |

Une limite à connaître : une ligne supprimée dans PostgreSQL reste dans Bronze.

Code : [`orchestration.py`](airflow/dags/orchestration.py) · Détails : [Protections automatiques](Docs/RUNBOOK.md#protections-automatiques-du-pipeline)

</details>

## Démarrer

**Prérequis :** Docker Desktop, [uv](https://docs.astral.sh/uv/) et un SQL Warehouse Databricks, qui est un service payant.

**1. Préparer la configuration**

```powershell
uv sync
Copy-Item airflow/walmart_dbt/profiles.example.yml airflow/walmart_dbt/profiles.yml
Copy-Item airflow/monitoring/.env.monitoring.example airflow/monitoring/.env.monitoring
```

Créez ensuite `airflow/.env` avec `DATABRICKS_HOST`, `DATABRICKS_TOKEN`, `DATABRICKS_HTTP_PATH` et `FERNET_KEY`. Choisissez aussi un mot de passe Grafana dans `.env.monitoring`.

> **Attention :** ces fichiers contiennent vos secrets. Ils ne doivent jamais être commités.

**2. Démarrer la plateforme**

```powershell
docker compose `
  --env-file airflow/.env `
  --env-file airflow/monitoring/.env.monitoring `
  -f airflow/docker-compose.yaml `
  -f airflow/monitoring/docker-compose.monitoring.yml `
  --profile observability `
  up -d --build
```

**3. Lancer le générateur**

```powershell
uv run "Walmart Data Engineering/Walmart dataset/generator_web_app.py"
```

**4. Lancer le pipeline sans attendre l'heure suivante** (dans un second terminal)

```powershell
docker compose -f airflow/docker-compose.yaml exec airflow-apiserver airflow dags trigger orchestrate
```

| Interface | Adresse |
|---|---|
| Order Pulse | <http://127.0.0.1:5050> |
| Airflow | <http://localhost:8080> |
| Grafana | <http://127.0.0.1:3000> |
| Prometheus | <http://127.0.0.1:9090> |

Identifiants locaux, contrôles, arrêt et dépannage : [Docs/RUNBOOK.md](Docs/RUNBOOK.md)

## Le plan du dépôt

![Plan d'un magasin vu du dessus, une salle par dossier : caisses, quai de livraison, entrepôt, surveillance, accueil et vitrine](Docs/images/accueil/plan_depot.svg)

Chaque dossier a son propre README, avec un schéma et la liste de ses fichiers :

| Salle | Partie | README |
|---|---|---|
| Caisses | Source des ventes | [Walmart dataset](Walmart%20Data%20Engineering/Walmart%20dataset/README.md) · [ddl](Walmart%20Data%20Engineering/Walmart%20dataset/ddl/README.md) · [data](Walmart%20Data%20Engineering/Walmart%20dataset/data/README.md) |
| Quai de livraison | Orchestration | [airflow](airflow/README.md) · [dags](airflow/dags/README.md) |
| Entrepôt | Transformation | [walmart_dbt](airflow/walmart_dbt/README.md) · [models](airflow/walmart_dbt/models/README.md) · [snapshots](airflow/walmart_dbt/snapshots/README.md) · [tests](airflow/walmart_dbt/tests/README.md) |
| Surveillance | Supervision | [monitoring](airflow/monitoring/README.md) · [grafana](airflow/monitoring/grafana/README.md) · [prometheus](airflow/monitoring/prometheus/README.md) |
| Accueil | Documentation | [Docs](Docs/README.md) · [images](Docs/images/README.md) |

<details>
<summary><b>L'arborescence des fichiers</b></summary>

```text
Walmart Streaming Flow/
├── Walmart Data Engineering/Walmart dataset/
│   ├── generator_web_app.py              interface Order Pulse
│   ├── continuous_order_generator.py     création des commandes
│   ├── business_rules.py                 règles métier
│   ├── realign_business_data.py          mise en cohérence de l'historique
│   ├── ddl/, docker-init/                schéma et initialisation de la base source
│   ├── data/                             fichiers CSV de départ
│   └── templates/, static/               pages et styles de l'interface
├── airflow/
│   ├── docker-compose.yaml, Dockerfile   Airflow et base source
│   ├── dags/                             DAG et ingestion
│   ├── walmart_dbt/                      modèles, snapshots, macros et tests dbt
│   ├── monitoring/                       Prometheus, Grafana, Loki, Alloy, exporteur
│   └── tools/                            maintien du poste en éveil
├── powerbi/exploration/                  maquettes du rapport et mesures DAX
├── Docs/                                 documentation détaillée et schémas
├── pyproject.toml, uv.lock               environnement Python
└── README.md
```

</details>

## Les choix techniques

| Choix | Raison | Contrepartie |
|---|---|---|
| PostgreSQL local dans Docker | Source gratuite et reproductible | Inaccessible depuis Databricks |
| Envoi des données par Airflow | Pas de connecteur externe | Adapté à un volume modeste |
| Numéro `change_version` | Repère fiable des commandes modifiées | Les suppressions ne sont pas détectées |
| Traitement horaire, sans Kafka | Suffisant pour l'analyse des ventes | Jusqu'à environ 70 minutes de délai |
| Dimensions en version courante | Relations simples dans Power BI | L'analyse historique passe par `snapshots` |

## Les limites et la suite

- [ ] Construire et valider le rapport Power BI.
- [ ] Tester Gold avant de le publier.
- [ ] Ajouter des tests unitaires Python et une intégration continue.
- [ ] Envoyer une notification quand une alerte se déclenche.
- [ ] Détecter les suppressions dans la base source.
- [ ] Héberger l'orchestration ailleurs que sur un poste personnel.

## La documentation détaillée

| Besoin | Document |
|---|---|
| Comprendre le flux complet | [ARCHITECTURE.md](Docs/ARCHITECTURE.md) |
| Connaître les règles de vente | [BUSINESS_RULES.md](Docs/BUSINESS_RULES.md) |
| Explorer les tables et les tests | [DATA_MODEL.md](Docs/DATA_MODEL.md) |
| Installer, lancer ou dépanner | [RUNBOOK.md](Docs/RUNBOOK.md) |
| Suivre l'état de la plateforme | [MONITORING.md](Docs/MONITORING.md) |
| Construire le rapport | [POWER_BI.md](Docs/POWER_BI.md) |

## L'auteur

<p align="center">
  <a href="https://github.com/amine-LabsCraft"><img src="Docs/images/signature.svg" alt="Merci de votre visite. Vous avez été servi par Amine Ait Ali, Data Engineering et Analytics Engineering. 25 magasins, 26 tables Databricks, 10 tâches Airflow, 151 tests dbt, 11 règles d'alerte. Total : 1 pipeline."></a>
</p>

<p align="center">
  <a href="https://github.com/amine-LabsCraft"><img src="Docs/images/accueil/panneau_github.svg" width="230" alt="GitHub : voir mes projets"></a>
  <a href="https://amine-aitali-5752.netlify.app/"><img src="Docs/images/accueil/panneau_portfolio.svg" width="230" alt="Portfolio : me découvrir"></a>
</p>

<p align="center">Projet sous <a href="LICENSE">licence MIT</a>.</p>
