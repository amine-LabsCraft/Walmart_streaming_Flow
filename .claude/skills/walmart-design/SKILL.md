---
name: walmart-design
description: "Habiller les pages Walmart en bleu et jaune, positionner les visuels Power BI et utiliser les fonds SVG ou PNG du projet."
---

# Direction artistique et fabrication des pages

Utilise les fonds et pictogrammes du rapport à sept pages dans `powerbi/rapport/ressources/`. Respecte la palette et les règles de lisibilité du rapport.

Ouvre `assets/reference-accueil.png` pour la première page et `assets/reference-synthese.png` pour Ventes et lis `references/pages.md` dans ce dossier. Sur chaque page d’analyse, pose ces trois questions avant de choisir une étiquette. Quelle valeur doit être lue en premier ? À quoi la comparer ? Sur quoi cliquer pour vérifier son origine ? Place la réponse principale en haut à gauche, sa comparaison juste dessous et le détail exploitable sous les graphiques.

## Ressources à utiliser

- Le thème en service est `powerbi/rapport/ressources/Walmart-Canada.json`. Importe-le depuis le menu des thèmes. `assets/Walmart-Canada.json` est le point de départ de la palette. Le thème donne les valeurs par défaut. Contrôle ensuite les couleurs de chaque série et le contraste du texte dans Desktop.
- Canevas personnalisé **1440 × 810**. Chaque page a son fond dans `powerbi/rapport/ressources/` : `fond-accueil`, `fond-ventes`, `fond-ecarts`, `fond-magasins`, `fond-produits`, `fond-clients` et `fond-alertes`. Pose le PNG en **arrière-plan du canevas**, ajusté au cadre, transparence à 0 %. Évite le papier peint extérieur et les images flottantes qui interceptent les clics.
- Les SVG du même nom sont les originaux vectoriels. `powerbi/rapport/ressources/sources/` contient le programme qui les dessine. Les fichiers `fond-01` à `fond-06` de `assets/` sont les premiers dessins. Ils servent de référence de style et ne correspondent plus aux positions du rapport.
- **Ne colle jamais `reference-synthese.*` ni une maquette entière comme page Power BI.** Le navigateur, les boutons, les segments, les valeurs, les titres et les graphiques sont des objets natifs. L'illustration de référence indique la hiérarchie, le contraste et le rythme. Les tracés, points et libellés génériques disparaissent du livrable.
- Pour adapter un SVG, garde le viewBox et les marges, utilise des tracés simples, des traits de même épaisseur et des identifiants locaux uniques. Aucun script, `foreignObject`, police web ou lien réseau. Vérifie le rendu après insertion. Les icônes décoratives ne doivent pas entrer dans l'ordre de tabulation.

## Palette

| Usage | Choix |
|---|---|
| En-tête, total, légende forte | Bleu marine `#002B68` |
| Période choisie, valeur principale, magasin choisi | Bleu `#0054C8` |
| Période précédente, repère réseau | Bleu ardoise `#557397`, ligne en tirets ou barre adjacente |
| Élément actif et accent | Jaune `#FFC220`, texte marine, réservé à un élément à la fois dans la navigation |
| Titres, nombres, variation négative | Noir `#101820` en touches |
| Texte secondaire, canevas, surfaces | `#425D7B`, `#F0F5FB`, `#FFFFFF` |

Dans les écarts, associe signe, position par rapport à zéro et teinte. Bleu pour un montant positif et encre pour un montant négatif. Une hausse du taux de retour ne signifie pas une amélioration. Aucun texte jaune sur blanc, aucune ligne jaune isolée sur fond clair. Si le jaune marque un point de courbe, ajoute un contour marine. Pour les catégories nominales, réutilise les mêmes bleus par catégorie et des libellés explicites. Évite les palettes multicolores et les légendes qui nécessitent de distinguer dix nuances.

## Placement commun aux six pages d'analyse, en unités du canevas

Chaque quadruplet indique X, Y, largeur et hauteur. Ces positions viennent du rapport livré. Les fonds des visuels sont transparents, sans ombre ni cadre supplémentaire.

| Objet | Position ou règle |
|---|---|
| Navigateur de pages | `190,10,942,40`. Six entrées, d'Accueil à Clients et horaires. Texte blanc sur marine, sélection jaune à texte marine |
| Alertes | `1136,10,118,40`. Bouton avec cloche, jaune sur la page Alertes |
| Réinitialisation | `1268,10,148,40`. Rétablit la période du 13 juillet au 11 octobre 2026 et vide les autres segments, sans changer de page |
| Titre de page | `80,62,478,48`. Une ligne. Sur la fiche d'un magasin, le titre devient son nom |
| Période comparée | `82,99,476,24`. Phrase calculée, sous le titre |
| Période, Province, Canal, Catégorie | `570,66,280,62`, `866,66,180,62`, `1062,66,150,62`, `1228,66,188,62`. Période de type Entre sur la date simple. Autres segments déroulants |
| Indicateur principal | `44,146,196,90` et son complément `258,146,160,90`. Texte blanc sur la surface bleue |
| Autres indicateurs | `448,146,292,90`, `780,146,292,90`, `1112,146,290,90`. Écarts en a deux, Clients et horaires en a quatre |
| Corps | Les zones de chaque visuel sont dans `references/pages.md` |

## Finition

- Cartes natives séparées, sur une même ligne. Valeur forte de 24 à 28 pt, intitulé de 11 à 12 pt, comparaison de 10 à 11 pt. Titre de visuel de 13 à 14 pt. Étiquettes d'axes et de table d'au moins 10 pt. Aligne les valeurs sur une même ligne de base. Ne tasse pas les nombres pour combler un manque de place.
- Utilise les libellés de référence natifs des cartes pour les variations. Au besoin, groupe deux cartes transparentes. Formats français et espaces insécables, montants CAD, signes explicites et une décimale pour les taux. Réserve deux décimales aux prix et paniers. Affiche les unités abrégées seulement quand elles apportent une vraie économie de place. Montants exacts en infobulle.
- Privilégie des titres descriptifs courts et des sous-titres qui précisent le dénominateur ou la période. Une phrase de constat doit se recalculer avec les filtres. Supprime les titres « Somme de… », les sous-titres automatiques et les noms SQL visibles.
- Barres ancrées à zéro, courbes linéaires, grille fine, libellés horizontaux. Place les étiquettes sur les extrêmes utiles, évite le texte sur chaque point. Une matrice de chaleur a des valeurs lisibles sur ses cellules les plus foncées. Chauffe uniquement les cellules de données.
- Compare le rendu au modèle graphique en taille réelle puis à la taille de la fenêtre. Si une décoration ou un deuxième cadre attire davantage l'œil que le chiffre principal, retire l'élément superflu. La fidélité des valeurs et la lisibilité priment sur les coordonnées.
