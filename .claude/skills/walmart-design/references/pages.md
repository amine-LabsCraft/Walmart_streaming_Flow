# Plan des six pages retenues

Les zones sont données dans l'ordre X, Y, largeur, hauteur. Conserve les noms d'onglets pour la navigation. Si le modèle nomme un champ autrement, utilise l'équivalent vérifié.

## 1 • Accueil

**Bienvenue** — Orienter un visiteur vers la bonne analyse en un clic. Aucun segment ni carte chiffrée sur cette page. Utilise `fond-01.png` sur le canevas 1440 × 810. Le magasin illustré et les cinq tuiles ont déjà leurs libellés. Ne double pas les textes et ne dessine pas de bandeau supplémentaire.

Superpose **cinq boutons natifs vides**. Action activée, type « Navigation de page ». Fond entièrement transparent au repos, aucun texte visible, aucune icône, aucun contour au repos. Prévois un contour bleu de 2 unités au survol et une mise en évidence à l'appui. Règle le texte de remplacement et l'infobulle selon l'objectif. L'ensemble de chaque tuile doit être cliquable. Ordre de tabulation de gauche à droite.

| Destination | X, Y, largeur, hauteur | Objectif |
|---|---|---|
| Ventes | 48,522,256,212 | Suivre le chiffre d'affaires et le panier |
| Écarts | 320,522,256,212 | Expliquer les variations par volume et par panier |
| Magasins | 592,522,256,212 | Comparer les points de vente et consulter leur fiche |
| Produits | 864,522,256,212 | Analyser les meilleures ventes par produit et marque |
| Clients et horaires | 1136,522,256,212 | Comprendre la fréquence d'achat et les heures de pointe |

Dans Desktop en mode édition, teste par Ctrl+clic. Depuis chaque analyse, Accueil doit ramener ici. Ne crée aucune page supplémentaire pour les détails. Enregistre le rapport ouvert sur ce menu.

## 2 • Ventes

**Performance du réseau** — La direction doit pouvoir repérer la variation du chiffre d'affaires et le premier magasin à examiner.

Cartes dans l'ordre : CA net et écart relatif, commandes payées et variation, panier moyen et variation, taux de retour en valeur et montant retourné. En cas de filtre produit, adapte le libellé du panier selon le skill KPI.

| Surface | Composition |
|---|---|
| 24,260,844,268 | **CA net par semaine**. Courbes de CA net et CA net période précédente sur la même échelle. Utilise le début de semaine existant, à défaut le repli temporel du skill KPI. Infobulle avec les dates des deux périodes et l'écart en dollars |
| 884,260,532,268 | **Écart de CA par province**. Cascade native sur `dim_store[store_province]` et Écart CA. Total marine égal à la variation du périmètre sélectionné. Vérifie les libellés des petites provinces. Si les noms sont tronqués, préfère des barres horizontales divergentes |
| 24,544,1392,232 | **Les cinq plus faibles écarts de CA**. Table des magasins, CA net, écart en dollars avec barres centrées sur zéro, écart en %, commandes payées. Classe les écarts signés en dollars par ordre croissant, de la plus forte baisse à la plus forte hausse. Garde les cinq premières lignes sans total. Écarte les périodes non comparables. Si moins de cinq ou ex æquo, adapte le titre. Un écart positif peut figurer parmi les plus faibles |

L'extraction depuis la table doit mener au bon magasin sur la page 4. Ne transforme pas une petite base de commandes en alerte automatique.

## 3 • Écarts

**Origine de la variation du CA** — Séparer variation du nombre de commandes et variation de la dépense par commande avant de chercher dans quel segment apparaît l'écart.

Cartes : Écart CA et Écart CA %, Effet volume et Écart commandes %, Effet panier et Écart panier %. Indique « Décomposition comptable » en infobulle. Les effets restent signés.

| Surface | Composition |
|---|---|
| 24,260,1392,246 | **Où se concentre l'écart ?** Arbre de décomposition natif de l'Écart CA, ouvert sur la province. Niveaux explorables magasin, catégorie et canal. Si les montants négatifs sont peu lisibles, analyse le CA net et renomme le titre « Répartition du CA net » |
| 24,522,504,254 | **Contribution par catégorie**. Barres horizontales divergentes sur `dim_product[category_label]` et Écart CA, tri par valeur signée. Montants avant et après en infobulle |
| 544,522,872,254 | **Écart par catégorie et province**. Matrice de l'Écart CA. Cellules négatives gris bleuté, zéro blanc, positives bleues. Chiffres signés et texte contrasté. Retire les totaux redondants. Si les provinces prennent trop de place, garde le défilement horizontal plutôt que de masquer leur identité |

Le cumul des contributions par catégorie retrouve l'écart global sur les périodes couvertes. N'additionne pas les effets panier et volume de différents magasins pour expliquer le réseau.

## 4 • Magasins

**Comparaison des magasins** — Distinguer le poids d'un point de vente de son évolution et repérer des groupes de magasins comparables.

Cartes : CA net et variation, CA moyen par magasin avec ventes, panier moyen et variation, taux de retour en valeur et montant retourné.

| Surface | Composition |
|---|---|
| 24,260,764,286 | **Volume et panier par magasin**. Nuage de points. X commandes payées, Y panier moyen, taille CA net. Une bulle par identifiant de magasin, nom et province en infobulle. Ajoute les deux lignes de moyenne des points visibles, si disponibles et lisibles |
| 804,260,612,286 | **Poids des provinces et magasins**. Treemap hiérarchique, province puis magasin, surface CA net. Le nom et le montant priment sur la couleur. Affiche le détail au survol. Si la surface devient illisible, utilise un classement horizontal hiérarchique |
| 24,562,1392,214 | **Détail des magasins**. Table triée par CA net décroissant. Magasin, province, CA net, écart relatif, commandes payées, panier moyen et taux de retour. Colonnes numériques alignées à droite, en-têtes fixes, défilement et sélection d’un magasin |

Ne fige jamais le nombre de magasins dans le titre. Compare les écarts avec les volumes observés.

### Vue détaillée intégrée à la page 4

Conserve le fond 04 et les segments. Prépare deux groupes de visuels « Comparatif » et « Détail » dans le volet Sélection de cette même page. Deux signets locaux « Voir la fiche » et « Comparer » ne mémorisent que l'affichage des groupes sélectionnés, option Données désactivée. Place un bouton de bascule dans la zone du titre et raccourcis le titre si nécessaire. Le magasin se choisit par un segment local dans la vue détail ou par extraction depuis Ventes. Un échec de bascule ne doit pas bloquer le rapport. À défaut, garde sur Magasins la table et les visuels de comparaison avec filtrage par magasin.

**Détail du magasin** — Répondre à une sélection unique. Affiche le magasin et sa province dans le titre ou l'infobulle. Sans sélection unique, affiche « Choisissez un magasin » et masque les chiffres du réseau qui pourraient être attribués à tort à un magasin. Prévois le retour au comparatif et l'accès à l’accueil.

Cartes : CA net et variation, Écart CA en dollars et variation des commandes, panier moyen et variation, taux de retour en valeur et montant retourné.

| Surface | Composition |
|---|---|
| 24,260,764,286 | **Ventes du magasin**. Deux courbes au même grain et avec les mêmes couleurs que la page Ventes |
| 804,260,612,286 | **Poids des rayons dans les ventes**. Deux barres par catégorie, Part du CA et Part du CA réseau. Même période et canal. En infobulle, différence en points de pourcentage |
| 24,562,670,214 | **Commandes payées par heure locale**. Aires à partir de zéro sur les 24 heures, lecture chronologique |
| 710,562,706,214 | **Produits du magasin**. Table défilante des dix premiers par CA net, avec articles vendus et montant retourné. Choisir un produit actualise la courbe et les heures. Garde le comparatif de répartition par rayon indépendant de ce clic pour préserver ses dénominateurs |

Après extraction, affiche la bonne fiche même si un autre magasin avait été consulté. En cas de conflit du segment et du filtre d'extraction, donne la priorité à l'extraction et ajoute un moyen fiable de réinitialiser le segment. Si une navigation directe ne peut garantir une sélection unique, utilise des mesures d'affichage conditionnelles avec `HASONEVALUE(dim_store[store_id])`.

## 5 • Produits

**Ventes par produit et par marque** — Identifier si une catégorie pèse par sa quantité ou par le prix de ses articles.

Cartes : CA net et variation, articles vendus, prix moyen vendu pondéré, part du CA des marques maison.

| Surface | Composition |
|---|---|
| 24,260,920,228 | **Rang des catégories par mois**. Ruban natif par `dim_date[year_month]`, CA net et `category_label`. Même teinte par catégorie d'un mois à l'autre. Conserve une légende lisible. Si une seule catégorie est choisie, la valeur mensuelle reste informative |
| 960,260,456,228 | **Marques maison et autres marques**. Anneau à deux parts de CA avec étiquettes directes à partir des deux mesures de CA. Bleu et bleu clair. Si le visuel exige un champ de légende absent, utilise une barre empilée à 100 % des deux mesures |
| 24,504,1392,272 | **Produits en tête des ventes**. Dix premiers selon le CA net. Barres horizontales triées, nom du produit, montant, articles vendus et prix moyen en infobulle. Contrôle les homonymes par `product_id`. En cas de collision, passe à une table avec identifiant et barres de données |

Pour la tendance mensuelle, applique la règle des mois complets du skill KPI. Ne conclus ni à une rupture de stock ni à une rentabilité supérieure.

## 6 • Clients et horaires

**Fréquence et heures d’achat** — Rechercher les créneaux chargés et vérifier comment ils diffèrent entre le web et les magasins.

Cartes : clients acheteurs, clients récurrents % avec « 2 commandes payées ou plus », part en ligne du CA net, taux d'annulation en ligne. Montre « Hors périmètre » pour les deux indicateurs web si seul le magasin est sélectionné.

| Surface | Composition |
|---|---|
| 24,260,1392,274 | **Commandes payées par jour et heure locale**. Matrice 7 × 24. Jour de semaine en ligne et `dim_time[hour_label]` en colonne. Conserve les 24 heures et différencie zéro et absence de données. Pas de totaux. Dégradé monochrome, contraste adapté aux valeurs. Si le tri des jours manque, utilise `day_of_week` suivi du nom dans une disposition tabulaire ou un axe numérique avec légende « 1 = lundi » |
| 24,550,554,226 | **Fréquence d’achat**. Distribution des acheteurs en 1, 2, 3, 4, 5, 6+ commandes payées. Si les tranches n'existent pas, utilise les six mesures de fréquence du skill KPI dans un graphique en colonnes, ou une matrice de mesures en lignes avec barres de données |
| 594,550,822,226 | **CA en magasin et en ligne**. Aires empilées, X `year_month`, série `dim_order_profile[channel_label]`, CA net à partir de zéro. Reprends la même fenêtre de mois complets que sur la page Produits et le même code couleur par canal |

Le filtre Canal ne doit pas changer la part web en une tautologie. Le skill KPI donne le comportement attendu.
