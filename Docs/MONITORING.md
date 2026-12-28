# Monitoring — Prometheus, Grafana, Loki

Démarrage complet de la plateforme : voir [RUNBOOK.md](RUNBOOK.md). Vue d'ensemble : [ARCHITECTURE.md](ARCHITECTURE.md).

## Objectif

La couche de monitoring observe le flux `Générateur → PostgreSQL local → Airflow → Databricks → dbt Gold → Power BI`. Elle est optionnelle : le pipeline principal reste exécutable avec son fichier Compose historique uniquement.

```mermaid
flowchart LR
    Generator["Générateur Flask"] --> Source["PostgreSQL local"]
    Source --> Airflow["Airflow horaire"]
    Airflow --> Lakehouse["Databricks Bronze / Silver"]
    Lakehouse --> Gold["dbt Gold"]
    Gold --> PowerBI["Power BI"]

    Generator -. métriques .-> Prometheus
    Source -. lecture seule .-> Exporter["Walmart Exporter"]
    Airflow -. OpenTelemetry .-> Alloy
    Airflow -. journaux des tâches .-> Alloy
    Gold -. agrégats optionnels .-> Exporter
    Exporter --> Prometheus
    Alloy --> Prometheus
    Alloy --> Loki
    Prometheus --> Grafana
    Loki --> Grafana
    Prometheus -- alertes --> Alertmanager
    Alertmanager -. "e-mails, si activés" .-> Destinataire
```

## Démarrage

Depuis la racine `Walmart Streaming Flow` :

```powershell
Copy-Item `
  airflow/monitoring/.env.monitoring.example `
  airflow/monitoring/.env.monitoring

docker compose `
  --env-file airflow/.env `
  --env-file airflow/monitoring/.env.monitoring `
  -f airflow/docker-compose.yaml `
  -f airflow/monitoring/docker-compose.monitoring.yml `
  --profile observability `
  up -d --build
```

Le démarrage historique reste inchangé :

```powershell
docker compose -f airflow/docker-compose.yaml up -d
```

L’exporter lit directement le conteneur `walmart-source-db` : aucune URL de
base source n’est à recopier dans `.env.monitoring`.

## Interfaces

| Service      |      Adresse            | Utilité                  |
|--------------|---------------------    |--------------------------|
| Grafana      | `http://127.0.0.1:3000` | Dashboards techniques    |
| Prometheus   | `http://127.0.0.1:9090` | Métriques et règles      |
| Alertmanager | `http://127.0.0.1:9093` | Alertes en cours         |
| Grafana Alloy| `http://127.0.0.1:12345`| État du collecteur OTEL  |
| Airflow      | `http://127.0.0.1:8080` | Orchestration existante  |

## Dashboards provisionnés

1. **Platform Overview** : disponibilité des services, mémoire des conteneurs et logs Docker.
2. **Airflow Pipeline** : dernier succès, runs en cours, tentatives échouées en 24 heures, durée des tâches et journaux d'Airflow et de dbt.
3. **Generator & Source** : mode, commandes, inscriptions, âge du dernier événement, articles moyens et volumes PostgreSQL. Sans commande récente, l'âge et la moyenne restent vides.
4. **Data Freshness & Quality** : fraîcheur technique basée sur les insertions/modifications, retard de traitement Source–Gold, dates métier futures, commandes orphelines et `order_item_id` nuls. Le panneau **Gold Monitoring** distingue un suivi désactivé d'une lecture en échec.

[Voir les quatre tableaux pendant une vente réelle](../airflow/monitoring/grafana/dashboards/README.md#quatre-vues-pendant-une-vente-réelle)

## Une vente suivie de bout en bout

Une commande de 96,95 $ a été créée dans Order Pulse le 28 décembre 2026. Les heures sont en UTC. Le délai part de son écriture dans PostgreSQL.

| Étape | Heure | Délai | Ce qui rythme l’étape |
|---|---|---:|---|
| Commande écrite dans PostgreSQL | 10:30:39 | 0 s | Le clic dans Order Pulse |
| Compteur relevé par Prometheus | 10:30:50 | 11 s | Un relevé toutes les 15 s |
| Commande visible dans Grafana | 10:31:09 | 30 s | Une page rafraîchie toutes les 10 s |
| Lignes copiées dans Bronze | 10:32:21 | 1 min 42 s | Un lot lancé à la main à 10:31:55 |
| Silver technique à jour | 10:34:01 | 3 min 22 s | L’attente de la tâche précédente |
| Silver métier à jour | 10:37:41 | 7 min 02 s | 106 contrôles avant cette étape |
| Lignes présentes dans Gold | 10:40:06 | 9 min 27 s | Les dimensions, puis les faits |
| Derniers contrôles réussis | 10:41:37 | 10 min 58 s | 153 contrôles au total |
| Chiffres à jour dans Power BI | 10:43:52 | 13 min 12 s | Une actualisation demandée à 10:43:39 |
| Gold relue par la supervision | 10:55:21 | 24 min 42 s | Une lecture de Gold toutes les 15 min au plus |

Le lot horaire ajoute l’attente du prochain départ, jusqu’à une heure. Power BI ne change jamais seul. Il faut lancer l’actualisation.

### Lire les deux mesures de fraîcheur

| Panneau | Calcul | Le 28 décembre |
|---|---|---|
| **Source Change Age** | Heure actuelle moins dernier changement de la source | 25 min à 10 h 56 : aucune vente depuis 10 h 30 |
| **Source → Gold Processing Lag** | Dernier changement de la source moins dernier lot Gold, jamais sous zéro | 0 s : le lot de 10 h 37 a suivi la vente |

Entre deux lectures de Gold, le tableau garde la valeur précédente. Il affichait encore 13,8 minutes de retard à 10 h 51, alors que la vente était déjà dans Gold. En cas de doute, comparez avec l’heure du dernier succès dans **Airflow Pipeline**.

L’exporteur lit Gold en arrière-plan. Si l’entrepôt met plus de deux secondes à se réveiller, le relevé rend les dernières valeurs connues. Les mesures de PostgreSQL et d’Airflow ne sont donc plus perdues pendant ce réveil.

## Procédure de travail quotidienne

```powershell
# 1. Terminal 1 : Airflow, la base source et l'observabilité
docker compose `
  --env-file airflow/.env `
  --env-file airflow/monitoring/.env.monitoring `
  -f airflow/docker-compose.yaml `
  -f airflow/monitoring/docker-compose.monitoring.yml `
  --profile observability `
  up -d

# 2. Terminal 2, si vous voulez de nouvelles commandes : Order Pulse
uv run "Walmart Data Engineering/Walmart dataset/generator_web_app.py"

# 3. Vérifier tous les conteneurs
docker compose `
  --env-file airflow/.env `
  --env-file airflow/monitoring/.env.monitoring `
  -f airflow/docker-compose.yaml `
  -f airflow/monitoring/docker-compose.monitoring.yml `
  --profile observability `
  ps
```

## Activer le contrôle Gold

Dans `airflow/monitoring/.env.monitoring` :

```dotenv
WALMART_DATABRICKS_METRICS_ENABLED=true
WALMART_GOLD_TABLE=walmart.gold.fact_orders
```

Puis :

```powershell
docker compose `
  --env-file airflow/.env `
  --env-file airflow/monitoring/.env.monitoring `
  -f airflow/docker-compose.yaml `
  -f airflow/monitoring/docker-compose.monitoring.yml `
  --profile observability `
  up -d walmart-exporter
```

Cette option utilise l’API Databricks Statement Execution avec une requête agrégée en lecture seule. Elle reste désactivée par défaut pour éviter de démarrer le SQL Warehouse uniquement pour le monitoring.

> **Coût** : le Gold n'est reconstruit qu'une fois par heure. L'exporter garde donc son résultat en cache pendant `WALMART_GOLD_CACHE_SECONDS` (900 s par défaut), contre 30 s pour les métriques locales. Avec un cache de 30 s, le SQL Warehouse recevait une requête toutes les 30 secondes et ne s'arrêtait jamais (facturation en continu). Ne descendez pas sous la durée d'arrêt automatique du warehouse.

## Alertes et e-mails

> **Une baisse du CA relève des [alertes magasins](ALERTES_MAGASINS.md).** Ces seuils sont calculés dans la restitution. Ils ne déclenchent aucun courriel d’exploitation.

Les [fichiers de règles](../airflow/monitoring/prometheus/rules/README.md) déclarent 18 conditions. Quatre concernent le générateur, huit le pipeline et six la plateforme. Parmi elles, neuf sont critiques, sept sont des avertissements et deux suivent la pause ou l’échec des notifications sans produire d’e-mail.

Prometheus évalue les règles. [Alertmanager](../airflow/monitoring/alertmanager/README.md) décide ensuite qui prévenir, à quel rythme, et quelles alertes retenir. Il démarre et s'arrête avec la supervision : aucun terminal, aucune tâche planifiée ne s'ajoute.

> Le circuit complet est testé sur ce PC, avec de vrais Prometheus et Alertmanager, une boîte aux lettres locale et une adresse fictive. **L'envoi réel est désactivé.** Il reste à raccorder un compte SMTP, puis à constater la réception.

### Ce qui déclenche une alerte

| Alerte | Se déclenche quand | Gravité |
|---|---|---|
| La base source ne répond plus | 2 minutes sans réponse de PostgreSQL | Critique |
| Des commandes n'ont aucune ligne | Au moins une, pendant 5 minutes | Critique |
| Le DAG a échoué après toutes ses tentatives | Une tâche en échec après 2 nouvelles tentatives, ou un run de plus de 55 minutes | Critique |
| Les tests refusent la dernière version de Gold | `gold_facts_tests` en échec final | Critique |
| La publication de Gold a échoué | `publish_gold` en échec final, si ce circuit est activé | Critique |
| La base interne d'Airflow ne répond plus | 2 minutes sans réponse | Critique |
| Airflow signale une panne | Interface ou scheduler sans réponse correcte pendant 3 minutes | Critique |
| Des lignes de Gold n'ont pas d'identifiant | Au moins une, pendant 5 minutes, si le suivi de Gold est activé | Critique |
| Les contrôles sont interrompus | L'exporter ne répond plus depuis 2 minutes | Critique |
| Le run horaire est en retard | Aucun succès depuis 90 minutes, pendant 10 minutes, alors qu'Airflow fonctionnait | Avertissement |
| Gold est en retard sur la base source | Une modification vieille de 90 minutes n'est pas dans Gold, si son suivi est activé | Avertissement |
| Order Pulse ne répond plus | 2 minutes sans réponse, **uniquement s'il est déclaré attendu** | Avertissement |
| La génération est active, mais ne crée plus de commandes | Deux intervalles manqués et 30 secondes, pendant 3 minutes | Avertissement |
| La génération s'est arrêtée sur une erreur | 3 minutes en erreur | Avertissement |
| Une inscription de client a échoué | Une erreur dans les 10 dernières minutes | Avertissement |
| Un outil de supervision ne répond plus | Grafana, Loki ou un exporter, pendant 5 minutes | Avertissement |

Les raisons des seuils sont dans [rules](../airflow/monitoring/prometheus/rules/README.md).

### Ce qui n'est pas une panne

| Situation | Comportement |
|---|---|
| Tout est éteint, ou la supervision n'est pas démarrée | Aucun processus, aucun e-mail |
| Plateforme sans Order Pulse | Normal. Le fichier de découverte peut être périmé : il ne prouve rien |
| Order Pulse ouvert, génération en pause | Normal |
| Nuit d'arrêt, PC en veille, premier run après la reprise | Le retard n'est compté que si le scheduler a répondu pendant 75 des 90 dernières minutes |
| Run coupé par un arrêt, ou échec d'une session précédente | Ignoré : le premier run de la session fait foi |
| Tâche que Airflow relance encore | Ignorée : seul l'échec final compte |
| DAG mis en pause dans Airflow | Aucun retard signalé |
| Première vente après une longue période calme | Gold n'est en retard que si cette vente a plus de 90 minutes |

### Dire ce qui est attendu

Par défaut, Order Pulse n'est pas attendu. Pour être prévenu s'il s'arrête pendant une session, déclarez-le. La déclaration finit seule :

```powershell
.\scripts\session-alertes.ps1                         # affiche l'état
.\scripts\session-alertes.ps1 Attendre -Minutes 240   # Order Pulse doit tourner pendant 4 heures
.\scripts\session-alertes.ps1 Liberer                 # il peut de nouveau rester fermé
.\scripts\session-alertes.ps1 Pause -Minutes 30       # aucun e-mail pendant une maintenance
.\scripts\session-alertes.ps1 Reprendre               # fin de la pause
```

Le script écrit `airflow/monitoring/runtime/session.json`, propre à ce poste, puis se termine. Une génération lancée est surveillée dans tous les cas : bloquée ou en erreur, elle est signalée même sans déclaration.

### Un incident, un message

- **Un seul destinataire.** Le projet écrit à une adresse, sans copie visible ou cachée. Une adresse en trop ou illisible bloque l'envoi. Le motif s'affiche sans l'adresse.
- **Une panne, une alerte.** Si la base source tombe, les échecs du DAG et d'Order Pulse qui en découlent sont retenus. Les alertes d'un même composant partagent un message.
- **Pas de répétition.** Un incident ouvert est rappelé toutes les 4 heures (`WALMART_ALERT_REPEAT_INTERVAL`). Un retour à la normale envoie un seul message, avec la durée. Si la panne revient ensuite, c'est un nouvel incident.
- **Pas de fausse résolution.** Une mesure perdue ne ferme pas une alerte : la dernière valeur connue est gardée une heure.

Les e-mails sont en HTML, avec une version texte identique. Ils contiennent des comptes et des durées, jamais une donnée client. Leurs liens s'ouvrent uniquement sur ce PC.

### Activer l'envoi

Il faut un compte qui accepte l'envoi SMTP par mot de passe. L'adresse du destinataire ne sert pas à choisir ce compte.

- **Gmail** : `smtp.gmail.com:587`, avec la validation en deux étapes et un [mot de passe d'application](https://support.google.com/accounts/answer/185833), jamais le mot de passe du compte.
- **Outlook.com** : les comptes personnels n'acceptent plus ce type de connexion depuis septembre 2024.
- **Établissement ou hébergeur** : demandez le serveur, le port et l'autorisation d'envoi.

1. Dans `airflow/monitoring/.env.alertes.local`, gardez `WALMART_ALERT_RECIPIENTS` et ajoutez les autres lignes de [.env.alertes.example](../airflow/monitoring/.env.alertes.example), avec vos valeurs et `WALMART_ALERT_EMAIL_ENABLED=true`.

2. Enregistrez le mot de passe dans son fichier. La saisie reste masquée :

```powershell
$motDePasse = Read-Host "Mot de passe d'application" -AsSecureString
[IO.File]::WriteAllText("$PWD\airflow\monitoring\alertmanager\secrets\smtp-password", [Net.NetworkCredential]::new('', $motDePasse).Password)
```

3. Contrôlez les réglages. La commande n'affiche aucune adresse et n'envoie rien :

```powershell
uv run airflow/monitoring/alertmanager/render_config.py --check --env-file airflow/monitoring/.env.alertes.local
```

4. Appliquez-les. Seuls ces deux conteneurs sont recréés, les volumes restent :

```powershell
docker compose `
  --env-file airflow/.env `
  --env-file airflow/monitoring/.env.monitoring `
  -f airflow/docker-compose.yaml `
  -f airflow/monitoring/docker-compose.monitoring.yml `
  --profile observability `
  up -d --force-recreate alertmanager-config alertmanager
```

Aux démarrages suivants, la commande habituelle suffit. Un réglage absent ou illisible désactive l'envoi, sans empêcher la plateforme de démarrer.

### Vérifier la réception réelle

Ce contrôle envoie de vrais messages : prévenez d'abord le destinataire. Il arrête Grafana, sans effet sur les données. Attendez que la supervision tourne depuis plus de cinq minutes.

1. Vérifiez la dernière ligne de préparation. Elle doit annoncer l'envoi activé et un destinataire sur un attendu :

```powershell
docker logs --tail 5 airflow-alertmanager-config-1
```

2. Arrêtez Grafana. Un message part après environ six minutes :

```powershell
docker stop airflow-grafana-1
```

3. Relancez-le. Le retour à la normale arrive dans les cinq à six minutes :

```powershell
docker start airflow-grafana-1
```

4. Demandez au destinataire de confirmer les deux messages, y compris dans les indésirables. Un message accepté par le serveur n'est pas une preuve de réception.

Si rien n'arrive, lisez le journal, qui reste sur ce PC : `docker logs --tail 50 airflow-alertmanager-1`.

### Désactiver l'envoi

Remettez `WALMART_ALERT_EMAIL_ENABLED=false`, puis relancez la commande de l'étape 4. Les alertes restent visibles sur <http://127.0.0.1:9093>. Pour couper aussi l'accès au compte, supprimez le mot de passe d'application chez le fournisseur.

### Limites

- **PC ou Docker arrêté** : personne n'est prévenu. Le circuit ne surveille que les sessions de travail, et aucun outil externe ne le surveille.
- **Livraison** : un message peut arriver deux fois si le PC s'arrête brutalement juste après l'envoi. Un arrêt normal garde la trace de ce qui est parti.
- **Serveur SMTP en panne** : Alertmanager insiste pendant 5 minutes, puis réessaie toutes les 5 minutes tant que l'incident dure. Un incident commencé et terminé pendant la panne du serveur n'est jamais annoncé.
- **Résolution** : pas de message de retour à la normale si l'incident se termine pendant une pause, ou pendant que la plateforme est arrêtée.
- **Pause** : elle agit en moins d'une minute. À la fin, les incidents encore ouverts partent dans les 5 minutes.
- **Heure** : elle est toujours suivie de son décalage UTC. Il vient des données de fuseau du conteneur, qui peuvent être plus anciennes que celles de Windows.
- **Fichiers privés** : le projet est dans OneDrive, donc `.env.alertes.local` et le mot de passe y sont copiés. `docker compose config` affiche aussi l'adresse : ne partagez pas sa sortie.

## Règles de sécurité et non-régression

- Grafana, Prometheus et Alertmanager sont liés à `127.0.0.1`.
- Les secrets restent dans les fichiers `.env` et dans `alertmanager/secrets`, ignorés par Git.
- L'adresse du destinataire n'entre que dans un conteneur sans réseau, qui prépare la configuration puis s'arrête.
- Le Walmart Exporter utilise uniquement des `SELECT`.
- Aucune dépendance Airflow ne pointe vers Grafana ou Prometheus.
- Une panne de l’observabilité ne change pas le statut du DAG métier.
- Aucun modèle dbt, test dbt ou schéma Gold n’est modifié.
- Les identifiants `order_id`, `customer_id`, `store_id` et `employee_id` ne deviennent jamais des labels Prometheus.

## Arrêter uniquement le monitoring

```powershell
docker compose `
  --env-file airflow/.env `
  --env-file airflow/monitoring/.env.monitoring `
  -f airflow/docker-compose.yaml `
  -f airflow/monitoring/docker-compose.monitoring.yml `
  stop grafana prometheus alloy loki blackbox-exporter `
       airflow-postgres-exporter cadvisor walmart-exporter alertmanager
```

Les volumes Prometheus, Alertmanager, Loki et Grafana restent conservés.

## Diagnostic rapide

```powershell
# Cibles Prometheus
Start-Process "http://127.0.0.1:9090/targets"

# Santé Grafana
Invoke-RestMethod "http://127.0.0.1:3000/api/health"

# Métriques du générateur
Invoke-WebRequest "http://127.0.0.1:5050/metrics"

# Logs d'un service de monitoring
docker compose `
  --env-file airflow/.env `
  --env-file airflow/monitoring/.env.monitoring `
  -f airflow/docker-compose.yaml `
  -f airflow/monitoring/docker-compose.monitoring.yml `
  logs --tail 100 walmart-exporter
```
