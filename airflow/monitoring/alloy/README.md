[Magasin](../../../README.md) / [airflow](../../README.md) / [monitoring](../README.md) / **alloy**

# Les deux circuits d’Alloy

Le collecteur reçoit les métriques Airflow et lit les journaux Docker. Il envoie les séries numériques à Prometheus et les messages à Loki.

[![Allée 6 · Superviser — Airflow et Docker → Alloy → Deux destinations](../../../Docs/images/dossiers/visite-alloy.svg)](../../../README.md#6-superviser-la-plateforme)

<!-- visite:alloy -->

**[▶ Film · 1 min 19 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#alloy)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#alloy) · [Dossier suivant →](../loki/README.md)

> **[Chapitre 4 · Les 42 $ disparus](../../../Docs/README.md#chapitre-4)** · Étape 10 sur 16
>
> Les métriques indiquent quand chercher. Pour découvrir ce qu’une tâche a écrit pendant ce créneau, suivons le second circuit d’Alloy.

### Le trajet des nombres

Alloy reçoit des mesures émises par Airflow et les achemine vers Prometheus. Une durée d’exécution peut ainsi être comparée aux durées des autres lots.

<details>
<summary><b>Le trajet du texte</b></summary>

Alloy lit aussi les messages des conteneurs et leur associe des étiquettes. Le service Loki reçoit ces journaux. Une étiquette de service aide à retrouver la bonne exécution parmi de nombreuses lignes.

</details>

[Ouvrir `config.alloy`](config.alloy) · [Suivre les métriques](../prometheus/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Les courbes sont à jour mais le journal est vide. Quel circuit suivre ?</b></summary>

Commencez par la découverte des conteneurs et les étapes de transmission vers Loki. La présence de métriques ne suffit pas pour valider le chemin des journaux.

[Consulter `config.alloy`](config.alloy)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Collecteur Alloy](../../../Docs/images/dossiers/alloy.png)

</details>

[config.alloy](config.alloy) décrit deux circuits indépendants.

| Circuit | Entrée | Sortie |
|---|---|---|
| Métriques | Airflow envoie ses mesures en OTLP | Prometheus |
| Journaux | Alloy lit les journaux des conteneurs Docker | Loki |

Chaque journal reçoit le nom du conteneur, le nom du service et le projet. Ces étiquettes servent à filtrer dans Grafana.

Interface : <http://127.0.0.1:12345>. Elle montre l'état de chaque étape.

Destinations : [prometheus](../prometheus) et [loki](../loki)

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers)

<!-- histoire -->

## La suite du ticket

Une recherche sur un incident ancien ne donne rien. Est-ce suffisant pour écarter l’erreur ?

**[Suite · Retrouver la ligne d’erreur →](../loki/README.md)**

[← Qui prévenir, et quand se taire](../alertmanager/README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-4) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
