[Magasin](../../../../README.md) / [.claude](../../../README.md) / [skills](../../README.md) / [walmart-kpi](../README.md) / **references**

# Les formules du rapport

La bibliothèque DAX regroupe les formules candidates. Chaque calcul dépend des noms et types réellement présents dans le modèle de travail.

[![Allée 7 · Analyser — Champs → Mesure → Résultat filtré](parcours.svg)](../../../../README.md#7-analyser-dans-power-bi)

<!-- visite:calculs -->

**[▶ Film · 1 min 20 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#calculs)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#calculs) · [Dossier suivant →](../../walmart-design/README.md)

> **[Chapitre 5 · Ce que le rapport raconte](../../../../Docs/README.md#chapitre-5)** · Étape 6 sur 10
>
> Le montant net vaut déjà 0 $. Soustraire encore les 42 $ retournés produirait une perte fictive. Il faut montrer les deux montants séparément.

### Relier une formule au modèle

Les mesures DAX utilisent les colonnes du modèle dans le contexte choisi par le lecteur. Une somme de ventes nettes suit les filtres de date et de magasin. Le nombre de tickets demande un décompte distinct.

<details>
<summary><b>Contrôle mental</b></summary>

Le retour complet ramène le net de Camille à zéro. En retranchant encore 42 $ du net, on afficherait moins 42 $. Les montants retournés sont présentés séparément pour expliquer la variation.

</details>

[Ouvrir `mesures.dax`](mesures.dax) · [Comparer aux mesures retenues](../../../../powerbi/rapport/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Pourquoi deux mesures de commande ?</b></summary>

Les commandes passées incluent tous les statuts. Les commandes payées servent notamment au calcul du panier sur les ventes retenues.

[Consulter `mesures.dax`](mesures.dax)

</details>

---

[Plan des allées](../../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Les vérifications du rapport](../../walmart-controle/README.md)

<!-- histoire -->

## La suite du ticket

Où chercher la position des visuels ?

**[Suite · La direction graphique →](../../walmart-design/README.md)**

[← Les définitions commerciales](../README.md) · [Sommaire du chapitre](../../../../Docs/README.md#chapitre-5) · [Racine](../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../Docs/films/README.md)

</details>

<!-- /histoire -->
