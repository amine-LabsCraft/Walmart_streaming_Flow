[Magasin](../../README.md) / [airflow](../README.md) / **monitoring**

# Le poste de surveillance

Une caisse peut fonctionner alors que le rapport prend du retard. Suivez séparément les ventes à la source, les tâches Airflow et la fraîcheur des tables.

[![Allée 6 · Superviser — Événements → Mesures et logs → Grafana](../../Docs/images/dossiers/visite-monitor.svg)](../../README.md#6-superviser-la-plateforme)

<!-- visite:monitor -->

**[▶ Film · 1 min 44 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#monitor)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#monitor) · [Dossier suivant →](blackbox/README.md)

> **[Chapitre 4 · Les 42 $ disparus](../../Docs/README.md#chapitre-4)** · Étape 2 sur 16
>
> Deux explications restent possibles. Le pipeline a pu prendre du retard, ou la commande a réellement changé. Les écrans de supervision permettent de commencer l’enquête.

### Un diagnostic en trois questions

La caisse écrit-elle encore des ventes ? Le lot horaire est-il terminé ? À quand remonte la dernière donnée publiée ? Ces trois questions séparent la disponibilité du magasin, le travail du pipeline et la fraîcheur du résultat.

<details>
<summary><b>Les compteurs et les messages</b></summary>

Prometheus enregistre les valeurs au fil du temps. Loki rassemble les journaux. Grafana les montre sur une période commune. On peut ainsi passer d’une courbe anormale à l’événement qui l’explique.

</details>

<details>
<summary><b>L’ordre de l’enquête</b></summary>

Commencez par une sonde, puis examinez les métriques et les alertes. Enfin, lisez le journal de la tâche concernée. La supervision s’observe ici en lecture seule.

</details>

<details>
<summary>Explorer les 8 sous-dossiers</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [blackbox](blackbox/README.md) | Les sondes de disponibilité |
| [runtime](runtime/README.md) | Retrouver Order Pulse |
| [exporters](exporters/README.md) | Des états aux métriques |
| [prometheus](prometheus/README.md) | Le relevé des métriques |
| [alertmanager](alertmanager/README.md) | Qui prévenir, et quand se taire |
| [alloy](alloy/README.md) | Les deux circuits d’Alloy |
| [loki](loki/README.md) | Retrouver la ligne d’erreur |
| [grafana](grafana/README.md) | Les écrans de supervision |

</details>

[Ouvrir `docker-compose.monitoring.yml`](docker-compose.monitoring.yml) · [Comprendre les seuils d’alerte](prometheus/rules/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Un panneau Gold est vide. Les ventes ont-elles disparu ?</b></summary>

Vérifiez d’abord si la collecte Gold est activée. Elle est facultative car la lecture peut démarrer le SQL Warehouse. Comparez ensuite la dernière vente à la source et le dernier succès Airflow.

[Consulter `docker-compose.monitoring.yml`](docker-compose.monitoring.yml)

</details>

<details>
<summary><b>Localiser le premier signal en cas de retard</b></summary>

![Les quatre écrans et les dix-huit règles techniques](../../Docs/images/accueil/poste.svg)

Si la source reçoit des ventes, passez à l’écran du pipeline pour retrouver le dernier succès. L’écran de fraîcheur aide ensuite à mesurer le décalage avec Gold, lorsque son suivi est actif.

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Supervision](../../Docs/images/dossiers/monitoring.png)

</details>

Cette partie facultative montre si les ventes arrivent, si le pipeline réussit et si les données sont à jour. Elle lit les autres composants sans les modifier.

## Contenu

[18 règles techniques](prometheus/rules/README.md) · [Gérer la session](../../scripts/README.md) · [Distinguer les alertes commerciales](../../Docs/ALERTES_MAGASINS.md)

| Dossier | Rôle |
|---|---|
| [prometheus](prometheus) | Collecte les métriques et évalue les alertes |
| [alertmanager](alertmanager/README.md) | Regroupe les alertes et peut les envoyer par e-mail (désactivé par défaut) |
| [grafana](grafana) | Affiche les tableaux de bord |
| [loki](loki) | Conserve les journaux pendant 7 jours |
| [alloy](alloy) | Transmet les métriques d'Airflow, les journaux des conteneurs et ceux des tâches |
| [blackbox](blackbox) | Vérifie que les services répondent |
| [exporters](exporters/README.md) | Rôle des services de mesure |
| [walmart-exporter](exporters/walmart-exporter) | Mesure la source, le DAG et, sur option, Gold |
| [runtime](runtime) | Port d'Order Pulse et état déclaré de la session |

Deux services n'ont pas de dossier : `airflow-postgres-exporter`, pour la base interne d'Airflow, et `cadvisor`, pour les ressources des conteneurs. Ils sont définis dans [docker-compose.monitoring.yml](docker-compose.monitoring.yml).

## Voir une vente traverser la supervision

[Les quatre tableaux pendant une vente réelle](grafana/dashboards/README.md#quatre-vues-pendant-une-vente-réelle) · [Les délais mesurés, de PostgreSQL à Power BI](../../Docs/MONITORING.md#une-vente-suivie-de-bout-en-bout)

## Démarrer

Depuis la racine du projet :

```powershell
Copy-Item airflow/monitoring/.env.monitoring.example airflow/monitoring/.env.monitoring
```

Remplacez la valeur de `GRAFANA_ADMIN_PASSWORD` dans ce fichier, puis lancez :

```powershell
docker compose `
  --env-file airflow/.env `
  --env-file airflow/monitoring/.env.monitoring `
  -f airflow/docker-compose.yaml `
  -f airflow/monitoring/docker-compose.monitoring.yml `
  --profile observability `
  up -d --build
```

Grafana : <http://127.0.0.1:3000> · Prometheus : <http://127.0.0.1:9090> · Alertes : <http://127.0.0.1:9093> · Alloy : <http://127.0.0.1:12345>

## Si Prometheus ne trouve pas Order Pulse

Docker Desktop ne peut pas toujours joindre une application limitée à l'adresse locale. Lancez alors Order Pulse ainsi :

```powershell
$env:GENERATOR_BIND_HOST = "0.0.0.0"
uv run "Walmart Data Engineering/Walmart dataset/generator_web_app.py"
```

Gardez le pare-feu Windows actif et n'exposez pas ce port sur Internet.

## Surveiller Gold

Cette mesure est désactivée par défaut, car elle peut démarrer le SQL Warehouse Databricks, qui est facturé. Pour l'activer, dans `.env.monitoring` :

```dotenv
WALMART_DATABRICKS_METRICS_ENABLED=true
WALMART_GOLD_TABLE=walmart.gold.fact_orders
```

L'exporteur lance alors une seule requête de lecture, au plus toutes les 15 minutes.

Détails : [MONITORING.md](../../Docs/MONITORING.md)

---

[Plan des allées](../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Les écrans de supervision](grafana/README.md)

<!-- histoire -->

## La suite du ticket

Une sonde Grafana réussit. Le dernier DAG a-t-il réussi lui aussi ?

**[Suite · Les sondes de disponibilité →](blackbox/README.md)**

[← Les questions ponctuelles](../walmart_dbt/analyses/README.md) · [Sommaire du chapitre](../../Docs/README.md#chapitre-4) · [Racine](../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../Docs/films/README.md)

</details>

<!-- /histoire -->
