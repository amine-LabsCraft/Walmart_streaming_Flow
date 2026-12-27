[Magasin](../../../../README.md) / [airflow](../../../README.md) / [monitoring](../../README.md) / [prometheus](../README.md) / **rules**

# Quand une alerte se déclenche

Les règles associent une expression à un problème précis. Certaines imposent que la condition reste vraie pendant plusieurs évaluations avant le déclenchement.

[![Allée 6 · Superviser — Condition → Durée requise → Alerte active](../../../../Docs/images/dossiers/visite-rules.svg)](../../../../README.md#6-superviser-la-plateforme)

<!-- visite:rules -->

**[▶ Film · 1 min 43 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#rules)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#rules) · [Dossier suivant →](../../alertmanager/README.md)

> **[Chapitre 4 · Les 42 $ disparus](../../../../Docs/README.md#chapitre-4)** · Étape 8 sur 16
>
> Un retard de 91 minutes ne déclenche pas immédiatement l’alerte. Le dépassement du seuil doit persister dix minutes. Et si une tâche avait simplement été relancée ?

### Trois familles d’alertes

Quatre règles suivent le générateur, huit le pipeline et six la plateforme. Le nombre de règles ne dit pas combien de notifications sont envoyées. Deux règles restent visibles uniquement à l’écran.

<details>
<summary><b>Quand prévenir ?</b></summary>

Supposons que la limite de retard soit franchie à 11 h 30. Si la règle exige dix minutes continues, une reprise à 11 h 35 peut éviter le déclenchement. Une persistance jusqu’à 11 h 40 mérite une alerte.

</details>

<details>
<summary><b>Interpréter le signal</b></summary>

Une alerte attire l’attention sur une condition mesurée. Elle ne fournit pas à elle seule la cause du problème. Pour expliquer ce qui s’est passé, il faut lire les événements autour de cette heure.

</details>

[Ouvrir `pipeline-alerts.yml`](pipeline-alerts.yml) · [Remonter à la mesure](../README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Le dernier succès du DAG date de 91 minutes. L’alerte est-elle forcément active ?</b></summary>

La condition de retard dépasse 90 minutes, puis doit rester vraie pendant 10 minutes. Pendant cette attente, la règle peut encore être en état pending.

[Consulter `pipeline-alerts.yml`](pipeline-alerts.yml)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Règles d'alerte](../../../../Docs/images/dossiers/rules.png)

</details>

| Alerte | Se déclenche quand |
|---|---|
| **[generator-alerts.yml](generator-alerts.yml)** | |
| `WalmartGeneratorUnavailable` | Order Pulse est déclaré attendu et ne répond plus depuis 2 minutes |
| `WalmartGeneratorStalled` | Il est actif, mais ne crée plus de commandes depuis 3 minutes |
| `WalmartGeneratorFailed` | La génération s'est arrêtée sur une erreur depuis 3 minutes |
| `WalmartGeneratorErrors` | Une inscription de client a échoué dans les 10 dernières minutes |
| **[pipeline-alerts.yml](pipeline-alerts.yml)** | |
| `WalmartSourceUnavailable` | La base source ne répond plus |
| `WalmartOrdersWithoutItems` | Une commande n'a aucune ligne |
| `WalmartPipelineFailed` | Le dernier run a échoué après toutes ses tentatives, ou a dépassé 55 minutes |
| `WalmartGoldRejected` | Les tests Gold ont refusé la dernière version |
| `WalmartGoldPublicationFailed` | La copie de la version testée a échoué (circuit facultatif) |
| `WalmartHourlyPipelineLate` | Le dernier succès remonte à plus de 90 minutes et cette condition persiste pendant 10 minutes, alors qu'Airflow fonctionnait |
| `WalmartSourceToGoldLag` | Le suivi Gold est actif et une modification vieille de 90 minutes manque dans Gold, pendant 10 minutes |
| `WalmartGoldOrderItemNull` | Une ligne Gold n'a pas d'identifiant |
| **[platform-alerts.yml](platform-alerts.yml)** | |
| `AirflowMetadataDatabaseUnavailable` | La base interne d'Airflow est arrêtée |
| `WalmartEndpointUnavailable` | L'interface ou le scheduler d'Airflow ne répond plus correctement |
| `WalmartExporterUnavailable` | L'exporteur est arrêté |
| `WalmartMonitoringIncomplete` | Grafana, Loki ou un autre outil de supervision ne répond plus depuis 5 minutes |
| `WalmartNotificationsPaused`, `WalmartEmailDeliveryFailed` | Jamais envoyées : elles retiennent les autres pendant une pause, ou signalent à l'écran un serveur SMTP en panne |

`WalmartSourceToGoldLag` et `WalmartGoldOrderItemNull` demandent que le suivi de Gold soit activé. Une génération arrêtée volontairement, une nuit d'arrêt ou un DAG en pause ne déclenchent rien.

Les alertes sont visibles sur <http://127.0.0.1:9090/alerts>. [Alertmanager](../../alertmanager/README.md) les regroupe et peut les envoyer par e-mail ; cet envoi est désactivé par défaut.

## Pourquoi ces seuils

Les essais couvrent 49 situations simulées. Les règles appliquées sont les suivantes.

| Règle | Avant | Maintenant | Raison |
|---|---|---|---|
| `WalmartGeneratorUnavailable` | Cible `DOWN` pendant 2 min | 3 min pour démarrer puis 2 min, si Order Pulse est déclaré attendu | Fermer le terminal 2 déclenchait l'alerte. À l'inverse, une application dont les mesures disparaissaient n'était pas signalée |
| `WalmartGeneratorStalled` | 1 min | 3 min | L'expression comparait des séries aux étiquettes différentes : elle ne se déclenchait jamais. Trois minutes laissent d'abord passer une panne de la source, qui l'explique |
| `WalmartGeneratorErrors` | Toute erreur, 5 min | Inscriptions seulement, 10 min | La première erreur était invisible, car Order Pulse ne publiait ce compteur qu'après elle : il part maintenant de zéro. Une erreur de commande arrête la génération et a sa propre alerte |
| `WalmartHourlyPipelineLate` | 90 min, puis 10 min | Mêmes durées, si le scheduler a répondu pendant 75 des 90 dernières minutes | Chaque reprise après une nuit d'arrêt était signalée comme un retard |
| `WalmartSourceToGoldLag` | Écart avec la dernière modification | Modification déjà vieille de 90 min | La première vente après une période calme était signalée comme un retard |
| `WalmartEndpointUnavailable` | 2 min, quatre services | 3 min, Airflow seulement | La panne de sa base interne passe avant ses effets. Grafana et Loki deviennent un avertissement |
| Source, base d'Airflow, exporteur | 2 min | 2 min, après les 5 premières minutes de Prometheus | Des conteneurs encore en démarrage étaient signalés en panne |

Une mesure perdue ne ferme plus une alerte : sa dernière valeur est gardée une heure.

---

[Plan des allées](../../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Quatre tableaux pour un diagnostic](../../grafana/dashboards/README.md)

<!-- histoire -->

## La suite du ticket

Un arrêt volontaire doit-il déclencher un e-mail ?

**[Suite · Qui prévenir, et quand se taire →](../../alertmanager/README.md)**

[← Le relevé des métriques](../README.md) · [Sommaire du chapitre](../../../../Docs/README.md#chapitre-4) · [Racine](../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../Docs/films/README.md)

</details>

<!-- /histoire -->
