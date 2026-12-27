[Magasin](../../../README.md) / [airflow](../../README.md) / [monitoring](../README.md) / **runtime**

# Retrouver Order Pulse

Le générateur annonce le port réellement utilisé dans un fichier de découverte. Prometheus peut ainsi retrouver la cible quand le port habituel est occupé.

[![Allée 6 · Superviser — Port choisi → Fichier JSON → Cible découverte](../../../Docs/images/dossiers/visite-runtime.svg)](../../../README.md#6-superviser-la-plateforme)

<!-- visite:runtime -->

**[▶ Film · 1 min 24 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#runtime)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#runtime) · [Dossier suivant →](../exporters/README.md)

> **[Chapitre 4 · Les 42 $ disparus](../../../Docs/README.md#chapitre-4)** · Étape 4 sur 16
>
> Pour vérifier que la caisse est active, il faut retrouver son port. Order Pulse le publie au démarrage pour que la supervision puisse suivre la bonne instance.

### Une adresse qui peut changer

Order Pulse essaie le port 5050. Si ce port est occupé, il peut en utiliser un autre. Au démarrage, il inscrit sa cible dans un fichier JSON propre au poste.

<details>
<summary><b>La découverte automatique</b></summary>

Prometheus relit ce fichier toutes les cinq secondes. Une absence de données peut donc venir d’une cible périmée. Vérifiez le port publié avant de conclure que la caisse est arrêtée.

</details>

[Ouvrir `prometheus.yml`](../prometheus/prometheus.yml) · [Revenir au générateur](../../../Walmart%20Data%20Engineering/Walmart%20dataset/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Pourquoi le JSON manque-t-il dans un clone neuf ?</b></summary>

Le générateur produit le fichier au démarrage sur le poste courant. Les fichiers de configuration de Prometheus indiquent quel motif de nom rechercher et à quel intervalle.

[Consulter `prometheus.yml`](../prometheus/prometheus.yml)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Port d'Order Pulse](../../../Docs/images/dossiers/runtime.png)

</details>

Order Pulse utilise le port 5050, ou le suivant s'il est occupé. Au démarrage, il écrit le port choisi dans `generator-targets.json`, et Prometheus relit ce fichier toutes les 5 secondes.

Ce fichier est créé automatiquement. Il est propre à chaque poste et n'est pas commité : ne le modifiez pas à la main.

Si Order Pulse n'apparaît pas dans <http://127.0.0.1:9090/targets>, relancez-le : le fichier sera réécrit.

Le fichier reste en place quand Order Pulse se ferme. Il ne dit donc pas si l'application doit tourner : `session.json`, écrit par [session-alertes.ps1](../../../scripts/session-alertes.ps1), porte cette information, avec les pauses de notification. L'exporteur lit ce dossier en lecture seule.

Lecture du fichier : [prometheus](../prometheus)

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Le relevé des métriques](../prometheus/README.md)

<!-- histoire -->

## La suite du ticket

Pourquoi séparer l’exporteur du générateur de ventes ?

**[Suite · Des états aux métriques →](../exporters/README.md)**

[← Les sondes de disponibilité](../blackbox/README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-4) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
