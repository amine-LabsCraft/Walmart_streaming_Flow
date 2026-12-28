# Plan des sept pages livrées

Ce plan décrit le rapport enregistré dans `powerbi/rapport/projet/`. Les zones sont données dans l'ordre X, Y, largeur, hauteur, sur un canevas de 1440 × 810. Si tu déplaces un visuel dans Desktop, mets ce plan à jour.

Le navigateur, Alertes, Réinitialiser, le titre et les segments sont communs aux six analyses. Leurs positions sont dans le `SKILL.md` du dossier parent. Garde les noms d'onglets, car les boutons les utilisent.

## 1 • Accueil

**Performance commerciale** : orienter un visiteur vers la bonne analyse en un clic. Aucun segment ni indicateur de vente.

| Zone | Contenu |
|---|---|
| 46,132,400,48 et 45,170,640,170 | « Bienvenue », puis le titre de la page |
| 48,342,560,34 | Réseau, nombre de supercentres, données simulées |
| 48,378,720,30 | Actualisation du modèle et dernière commande, lues dans le modèle |
| 1212,12,204,40 | **Comment actualiser ?** Ouvre le panneau 948,62,468,442 : trois dates et trois étapes |
| 1160,464,232,32 | **Voir les ventes récentes** : page Ventes, du 12 octobre au 31 décembre 2026 |
| 48,510 · 320,510 · 592,510 · 864,510 · 1136,510 (256 × 212) | Tuiles Ventes, Écarts, Magasins, Produits, Clients et horaires |
| 48,738,1344,48 | Bandeau Alertes magasins |

En mode édition, teste les boutons par Ctrl+clic. Depuis chaque analyse, Accueil ramène ici. Enregistre le rapport ouvert sur cette page.

## 2 • Ventes

**Performance du réseau** : repérer la variation du CA net et le premier magasin à examiner.

Bandeau : CA net avec sa part en magasin et en ligne, commandes payées, panier moyen, taux de retour en valeur.

| Zone | Visuel |
|---|---|
| 38,268,788,278 | **CA net par semaine et écart avec la période précédente** : deux courbes et une barre d'écart par semaine |
| 870,268,532,278 | **Écart de CA par province** : barres horizontales autour de zéro |
| 38,575,1364,206 | **Les cinq plus fortes baisses de CA par magasin** : table avec barres et petite courbe par semaine |

L'extraction depuis la table mène au bon magasin. Un petit nombre de commandes ne devient pas une alerte.

## 3 • Écarts

**Origine de la variation du CA** : séparer le nombre de commandes et le panier moyen avant de chercher le segment concerné.

Bandeau : variation du CA net avec les deux périodes, effet du nombre de commandes (504,146,404,90), effet du panier moyen (986,146,410,90). Les effets restent signés et leur somme donne la variation.

| Zone | Visuel |
|---|---|
| 38,268,304,214 | Les deux effets, par canal |
| 356,264,434,218 | Les deux effets, par catégorie |
| 830,268,574,512 | **Où se concentre la variation ?** Arbre de décomposition, ouvert sur le canal |
| 38,507,754,278 | **Variation par province et catégorie** : matrice, dégradé de bleu |

N'additionne pas les effets de différents magasins pour expliquer le réseau.

## 4 • Magasins

**Comparer, puis ouvrir une fiche** : distinguer le poids d'un magasin de son évolution.

La page porte deux groupes de visuels, « Comparatif » et « Détail ». Deux boutons (346,99,80,28 et 426,99,132,28) affichent l'un ou l'autre.

| Zone du comparatif | Visuel |
|---|---|
| Bandeau | Magasins en croissance, gains et pertes cumulés, CA net moyen, part des cinq premiers, taux de retour |
| 38,268,748,270 | **Commandes et panier moyen par magasin** : nuage de points, une bulle par magasin |
| 830,268,572,270 | **CA net moyen par magasin**, par province puis par magasin |
| 38,570,1364,201 | **Tous les magasins** : table triée par CA net, avec une petite courbe |

| Zone de la fiche | Visuel |
|---|---|
| 80,62,478,40 | Nom du magasin choisi |
| 806,68,392,58 et 1284,66,132,62 | Choix du magasin et du canal. Province et Catégorie disparaissent de la fiche |
| Bandeau | CA net, en magasin et en ligne, commandes payées, panier moyen, taux de retour |
| 38,268,748,270 | CA net par semaine |
| 830,268,572,270 | Poids des catégories dans les ventes, comparé au réseau |
| 38,570,646,210 | Commandes payées par heure locale |
| 720,570,682,201 | Les dix premiers produits du magasin |

Ne fige jamais le nombre de magasins dans un titre. Sans magasin choisi, la fiche n'affiche aucun chiffre du réseau. Après une extraction, elle montre le magasin demandé, même si un autre avait été consulté.

## 5 • Produits

**Produits et marques** : savoir si une catégorie pèse par la quantité ou par le prix.

Bandeau : part des dix premiers produits, articles vendus, prix moyen vendu, part des marques maison.

| Zone | Visuel |
|---|---|
| 38,262,864,290 | **Les dix premiers produits**. Deux tables superposées, par CA net ou par quantité, avec les boutons 712,264,82,28 et 796,264,106,28 |
| 946,262,456,290 | **Les huit premières marques par CA net** : marques maison en bleu marine |
| 38,580,868,200 | **Rang mensuel des catégories**, mois complets seulement |
| 946,580,456,200 | Dernier mois complet comparé au mois précédent |

Ne conclus ni à une rupture de stock ni à une rentabilité supérieure.

## 6 • Clients et horaires

**Fréquence et heures d'achat** : repérer les créneaux chargés et distinguer le web des magasins.

Bandeau : clients acheteurs, clients inscrits (448,146,192,90), clients récurrents (672,146,236,90), part du CA net en ligne (942,146,192,90), commandes en ligne annulées (1168,146,238,90).

| Zone | Visuel |
|---|---|
| 38,268,1364,280 | **Commandes payées par jour et heure locale** : matrice de 7 × 24, zéros visibles |
| 38,576,428,204 | **Acheteurs selon leur nombre de commandes** : de 1 à 6 ou plus |
| 510,576,452,204 | **Part du CA net en ligne, par mois**, hors filtre Période |
| 1006,576,405,204 | **En magasin et en ligne** : table des deux canaux |

La carte des inscrits compte les clients inscrits à la fin de la période. Elle reste vide pour un responsable limité à certains magasins.

## 7 • Alertes

**Choisir le magasin à examiner** : classer les magasins selon la baisse du CA net et le taux de retour.

Segments Période, Province et Canal. Le bouton des seuils (1234,91,178,29) ouvre le panneau 968,264,430,512, avec trois réglages à 30 %, 20 % et 5 %.

| Zone | Visuel |
|---|---|
| 44,146,270,90 | Baisses de CA cumulées |
| 376,146,250,62 et 376,214,236,10 | Magasins en alerte et barre de répartition |
| 642,139,770,102 | Trois tuiles qui filtrent : Critiques, À surveiller, Sans alerte |
| 736,266,184,32 | Choix entre « En alerte » et « Tous » |
| 25,332,910,416 | Liste des magasins, par priorité |
| 40,754,880,26 | Phrase de synthèse sous la liste |
| 970,266,432,510 | Magasin choisi : indicateurs, courbe, constat et bouton vers sa fiche |

Les deux seuils se cumulent sans compter un magasin deux fois. La règle complète est dans `Docs/ALERTES_MAGASINS.md`.
