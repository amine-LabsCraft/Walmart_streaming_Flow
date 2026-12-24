[Projet](../../../README.md) / [airflow](../..) / [monitoring](..) / **grafana**

# Grafana

![Grafana](../../../Docs/images/dossiers/grafana.png)

Grafana démarre avec ses sources de données et ses tableaux de bord déjà installés.

| Élément | Rôle |
|---|---|
| [dashboards](dashboards) | Les 4 tableaux de bord, en JSON |
| [datasources.yml](provisioning/datasources/datasources.yml) | Connexions à Prometheus et à Loki |
| [provider.yml](provisioning/dashboards/provider.yml) | Chargement des tableaux, relus toutes les 30 secondes |

Les tableaux ne sont pas modifiables depuis l'interface. Pour en changer un, modifiez son fichier JSON.

Interface : <http://127.0.0.1:3000>. Les identifiants viennent de `airflow/monitoring/.env.monitoring`.
