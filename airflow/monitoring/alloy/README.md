[Projet](../../../README.md) / [airflow](../..) / [monitoring](..) / **alloy**

# Collecteur Alloy

![Collecteur Alloy](../../../Docs/images/dossiers/alloy.png)

[config.alloy](config.alloy) décrit deux circuits indépendants.

| Circuit | Entrée | Sortie |
|---|---|---|
| Métriques | Airflow envoie ses mesures en OTLP | Prometheus |
| Journaux | Alloy lit les journaux des conteneurs Docker | Loki |

Chaque journal reçoit le nom du conteneur, le nom du service et le projet. Ces étiquettes servent à filtrer dans Grafana.

Interface : <http://127.0.0.1:12345>. Elle montre l'état de chaque étape.

Destinations : [prometheus](../prometheus) et [loki](../loki)
