[Magasin](../../../README.md) / [airflow](../../README.md) / [monitoring](../README.md) / **prometheus**

# Le relevé des métriques

Prometheus conserve une série de valeurs datées pour chaque mesure. Les mêmes séries alimentent les graphiques et les conditions d’alerte.

[![Allée 6 · Superviser — Cibles → Séries temporelles → Règles](../../../Docs/images/dossiers/visite-prom.svg)](../../../README.md#6-superviser-la-plateforme)

<!-- visite:prom -->

**[▶ Film · 1 min 19 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#prom)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#prom) · [Dossier suivant →](rules/README.md)

> **[Chapitre 4 · Les 42 $ disparus](../../../Docs/README.md#chapitre-4)** · Étape 7 sur 16
>
> Les points de mesure s’accumulent toutes les quinze secondes. Pour juger le retard, cherchons le moment du dernier succès du DAG.

### Une courbe est une suite de relevés

La configuration définit les cibles interrogées toutes les quinze secondes. Le générateur, l’exporteur et les services techniques fournissent des observations différentes. Les étiquettes permettent de distinguer leur origine.

<details>
<summary><b>Choisir le bon intervalle</b></summary>

Un graphique sur cinq minutes peut masquer le dernier lot horaire. Élargissez la fenêtre pour voir le passage prévu à 11 h, son démarrage et le dernier succès connu.

</details>

<details>
<summary>Explorer le sous-dossier</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [rules](rules/README.md) | Quand une alerte se déclenche |

</details>

[Ouvrir `prometheus.yml`](prometheus.yml) · [Retrouver la cible du générateur](../runtime/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>La cible du générateur est UP. Produit-il des ventes ?</b></summary>

Cette valeur indique que la collecte répond. Vérifiez aussi le mode du générateur et l’ancienneté de sa dernière commande avant de conclure qu’il tourne.

[Consulter `prometheus.yml`](prometheus.yml)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Métriques avec Prometheus](../../../Docs/images/dossiers/prometheus.png)

</details>

[prometheus.yml](prometheus.yml) liste les services à interroger toutes les 15 secondes.

| Tâche de collecte | Ce qu'elle mesure |
|---|---|
| `walmart-generator` | Order Pulse |
| `walmart-exporter` | Source, DAG et Gold |
| `airflow-postgres` | Base interne d'Airflow |
| `cadvisor` | Mémoire et processeur des conteneurs |
| `blackbox-http` | Disponibilité de 4 services |
| `prometheus`, `alertmanager`, `alloy`, `blackbox-exporter` | Les outils de supervision eux-mêmes |

Les métriques sont conservées 15 jours. Celles d'Airflow ne sont pas interrogées ici : [alloy](../alloy) les envoie.

Pour vérifier la collecte, ouvrez <http://127.0.0.1:9090/targets>. Chaque ligne doit indiquer `UP`. `walmart-generator` est `DOWN` quand le terminal 2 est fermé : c'est normal.

Alertes : [rules](rules) · Envoi : [alertmanager](../alertmanager/README.md)

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers)

<!-- histoire -->

## La suite du ticket

Le dernier succès du DAG date de 91 minutes. L’alerte est-elle forcément active ?

**[Suite · Quand une alerte se déclenche →](rules/README.md)**

[← Le thermomètre du pipeline](../exporters/walmart-exporter/README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-4) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
