# Rapport V2 : ce qui a changé

La V2 garde les six pages, les données et le modèle de la première version. Chaque page donne maintenant une conclusion chiffrée, puis le détail qui permet de la vérifier. Ce document reprend les recommandations de l'audit de la première version et dit ce qui a été retenu, adapté ou ajouté.

Les chiffres cités portent sur la période d'ouverture du rapport, du 13 juillet au 11 octobre 2026, comparée aux 91 jours précédents. Les montants sont en dollars canadiens et **les données sont simulées**.

| À ouvrir | Contenu |
|---|---|
| [Version web](../Walmart_Streaming_Flow_V2.html) | Tout le rapport dans un seul fichier, navigable dans un navigateur |
| [Captures](captures/) | Les six pages, la fiche magasin et le classement par quantités |
| [Mesures DAX](mesures-v2.dax) | Les 96 mesures ajoutées, avec leur rôle |
| [Thème](Walmart-Canada-V2.json) et [ressources graphiques](ressources/) | Couleurs, polices, fonds et tuiles, avec le code qui les fabrique |
| [Code de la version web](site/) | Export des données, gabarit, style et script |

Le fichier `Walmart_Streaming_Flow_V2.pbix`, le projet PBIP et la sauvegarde de la première version restent sur le poste de travail, car ils contiennent l'adresse de l'espace Databricks.

## Ce que la V2 fait voir en premier

| Constat | Page |
|---|---|
| Toute la baisse vient du canal en ligne, qui perd 2 598 $ pendant que les ventes en magasin gagnent 356 $. | Écarts |
| Une seule semaine fait basculer le résultat : −4 264 $ du 5 au 11 octobre, contre +2 022 $ pour les douze autres réunies. | Ventes |
| Québec Lebourgneuf perd 4 748 $ dans une province qui en gagne 1 074. | Ventes |
| Toronto Stockyards et Trois-Rivières ont un CA proche avec des profils opposés : 133 commandes à 58,93 $ pour l'un, 93 à 80,92 $ pour l'autre. | Magasins |
| Trois téléviseurs font 12,2 % du CA net, soit 16 061 $. | Produits |
| 7 % des acheteurs, ceux qui ont commandé six fois ou plus, font 20 % du CA net. | Clients et horaires |

Dans le rapport, ces constats sont calculés par des mesures et changent avec les filtres.

## Page par page

### 01 · Accueil

| Avant | Après |
|---|---|
| <a href="../captures/01-accueil.png"><img src="../captures/01-accueil.png" alt="Accueil, première version" width="400"></a> | <a href="captures/01-accueil.png"><img src="captures/01-accueil.png" alt="Accueil, V2" width="400"></a> |

| Recommandation | Réponse |
|---|---|
| Mettre le sujet avant « Bienvenue » | Retenue. « Performance commerciale » devient le titre. Le réseau et la mention « Données simulées » passent dessous. |
| Poser une question par destination | Retenue, avec les cinq formulations de l'audit. |
| Unifier les cinq icônes | Retenue. Le jaune ne désigne plus que la page active. |
| Entourer le bouton survolé | Adaptée. La tuile entière passe en bleu et sa flèche avance. |
| *Ajout* | Une illustration redessinée pour le projet : un supercentre ouvert, avec ses rayons, ses caisses, son stationnement et son camion. |

### 02 · Ventes

| Avant | Après |
|---|---|
| <a href="../captures/02-ventes.png"><img src="../captures/02-ventes.png" alt="Ventes, première version" width="400"></a> | <a href="captures/02-ventes.png"><img src="captures/02-ventes.png" alt="Ventes, V2" width="400"></a> |

| Recommandation | Réponse |
|---|---|
| Réunir le CA, l'écart en dollars et le pourcentage | Retenue. La carte donne aussi le résultat de chaque canal. |
| Dater la période de comparaison | Retenue sur toutes les pages, sous le titre. La légende montre le trait plein et le trait pointillé. |
| Donner un titre exact au classement | Retenue. Si une hausse entre dans les cinq lignes, le titre devient « Magasins classés par variation de CA, en dollars ». |
| Ajouter la province et raccourcir les noms | Retenue, avec une barre d'écart et une courbe des semaines dans chaque ligne. |
| *Ajout* | Les écarts de chaque semaine sous la courbe, et le pourcentage à côté de l'écart de chaque province. |

### 03 · Écarts

| Avant | Après |
|---|---|
| <a href="../captures/03-ecarts.png"><img src="../captures/03-ecarts.png" alt="Écarts, première version" width="400"></a> | <a href="captures/03-ecarts.png"><img src="captures/03-ecarts.png" alt="Écarts, V2" width="400"></a> |

| Recommandation | Réponse |
|---|---|
| Parler de commandes et de panier au lieu de volume | Retenue. Le bandeau se lit comme une équation, avec les valeurs avant et après et la part de chaque effet. Si les deux effets s'opposent, il dit combien l'un compense de l'autre. |
| Ouvrir une branche de l'arbre | Adaptée. La branche ouverte est Canal puis Catégorie, car la baisse vient du canal en ligne. Les provinces sont déjà dans la matrice. |
| Réduire l'aide à une ligne | Retenue. |
| Ordonner la matrice comme l'arbre | Adaptée. Elle va de la plus forte baisse à la plus forte hausse, avec les totaux des deux côtés. |
| Comparer deux provinces dans une phrase | Retenue : « Électronique : Ontario −1 707 $, Québec +1 443 $ ». |
| *Ajout* | Les effets des commandes et du panier par canal et par catégorie. L'électronique perd des commandes, le canal en ligne perd du panier. |

### 04 · Magasins

| Avant | Après |
|---|---|
| <a href="../captures/04-magasins.png"><img src="../captures/04-magasins.png" alt="Magasins, première version" width="400"></a> | <a href="captures/04-magasins.png"><img src="captures/04-magasins.png" alt="Magasins, V2" width="400"></a> |
| <a href="../captures/04-magasins-fiche-trois-rivieres.png"><img src="../captures/04-magasins-fiche-trois-rivieres.png" alt="Fiche magasin, première version" width="400"></a> | <a href="captures/04-magasins-fiche-trois-rivieres.png"><img src="captures/04-magasins-fiche-trois-rivieres.png" alt="Fiche magasin, V2" width="400"></a> |

| Recommandation | Réponse |
|---|---|
| Nommer deux points du nuage | Adaptée, avec la solution de repli de l'audit : le sous-titre cite les deux magasins et suit les filtres. La version web les nomme sur le graphique. |
| Créer « Magasins en croissance » | Retenue : 14 sur 25, avec les gains et les pertes cumulés. |
| Renommer « CA net par province » | Adaptée. Ce total dépend surtout du nombre de magasins. La page compare le CA moyen par magasin, avec l'évolution de la province. |
| Réunir les deux vues dans un sélecteur | Retenue. « Réseau » et « Fiche magasin » gardent la même place dans les deux vues. |
| Fiche : dire ce que pèse le premier produit | Retenue. À Trois-Rivières, un téléviseur OLED fait 19,9 % du CA. |
| Fiche : écart au réseau | Retenue pour chaque catégorie, en points. |
| Expliquer un choix de magasin contradictoire | Retenue : « Cliquez sur « Effacer » pour continuer ». |

### 05 · Produits

| Avant | Après |
|---|---|
| <a href="../captures/05-produits.png"><img src="../captures/05-produits.png" alt="Produits, première version" width="400"></a> | <a href="captures/05-produits.png"><img src="captures/05-produits.png" alt="Produits par CA net, V2" width="400"></a> |
| | <a href="captures/05-produits-quantites.png"><img src="captures/05-produits-quantites.png" alt="Produits par quantité, V2" width="400"></a> |

| Recommandation | Réponse |
|---|---|
| Donner la première place au classement | Retenue. |
| Afficher les quantités et le prix moyen | Retenue, avec l'évolution du CA de chaque produit. |
| Choisir entre CA net et quantités | Retenue. Le tri, le titre et la phrase changent ensemble. |
| Raccourcir les libellés | Adaptée. La marque passe en premier et « 1 un. » disparaît. |
| Remplacer l'anneau par les marques | Retenue, avec huit marques. Les marques maison sont en bleu marine et portent la mention « maison ». Les produits frais sans marque sont exclus et le sous-titre donne leur montant. |
| Remplacer le ruban par une grille de rangs | Retenue. Avec une seule catégorie, la grille affiche son CA mensuel. |
| *Ajout* | Le dernier mois complet comparé au mois précédent. |

### 06 · Clients et horaires

| Avant | Après |
|---|---|
| <a href="../captures/06-clients-horaires.png"><img src="../captures/06-clients-horaires.png" alt="Clients et horaires, première version" width="400"></a> | <a href="captures/06-clients-horaires.png"><img src="captures/06-clients-horaires.png" alt="Clients et horaires, V2" width="400"></a> |

| Recommandation | Réponse |
|---|---|
| Dire ce que contient chaque case | Retenue : « Cumul sur 13 semaines », puis « samedi à 19 h (48 commandes, 3,7 par samedi) ». La moyenne est visible sans survol. |
| Masquer la colonne « N° » et alléger les zéros | Retenue. |
| Distinguer la première barre de fréquence | Retenue. |
| Expliquer les 61,3 % | Adaptée. « 566 sur 924 » est dans la carte. Le graphique dit ce que pèsent les acheteurs les plus fréquents. |
| Suivre la part mensuelle du canal en ligne | Retenue : 6,2 % en septembre 2026, au bout du trait. |
| Garder « Hors périmètre » pour les indicateurs web | Retenue. |
| *Ajout* | Les moments de la journée au-dessus des heures, les totaux et la comparaison des deux canaux. |

## Choix de conception

- **Une conclusion par graphique.** Le titre dit ce qui est mesuré, le sous-titre dit ce qu'il faut en retenir. Quand la comparaison est impossible, le sous-titre l'indique au lieu d'afficher zéro.
- **Un chiffre dominant différent sur chaque page.** Le CA net n'occupe plus la carte bleue que sur Ventes et sur la fiche magasin.
- **Des couleurs qui ont un sens.** Bleu pour une hausse, noir pour une baisse, jaune pour la page active. Les montants portent aussi un signe ou une flèche, pour se lire sans la couleur.
- **Une grille unique.** Navigation, titre, filtres, indicateurs et pied de page gardent la même place sur les cinq analyses. Les marges sont de 24 unités et les espaces de 16, sur un canevas de 1 440 × 810.
- **Des visuels natifs.** Les fonds dessinent les cadres. Tous les chiffres viennent de visuels Power BI qui réagissent aux filtres.

## Mesures ajoutées

Les 96 mesures sont rangées dans le dossier d'affichage V2 de la table `fact_orders`. Aucune table, colonne ou relation n'a été ajoutée ou modifiée.

| Dossier | Nombre | Rôle |
|---|---:|---|
| Commun | 4 | Périodes comparées et portée des graphiques mensuels |
| Ventes | 14 | Variations, résultat par canal, semaine décisive |
| Écarts | 7 | Part de chaque effet, phrases de la matrice et de l'arbre |
| Magasins | 13 | Croissance, concentration, comparaison de deux magasins |
| Fiche magasin | 13 | Rang, produit en tête, écart au réseau |
| Produits | 26 | Classements, marques, rangs mensuels |
| Clients et horaires | 19 | Pics, fréquence d'achat, canal en ligne |

Les 66 mesures de la première version sont toujours là. Neuf ne servent plus à aucun visuel : `CA autres marques`, `Fiche retours`, `Fiche évolution CA`, `Fiche évolution commandes`, `Fiche évolution panier`, `Mois couverts`, `Province du magasin`, `Titre plus faibles écarts` et `Total écart affiché`.

## Version web

[`Walmart_Streaming_Flow_V2.html`](../Walmart_Streaming_Flow_V2.html) reprend les six pages dans un fichier de 1,1 Mo. Il s'ouvre d'un double clic, sans Power BI, sans installation et sans connexion.

- **Partager.** Envoyer le fichier, dans une archive .zip si la messagerie bloque les pages HTML. Depuis GitHub, le télécharger d'abord : GitHub montre le code d'une page, pas la page.
- **Explorer.** Trois filtres (province, canal, catégorie), des graphiques cliquables, un tri sur la liste des magasins et un bouton « Tableau » pour lire les valeurs d'un graphique.
- **Retrouver une vue.** L'adresse garde la page et les filtres. Le bouton Retour du navigateur fonctionne.
- **Lire sur téléphone.** Les pages passent en une colonne. L'ouvrir dans un navigateur, car l'aperçu des messageries peut bloquer le script.

Les chiffres sont ceux du modèle. Un [script en lecture seule](site/exporter-donnees.ps1) a relevé les totaux avec les mesures du rapport pour 285 combinaisons de filtres. Le fichier ne contient ni commande individuelle ni information sur un client. La période est fixe et aucun filtre de date n'est proposé.

## Vérifications

| Contrôle | Résultat |
|---|---|
| Mesures sur 285 combinaisons de filtres : classements recalculés à part, gains et pertes, effets des commandes et du panier | Tout concorde avec les écarts affichés, après correction |
| Filtres, clics, onglets, remise à zéro et navigation dans Power BI | Testés à l'écran sur les pages modifiées |
| Fichier PBIX enregistré, fermé, puis ouvert dans une nouvelle fenêtre | Aucune invite, 162 mesures présentes, six pages affichées |
| Phrase de rang des 25 magasins, pour chaque canal, relue dans ce fichier rouvert | Les 75 phrases sont les mêmes dans la version web |
| Version web, 131 essais d'usage à la souris et au clavier | 131 réussis, aucune erreur et aucun appel à Internet |
| Version web, largeurs de 390 à 1 920 pixels | Aucune page qui déborde |

Le contrôle des 285 combinaisons a révélé cinq mesures à corriger. La plus gênante décalait d'une place le rang d'un magasin dans 18 cas sur 75, à cause d'arrondis. Les autres concernaient des accords au singulier et des magasins sans vente de référence.

## Limites connues

- Les listes affichent « All » quand Power BI Desktop est en anglais. Le mot suit la langue du logiciel.
- La remise à zéro rétablit les dates du 13 juillet au 11 octobre 2026.
- Dans Power BI, un magasin choisi dans la comparaison ne passe pas tout seul dans la fiche. La fiche reste vide tant qu'aucun magasin n'est choisi, pour ne pas lui attribuer les chiffres du réseau. Dans la version web, un clic sur le nom ouvre la fiche.
- Les branches ouvertes dans l'arbre ne reviennent pas à leur état de départ avec « Réinitialiser ».
- Le graphique de fréquence repose sur six mesures, une par barre.
- Le parcours au clavier a été testé dans la version web, pas dans Power BI.

## Refaire les fichiers

Les fonds et les tuiles, depuis `v2/ressources/sources` (Node.js et `playwright-core`) :

```powershell
$env:OUTILS = "<dossier node_modules>"; node generer.mjs
```

La version web, depuis `v2/site`, avec le rapport ouvert dans Power BI Desktop pour la première commande :

```powershell
.\exporter-donnees.ps1 -Sortie <dossier vide>
```

```powershell
node construire.mjs <dossier>
```

Sans argument, `node construire.mjs` reconstruit la page à partir de [`donnees.json`](site/donnees.json).
