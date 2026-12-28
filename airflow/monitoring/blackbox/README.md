[Magasin](../../../README.md) / [airflow](../../README.md) / [monitoring](../README.md) / **blackbox**

# Les sondes de disponibilité

Une sonde appelle une adresse de santé depuis le réseau Docker. La réponse indique si le service est joignable depuis ce réseau.

[![Allée 6 · Superviser — Requête HTTP → Délai de 5 s → Résultat de sonde](../../../Docs/images/dossiers/visite-sonde.svg)](../../../README.md#6-superviser-la-plateforme)

<!-- visite:sonde -->

**[▶ Film · 1 min 18 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#sonde)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#sonde) · [Dossier suivant →](../runtime/README.md)

> **[Chapitre 4 · Les 42 $ disparus](../../../Docs/README.md#chapitre-4)** · Étape 3 sur 16
>
> Les interfaces répondent. Une sonde HTTP réussie dit seulement qu’un service répond à la requête. Il nous manque encore une preuve de traitement.

### Cinq secondes pour répondre

La configuration Blackbox envoie une requête aux adresses de santé des services. Une réponse HTTP de succès reçue à temps rend la sonde positive pour cette adresse.

<details>
<summary><b>Un test volontairement limité</b></summary>

Imaginez que le serveur Airflow réponde alors que la tâche de copie a échoué. La sonde reste verte. Pour statuer sur le ticket, cherchez le résultat du dernier lot.

</details>

[Ouvrir `blackbox.yml`](blackbox.yml) · [Comparer disponibilité et activité](../grafana/dashboards/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Une sonde Grafana réussit. Le dernier DAG a-t-il réussi lui aussi ?</b></summary>

La sonde vérifie la réponse du service. Pour le résultat du traitement, consultez le dernier succès du DAG et les journaux des tâches.

[Consulter `blackbox.yml`](blackbox.yml)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Sondes de disponibilité](../../../Docs/images/dossiers/blackbox.png)

</details>

[blackbox.yml](blackbox.yml) définit une sonde nommée `http_2xx`. Elle envoie une requête HTTP et attend une réponse valide en 5 secondes au plus. Airflow répond même quand son planificateur est arrêté : la sonde lit donc la réponse. Elle échoue si la base interne, le planificateur ou le processeur de DAG est déclaré `unhealthy`.

La plateforme n'a pas de service triggerer. Airflow déclare toujours `unhealthy` le dernier qu'il a connu : la sonde n'en tient pas compte.

| Service testé | Adresse interne |
|---|---|
| API Airflow | `airflow-apiserver:8080/api/v2/monitor/health` |
| Planificateur Airflow | `airflow-scheduler:8974/health` |
| Grafana | `grafana:3000/api/health` |
| Loki | `loki:3100/ready` |

La liste des services se trouve dans [prometheus.yml](../prometheus/prometheus.yml). L'alerte `WalmartEndpointUnavailable` se déclenche après 3 minutes d'échec d'Airflow, et `WalmartMonitoringIncomplete` après 5 minutes d'échec de Grafana ou de Loki.

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Quand une alerte se déclenche](../prometheus/rules/README.md)

<!-- histoire -->

## La suite du ticket

Pourquoi le JSON manque-t-il dans un clone neuf ?

**[Suite · Retrouver Order Pulse →](../runtime/README.md)**

[← Le poste de surveillance](../README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-4) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
