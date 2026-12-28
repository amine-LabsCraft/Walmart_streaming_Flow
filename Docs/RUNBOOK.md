# Runbook — démarrer, exécuter, arrêter

Toutes les commandes se lancent dans PowerShell, depuis la racine du projet. Si le projet se trouve dans vos documents OneDrive, utilisez la commande suivante. Adaptez le chemin si vous avez choisi un autre emplacement.

```powershell
Set-Location -LiteralPath (Join-Path $HOME "OneDrive\Documents\Walmart Streaming Flow")
```

> N'utilisez jamais `docker compose down -v` sans le vouloir vraiment : `-v` efface les volumes (historique Airflow, base source, Prometheus, Grafana, Loki).

---

## 0. Prérequis (première installation)

| Élément | Vérification |
|---|---|
| Git | `git --version` |
| Docker Desktop démarré | `docker version` affiche une section `Server` |
| uv (Python 3.11) | `uv --version` |
| `airflow/.env` | contient `DATABRICKS_HOST`, `DATABRICKS_TOKEN`, `DATABRICKS_HTTP_PATH`, `FERNET_KEY` |
| `airflow/walmart_dbt/profiles.yml` | copie de `profiles.example.yml` |
| `airflow/monitoring/.env.monitoring` | copie de `.env.monitoring.example`, avec un mot de passe Grafana |

Récupérez d'abord le dépôt. Il contient les films et les captures. Sur une connexion lente, ajoutez `--depth 1` après `git clone` pour laisser l'historique de côté.

```powershell
git clone https://github.com/amine-LabsCraft/Walmart_streaming_Flow.git
Set-Location Walmart_streaming_Flow
```

Installez ensuite les dépendances, puis copiez les deux modèles de configuration.

```powershell
uv sync
Copy-Item airflow/walmart_dbt/profiles.example.yml airflow/walmart_dbt/profiles.yml
Copy-Item airflow/monitoring/.env.monitoring.example airflow/monitoring/.env.monitoring
```

Le générateur n'a besoin d'aucun `.env` : par défaut, il se connecte à `postgresql://walmart:walmart@localhost:5433/walmart`.

---

## 1. Démarrer la plateforme (terminal 1)

Lancez la plateforme complète : Airflow, base source et observabilité.

```powershell
docker compose `
  --env-file airflow/.env `
  --env-file airflow/monitoring/.env.monitoring `
  -f airflow/docker-compose.yaml `
  -f airflow/monitoring/docker-compose.monitoring.yml `
  --profile observability `
  up -d
```

Ajoutez `--build` après une modification du `Dockerfile`, de `airflow/requirements.txt` ou de l'exporter.

Pour Airflow seul, sans monitoring :

```powershell
docker compose -f airflow/docker-compose.yaml up -d
```

Vérifiez ensuite les conteneurs. Après environ une minute, ils doivent tous être `Up` ou `healthy` :

```powershell
docker compose -f airflow/docker-compose.yaml ps
```

| Conteneur | Rôle |
|---|---|
| `walmart-source-db` | Base source PostgreSQL (127.0.0.1:5433) |
| `airflow-apiserver`, `airflow-scheduler`, `airflow-dag-processor`, `airflow-worker` | Airflow |
| `postgres`, `redis` | Métadonnées et broker Airflow |
| `prometheus`, `grafana`, `loki`, `alloy`, `walmart-exporter`, `alertmanager`, … | Observabilité |

`airflow-init` et `alertmanager-config` préparent leurs fichiers, puis s'arrêtent : c'est normal.

Au premier démarrage, `walmart-source-db` charge le schéma `raw` et les CSV en quelques secondes.

---

## 2. Lancer le générateur (terminal 2)

```powershell
uv run "Walmart Data Engineering/Walmart dataset/generator_web_app.py"
```

Le terminal affiche l'adresse, par exemple `Order Pulse: http://127.0.0.1:5050`. Si le port 5050 est pris, le générateur choisit automatiquement un port entre 5051 et 5099.

Dans la page :

1. choisir l'intervalle (5 s, 10 s, 30 s ou une valeur libre) ;
2. **Démarrer** : une commande de 1 à 7 lignes est créée à chaque intervalle ;
3. **Inscrire un client** (onglet Nouveau client) : crée un nouveau client actif ;
4. **Arrêter** quand le volume voulu est atteint.

Vérification rapide :

```powershell
Invoke-RestMethod http://127.0.0.1:5050/api/status
```

---

## 3. Exécuter le pipeline

Le DAG `orchestrate` tourne automatiquement toutes les heures. Pour l'exécuter tout de suite, déclenchez-le depuis <http://localhost:8080> (`airflow` / `airflow`) ou en ligne de commande :

```powershell
docker compose -f airflow/docker-compose.yaml exec airflow-apiserver airflow dags trigger orchestrate
```

Ne lancez pas plusieurs exécutions manuelles en même temps. Les dix tâches doivent passer au vert :

```text
ingest_cdc → clean_target → source_freshness
→ silver_technical → silver_technical_tests
→ silver_business → silver_business_tests
→ gold_dimensions → gold_facts → gold_facts_tests
```

Durées indicatives : environ 30 s pour `ingest_cdc` en incrémental (le premier chargement complet prend environ 3 min) et environ 10 min pour le DAG complet.

Pour suivre les logs :

```powershell
docker compose -f airflow/docker-compose.yaml logs -f airflow-scheduler airflow-worker
docker compose -f airflow/docker-compose.yaml exec airflow-apiserver airflow dags list-runs orchestrate
```

---

## 4. Contrôler les résultats

### Base source

```powershell
docker compose -f airflow/docker-compose.yaml exec walmart-source-db `
  psql -U walmart -d walmart -c "SELECT COUNT(*), MAX(order_id), MAX(change_version) FROM raw.orders;"
```

### Databricks (SQL Editor)

```sql
SELECT COUNT(*), MAX(order_id) FROM walmart.bronze_local.orders;
SELECT COUNT(*) FROM walmart.silver_t.orders_t;

SELECT
    MAX(order_timestamp)      AS latest_order,
    COUNT(DISTINCT order_id)  AS orders,
    SUM(quantity)             AS items,
    SUM(net_sales_amount)     AS revenue
FROM walmart.gold.fact_orders;
```

`MAX(order_id)` doit être le même dans la source, `bronze_local` et `fact_orders` après un run réussi, si aucune commande n'a été générée entre-temps.

### Grafana

Ouvrez <http://127.0.0.1:3000> et le dossier **Walmart Streaming Flow** (voir [MONITORING.md](MONITORING.md)).

### Power BI

Pour une présentation sur les données figées, ouvrez [le rapport web](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow.html) ou [la page Alertes](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow.html#alertes). Aucun terminal n’est nécessaire pour cette lecture.

Pour afficher de nouvelles commandes dans Desktop, vérifiez le mode de publication et le dernier lot réussi. En mode direct, attendez le succès de `gold_facts_tests`. En mode `publish`, attendez le succès de `publish_gold`. Une répétition dans `gold_rehearsal` laisse `gold` inchangé. L’actualisation du modèle Import et la génération d’un nouvel export HTML sont deux étapes distinctes. [Guide Power BI](POWER_BI.md)

---

## 5. Interfaces

| Interface | Adresse |
|---|---|
| Order Pulse | <http://127.0.0.1:5050> |
| Airflow | <http://localhost:8080> |
| Grafana | <http://127.0.0.1:3000> |
| Prometheus | <http://127.0.0.1:9090> |
| Alertes en cours (Alertmanager) | <http://127.0.0.1:9093> |
| Alloy | <http://127.0.0.1:12345> |
| Base source | `postgresql://walmart:walmart@localhost:5433/walmart` |

---

## 6. Arrêter

1. Dans Order Pulse, cliquez sur **Arrêter**, puis faites `Ctrl+C` dans le terminal 2.
2. Arrêtez les conteneurs en conservant les volumes :

```powershell
docker compose `
  --env-file airflow/.env `
  --env-file airflow/monitoring/.env.monitoring `
  -f airflow/docker-compose.yaml `
  -f airflow/monitoring/docker-compose.monitoring.yml `
  --profile observability `
  down
```

Un arrêt voulu n'envoie aucun e-mail.

---

## Alertes et e-mails (facultatif)

Les alertes suivent la supervision : rien à lancer en plus. L'envoi d'e-mails est **désactivé** tant que vous n'avez pas suivi [Activer l'envoi](MONITORING.md#activer-lenvoi). Les alertes en cours restent visibles sur <http://127.0.0.1:9093>.

| Besoin | Commande |
|---|---|
| Savoir ce qui est attendu | `.\scripts\session-alertes.ps1` |
| Être prévenu si Order Pulse s'arrête pendant 4 heures | `.\scripts\session-alertes.ps1 Attendre -Minutes 240` |
| Fermer Order Pulse plus tôt que prévu | `.\scripts\session-alertes.ps1 Liberer` |
| Faire une maintenance sans e-mail | `.\scripts\session-alertes.ps1 Pause -Minutes 30` |
| Finir la pause | `.\scripts\session-alertes.ps1 Reprendre` |

Sans déclaration, le terminal 2 peut rester fermé. Chaque e-mail nomme la rubrique de ce document à ouvrir. Alertes, réglages et limites : [MONITORING.md](MONITORING.md#alertes-et-e-mails).

---

## Vérifier le projet (facultatif)

Un seul script contrôle le projet à la demande, puis se termine. Il ne démarre, n'arrête et ne modifie rien. Aucun terminal supplémentaire ne reste ouvert.

À faire une fois, avec une connexion internet :

```powershell
uv sync --group verification --inexact
```

`--inexact` garde les modules déjà installés. Les commandes habituelles du projet n'installent jamais ce groupe.

| Situation | Commande | Contrôles |
|---|---|---|
| Tout est arrêté | `.\scripts\verifier-projet.ps1` | Fichiers du projet, puis tests locaux sur des données inventées |
| Terminal 1 actif | `.\scripts\verifier-projet.ps1 -Mode Plateforme` | Les mêmes, puis les conteneurs PostgreSQL, Redis et Airflow |
| Terminaux 1 et 2 actifs | `.\scripts\verifier-projet.ps1 -Mode Session` | Les mêmes, puis `GET /api/status` d'Order Pulse |

- **Supervision** : ajoutez `-AvecObservabilite` si vous l'avez démarrée. Sans cette option, son absence n'est pas une erreur.
- **Port d'Order Pulse** : il est lu dans `airflow/monitoring/runtime/generator-targets.json`. Si ce fichier est absent ou périmé, donnez le port affiché dans le terminal 2 : `-Mode Session -PortGenerateur 5051`.
- **Génération en pause** : c'est un état normal. Une génération arrêtée sur une erreur est signalée à part.
- **Durée** : une à deux minutes et demie, selon la charge du PC.

Le bilan distingue trois états : `réussi`, `échoué` et `non exécuté`, avec le motif. Le code de sortie est `0` si rien n'a échoué, `1` sinon. Un composant hors du mode choisi est `non exécuté` et ne fait pas échouer le bilan.

> **Ce que ces tests ne prouvent pas.** Le SQL du projet est exécuté sur DuckDB et sur un PostgreSQL temporaire, avec un double de Databricks. Seul un run réel valide le SQL Warehouse, ses droits et Power BI. Le détail des tests est dans [tests/README.md](../tests/README.md).

---

## Réinitialiser la base source

Si le volume `walmart-source-db` est supprimé, il est recréé à partir des CSV. Ses identifiants et ses `change_version` repartent alors en arrière par rapport à `bronze_local`, et l'ingestion ignorerait les nouvelles commandes.

Avant de relancer le générateur, réalignez la source sur le bronze :

```powershell
uv run airflow/walmart_dbt/tools/restore_source_from_bronze.py            # simulation
uv run airflow/walmart_dbt/tools/restore_source_from_bronze.py --apply    # écriture
```

L'outil lit `DATABRICKS_*` dans `airflow/.env`, vide les tables `raw`, recopie `walmart.bronze_local`, puis repositionne la séquence `change_version`.

Pour un environnement neuf sans `bronze_local`, la base est initialisée à partir des CSV (données Faker). Appliquez alors les règles métier avant de générer des commandes :

```powershell
uv run "Walmart Data Engineering/Walmart dataset/realign_business_data.py" --apply
```

---

## Protections automatiques du pipeline

| Risque | Protection | Où |
|---|---|---|
| Deux runs en même temps (run horaire + déclenchement manuel) écrivent les mêmes tables et le même dossier `target` | `max_active_runs=1` : le run manuel attend (« queued ») la fin du run en cours | `orchestration.py` |
| Coupure réseau avec Databricks : requête terminée côté serveur, mais client bloqué | Délai réseau de 120 s par appel et 5 tentatives au maximum, au lieu de 600 à 900 s et 30 tentatives | `profiles.yml` (`connection_parameters`), `walmart_ingestion.py` |
| Tâche bloquée ou perdue | `execution_timeout` de 20 min par tâche, puis **2 nouvelles tentatives automatiques** (2 min, puis 4 min) | `orchestration.py` (`DEFAULT_ARGS`) |
| Run qui déborde sur l'heure suivante | `dagrun_timeout` de 55 min | `orchestration.py` |
| Worker recréé pendant une tâche (`docker compose up` après un changement de configuration) | Arrêt progressif Celery : le worker termine sa tâche (jusqu'à 15 min, `stop_grace_period`) avant de s'arrêter. Sinon, la tâche est relancée par les nouvelles tentatives | `docker-compose.yaml` |
| PC en veille (veille moderne Windows) pendant un run | Order Pulse empêche la mise en veille automatique tant que la génération tourne. Sinon, au réveil, Airflow détecte la tâche sans heartbeat, l'arrête puis la **relance automatiquement** | `continuous_order_generator.py` (`keep_system_awake`), `orchestration.py` |
| Ligne validée en retard (sa transaction se termine après une plus récente) : le watermark l'aurait dépassée | Fenêtre de recouvrement : 1 000 versions / 10 min relues à chaque run, sans doublon grâce au `MERGE` | `walmart_ingestion.py`, macro dbt `incremental_cdc_filter` |
| Copie coupée au milieu d'une table | Les lots de 1 000 lignes suivent l'ordre du watermark et passent tous par un `MERGE` : la nouvelle tentative reprend sans trou ni doublon | `walmart_ingestion.py` |
| Commande vendue pendant la copie : ses lignes arriveraient sans elle | Les six tables sont lues au même instant (`REPEATABLE READ`), puis la transaction source se termine avant les écritures distantes | `walmart_ingestion.py` |
| Gros rattrapage qui remplirait la mémoire du worker | PostgreSQL garde les résultats, le worker ne lit que 1 000 lignes à la fois | `walmart_ingestion.py` |
| Base source recréée (volume supprimé) : séquence et identifiants repartent en arrière | `ingest_cdc` échoue immédiatement (`SourceResetError`, sans nouvelle tentative) avant toute écriture | `walmart_ingestion.py`, `orchestration.py` |
| Test Silver lancé sur un Gold pas encore reconstruit | Les tests qui lisent aussi Gold attendent `gold_facts_tests` (`--indirect-selection buildable`) | `orchestration.py` |
| Version de Gold refusée par les tests, mais déjà lisible | Circuit candidat, tests, publication, à activer après une répétition : [Publier Gold après validation](#publier-gold-après-validation-facultatif) | `gold_publication.py`, `WALMART_GOLD_MODE` |
| Reconstruction de l'image avec des versions plus récentes et incompatibles | Toutes les dépendances Python de l'image Airflow sont figées | `airflow/requirements.txt` |
| SQL Warehouse jamais arrêté à cause du monitoring | Résultat Gold mis en cache 15 min dans l'exporter | `WALMART_GOLD_CACHE_SECONDS` |

Toutes les tâches sont idempotentes (`MERGE` sur la clé primaire, snapshots basés sur `updated_at`) : une nouvelle tentative ne crée jamais de doublon.

### Limites de la copie

La copie lit les lignes dont le compteur ou l'horodatage a avancé. Trois cas lui échappent :

| Cas | Ce qui se passe | Que faire |
|---|---|---|
| Transaction source restée ouverte pendant plus de 1 000 versions (`orders`, `order_items`) ou 10 minutes (autres tables) | Sa ligne arrive sous la marge relue : elle n'est jamais copiée. Le générateur valide chaque commande aussitôt ; le cas concerne surtout une correction manuelle laissée ouverte | Donnez une nouvelle version à la ligne : `UPDATE raw.orders SET updated_timestamp = updated_timestamp WHERE order_id = …`. Pour les autres tables, mettez l'heure UTC actuelle dans `updated_timestamp` |
| Ligne supprimée physiquement dans PostgreSQL | Elle reste dans Bronze, Silver et Gold. Son absence d'un lot ne prouve rien : un lot ne contient que les lignes modifiées | Désactivez la ligne avec `is_active = 'N'` au lieu de la supprimer. Supprimer la dernière commande déclenche aussi `SourceResetError` |
| Base recréée, puis alimentée jusqu'à dépasser l'ancien compteur avant le run suivant | `SourceResetError` ne la voit plus : les compteurs semblent continuer | Restaurez la source avant de relancer Order Pulse : [Réinitialiser la base source](#réinitialiser-la-base-source) |

Pour vérifier une copie, mettez Order Pulse en pause, lancez un run, puis comparez les deux côtés :

```sql
SELECT COUNT(*) AS commandes, SUM(total_amount) AS total FROM raw.orders;                       -- PostgreSQL
SELECT COUNT(*) AS commandes, SUM(total_amount) AS total FROM walmart.bronze_local.orders;      -- Databricks
```

> **Code de sortie `-15` (SIGTERM)** : la tâche a été arrêtée de l'extérieur, et la cause est dans les dernières lignes du log de la tâche. Causes possibles :
> - délai dépassé ;
> - tâche sans heartbeat ;
> - worker arrêté ;
> - run marqué en échec.
>
> Cas observé le 16/10/2026 : la **veille moderne de Windows** (journal Système, Kernel-Power 506/507) a coupé le réseau et gelé Docker pendant 18 à 44 minutes. La requête Databricks s'était terminée côté serveur, mais la réponse n'est jamais arrivée au conteneur. Au réveil, le scheduler a signalé `Detected a task instance without a heartbeat` et arrêté la tâche. La nouvelle tentative a réussi sans intervention.

### Garder le PC éveillé pendant le pipeline

Le pipeline tourne dans Docker sur ton PC : s'il dort, le pipeline dort aussi.

- Pendant la génération, Order Pulse demande à Windows de rester éveillé (fermer le capot ou le bouton d'alimentation restent prioritaires).
- Le DAG horaire tourne aussi quand le générateur est arrêté. Pour qu'il ne soit pas interrompu, choisis dans **Paramètres → Système → Alimentation → Écran, veille et mise en veille prolongée** la valeur « Jamais » pour la mise en veille sur secteur, pendant les sessions de travail.
- Un run interrompu par la veille reprend automatiquement au réveil : aucune action manuelle n'est nécessaire.
- Sans modifier les paramètres Windows, gardez une fenêtre ouverte avec le script fourni (aucun droit administrateur, la demande s'arrête avec Ctrl+C) :

```powershell
powershell -ExecutionPolicy Bypass -File airflow/tools/keep_awake.ps1
```

> Ne modifiez pas les fichiers dbt pendant qu'un run est en cours : le projet est monté en direct dans les conteneurs, un run en cours lirait un mélange de l'ancienne et de la nouvelle version.

## Publier Gold après validation (facultatif)

Par défaut, dbt écrit directement dans `walmart.gold`, puis lance les tests Gold. Un test en échec signale l'anomalie, mais Power BI peut déjà la lire.

Le circuit de publication inverse cet ordre. Les huit tables sont construites et testées dans `walmart.gold_candidate`. Elles ne sont copiées dans `gold` que si tous les tests bloquants ont réussi. Les lecteurs gardent les mêmes tables et les mêmes colonnes.

| `WALMART_GOLD_MODE` | dbt construit dans | La version testée va dans | Ce que voient les lecteurs |
|---|---|---|---|
| `direct` (par défaut) | `gold` | — | Gold avant la fin des tests |
| `rehearsal` (répétition) | `gold_candidate` | `gold_rehearsal` | Rien de nouveau : `gold` reste figé |
| `publish` | `gold_candidate` | `gold` | Uniquement des versions testées |

> **Non activé.** Le circuit est testé en local avec un double de Databricks (`tests/test_gold_publication.py`, `tests/test_pipeline.py`). Il n'a pas encore tourné sur le SQL Warehouse. Gardez `direct` tant que la répétition ci-dessous n'a pas réussi.

### 1. Répéter sans toucher aux lecteurs

1. Dans `airflow/.env`, ajoutez la ligne `WALMART_GOLD_MODE=rehearsal`.
2. Relancez la commande de [démarrage habituelle](#1-démarrer-la-plateforme-terminal-1). Les conteneurs Airflow sont recréés avec la variable. Les volumes ne changent pas.
3. Laissez passer deux runs. Le DAG compte alors onze tâches : `publish_gold` suit `gold_facts_tests`.
4. Lisez le journal. Chaque run doit se terminer par `published` :

```powershell
docker compose -f airflow/docker-compose.yaml exec airflow-worker python /opt/airflow/dags/gold_publication.py status
```

5. Essayez le retour arrière, puis vérifiez que la ligne `rolled_back` apparaît dans le journal :

```powershell
docker compose -f airflow/docker-compose.yaml exec airflow-worker python /opt/airflow/dags/gold_publication.py rollback
```

6. Dans l'éditeur SQL, comparez la répétition au candidat. Le premier run suivant doit remettre les deux nombres à égalité :

```sql
SELECT 'candidat' AS version, COUNT(*) AS lignes, SUM(net_sales_amount) AS net FROM walmart.gold_candidate.fact_orders
UNION ALL
SELECT 'répétition', COUNT(*), SUM(net_sales_amount) FROM walmart.gold_rehearsal.fact_orders;
```

Conditions pour passer à `publish` : les deux runs ont réussi, le retour arrière a fonctionné, et la durée de `publish_gold` laisse le DAG sous sa limite de 55 minutes. Le jeton doit pouvoir créer des schémas dans le catalogue `walmart`.

### 2. Activer

Remplacez la valeur par `WALMART_GOLD_MODE=publish`, puis relancez la commande de démarrage. La première publication copie d'abord le `gold` actuel dans `gold_previous`.

Actualisez Power BI **après** le succès de `publish_gold`, jamais pendant.

### 3. Revenir en arrière

| Besoin | Action |
|---|---|
| Remettre la version précédente en ligne | Mettez le DAG en pause dans Airflow, attendez la fin du run, lancez la commande `rollback` ci-dessus. Corrigez la cause avant de réactiver le DAG : le run suivant publie un nouveau candidat |
| Réparer tout de suite une copie coupée (Docker arrêté pendant `publish_gold`) | Même commande avec `repair`. Sans action, `gold_dimensions` répare au run suivant |
| Revenir au fonctionnement habituel | Si la dernière ligne du journal est `replacing`, lancez `repair`. Retirez la ligne `WALMART_GOLD_MODE` de `airflow/.env`, puis relancez la commande de démarrage |

`gold_previous` garde une seule version : celle que la dernière publication a remplacée. Un second retour arrière ne remonte pas plus loin.

### Ce que le circuit garantit, et ce qu'il ne garantit pas

- **Garanti par le code et les tests locaux.** Aucune copie sans succès des tests du même run, même si la tâche de test est forcée au vert dans Airflow. La version copiée est exactement la version testée. Relancer le même lot ne change rien. Un échec pendant la copie remet la version précédente.
- **Pas garanti : une bascule des huit tables en une fois.** Chaque table est remplacée par son propre commit, dimensions d'abord, `fact_orders` en dernier. Pendant la copie, un lecteur peut voir de nouvelles dimensions avec les anciennes ventes. Les montants viennent toujours d'une seule version, car ils sont tous dans `fact_orders`.
- **Power BI lit les huit tables par des requêtes séparées.** Même une bascule unique ne protégerait pas une actualisation lancée au milieu. Seul le moment de l'actualisation l'évite.
- **Historique commun.** `walmart.snapshots` ne dépend pas du mode. Un candidat refusé laisse ses versions dans l'historique : elles viennent de données Silver déjà testées, et la relance ne les double pas.
- **Piste pour plus tard.** Databricks documente des [transactions multi-tables](https://docs.databricks.com/aws/en/transactions/). Elles demandent des tables gérées avec les *catalog commits* et n'acceptent pas `CLONE`. Elles ne sont ni utilisées ni testées ici.

## Dépannage

| Symptôme | Action |
|---|---|
| `ingest_cdc` en échec de connexion | `walmart-source-db` doit être `healthy` ; vérifiez `DATABRICKS_*` dans `airflow/.env` et que le SQL Warehouse démarre |
| `source_freshness` en avertissement | Normal si aucune commande depuis plus de 2 h |
| Un test dbt échoue | Ouvrez le log de la tâche dans Airflow ; les échecs de relations sont stockés dans `walmart.dbt_test__audit` |
| `assert_fact_order_totals`, `assert_fact_lines_match_silver` ou `assert_fact_amounts_match_silver` échoue | Le log donne les numéros de commande ou de ligne. Comparez-les dans `silver_t` et `gold`. En mode `direct`, n'actualisez pas Power BI avant un run réussi |
| `publish_gold` échoue avec `No tested version was recorded` | Les tests du même run n'ont pas réussi. Rien n'a été copié : corrigez la cause, puis relancez tout le run |
| Générateur `DOWN` dans Prometheus | Normal si le terminal 2 est fermé. Sinon, vérifiez `airflow/monitoring/runtime/generator-targets.json` |
| Aucun e-mail pour une alerte visible sur `127.0.0.1:9093` | `docker logs --tail 20 airflow-alertmanager-config-1` dit si l'envoi est actif et pourquoi. Vérifiez aussi qu'aucune pause n'est en cours |
| E-mails envoyés, mais pas reçus | `docker logs --tail 50 airflow-alertmanager-1` donne la réponse du serveur SMTP. Cherchez ensuite dans les indésirables |
| Un e-mail annonce une panne attendue | Lancez `.\scripts\session-alertes.ps1 Pause` avant une maintenance, ou `Liberer` si Order Pulse doit rester fermé |
| Un conteneur n'est pas sain | `docker compose -f airflow/docker-compose.yaml logs --tail 100 <service>` |
| Tâche en échec avec `exit code -15` | Lire la fin du log et le log du scheduler (`without a heartbeat` = PC en veille ou worker arrêté ; sinon délai `execution_timeout` dépassé). Les nouvelles tentatives relancent la tâche automatiquement : vérifier que le run finit en succès avant toute action. |
| Erreur Power BI « cyclic reference » | Voir [POWER_BI.md](POWER_BI.md#actualisation-fiable) : désactiver la date/heure automatique, actualiser après le succès du DAG, réessayer. |
| `ingest_cdc` en échec avec `SourceResetError` | La base source a été recréée. Rien n'a été écrit dans le bronze. Arrêtez le générateur et suivez [Réinitialiser la base source](#réinitialiser-la-base-source), puis relancez le DAG. |
| Un run manuel reste en « queued » | Normal : un run est déjà en cours (`max_active_runs=1`). Il démarre dès la fin du précédent. |
| Parsing dbt | `docker compose -f airflow/docker-compose.yaml exec airflow-worker dbt parse --project-dir /opt/airflow/walmart_dbt --profiles-dir /opt/airflow/walmart_dbt` |
