<p align="center">
  <a href="#le-ticket-de-42-dollars"><b>Le récit</b></a> &nbsp; · &nbsp;
  <a href="#de-la-caisse-aux-alertes">Vidéo de 5 min</a> &nbsp; · &nbsp;
  <a href="#le-film-en-huit-chapitres">Les chapitres</a> &nbsp; · &nbsp;
  <a href="Docs/README.md#visiter-les-dossiers">Les dossiers</a> &nbsp; · &nbsp;
  <a href="https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/index.html">Médiathèque</a> &nbsp; · &nbsp;
  <a href="Docs/Rapport/README.md">Rapports</a> &nbsp; · &nbsp;
  <a href="#explorer-le-magasin-par-sujet">Les outils</a> &nbsp; · &nbsp;
  <a href="#démarrer">Démarrer le projet</a>
</p>

<h1 align="center">
  <a href="https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#prologue"><img src="Docs/images/accueil/magasin.svg" alt="Walmart Streaming Flow : des ventes en continu, une livraison chaque heure, des données prêtes à analyser"></a>
</h1>

## Le ticket de 42 dollars

**Lundi, 14 h 05.** Camille valide une commande en ligne. La caisse imprime un ticket de **42 $** pour quatre unités de trois articles différents.

**Mardi, après la livraison de 11 h.** Dans Power BI, le responsable sélectionne lundi. Les ventes ont baissé de **42 $** depuis la veille. Le numéro de commande est toujours là. Les trois lignes aussi.

> **Où sont passés les 42 $ ?**
>
> [Commencer l’enquête à la caisse →](Walmart%20Data%20Engineering/README.md) · [Tester les deux horloges](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html?ticket#source)

## De la caisse aux alertes

[**▶ Toutes les vidéos**](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/index.html#videos) · [**Écouter les pistes audio**](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/index.html#audios)

[![Voir la présentation de Walmart Streaming Flow en français. Du ticket de Camille aux sept pages du rapport, en cinq minutes.](Docs/films/presentation.png)](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/presentation.mp4)

**[▶ Voir la présentation · 5 min](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/presentation.mp4)** · [Chapitres, transcription et commandes](Docs/films/presentation.md) · [Sous-titres français](Docs/films/presentation.vtt)

Pourquoi un magasin dont les ventes progressent apparaît-il dans les alertes ? À **1 min 15**, suivez l’enquête dans le rapport. À **3 min 15**, passez aux deux terminaux pour lancer la simulation.

### Suivre le ticket dans les dossiers

**[▶ Voir les treize scènes en 2 min 26](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4)** · [Écouter l’histoire](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Lire les sous-titres et choisir une scène](Docs/films/README.md)

Pour explorer les dossiers dans l’ordre, ouvrez [le film depuis le prologue](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#prologue). Cliquez sur **Lancer le film** et laissez **Enchaîner** coché jusqu’à la dernière question du jury.

<details>
<summary><b>Déplier le ticket et refaire le calcul</b></summary>

| Sur le ticket | Quantité | Prix unitaire | Montant |
|---|---:|---:|---:|
| Article 01 | 2 | 6,47 $ | 12,94 $ |
| Article 02 | 1 | 19,90 $ | 19,90 $ |
| Article 03 | 1 | 9,16 $ | 9,16 $ |
| **Une commande · Trois lignes** | **4 unités** | | **42,00 $** |

La première ligne compte deux unités. Les trois lignes partagent le même numéro de commande. Si vous comptez les lignes, vous trouverez trois ventes apparentes là où Camille n’a passé qu’une seule commande.

</details>

### Choisir son parcours

| Je veux… | Point de départ |
|---|---|
| Comprendre le principe en une minute | [Voir le résumé](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42.mp4) · [Écouter le récit](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42.mp3) · [Lire les huit scènes](Docs/ticket-42.md) |
| Lire à mon rythme sur GitHub | [Choisir un chapitre](#le-film-en-huit-chapitres) ou [un dossier par sujet](Docs/README.md#les-huit-allées) |
| Suivre chaque dossier automatiquement | [▶ Lancer le film intégral](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#prologue) |
| Vérifier une notion ou un calcul | [Rechercher dans les guides interactifs](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#source) |
| Voir le résultat final | **[Télécharger le rapport interactif · 7 pages avec Alertes](powerbi/rapport/partage/Walmart_Streaming_Flow_V2.zip?raw=true)** · [Parcourir les pages en images](powerbi/rapport/v2/captures/README.md) · [Ouvrir le rapport en ligne](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow_V2.html) |
| Comprendre une alerte | [Voir les 9 magasins signalés](powerbi/rapport/v2/maquette-alertes/README.md) · [Comparer les périmètres RLS](Docs/ALERTES_MAGASINS.md#vérifier-le-périmètre-dans-power-bi) |
| Préparer la soutenance | [Rapport professionnel · 73 pages](Docs/Rapport/Professionnel/a-remettre/rapport.pdf) · [Mémoire · 66 pages](Docs/Rapport/Final/Rapport/Walmart_Streaming_Flow_Rapport_PFE.pdf) · [Soutenance · 27 diapositives](Docs/Rapport/Final/Presentation/Walmart_Streaming_Flow_Soutenance.pdf) · [Recette finale](Docs/RECETTE_CORRECTIONS.md) |
| Vérifier le code, plateforme arrêtée | [Tests locaux](tests/README.md) · [Scripts PowerShell](scripts/README.md) |

Les liens vidéo et audio ouvrent la médiathèque. Si la lecture ne démarre pas, cliquez sur **Lancer la vidéo** ou **Écouter le récit**. Hors connexion, ouvrez `Docs/index.html` depuis votre copie du projet.

### Les deux horloges de l’enquête

À la caisse, **Order Pulse** simule les achats de 25 supercentres canadiens. **PostgreSQL** garde le ticket et ses articles. Dans l’entrepôt, **Airflow** regroupe les changements chaque heure. **dbt** prépare les tables dans **Databricks**. **Power BI** utilise ces tables pour calculer les ventes.

Tout au long du trajet, gardez trois questions en tête.

1. **Quel ticket suit-on ?** Un même numéro peut figurer sur plusieurs lignes.
2. **Quelle heure regarde-t-on ?** L’achat, sa modification et le traitement peuvent avoir lieu à des moments différents.
3. **Quel montant additionne-t-on ?** La valeur imprimée sur le ticket et sa contribution aux ventes nettes peuvent évoluer différemment.

<details>
<summary><b>Comment piloter le film et la lecture vocale ?</b></summary>

**Chapitres** permet de chercher un dossier et **Tout lire** affiche son explication complète. Les huit résumés et les cinq scènes supplémentaires ont leur propre narration française et leurs sous-titres. Entre les vidéos, le navigateur peut lire les explications avec une voix française installée sur votre appareil.

</details>

### Le film en huit chapitres

Choisissez un titre pour lire son premier README, une durée pour le voir en vidéo ou [le sommaire détaillé](Docs/README.md#le-récit-par-chapitre) pour rejoindre une étape précise.

<!-- sommaire-histoire -->

**82 dossiers** · Le [prologue](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#prologue) dure 1 min 08 s. Comptez environ 2 h 03 min pour la lecture continue à vitesse normale.

| Chapitre | Question à résoudre | Durée |
|---|---|---|
| [1. Un panier de 42 $](Walmart%20Data%20Engineering/README.md) | Comment reconnaître un ticket parmi ses lignes ? | [▶ 11 min 40 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#source) |
| [2. La livraison de 15 h](airflow/README.md) | Quand la caisse transmet-elle un changement ? | [▶ 9 min 45 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#airflow) |
| [3. Un ticket, plusieurs lignes](airflow/walmart_dbt/README.md) | Pourquoi trois lignes valent-elles 42 $ et non 126 $ ? | [▶ 21 min 26 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#dbt) |
| [4. Les 42 $ disparus](airflow/walmart_dbt/analyses/README.md) | Comment savoir si la livraison a pris du retard ? | [▶ 23 min 16 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#analyses) |
| [5. Ce que le rapport raconte](powerbi/README.md) | Pourquoi le chiffre du lundi a-t-il changé ? | [▶ 13 min 25 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#power) |
| [6. Le chiffre à l’épreuve](.claude/skills/walmart-controle/README.md) | Comment vérifier le calcul sans se fier à la carte ? | [▶ 13 min 46 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#controle) |
| [7. Les preuves derrière le ticket](Docs/README.md) | Où trouver la preuve derrière un chiffre ? | [▶ 23 min 39 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#docs) |
| [8. La dernière question du jury](Docs/Rapport/Final/Presentation/theme/README.md) | Comment expliquer les 42 $ au jury ? | [▶ 5 min 54 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#beamer) |

<!-- /sommaire-histoire -->

<details>
<summary><b>Voir ou écouter uniquement le résumé</b></summary>

[![Le ticket de 42 dollars, résumé animé et sous-titré](Docs/images/ticket-42.png)](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42.mp4)

[Film court](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42.mp4) · [Récit audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42.mp3) · [Transcription et description des scènes](Docs/ticket-42.md)

</details>

*Le panier de Camille est fictif. Toutes les données sont synthétiques. Ce projet pédagogique est indépendant de Walmart Inc.*

## Explorer le magasin par sujet

Les chapitres suivent l’histoire de Camille. Les huit allées ci-dessous regroupent les outils par fonction. Le [plan des dossiers](Docs/README.md#visiter-les-dossiers) permet aussi de retrouver un fichier directement.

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

## L'objectif

Amener une vente de la caisse jusqu'à l'analyse sans la perdre, la dupliquer ni la déformer, même quand elle change de statut ou qu'une tâche est interrompue.

Deux rythmes indépendants font tourner le projet :

| Rythme | Fréquence | Rôle |
|---|---|---|
| Opérationnel | Une commande toutes les 10 secondes par défaut (réglable) | Order Pulse écrit les ventes dans PostgreSQL |
| Analytique | Une fois par heure | Airflow copie les changements et met à jour Gold |

La **génération** est donc continue, mais l'**analyse** n'est pas en temps réel : une vente met jusqu'à environ 70 minutes à atteindre Gold.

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

## Le trajet d'une vente

![Un tapis roulant relie Order Pulse, PostgreSQL, Bronze, Silver, Gold et Power BI : les ventes en continu, puis un lot chaque heure](Docs/images/pipeline_anime.svg)

La base PostgreSQL n'écoute que sur le poste local. Databricks ne peut pas la lire : c'est Airflow qui lui envoie les changements.

| Allée | Ce qu'elle produit | Outils | État |
|---|---|---|---|
| 1. Générer | Commandes, clients et changements de statut | Python, Flask, PostgreSQL | Fait |
| 2. Copier | Tables `bronze_local` | Python, Databricks | Fait |
| 3.&nbsp;Transformer | Tables Silver, historique et Gold | dbt | Fait |
| 4. Contrôler | 153 tests de données | dbt | Fait |
| 5.&nbsp;Orchestrer | Un DAG horaire, 10 ou 11 tâches | Airflow | Fait |
| 6.&nbsp;Superviser | 4 tableaux de bord et 18 règles d'alerte | Prometheus, Grafana, Loki | Fait |
| 7. Analyser | Sept pages dont Alertes, trois rôles essayés dans Desktop | Power BI | [Rapport et démonstration](Docs/POWER_BI.md) |

<details>
<summary><b>Le schéma d'architecture complet</b></summary>

![Architecture](Docs/images/architecture.png)

Détails : [Docs/ARCHITECTURE.md](Docs/ARCHITECTURE.md)

</details>

> **À essayer :** [la page interactive](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/pipeline_interactif.html) fait passer une commande dans le pipeline, étape par étape.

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

[![Rapport Power BI, vue du réseau du 13 juillet au 11 octobre 2026](powerbi/rapport/v2/captures/02-ventes.png)](powerbi/rapport/v2/captures/README.md)

<details>
<summary><b>Découvrir la décomposition des 2 242 $</b></summary>

Les 24 commandes en moins représentent **1 362 $** de baisse. La diminution du panier moyen explique les **880 $** restants. Ces chiffres portent sur les données simulées du 13 juillet au 11 octobre 2026, comparées aux 91 jours précédents.

[![Les deux effets et leur répartition par province et catégorie](powerbi/rapport/v2/captures/03-ecarts.png)](powerbi/rapport/v2/captures/README.md)

[Mesures DAX](powerbi/rapport/v2/AMELIORATIONS.md#mesures) · [Contrôles des chiffres](powerbi/rapport/controles.md)

</details>

[**Découvrir les sept pages**](powerbi/rapport/v2/captures/README.md) · [Parcours Power BI](powerbi/README.md) · [Choix page par page](powerbi/rapport/v2/AMELIORATIONS.md)

### Quel magasin mérite notre attention ?

Les **42 $ de Camille** servent à expliquer un retour. Changeons d’échelle. Sur les treize semaines de la V2, **9 magasins sur 25** déclenchent une alerte commerciale. Québec Lebourgneuf et Ottawa Merivale concentrent **57,9 %** des baisses de CA des magasins signalés.

[![Alertes magasins, les neuf cas à examiner et le détail de Québec Lebourgneuf](powerbi/rapport/v2/captures/07-alertes.png)](powerbi/rapport/v2/maquette-alertes/README.md)

[**Essayer les seuils**](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow_V2.html#alertes) · [Voir le calcul des 15 916,93 $](Docs/ALERTES_MAGASINS.md) · [Poursuivre le film](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#alertes)

<details>
<summary><b>Pourquoi la baisse cumulée dépasse-t-elle le recul du réseau ?</b></summary>

Six des neuf magasins en alerte cumulent 15 916,93 $ de baisses. Sur l’ensemble du réseau, les hausses ramènent le recul net à 2 242 $. Les trois autres magasins en alerte progressent. À Montréal Marché Central, par exemple, les ventes augmentent de 12,5 %, mais le taux de retour de 5,6 % place le magasin sous surveillance.

</details>

Le rapport comprend sept pages en mode Import, dont les alertes. Le fichier web montre les 25 magasins. Dans la copie privée Power BI Desktop, les [trois rôles simulés](powerbi/rapport/sept-pages/DEMONSTRATION.md) en montrent respectivement 25, 7 et 1. [Versions, fraîcheur et limites](Docs/POWER_BI.md)

## Le pipeline dynamique

[Avancer l’horloge du ticket de Camille et comparer la caisse au rapport](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html?ticket#fact)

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

**Choisissez le parcours adapté à votre séance.**

| Objectif | Ce qu’il faut lancer |
|---|---|
| Présenter les résultats figés | Ouvrir [le rapport à sept pages](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow_V2.html) depuis le dossier local, ou depuis [l’archive à transmettre](powerbi/rapport/partage/Walmart_Streaming_Flow_V2.zip?raw=true) |
| Vérifier le code sans services | [Préparer les dépendances](tests/README.md), puis exécuter `.\scripts\verifier-projet.ps1` |
| Produire de nouvelles commandes | Démarrer la plateforme dans le terminal 1 et Order Pulse dans le terminal 2. Suivre le [RUNBOOK](Docs/RUNBOOK.md) |

**Pour exécuter le pipeline complet**, prévoyez Docker Desktop, [uv](https://docs.astral.sh/uv/) et un SQL Warehouse Databricks, qui est un service payant.

**1. Préparer la configuration**

```powershell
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

## Le plan du dépôt

![Plan d'un magasin vu du dessus, une salle par dossier : caisses, quai de livraison, entrepôt, surveillance, accueil et vitrine](Docs/images/accueil/plan_depot.svg)

[**Parcourir les guides par allée**](Docs/README.md#visiter-les-dossiers) · [Visite interactive](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html)

Chaque guide explique une étape, pose une question concrète et renvoie au fichier qui permet de vérifier la réponse. Pour utiliser la recherche interactive, ouvrez `Docs/visite.html` dans un navigateur depuis votre copie du projet.

| Salle | Partie | README |
|---|---|---|
| Caisses | Source des ventes | [Walmart dataset](Walmart%20Data%20Engineering/Walmart%20dataset/README.md) · [ddl](Walmart%20Data%20Engineering/Walmart%20dataset/ddl/README.md) · [data](Walmart%20Data%20Engineering/Walmart%20dataset/data/README.md) |
| Quai de livraison | Orchestration | [airflow](airflow/README.md) · [dags](airflow/dags/README.md) |
| Entrepôt | Transformation | [walmart_dbt](airflow/walmart_dbt/README.md) · [models](airflow/walmart_dbt/models/README.md) · [snapshots](airflow/walmart_dbt/snapshots/README.md) · [tests](airflow/walmart_dbt/tests/README.md) |
| Surveillance | Supervision | [monitoring](airflow/monitoring/README.md) · [grafana](airflow/monitoring/grafana/README.md) · [prometheus](airflow/monitoring/prometheus/README.md) |
| Vitrine | Analyse | [Power BI](powerbi/README.md) · [Captures](powerbi/rapport/v2/captures/README.md) · [Démonstration des rôles](powerbi/rapport/sept-pages/DEMONSTRATION.md) |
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
│   ├── data/                             fichiers CSV de départ
│   └── templates/, static/               pages et styles de l'interface
├── airflow/
│   ├── docker-compose.yaml, Dockerfile   Airflow et base source
│   ├── dags/                             DAG et ingestion
│   ├── walmart_dbt/                      modèles, snapshots, macros et tests dbt
│   ├── monitoring/                       Prometheus, Grafana, Loki, Alloy, exporteur
│   └── tools/                            maintien du poste en éveil
├── powerbi/rapport/                      rapport à sept pages, mesures et captures
├── Docs/                                 documentation détaillée et schémas
├── scripts/                             vérification locale et gestion de session
├── tests/                               scénarios de contrôle sur données de test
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

- [x] Construire et valider le [rapport Power BI à sept pages](powerbi/rapport/v2/AMELIORATIONS.md).
- [x] Proposer un [circuit de publication après validation](Docs/RUNBOOK.md#publier-gold-après-validation-facultatif) en complément du mode direct.
- [x] Vérifier le projet [à la demande](scripts/README.md), même lorsque les services sont arrêtés.
- [x] Préparer les [notifications techniques facultatives](Docs/MONITORING.md#alertes-et-e-mails).
- [x] Ajouter une [page d’alertes commerciales aux seuils réglables](powerbi/rapport/v2/maquette-alertes/README.md).
- [x] Essayer les trois rôles de la septième page dans Desktop et [documenter leurs périmètres](powerbi/rapport/sept-pages/DEMONSTRATION.md).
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

## L'auteur

<p align="center">
  <a href="https://github.com/amine-LabsCraft"><img src="Docs/images/signature.svg" alt="Merci de votre visite. Vous avez été servi par Amine Ait Ali, Data Engineering et Analytics Engineering. 25 magasins, 26 tables Databricks, 10 tâches Airflow, 153 tests dbt, 18 règles d'alerte. Total : 1 pipeline."></a>
</p>

<p align="center">
  <a href="https://github.com/amine-LabsCraft"><img src="Docs/images/accueil/panneau_github.svg" width="230" alt="GitHub : voir mes projets"></a>
  <a href="https://amine-aitali-5752.netlify.app/"><img src="Docs/images/accueil/panneau_portfolio.svg" width="230" alt="Portfolio : me découvrir"></a>
</p>

<p align="center">Projet sous <a href="LICENSE">licence MIT</a>.</p>
