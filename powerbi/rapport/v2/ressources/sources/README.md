[Magasin](../../../../../README.md) / [powerbi](../../../../README.md) / [rapport](../../../README.md) / [v2](../../README.md) / [ressources](../README.md) / **sources**

# La fabrication des illustrations

Les façades, les icônes et les tuiles de la V2 commencent par des formes dessinées en JavaScript. Les mêmes formes se retrouvent dans le décor de Power BI et dans le rapport web.

[![Allée 7 · Analyser — Formes → Dessin SVG → Export PNG](../../../../../Docs/images/dossiers/visite-atelier.svg)](../../../../../README.md#7-analyser-dans-power-bi)

<!-- visite:atelier -->

**[▶ Film · 1 min 33 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#atelier)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#atelier) · [Dossier suivant →](../../site/README.md)

> **[Chapitre 6 · Le chiffre à l’épreuve](../../../../../Docs/README.md#chapitre-6)** · Étape 6 sur 9
>
> Derrière la vitrine bleue, on retrouve le même dessin du magasin sur plusieurs supports. Mais comment faire voyager les chiffres avec ce dessin ?

### Un magasin fait de formes

Le dessin de la ville et la façade du supercentre sont composés de formes vectorielles. Un autre fichier fournit les icônes et les flèches. Une même illustration peut ainsi servir à plusieurs écrans.

<details>
<summary><b>Deux formats pour un décor</b></summary>

Le générateur assemble les formes, crée le dessin SVG puis enregistre une image PNG en haute résolution. Une fois posé dans Power BI, ce fond laisse les cartes et les graphiques afficher les résultats.

</details>

[Ouvrir `illustration.mjs`](illustration.mjs) · [Voir les fonds de la V2](../README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Le bâtiment change sur l’accueil. Faut-il revoir le calcul des ventes ?</b></summary>

La façade vient de la fonction `supercentre`. On peut en modifier les formes sans toucher aux mesures. Les rendus fixes et la page web doivent ensuite être reconstruits pour montrer la nouvelle version.

[Consulter `illustration.mjs`](illustration.mjs)

</details>

## Du dessin à la page

| Fichier | Que produit-il ? |
|---|---|
| [illustration.mjs](illustration.mjs) | La ville et la façade du magasin |
| [icones.mjs](icones.mjs) | Les symboles, la marque et les flèches |
| [generer.mjs](generer.mjs) | La composition des fonds et des tuiles, puis les versions SVG et PNG |

[![Fond d’accueil du rapport V2](../fond-accueil.svg)](../fond-accueil.svg)

Comparez le [dessin vectoriel](../fond-accueil.svg) et son [rendu PNG](../fond-accueil.png). Pour les fonds, le générateur double la résolution du PNG. Pour les tuiles, il la triple. Les formes restent ainsi nettes à la taille d’affichage prévue.

[Plan des allées](../../../../../Docs/README.md#visiter-les-dossiers) · [Retrouver la façade sur le site](../../site/README.md)

<!-- histoire -->

## La suite du ticket

La page web peut-elle retrouver le ticket individuel de Camille ?

**[Suite · Le rapport web hors ligne →](../../site/README.md)**

[← Les ressources visuelles de la V2](../README.md) · [Sommaire du chapitre](../../../../../Docs/README.md#chapitre-6) · [Racine](../../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../../Docs/films/README.md)

</details>

<!-- /histoire -->
