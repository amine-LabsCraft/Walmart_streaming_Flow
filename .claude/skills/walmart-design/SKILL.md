---
name: walmart-design
description: "Habiller les pages Walmart en bleu et jaune, positionner les visuels Power BI et utiliser les fonds SVG ou PNG du projet."
---

# Direction artistique et fabrication des pages

Utilise les fonds et pictogrammes du rapport à sept pages dans `powerbi/rapport/v2/ressources/`. Respecte la palette et les règles de lisibilité du rapport.

Ouvre `assets/reference-accueil.png` pour la première page et `assets/reference-synthese.png` pour Ventes et lis `references/pages.md` dans ce dossier. Sur chaque page d’analyse, pose ces trois questions avant de choisir une étiquette. Quelle valeur doit être lue en premier ? À quoi la comparer ? Sur quoi cliquer pour vérifier son origine ? Place la réponse principale en haut à gauche, sa comparaison juste dessous et le détail exploitable sous les graphiques.

## Ressources à utiliser

- Importe `assets/Walmart-Canada.json` depuis le menu des thèmes. Le thème donne les valeurs par défaut. Contrôle ensuite les couleurs de chaque série et le contraste du texte dans Desktop.
- Canevas personnalisé **1440 × 810**. Pour la page N, utilise son `assets/fond-0N.png` en **arrière-plan du canevas**, ajusté au cadre, transparence du fond à 0 %. Les fichiers sont en double résolution. Les coordonnées ci-dessous restent en 1440 × 810. Évite le papier peint extérieur et les images flottantes qui interceptent les clics.
- Les SVG du même nom sont les originaux vectoriels. Le premier contient le décor illustré et les cinq intitulés de l'accueil. Les cinq autres contiennent la signature, le pictogramme de page et les surfaces. Les copies de travail restent dans le dossier du rapport. Si le fond est indisponible, recrée ces surfaces par formes verrouillées à l’arrière-plan.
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

## Placement commun aux cinq pages d'analyse, en unités du canevas

Chaque quadruplet indique X, Y, largeur et hauteur. Règle les dimensions avant la position. Les fonds des visuels sont transparents, sans ombre ni cadre supplémentaire.

| Objet | Position ou règle |
|---|---|
| Navigateur de pages | `372,11,970,40`. Six entrées, texte blanc sur marine. Sélection jaune à texte marine. Vérifie « Clients et horaires » et réduis les marges internes si nécessaire |
| Réinitialisation | `1372,11,44,40`. Bouton natif avec icône blanche et infobulle « Rétablir la sélection initiale ». Utilise un signet testé qui restaure les segments sans changer de page. Sur Magasins, prévois un retour au comparatif |
| Titre de page | `80,72,475,52`. Segoe UI Semibold 19–21 pt. Une ligne. Dans le détail intégré à Magasins, adapte le titre à la sélection |
| Période, Province, Canal, Catégorie | `570,68,280,62`, `866,68,180,62`, `1062,68,150,62`, `1228,68,188,62`. Période de type Entre sur la date simple. Autres segments déroulants |
| Détail intégré à Magasins | Garde Période et Canal, mets Magasin en `866,68,340,62` et décale Canal en `1228,68,188,62`. Retire Province et Catégorie de la fiche, y compris toute synchronisation cachée |
| KPI principal | `44,142,315,96`. Texte blanc sur la surface bleue. Garde les motifs de droite dégagés |
| Autres KPI | `446,142,288,96`, `777,142,288,96`, `1109,142,288,96`. Page 3 uniquement, deux emplacements `446,142,450,96` et `943,142,450,96` |
| Corps | Les rectangles de `references/pages.md` indiquent les surfaces. Retire 12 à 16 unités à gauche et à droite et 8 à 12 en haut et en bas pour poser chaque visuel |
| Pied de page | `24,780,1392,26`. À gauche, période et devise. À droite, date de dernière commande du modèle. Ne la présente pas comme heure d'actualisation |

## Finition

- Quatre cartes natives séparées, trois sur la page 3. Valeur forte de 24 à 28 pt, intitulé de 11 à 12 pt, comparaison de 10 à 11 pt. Titre de visuel de 13 à 14 pt. Étiquettes d'axes et de table d'au moins 10 pt. Aligne les valeurs sur une même ligne de base. Ne tasse pas les nombres pour combler un manque de place.
- Utilise les libellés de référence natifs des cartes pour les variations. Au besoin, groupe deux cartes transparentes. Formats français et espaces insécables, montants CAD, signes explicites et une décimale pour les taux. Réserve deux décimales aux prix et paniers. Affiche les unités abrégées seulement quand elles apportent une vraie économie de place. Montants exacts en infobulle.
- Privilégie des titres descriptifs courts et des sous-titres qui précisent le dénominateur ou la période. Une phrase de constat doit se recalculer avec les filtres. Supprime les titres « Somme de… », les sous-titres automatiques et les noms SQL visibles.
- Barres ancrées à zéro, courbes linéaires, grille fine, libellés horizontaux. Place les étiquettes sur les extrêmes utiles, évite le texte sur chaque point. Une matrice de chaleur a des valeurs lisibles sur ses cellules les plus foncées. Chauffe uniquement les cellules de données.
- Compare le rendu au modèle graphique en taille réelle puis à la taille de la fenêtre. Si une décoration ou un deuxième cadre attire davantage l'œil que le chiffre principal, retire l'élément superflu. La fidélité des valeurs et la lisibilité priment sur les coordonnées.
