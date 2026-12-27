[Magasin](../../../README.md) / [airflow](../../README.md) / [monitoring](../README.md) / **exporters**

# Des états aux métriques

L’exporteur du projet rassemble des mesures sur PostgreSQL, Airflow et, si cette lecture est activée, Gold. Prometheus vient les collecter.

[![Allée 6 · Superviser — Source et DAG → Exporteur → Prometheus](../../../Docs/images/dossiers/visite-exporteurs.svg)](../../../README.md#6-superviser-la-plateforme)

<!-- visite:exporteurs -->

**[▶ Film · 1 min 17 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#exporteurs)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#exporteurs) · [Dossier suivant →](walmart-exporter/README.md)

> **[Chapitre 4 · Les 42 $ disparus](../../../Docs/README.md#chapitre-4)** · Étape 5 sur 16
>
> La caisse peut fonctionner pendant qu’un traitement reste en attente. L’exporteur observe séparément la source, le DAG et, si le suivi est activé, Gold.

### Un intermédiaire de lecture

Un exporteur transforme des observations dispersées en séries de nombres faciles à collecter. Le dossier regroupe ce type de service. Son sous-dossier Walmart en contient l’implémentation.

<details>
<summary><b>Chaque mesure a une origine</b></summary>

Le nombre de commandes vient de la source. La date de fin d’un traitement vient d’Airflow. Comparer ces mesures permet de situer un ralentissement entre deux étapes.

</details>

<details>
<summary>Explorer le sous-dossier</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [walmart-exporter](walmart-exporter/README.md) | Le thermomètre du pipeline |

</details>

[Ouvrir `app.py`](walmart-exporter/app.py) · [Suivre la collecte](../prometheus/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Pourquoi séparer l’exporteur du générateur de ventes ?</b></summary>

Le processus qui produit les ventes peut s’arrêter. Le service de mesure peut encore interroger la base et comparer sa dernière modification au dernier passage Airflow.

[Consulter `app.py`](walmart-exporter/app.py)

</details>

**Dans ce dossier** · [Le thermomètre du pipeline](walmart-exporter/README.md)

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers)

<!-- histoire -->

## La suite du ticket

Prometheus interroge le service toutes les 15 secondes. Gold est-il lu à chaque fois ?

**[Suite · Le thermomètre du pipeline →](walmart-exporter/README.md)**

[← Retrouver Order Pulse](../runtime/README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-4) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
