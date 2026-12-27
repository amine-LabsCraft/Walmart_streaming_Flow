[Magasin](../../../../../README.md) / [airflow](../../../../README.md) / [monitoring](../../../README.md) / [grafana](../../README.md) / [provisioning](../README.md) / **datasources**

# Deux sources pour Grafana

Le nom de la source guide le lecteur. Son identifiant relie les panneaux aux services Prometheus et Loki sur le réseau Docker.

[![Allée 6 · Superviser — Identifiant → Service Docker → Données du panneau](../../../../../Docs/images/dossiers/visite-datasources.svg)](../../../../../README.md#6-superviser-la-plateforme)

<!-- visite:datasources -->

**[▶ Film · 1 min 17 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#datasources)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#datasources) · [Dossier suivant →](../../README.md)

> **[Chapitre 4 · Les 42 $ disparus](../../../../../Docs/README.md#chapitre-4)** · Étape 14 sur 16
>
> La courbe vient de Prometheus. Le message de la tâche vient de Loki. Les deux sources permettent de relire le même intervalle.

### Choisir une connexion

Le fichier datasources.yml donne à chaque source un identifiant stable. Le panneau qui trace une durée appelle Prometheus. Celui qui présente les messages interroge Loki.

<details>
<summary><b>Qui ouvre la connexion ?</b></summary>

C’est le service Grafana qui utilise les noms internes du réseau Docker. Un nom valide depuis le conteneur peut être inconnu du navigateur installé sur le poste.

</details>

[Ouvrir `datasources.yml`](datasources.yml) · [Retrouver les séries numériques](../../../prometheus/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Où trouver le texte d’une erreur si une courbe chute ?</b></summary>

Choisissez Loki dans Explore et filtrez le service concerné. Prometheus, la source par défaut, donne la mesure et son horodatage. Le YAML déclare les deux connexions.

[Consulter `datasources.yml`](datasources.yml)

</details>

## Quel service interroger ?

| Besoin | UID | Adresse interne Docker |
|---|---|---|
| Courbe ou alerte | `prometheus` | `http://prometheus:9090` |
| Journaux d’un conteneur | `loki` | `http://loki:3100` |

Ces noms de services sont résolus depuis le conteneur Grafana. Le navigateur de l’utilisateur passe par Grafana.

---

[Plan des allées](../../../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Retrouver la ligne d’erreur](../../../loki/README.md)

<!-- histoire -->

## La suite du ticket

Le tableau existe mais ses courbes restent vides. Où commencer ?

**[Suite · Les écrans de supervision →](../../README.md)**

[← Le chargement des tableaux](../dashboards/README.md) · [Sommaire du chapitre](../../../../../Docs/README.md#chapitre-4) · [Racine](../../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../../Docs/films/README.md)

</details>

<!-- /histoire -->
