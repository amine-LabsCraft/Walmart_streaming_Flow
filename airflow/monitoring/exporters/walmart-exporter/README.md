[Magasin](../../../../README.md) / [airflow](../../../README.md) / [monitoring](../../README.md) / [exporters](../README.md) / **walmart-exporter**

# Le thermomètre du pipeline

Le service mesure séparément l’état de la source, des exécutions et de la table de faits. Il réutilise les résultats récents pour limiter les requêtes.

[![Allée 6 · Superviser — Lecture → Cache → Métriques](../../../../Docs/images/dossiers/visite-exporteur.svg)](../../../../README.md#6-superviser-la-plateforme)

<!-- visite:exporteur -->

**[▶ Film · 1 min 42 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#exporteur)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#exporteur) · [Dossier suivant →](../../prometheus/README.md)

> **[Chapitre 4 · Les 42 $ disparus](../../../../Docs/README.md#chapitre-4)** · Étape 6 sur 16
>
> Une même valeur de Gold peut rester affichée pendant quinze minutes à cause du cache. Deux relevés identiques ne suffisent donc pas à conclure que la livraison est bloquée.

### Le programme et son exécution

Le fichier app.py réalise les lectures et publie les mesures. Le fichier de dépendances précise les bibliothèques requises. Le Dockerfile prépare le conteneur qui exécutera ce service.

<details>
<summary><b>Lire les familles de valeurs</b></summary>

Les mesures de la source couvrent les commandes et les anomalies. Celles d’Airflow décrivent les exécutions. Le suivi facultatif de Gold donne des indications sur la dernière publication.

</details>

<details>
<summary><b>La durée du cache</b></summary>

Une collecte peut récupérer une valeur déjà calculée. Si le cache de Gold dure quinze minutes, deux relevés séparés de trente secondes peuvent être identiques alors que le calcul avance.

</details>

[Ouvrir `app.py`](app.py) · [Voir quelles alertes dépendent de Gold](../../prometheus/rules/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Prometheus interroge le service toutes les 15 secondes. Gold est-il lu à chaque fois ?</b></summary>

La lecture Gold est facultative. Lorsqu’elle est active, le résultat est mis en cache plus longtemps que celui des contrôles locaux. Plusieurs collectes peuvent donc afficher la même valeur.

[Consulter `app.py`](app.py)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Exporteur Walmart](../../../../Docs/images/dossiers/walmart-exporter.png)

</details>

Ce petit service Python transforme l'état du pipeline en métriques pour Prometheus. Toutes ses lectures sont en lecture seule.

| Fichier | Rôle |
|---|---|
| [app.py](app.py) | Lit les données et publie les métriques |
| [Dockerfile](Dockerfile) | Image Python 3.12, sans droits administrateur |
| `requirements.txt` | Dépendances |

## Métriques

| Préfixe | Exemples |
|---|---|
| `walmart_source_` | Nombre de commandes, dernière modification, commandes sans ligne |
| `walmart_airflow_` | Dernier succès, dernier échec, tâches en échec définitif, tentatives échouées en 24 heures, DAG en pause |
| `walmart_gold_` | Nombre de lignes, dernière mise à jour, clés vides |
| `walmart_session_`, `walmart_notifications_` | Order Pulse attendu ou non, pause des notifications |

Une valeur qui n'a pas pu être mesurée est absente. Un zéro voudrait dire « aucune anomalie » et fermerait une alerte encore vraie.

Les résultats sont gardés en mémoire 30 secondes, ou 15 minutes pour Gold. Ce délai évite de garder le SQL Warehouse Databricks allumé en permanence.

Un Warehouse endormi met environ 15 secondes à répondre, alors que Prometheus abandonne un relevé après 10 secondes. La lecture de Gold se poursuit donc en arrière-plan : le relevé part avec les valeurs précédentes et les nouvelles arrivent au suivant.

Activation du suivi de Gold : [supervision](../..)

---

[Plan des allées](../../../../Docs/README.md#visiter-les-dossiers)

<!-- histoire -->

## La suite du ticket

La cible du générateur est UP. Produit-il des ventes ?

**[Suite · Le relevé des métriques →](../../prometheus/README.md)**

[← Des états aux métriques](../README.md) · [Sommaire du chapitre](../../../../Docs/README.md#chapitre-4) · [Racine](../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../Docs/films/README.md)

</details>

<!-- /histoire -->
