[Projet](../../README.md) / [airflow](..) / **monitoring**

# Supervision

![Supervision](../../Docs/images/dossiers/monitoring.png)

Cette partie facultative montre si les ventes arrivent, si le pipeline réussit et si les données sont à jour. Elle lit les autres composants sans les modifier.

## Contenu

| Dossier | Rôle |
|---|---|
| [prometheus](prometheus) | Collecte les métriques et évalue les alertes |
| [grafana](grafana) | Affiche les tableaux de bord |
| [loki](loki) | Conserve les journaux pendant 7 jours |
| [alloy](alloy) | Transmet les métriques d'Airflow et les journaux Docker |
| [blackbox](blackbox) | Vérifie que les services répondent |
| [walmart-exporter](exporters/walmart-exporter) | Mesure la source, le DAG et, sur option, Gold |
| [runtime](runtime) | Indique à Prometheus le port d'Order Pulse |

Deux services n'ont pas de dossier : `airflow-postgres-exporter`, pour la base interne d'Airflow, et `cadvisor`, pour les ressources des conteneurs. Ils sont définis dans [docker-compose.monitoring.yml](docker-compose.monitoring.yml).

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

Grafana : <http://127.0.0.1:3000> · Prometheus : <http://127.0.0.1:9090> · Alloy : <http://127.0.0.1:12345>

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
