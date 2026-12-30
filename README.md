# Walmart Streaming Flow

Ce projet suit des ventes simulées dans 25 magasins, de la caisse jusqu’à un rapport Power BI de sept pages.

## Le ticket de 42 dollars

Lundi, Camille paie **42 $** en ligne. Mardi, les ventes du lundi ont baissé de **42 $**. Pourtant, le ticket existe toujours.

[![01 · Voir l’enquête, film de 2 min 26. Un ticket de 42 dollars et deux lectures des ventes du lundi.](Docs/images/accueil/action_1_enquete.svg)](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4)

[![02 · Suivre le parcours. Le récit, un dossier après l’autre.](Docs/images/accueil/action_2_parcours.svg)](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#prologue)

[![03 · Explorer le rapport. Sept pages, dans le navigateur.](Docs/images/accueil/action_3_rapport.svg)](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow.html)

Pour installer le projet, passez directement à [Démarrer](#démarrer).

<details>
<summary><b>Choisir un autre format</b></summary>

| Récit | Vidéo | Audio | Texte |
|---|---|---|---|
| Le ticket de 42 $, en treize scènes | [2 min 26](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) | [Écouter](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) | [Lire](Docs/films/README.md) |
| Le même ticket, en résumé | [1 min 04](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42.mp4) | [Écouter](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42.mp3) | [Lire](Docs/ticket-42.md) |
| De la caisse aux alertes, puis le lancement du projet | [5 min](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/presentation.mp4) | | [Lire](Docs/films/presentation.md) |

Les vidéos sont sous-titrées en français. Tous les formats sont réunis dans la [médiathèque](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/index.html).

### Le film en huit chapitres

Un titre ouvre le premier guide du chapitre. Une durée lance la lecture à cet endroit.

<!-- sommaire-histoire -->

**82 dossiers** · Le [prologue](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#prologue) dure 1 min 08 s. Comptez environ 2 h 04 min pour la lecture continue à vitesse normale.

| Chapitre | Question à résoudre | Durée |
|---|---|---|
| [1. Un panier de 42 $](Walmart%20Data%20Engineering/README.md) | Comment reconnaître un ticket parmi ses lignes ? | [▶ 11 min 40 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#source) |
| [2. La livraison de 15 h](airflow/README.md) | Quand la caisse transmet-elle un changement ? | [▶ 9 min 45 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#airflow) |
| [3. Un ticket, plusieurs lignes](airflow/walmart_dbt/README.md) | Pourquoi trois lignes valent-elles 42 $ et non 126 $ ? | [▶ 21 min 26 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#dbt) |
| [4. Les 42 $ disparus](airflow/walmart_dbt/analyses/README.md) | Comment savoir si la livraison a pris du retard ? | [▶ 23 min 20 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#analyses) |
| [5. Ce que le rapport raconte](powerbi/README.md) | Pourquoi le chiffre du lundi a-t-il changé ? | [▶ 13 min 24 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#power) |
| [6. Le chiffre à l’épreuve](.claude/skills/walmart-controle/README.md) | Comment vérifier le calcul sans se fier à la carte ? | [▶ 13 min 59 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#controle) |
| [7. Les preuves derrière le ticket](Docs/README.md) | Où trouver la preuve derrière un chiffre ? | [▶ 23 min 39 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#docs) |
| [8. La dernière question du jury](Docs/Rapport/Final/Presentation/theme/README.md) | Comment expliquer les 42 $ au jury ? | [▶ 5 min 54 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#beamer) |

<!-- /sommaire-histoire -->

</details>

## Le trajet d'une vente

![Order Pulse, PostgreSQL, Bronze, Silver, Gold et Power BI reliés par un tapis roulant. Les ventes arrivent en continu, un lot part chaque heure et le rapport s’actualise sur demande.](Docs/images/pipeline_anime.svg)

Une vente met jusqu’à 70 minutes environ pour atteindre Gold, car le lot part chaque heure. Power BI garde ses anciens chiffres jusqu’à la prochaine actualisation. Une vente peut donc être dans Gold et encore absente du rapport.

[**Tester les deux horloges**](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html?ticket#source)

<details>
<summary><b>Ce que produit chaque étape</b></summary>

| Allée | Ce qu'elle produit | Outils | État |
|---|---|---|---|
| 1. Générer | Commandes, clients et changements de statut | Python, Flask, PostgreSQL | Fait |
| 2. Copier | Tables `bronze_local` | Python, Databricks | Fait |
| 3.&nbsp;Transformer | Tables Silver, historique et Gold | dbt | Fait |
| 4. Contrôler | 153 tests de données | dbt | Fait |
| 5.&nbsp;Orchestrer | Un DAG horaire, 10 ou 11 tâches | Airflow | Fait |
| 6.&nbsp;Superviser | 4 tableaux de bord et 18 règles d'alerte | Prometheus, Grafana, Loki | Fait |
| 7. Analyser | Sept pages dont Alertes, trois rôles essayés dans Desktop | Power BI | [Rapport et démonstration](Docs/POWER_BI.md) |

Databricks ne peut pas lire la base PostgreSQL, ouverte au seul poste local. C'est Airflow qui lui envoie les changements.

</details>

<details>
<summary><b>Le schéma d'architecture complet</b></summary>

![Architecture](Docs/images/architecture.png)

[Lire l'architecture](Docs/ARCHITECTURE.md) · [Suivre une commande étape par étape](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/pipeline_interactif.html)

</details>

## Une vente réelle, avant et après

![Trois cartes du rapport avant et après la vente : CA net de zéro à 96,95 $, commandes payées de zéro à 1, clients inscrits de 2 005 à 2 006](Docs/images/essai-avant-apres.png)

Le 28 décembre 2026, un client s’inscrit dans Order Pulse et une commande de **96,95 $** est payée. Après un lot Airflow et une actualisation, le rapport compte exactement cette commande, ce montant et cet inscrit. La vente était dans Gold au bout de 9 min 27 s.

[Suivre cette vente dans la supervision](airflow/monitoring/grafana/dashboards/README.md#quatre-vues-pendant-une-vente-réelle) · [Voir le calcul](powerbi/rapport/controles.md#une-vente-réelle-avant-et-après)

*Projet pédagogique indépendant de Walmart Inc. Les ventes, les clients et le panier de Camille sont inventés.*

## Explorer le magasin par sujet

![Coupe du magasin : la caisse, la base source, le quai de livraison, l’entrepôt Databricks et le rapport](Docs/images/accueil/magasin.svg)

Chaque allée mène à une étape du projet.

<p align="center">
  <a href="#1-générer-les-ventes"><img src="Docs/images/accueil/allee_1_generer.svg" width="158" alt="Allée 1 : générer les ventes avec Order Pulse"></a>
  <a href="#2-copier-les-changements"><img src="Docs/images/accueil/allee_2_copier.svg" width="158" alt="Allée 2 : copier les changements"></a>
  <a href="#3-transformer-avec-dbt"><img src="Docs/images/accueil/allee_3_transformer.svg" width="158" alt="Allée 3 : transformer avec dbt"></a>
  <a href="#4-contrôler-la-qualité"><img src="Docs/images/accueil/allee_4_controler.svg" width="158" alt="Allée 4 : contrôler la qualité avec 153 tests"></a>
  <br>
  <a href="#5-orchestrer-avec-airflow"><img src="Docs/images/accueil/allee_5_orchestrer.svg" width="158" alt="Allée 5 : orchestrer avec Airflow"></a>
  <a href="#6-superviser-la-plateforme"><img src="Docs/images/accueil/allee_6_superviser.svg" width="158" alt="Allée 6 : superviser avec Grafana"></a>
  <a href="#7-analyser-dans-power-bi"><img src="Docs/images/accueil/allee_7_analyser.svg" width="158" alt="Allée 7 : analyser dans Power BI"></a>
  <a href="#démarrer"><img src="Docs/images/accueil/allee_8_demarrer.svg" width="158" alt="Démarrer le projet en 4 commandes"></a>
</p>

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

![153 contrôles dbt répartis entre les trois étapes](Docs/images/accueil/code_barres.svg)

| Étape | Tests déclarés | Effet d’une erreur bloquante |
|---|---:|---|
| Silver technique | 106 | Le traitement s’arrête avant Silver métier |
| Silver métier | 6 | Gold conserve la version précédente |
| Gold | 41 | En mode direct, la version est déjà visible. Avec une version candidate, la copie est bloquée |

Le manifeste dbt du projet recense **153 tests distincts**, dont 147 bloquants et 6 avertissements. Le rapprochement entre Silver et Gold est sélectionné une seule fois, à l’étape Gold. Pour savoir lesquels ont effectivement réussi, consultez les résultats de l’exécution concernée.

Code : [`tests/`](airflow/walmart_dbt/tests) · Détails : [Tests de qualité](Docs/DATA_MODEL.md#tests-de-qualité)

## 5. Orchestrer avec Airflow

Une fois par heure, Airflow démarre un lot si la plateforme fonctionne. La carte décrit les dix tâches du mode direct. Les contrôles Silver doivent réussir avant de construire Gold.

![Une carte de fidélité de dix tampons, un par tâche du DAG orchestrate, avec un contrôle avant Gold](Docs/images/accueil/carte_dag.svg)

- Les dix tâches s’enchaînent en série, avec un seul lot actif.
- En mode `rehearsal` ou `publish`, la onzième tâche `publish_gold` copie la version candidate testée. Une répétition laisse les tables des lecteurs intactes. [Choisir le mode de publication](Docs/RUNBOOK.md#publier-gold-après-validation-facultatif)
- Chaque tâche est limitée à 20 minutes et relancée deux fois en cas d'échec.
- Pour mesurer la durée du dernier lot, relevez ses heures de début et de fin dans Airflow.

<details>
<summary><b>Le schéma du DAG</b></summary>

![DAG Airflow](Docs/images/airflow_dag.png)

</details>

Code : [`orchestration.py`](airflow/dags/orchestration.py)

## 6. Superviser la plateforme

Quatre tableaux de bord Grafana rassemblent les mesures de Prometheus et les journaux de Loki. Les **18 règles techniques** suivent la plateforme pendant les sessions de travail.

![Les quatre tableaux de bord et les trois familles de règles](Docs/images/accueil/poste.svg)

<details>
<summary><b>Quelle alerte faut-il consulter ?</b></summary>

| Famille | Règles | Exemple |
|---|---:|---|
| Générateur | 4 | Order Pulse est attendu, mais ne répond plus |
| Pipeline | 8 | Une commande est sans ligne ou la version candidate de Gold est refusée |
| Plateforme | 6 | L’exporteur ne répond plus ou les notifications sont suspendues |

Les [règles Prometheus](airflow/monitoring/prometheus/rules/README.md) décrivent chaque seuil. [Alertmanager](airflow/monitoring/alertmanager/README.md) regroupe les incidents. L’envoi par e-mail est facultatif et désactivé par défaut. Les deux règles de suivi des notifications restent à l’écran.

Le poste peut rester éteint entre deux séances. Le [script de session](scripts/README.md) indique quand Order Pulse est attendu. Les [alertes de vente](Docs/ALERTES_MAGASINS.md) suivent, elles, les magasins et les retours.

</details>

Code : [`airflow/monitoring/`](airflow/monitoring) · Détails : [Docs/MONITORING.md](Docs/MONITORING.md)

## 7. Analyser dans Power BI

Sur les treize semaines présentées, les ventes nettes du réseau reculent de **2 242 $**. La page Écarts permet de distinguer la baisse du nombre de commandes et celle du panier moyen. Quel effet pèse le plus ?

[![Rapport Power BI, vue du réseau du 13 juillet au 11 octobre 2026](powerbi/rapport/captures/02-ventes.png)](powerbi/rapport/captures/README.md)

<details>
<summary><b>Découvrir la décomposition des 2 242 $</b></summary>

Les 24 commandes en moins représentent **1 362 $** de baisse. La diminution du panier moyen explique les **880 $** restants. Ces chiffres portent sur les données simulées du 13 juillet au 11 octobre 2026, comparées aux 91 jours précédents.

[![Les deux effets et leur répartition par province et catégorie](powerbi/rapport/captures/03-ecarts.png)](powerbi/rapport/captures/README.md)

[Mesures DAX](powerbi/rapport/conception.md#mesures) · [Contrôles des chiffres](powerbi/rapport/controles.md)

</details>

[**Découvrir les sept pages**](powerbi/rapport/captures/README.md) · [Parcours Power BI](powerbi/README.md) · [Choix page par page](powerbi/rapport/conception.md)

### Quel magasin mérite notre attention ?

Les **42 $ de Camille** servent à expliquer un retour. Changeons d’échelle. Sur les treize semaines du rapport, **9 magasins sur 25** déclenchent une alerte commerciale. Québec Lebourgneuf et Ottawa Merivale concentrent **57,9 %** des baisses de CA des magasins signalés.

[![Alertes magasins, les neuf cas à examiner et le détail de Québec Lebourgneuf](powerbi/rapport/captures/07-alertes.png)](powerbi/rapport/alertes/README.md)

[**Essayer les seuils**](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow.html#alertes) · [Voir le calcul des 15 916,93 $](Docs/ALERTES_MAGASINS.md) · [Poursuivre le film](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#alertes)

<details>
<summary><b>Pourquoi la baisse cumulée dépasse-t-elle le recul du réseau ?</b></summary>

Six des neuf magasins en alerte cumulent 15 916,93 $ de baisses. Sur l’ensemble du réseau, les hausses ramènent le recul net à 2 242 $. Les trois autres magasins en alerte progressent. À Montréal Marché Central, par exemple, les ventes augmentent de 12,5 %, mais le taux de retour de 5,6 % place le magasin sous surveillance.

</details>

Le rapport comprend sept pages en mode Import, dont les alertes. Le fichier web montre les 25 magasins. Dans la copie privée Power BI Desktop, les [trois rôles simulés](powerbi/rapport/alertes/demonstration.md) en montrent respectivement 25, 7 et 1. [Versions, fraîcheur et limites](Docs/POWER_BI.md)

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

Choisissez selon votre séance.

| Objectif | Ce qu’il faut lancer |
|---|---|
| Présenter les résultats figés | Ouvrir [le rapport à sept pages](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow.html) depuis le dossier local, ou depuis [l’archive à transmettre](powerbi/rapport/partage/Walmart_Streaming_Flow.zip?raw=true) |
| Vérifier le code sans services | [Lancer deux commandes](#vérifier) depuis la racine |
| Produire de nouvelles commandes | Démarrer la plateforme dans le terminal 1 et Order Pulse dans le terminal 2. Suivre le [RUNBOOK](Docs/RUNBOOK.md) |

**Pour exécuter le pipeline complet**, prévoyez Git, Docker Desktop, [uv](https://docs.astral.sh/uv/) et un SQL Warehouse Databricks. Ce service peut être payant selon votre compte.

**1. Récupérer le projet et préparer la configuration**

```powershell
git clone https://github.com/amine-LabsCraft/Walmart_streaming_Flow.git
Set-Location Walmart_streaming_Flow
uv sync
Copy-Item airflow/walmart_dbt/profiles.example.yml airflow/walmart_dbt/profiles.yml
Copy-Item airflow/monitoring/.env.monitoring.example airflow/monitoring/.env.monitoring
```

Créez ensuite `airflow/.env` avec `DATABRICKS_HOST`, `DATABRICKS_TOKEN`, `DATABRICKS_HTTP_PATH` et `FERNET_KEY`. Choisissez aussi un mot de passe Grafana dans `.env.monitoring`.

> **Attention :** ces fichiers contiennent vos secrets. Ils ne doivent jamais être commités.

**2. Démarrer la plateforme dans le terminal 1**

```powershell
docker compose `
  --env-file airflow/.env `
  --env-file airflow/monitoring/.env.monitoring `
  -f airflow/docker-compose.yaml `
  -f airflow/monitoring/docker-compose.monitoring.yml `
  --profile observability `
  up -d --build
```

**3. Lancer le générateur dans le terminal 2**

```powershell
uv run "Walmart Data Engineering/Walmart dataset/generator_web_app.py"
```

**4. Déclencher le DAG depuis le terminal 1 sans attendre l’heure suivante**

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

## Vérifier

Depuis la racine du projet, sans service démarré ni compte Databricks :

```powershell
uv sync --group verification --inexact
.\scripts\verifier-projet.ps1
```

La première commande prépare les outils de test. La seconde rejoue les contrôles locaux en deux minutes environ, puis affiche un bilan. Un outil absent du poste est signalé « non exécuté ».

| Question | Où trouver la réponse |
|---|---|
| Que prouve chaque test ? | [Les tests, famille par famille](tests/README.md) |
| Les chiffres du rapport sont-ils exacts ? | [Contrôles du rapport](powerbi/rapport/controles.md) |
| Combien de temps met une vente ? | [Délais mesurés, étape par étape](Docs/MONITORING.md#une-vente-suivie-de-bout-en-bout) |
| Comment reproduire les contrôles de la remise ? | [Recette](Docs/RECETTE_CORRECTIONS.md) |

## Le plan du dépôt

![Plan d'un magasin vu du dessus, une salle par dossier : caisses, quai de livraison, entrepôt, surveillance, accueil et vitrine](Docs/images/accueil/plan_depot.svg)

Chaque dossier a son guide. Il explique une étape, pose une question et renvoie au fichier qui permet de vérifier la réponse. [**Parcourir les guides**](Docs/README.md#visiter-les-dossiers)

| Salle | Partie | README |
|---|---|---|
| Caisses | Source des ventes | [Walmart dataset](Walmart%20Data%20Engineering/Walmart%20dataset/README.md) · [ddl](Walmart%20Data%20Engineering/Walmart%20dataset/ddl/README.md) · [data](Walmart%20Data%20Engineering/Walmart%20dataset/data/README.md) |
| Quai de livraison | Orchestration | [airflow](airflow/README.md) · [dags](airflow/dags/README.md) |
| Entrepôt | Transformation | [walmart_dbt](airflow/walmart_dbt/README.md) · [models](airflow/walmart_dbt/models/README.md) · [snapshots](airflow/walmart_dbt/snapshots/README.md) · [tests](airflow/walmart_dbt/tests/README.md) |
| Surveillance | Supervision | [monitoring](airflow/monitoring/README.md) · [grafana](airflow/monitoring/grafana/README.md) · [prometheus](airflow/monitoring/prometheus/README.md) |
| Vitrine | Analyse | [Power BI](powerbi/README.md) · [Captures](powerbi/rapport/captures/README.md) · [Démonstration des rôles](powerbi/rapport/alertes/demonstration.md) |
| Soutenance | Présenter le projet | [Rapports et sources](Docs/Rapport/README.md) · [Présentation](Docs/Rapport/Final/Presentation/README.md) · [Vérifications](Docs/Rapport/Professionnel/controle-interne/verification.md) |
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
│   ├── data/                             jeu de données local, six CSV de départ
│   └── templates/, static/               pages et styles de l'interface
├── airflow/
│   ├── docker-compose.yaml, Dockerfile   Airflow et base source
│   ├── dags/                             DAG et ingestion
│   ├── walmart_dbt/                      modèles, snapshots, macros et tests dbt
│   ├── monitoring/                       Prometheus, Grafana, Loki, Alloy, exporteur
│   └── tools/                            maintien du poste en éveil
├── powerbi/rapport/                      rapport à sept pages, mesures et captures
├── Docs/                                 documentation détaillée et schémas
├── scripts/                              vérification locale et gestion de session
├── tests/                                scénarios de contrôle sur données de test
├── pyproject.toml, uv.lock               environnement Python
└── README.md
```

</details>

## Les outils

![Les outils du projet, du générateur Python au rapport Power BI](Docs/images/accueil/rayon_outils.svg)

<details>
<summary><b>Le rôle et la version de chaque outil</b></summary>

| Outil | Version | Rôle dans le projet |
|---|---|---|
| [Python](https://www.python.org/) | 3.11 à 3.13 | Générateur de ventes, ingestion et exporteur de métriques |
| [Flask](https://flask.palletsprojects.com/) | 3.1 | Interface Order Pulse |
| [PostgreSQL](https://www.postgresql.org/) | 16 | Base source des ventes |
| [Docker](https://www.docker.com/) | Compose | Services locaux : base source, Airflow, supervision |
| [Airflow](https://airflow.apache.org/) | 3.2 | 10 tâches en mode direct, 11 avec la publication contrôlée |
| [Databricks](https://www.databricks.com/) | Delta Lake | Stockage et calcul des couches Bronze, Silver et Gold |
| [dbt](https://www.getdbt.com/) | 1.11 | Transformations SQL, historique et tests |
| [Prometheus](https://prometheus.io/) | 3.13 | Métriques et règles d'alerte |
| [Grafana](https://grafana.com/) | 13.1 | Tableaux de bord ; Loki et Alloy fournissent les journaux |
| [Power BI](https://powerbi.microsoft.com/) | Desktop | [Rapport de sept pages](powerbi/rapport/README.md) sur le schéma en étoile |

</details>

<details>
<summary><b>Comment les outils s'enchaînent</b></summary>

![Vue d'ensemble des technologies](Docs/images/overview.png)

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

- [x] Construire et valider le [rapport Power BI à sept pages](powerbi/rapport/conception.md).
- [x] Proposer un [circuit de publication après validation](Docs/RUNBOOK.md#publier-gold-après-validation-facultatif) en complément du mode direct.
- [x] Vérifier le projet [à la demande](scripts/README.md), même lorsque les services sont arrêtés.
- [x] Préparer les [notifications techniques facultatives](Docs/MONITORING.md#alertes-et-e-mails).
- [x] Ajouter une [page d’alertes commerciales aux seuils réglables](powerbi/rapport/alertes/README.md).
- [x] Essayer les trois rôles de la septième page dans Desktop et [documenter leurs périmètres](powerbi/rapport/alertes/demonstration.md).
- [x] Vérifier les connexions réelles dans Power BI Service si une publication est prévue.
- [x] Détecter les suppressions dans la base source.
- [x] Héberger l'orchestration ailleurs que sur un poste personnel.

## La documentation détaillée

| Besoin | Document |
|---|---|
| Comprendre le flux complet | [ARCHITECTURE.md](Docs/ARCHITECTURE.md) |
| Connaître les règles de vente | [BUSINESS_RULES.md](Docs/BUSINESS_RULES.md) |
| Explorer les tables et les tests | [DATA_MODEL.md](Docs/DATA_MODEL.md) |
| Installer, lancer ou dépanner | [RUNBOOK.md](Docs/RUNBOOK.md) |
| Suivre l'état de la plateforme | [MONITORING.md](Docs/MONITORING.md) |
| Explorer le rapport et ses calculs | [Power BI](powerbi/rapport/README.md) |
| Lire le rapport professionnel | [Rapport, 96 pages](https://github.com/amine-LabsCraft/Walmart_streaming_Flow/raw/main/Docs/Rapport/Professionnel/a-remettre/rapport.pdf) |
| Lire le mémoire de soutenance | [Mémoire, 75 pages](https://github.com/amine-LabsCraft/Walmart_streaming_Flow/raw/main/Docs/Rapport/Final/Rapport/Walmart_Streaming_Flow_Rapport_PFE.pdf) |
| Revoir la soutenance | [Présentation, 27 diapositives](https://github.com/amine-LabsCraft/Walmart_streaming_Flow/raw/main/Docs/Rapport/Final/Presentation/Walmart_Streaming_Flow_Soutenance.pdf) |

## L'auteur

<p align="center">
  <a href="https://github.com/amine-LabsCraft"><img src="Docs/images/signature.svg" alt="Merci de votre visite. Vous avez été servi par Amine Ait Ali, Data Engineering et Analytics Engineering. 25 magasins, 26 tables Databricks, 10 tâches Airflow, 153 tests dbt, 18 règles d'alerte. Total : 1 pipeline."></a>
</p>

<p align="center">
  <a href="https://github.com/amine-LabsCraft"><img src="Docs/images/accueil/panneau_github.svg" width="230" alt="GitHub : voir mes projets"></a>
  <a href="https://amine-aitali-5752.netlify.app/"><img src="Docs/images/accueil/panneau_portfolio.svg" width="230" alt="Portfolio : me découvrir"></a>
</p>

<p align="center">Projet sous <a href="LICENSE">licence MIT</a>.</p>
