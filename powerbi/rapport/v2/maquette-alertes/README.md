[Magasin](../../../../README.md) / [Power BI](../../../README.md) / [Rapport](../../README.md) / [V2](../README.md) / **maquette-alertes**

# Les alertes des magasins

Une baisse du chiffre d’affaires et un taux de retour élevé demandent des vérifications différentes. La page Alertes aide à décider quel magasin ouvrir et quel indicateur lire.

[![Allée 7 · Analyser — Seuil → Magasin → Explication](../../../../Docs/images/dossiers/visite-alertes.svg)](../../../../README.md#7-analyser-dans-power-bi)

Le raccourci ouvre directement la septième page du rapport V2.

<!-- visite:alertes -->

**[▶ Film · 2 min 07 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#alertes)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#alertes) · [Dossier suivant →](../captures/README.md)

**Les retours de Montréal** · 17 s · [Voir la scène](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/alertes.mp4) · [Écouter](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/alertes.mp3) · [Lire la transcription](../../../../Docs/films/README.md#alertes)

> **[Chapitre 6 · Le chiffre à l’épreuve](../../../../Docs/README.md#chapitre-6)** · Étape 8 sur 9
>
> La direction repère neuf magasins à examiner. Le ticket de Camille nous a appris à distinguer une vente et un retour. Ce réflexe explique aussi pourquoi un magasin en croissance peut figurer dans la liste.

### Choisir un magasin

Les seuils initiaux signalent quatre magasins dont le chiffre d’affaires recule de plus de 30 %. Cinq autres sont à surveiller. Pour chacun, vérifiez aussi le taux de retour.

<details>
<summary><b>Séparer volume et panier</b></summary>

À Québec Lebourgneuf, le recul atteint 4 748 dollars. La baisse du panier moyen en explique près de 3 519. L’effet du nombre de commandes représente le reste.

</details>

<details>
<summary><b>Comparer les périmètres</b></summary>

Le rapport web permet de choisir une province. Dans la copie privée du rapport, la sécurité au niveau des lignes limite les magasins accessibles. Pour vérifier la différence, effacez les filtres sous le rôle du magasin. Laval doit rester invisible.

</details>

[Ouvrir `Alertes.html`](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/v2/maquette-alertes/Alertes.html) · [Revenir au rapport web](../site/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Pourquoi Montréal Marché Central apparaît-il dans la liste malgré des ventes en hausse ?</b></summary>

Son CA progresse de 12,5 %, mais son taux de retour atteint 5,6 %. Cela suffit à dépasser le seuil de 5 %. Chaque magasin compte une seule fois, même si deux motifs sont présents.

[Consulter `Alertes.html`](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/v2/maquette-alertes/Alertes.html)

</details>

## Neuf alertes, deux questions

[![Priorités et motifs de la page Alertes](../captures/07-alertes.png)](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/v2/maquette-alertes/Alertes.html)

1. Ouvrez [la page Alertes du rapport](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/v2/maquette-alertes/Alertes.html) depuis une copie du dépôt. Les six autres pages et les fiches magasin sont dans le même fichier.
2. Sélectionnez **Québec**. Deux magasins sur sept apparaissent. Le premier connaît une baisse des ventes et le second dépasse le seuil de retours.
3. Dans **Seuils d’alerte**, passez la limite des retours de 5 à 6 %. Montréal Marché Central quitte la liste. Réinitialisez ensuite les seuils et la province.

Le HTML contient les agrégats des 25 magasins. Le [guide des alertes et des rôles](../../../../Docs/ALERTES_MAGASINS.md) explique les calculs. La [fiche de démonstration](../../sept-pages/DEMONSTRATION.md) donne les vérifications à refaire dans Power BI Desktop. Dans la page web, choisir une province ne protège aucune donnée.

[Parcourir les dossiers](../../../../Docs/README.md#visiter-les-dossiers) · [Les alertes du pipeline](../../../../airflow/monitoring/prometheus/rules/README.md)

<!-- histoire -->

## La suite du ticket

Pourquoi conserver deux images pour la page Magasins ?

**[Suite · Comparer les captures de la V2 →](../captures/README.md)**

[← Le rapport web hors ligne](../site/README.md) · [Sommaire du chapitre](../../../../Docs/README.md#chapitre-6) · [Racine](../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../Docs/films/README.md)

</details>

<!-- /histoire -->
