[Magasin](../../../../README.md) / [.claude](../../../README.md) / [skills](../../README.md) / [walmart-controle](../README.md) / **references**

# La requête témoin

La requête DAX rassemble des résultats agrégés pour comparer les ventes, les retours, les volumes et les acheteurs à une lecture du rapport.

[![Allée 4 · Contrôler — Même filtre → Deux calculs → Comparaison](parcours.svg)](../../../../README.md#4-contrôler-la-qualité)

<!-- visite:temoin -->

**[▶ Film · 1 min 14 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#temoin)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#temoin) · [Dossier suivant →](../../../../powerbi/rapport/mesures/README.md)

> **[Chapitre 6 · Le chiffre à l’épreuve](../../../../Docs/README.md#chapitre-6)** · Étape 2 sur 9
>
> Le calcul témoin repart des lignes. Pour notre panier intégralement retourné, les trois réponses attendues sont une commande distincte, 0 $ net et 42 $ retournés.

### Un calcul indépendant

La requête témoin calcule les valeurs attendues à partir des données filtrées. Pour Camille, additionnez les trois lignes nettes et dénombrez les numéros de commande différents.

<details>
<summary><b>Comparer avant d’arrondir</b></summary>

Un affichage en milliers peut cacher plusieurs dollars de différence. Conservez les valeurs complètes pendant le contrôle. L’arrondi vient après la comparaison.

</details>

[Ouvrir `temoin.dax`](temoin.dax) · [Consulter les formules de référence](../../walmart-kpi/references/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>La carte arrondie suffit-elle à contrôler le CA ?</b></summary>

Comparez les montants exacts avant formatage. Une différence de plusieurs dollars peut disparaître dans un affichage en milliers.

[Consulter `temoin.dax`](temoin.dax)

</details>

---

[Plan des allées](../../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Le rapport de travail](../../../../powerbi/rapport/README.md)

<!-- histoire -->

## La suite du ticket

Faut-il soustraire les retours du CA net ?

**[Suite · Les mesures du rapport →](../../../../powerbi/rapport/mesures/README.md)**

[← Les vérifications du rapport](../README.md) · [Sommaire du chapitre](../../../../Docs/README.md#chapitre-6) · [Racine](../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../Docs/films/README.md)

</details>

<!-- /histoire -->
