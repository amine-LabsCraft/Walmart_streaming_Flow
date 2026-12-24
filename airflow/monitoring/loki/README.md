[Projet](../../../README.md) / [airflow](../..) / [monitoring](..) / **loki**

# Journaux avec Loki

![Journaux avec Loki](../../../Docs/images/dossiers/loki.png)

[loki.yml](loki.yml) configure le stockage des journaux.

| Réglage | Valeur |
|---|---|
| Stockage | Disque local, dans un volume Docker |
| Conservation | 7 jours, puis suppression automatique |
| Accès | Interne à Docker, par Grafana |

## Exemple de recherche

Dans Grafana, ouvrez **Explore**, choisissez **Loki**, puis saisissez :

```text
{service="airflow-worker"} |= "ERROR"
```

Les journaux arrivent par [alloy](../alloy).
