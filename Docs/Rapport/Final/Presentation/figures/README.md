[Magasin](../../../../../README.md) / [Docs](../../../../README.md) / [Rapport](../../../README.md) / [Final](../../README.md) / [Presentation](../README.md) / **figures**

# Les visuels projetés

Les graphiques distinguent le temps d’une exécution, le coût de ses tâches et les heures d’achat. Une capture présente aussi la caisse Order Pulse.

[![Allée 8 · Démarrer — Durées → Graphiques → Projection](parcours.svg)](../../../../../README.md#démarrer)

<!-- visite:projection -->

**[▶ Film · 1 min 20 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#projection)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#projection) · [Dossier suivant →](../slides/README.md)

> **[Chapitre 8 · La dernière question du jury](../../../../README.md#chapitre-8)** · Étape 2 sur 4
>
> Une courbe de durée rappelle que le rapport peut être en retard sur la caisse. Mais cette fois, le traitement est terminé. Le montant initial est toujours inscrit sur le ticket.

### Deux durées à distinguer

Un graphique compare les exécutions entières. Un autre décompose le temps par tâche. Pour expliquer une livraison longue, repérez le passage concerné puis cherchez l’étape qui a consommé du temps.

<details>
<summary><b>L’heure du magasin</b></summary>

Le graphique des heures décrit les achats. La capture d’Order Pulse rappelle où ils apparaissent. Cette heure métier est différente de la durée du traitement informatique.

</details>

[Ouvrir `g-durees-taches.tex`](g-durees-taches.tex) · [Retrouver les figures du mémoire](../../Rapport/figures/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Quel dessin explique quelle tâche prend le plus de temps ?</b></summary>

Comparez les tâches dans g-durees-taches.tex. Le graphique des exécutions sert à comparer les passages complets du pipeline.

[Consulter `g-durees-taches.tex`](g-durees-taches.tex)

</details>

![Interface utilisée dans la démonstration](order-pulse.png)

<details>
<summary><b>Parcourir les fichiers du dossier</b></summary>

- [g-durees-runs.tex](g-durees-runs.tex)
- [g-durees-taches.tex](g-durees-taches.tex)
- [g-heures.tex](g-heures.tex)
- [order-pulse.png](order-pulse.png)
- [pbi-accueil.png](pbi-accueil.png)
- [pbi-alertes.png](pbi-alertes.png)
- [pbi-clients.png](pbi-clients.png)
- [pbi-ecarts.png](pbi-ecarts.png)
- [pbi-magasins.png](pbi-magasins.png)
- [pbi-produits.png](pbi-produits.png)
- [pbi-ventes.png](pbi-ventes.png)

</details>

## Lire les barres de durée

Dans [le graphique des exécutions](g-durees-runs.tex), trois passages longs atteignent 36,6, 30,5 et 28,3 minutes. Le passage de 27,7 minutes mérite aussi qu’on s’y arrête. La médiane porte sur les 14 exécutions sans reprise.

<details>
<summary><b>La barre la plus longue représente-t-elle un échec ?</b></summary>

Les trois barres les plus longues correspondent à des succès après reprise automatique. L’exécution de 27,7 minutes a échoué. La hauteur indique le temps passé et la légende fournit le résultat.

</details>

---

[Plan des allées](../../../../README.md#visiter-les-dossiers)

<!-- histoire -->

## La suite du ticket

Où préparer un complément technique pour les questions du jury ?

**[Suite · Le récit de la démonstration →](../slides/README.md)**

[← La charte de projection](../theme/README.md) · [Sommaire du chapitre](../../../../README.md#chapitre-8) · [Racine](../../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../films/README.md)

</details>

<!-- /histoire -->
