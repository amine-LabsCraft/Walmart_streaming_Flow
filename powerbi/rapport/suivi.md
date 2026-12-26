# Suivi du rapport Walmart Streaming Flow, première version

État au 25/12/2026, 20 h 17 : **six pages construites, enregistrées et vérifiées**. La copie enregistrée a aussi été rouverte avec succès.

## Fichiers

| Fichier | Contenu |
|---|---|
| `Walmart_Streaming_Flow.pbix` | Copie de travail, enregistrée à 20 h 15, qui s'ouvre sur Accueil |
| `Walmart-Canada.json` | Thème importé dans le rapport |
| `mesures-ajoutees.dax` | Les 66 mesures ajoutées à `fact_orders` |
| `captures/` | Les six pages et la fiche du magasin de Trois-Rivières |

Aucune table, colonne ou relation n'a été modifiée. Les données sont celles chargées par Amine le 25/12/2026 à 12 h 49, sans actualisation depuis.

## Période de départ

Du 13/07/2026 au 11/10/2026, soit 13 semaines complètes, comparées aux 91 jours précédents (13/04 au 12/07/2026). Aucun filtre de province, de canal ou de catégorie. Montants en dollars canadiens. Les données vont du 16/10/2025 10:56 au 18/10/2026 07:27.

## État des pages

| Page | Contenu | État |
|---|---|---|
| Accueil | Cinq boutons natifs vers les analyses | Construite, enregistrée, vérifiée |
| Ventes | Quatre cartes, courbe hebdomadaire, écarts par province, cinq magasins en recul | Construite, enregistrée, vérifiée |
| Écarts | Effets volume et panier, arbre de décomposition, catégories, matrice catégorie × province | Construite, enregistrée, vérifiée |
| Magasins | Comparaison des 25 magasins et fiche détaillée sur la même page | Construite, enregistrée, vérifiée |
| Produits | Quatre cartes, rang mensuel, marques maison, dix produits en tête | Construite, enregistrée, vérifiée |
| Clients et horaires | Quatre cartes, matrice 7 jours × 24 heures, fréquence, canaux par mois | Construite, enregistrée, vérifiée |

## Valeurs lues à l'écran et témoins DAX

Période de départ, sans autre filtre, sauf la dernière ligne, limitée au magasin de Trois-Rivières.

| Indicateur | À l'écran | Témoin |
|---|---|---|
| CA net | 132 119 $ (−1,7 %) | 132 118,82 $ (−1,669 %) |
| Commandes payées | 2 343 (−1,0 %) | 2 343 contre 2 367 |
| Panier moyen | 56,39 $ | 56,389 $ |
| Taux de retour en valeur | 2,4 % (3 248 $) | 2,400 % (3 248,41 $) |
| Écart = volume + panier | −2 242 $ = −1 362 $ − 880 $ | −2 242,43 $ = −1 362,34 $ − 880,09 $ |
| CA moyen par magasin | 5 285 $ | 5 284,75 $ |
| Articles, prix moyen, marques maison | 10 606 · 12,46 $ · 19,1 % | 10 606 · 12,457 $ · 19,081 % |
| Clients acheteurs, récurrents | 924 · 61,3 % | 924 · 61,255 % |
| Part en ligne, annulation en ligne | 8,5 % · 6,1 % | 8,469 % · 6,148 % |
| Fiche Trois-Rivières : CA, panier, retours | 7 526 $ (+56,3 %) · 80,92 $ · 3,9 % | 7 525,80 $ (+56,255 %) · 80,923 $ · 3,856 % |

## Contrôles réellement faits

- **Calculs.** CA recalculé sans mesure sur les deux périodes. Les 25 magasins, les 54 cellules d'écart et les 168 créneaux horaires ont été comparés un par un. Autres sélections comparées à DAX : du 01/09 au 11/10/2026, Ontario, Québec × Épicerie, Québec × Vêtements, Nouvelle-Écosse × En ligne, puis chaque canal seul.
- **Filtres.** Segments synchronisés sur les cinq analyses, changement de période, filtres conjoints, clics croisés sur une province, une catégorie, un magasin et un produit, puis retour à l'état initial. Les graphiques mensuels ignorent Période mais suivent les autres filtres.
- **Sélection sans vente** (Alberta × En ligne × Électronique). Aucune erreur, tirets sur les cartes et message en pied de page.
- **Navigation.** Cinq boutons d'accueil, six destinations du navigateur, retour à l'accueil et réinitialisation depuis chaque analyse, bascule entre comparaison et fiche. Extraction de Ventes vers Ottawa Merivale, Winnipeg Kenaston et Sherbrooke, y compris quand un autre magasin était déjà choisi.
- **Rendu.** Sept captures comparées côte à côte, fond propre à chaque page, libellés d'axes à 10 points, nom de magasin le plus long, contraste de la matrice horaire, texte de remplacement sur les visuels, segments et boutons.
- **Fichier enregistré.** Archive saine, six pages visibles, ouverture sur Accueil, aucun visuel externe, 66 mesures identiques entre le modèle et le fichier `.dax`.
- **Réouverture, distincte de l'enregistrement.** La version de 20 h 04 a été ouverte dans une seconde fenêtre, sans invite ni actualisation. Les six pages, les valeurs, le filtre de canal, la réinitialisation et la bascule de la fiche y fonctionnent. Cette fenêtre a été fermée sans enregistrer. La version finale de 20 h 15 a exactement les mêmes définitions de pages. Les captures datent aussi de 20 h 04.

## Corrections faites pendant les contrôles

- Les libellés d'axes tombaient à 9 points à cause de l'option « Responsive ». Elle est désactivée dans le thème.
- Les semaines, mois et créneaux sans vente disparaissaient. Ils valent maintenant 0, et une sélection sans aucune vente reste vide.
- « Hors périmètre » n'apparaît que si le canal En magasin est seul choisi.
- Arbre d'Écarts : barres élargies et noms complets au survol.
- Fiche magasin : trois étiquettes « Réseau » sur six se masquaient. La valeur du réseau se lit maintenant au survol.
- Ordre clavier remis de la navigation au détail. Il commençait par la table du bas.

## Choix et limites

- **Dates fixes.** Le bouton ↶ ramène toujours au 13/07–11/10/2026. Après un nouveau chargement, il faudra mettre à jour les cinq signets « Rétablir ».
- L'extraction arrive sur la comparaison filtrée. Un clic sur « Voir la fiche » ouvre le détail. Si un autre magasin était choisi, un message invite à cliquer sur « Effacer ».
- Des barres remplacent la cascade de Ventes et le treemap de Magasins, pour garder tous les libellés lisibles.
- L'arbre d'Écarts montre trois branches à la fois, avec des flèches pour les suivantes.
- Dans Magasins, l'en-tête « Panier moyen » du tableau reste le même quand une catégorie est choisie, alors que la carte devient « Dépense par commande filtrée ».
- « All » dans les segments vient de la langue anglaise de Power BI Desktop. L'anneau écrit « 19,1% » sans espace.
- Sans aucune vente, le nuage de Magasins garde des axes de −1 à 1.
- Le volet Filtres est masqué pour les lecteurs. L'œil du volet permet de le réafficher.
- Le 17/10/2026 n'a aucune commande. Ce jour est hors de la période de départ.

## Non effectué

- Essai dans Power BI Service et affichage mobile : aucune publication ni version mobile demandée.
- Lecteur d'écran. Le parcours à la touche Tab a été essayé sur Ventes seulement, pour les quatre premiers éléments.
- Extraction vers un magasin dans la fenêtre rouverte. Elle a été rejouée ensuite dans la fenêtre principale.

## Suite

La deuxième version est décrite dans [Rapport V2 : ce qui a changé](v2/AMELIORATIONS.md). Les fichiers PBIX restent sur le poste de travail : ils contiennent l'adresse de l'espace Databricks et toutes les tables importées, avec des noms, courriels et salaires synthétiques.
