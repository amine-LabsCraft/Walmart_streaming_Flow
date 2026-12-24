[Projet](../../../README.md) / [airflow](../..) / [monitoring](..) / **prometheus**

# Métriques avec Prometheus

![Métriques avec Prometheus](../../../Docs/images/dossiers/prometheus.png)

[prometheus.yml](prometheus.yml) liste les services à interroger toutes les 15 secondes.

| Tâche de collecte | Ce qu'elle mesure |
|---|---|
| `walmart-generator` | Order Pulse |
| `walmart-exporter` | Source, DAG et Gold |
| `airflow-postgres` | Base interne d'Airflow |
| `cadvisor` | Mémoire et processeur des conteneurs |
| `blackbox-http` | Disponibilité de 4 services |
| `prometheus`, `alloy`, `blackbox-exporter` | Les outils de supervision eux-mêmes |

Les métriques sont conservées 15 jours. Celles d'Airflow ne sont pas interrogées ici : [alloy](../alloy) les envoie.

Pour vérifier la collecte, ouvrez <http://127.0.0.1:9090/targets>. Chaque ligne doit indiquer `UP`.

Alertes : [rules](rules)
