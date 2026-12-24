[Projet](../../../README.md) / [airflow](../..) / [monitoring](..) / **blackbox**

# Sondes de disponibilité

![Sondes de disponibilité](../../../Docs/images/dossiers/blackbox.png)

[blackbox.yml](blackbox.yml) définit une sonde nommée `http_2xx`. Elle envoie une requête HTTP et attend une réponse valide en 5 secondes au plus.

| Service testé | Adresse interne |
|---|---|
| API Airflow | `airflow-apiserver:8080/api/v2/monitor/health` |
| Planificateur Airflow | `airflow-scheduler:8974/health` |
| Grafana | `grafana:3000/api/health` |
| Loki | `loki:3100/ready` |

La liste des services se trouve dans [prometheus.yml](../prometheus/prometheus.yml). L'alerte `WalmartEndpointUnavailable` se déclenche après 2 minutes d'échec.
