# Rapport V2 · Choix de conception

L’accueil donne accès à six analyses. Pour chaque page, une capture illustre les choix de présentation et les indicateurs qui les justifient.

Les chiffres cités portent sur la période d'ouverture du rapport, du 13 juillet au 11 octobre 2026, comparée aux 91 jours précédents. Les montants sont en dollars canadiens et **les données sont simulées**.

| À ouvrir | Contenu |
|---|---|
| [Version web](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow_V2.html) | Les sept pages dans un seul fichier, à ouvrir dans un navigateur |
| [PDF](../partage/Walmart_Streaming_Flow_V2.pdf) | Les mêmes vues et les 25 fiches magasin, en 35 feuilles reliées par des liens |
| [Dossier de remise](../partage/Walmart_Streaming_Flow_V2.zip) | La version web, le PDF et un mode d'emploi |
| [Captures](captures/README.md) | Les sept pages dans Power BI Desktop |
| [Mesures DAX](#mesures) | Les 229 mesures, en trois fichiers |
| [Projet Power BI](projet/README.md) | Les pages, le modèle et les rôles, sans données |
| [Thème](../Walmart-Canada.json) et [ressources graphiques](ressources/README.md) | Couleurs, polices, fonds et tuiles, avec le code qui les fabrique |
| [Code de la version web](site/README.md) | Export des données, gabarit, style et script |

Le fichier `Walmart_Streaming_Flow_V2.pbix` reste hors du dépôt. Il contient les données importées, l'adresse de l'espace Databricks et les comptes des responsables.

## Ce que la V2 fait voir en premier

| Constat | Page |
|---|---|
| Toute la baisse vient du canal en ligne, qui perd 2 598 $ pendant que les ventes en magasin gagnent 356 $. | Écarts |
| Une seule semaine fait basculer le résultat : −4 264 $ du 5 au 11 octobre, contre +2 022 $ pour les douze autres réunies. | Ventes |
| Québec Lebourgneuf perd 4 748 $ dans une province qui en gagne 1 074. | Ventes |
| Toronto Stockyards et Trois-Rivières ont un CA proche avec des profils opposés : 133 commandes à 58,93 $ pour l'un, 93 à 80,92 $ pour l'autre. | Magasins |
| Trois téléviseurs font 12,2 % du CA net, soit 16 061 $. | Produits |
| 7 % des acheteurs, ceux qui ont commandé six fois ou plus, font 20 % du CA net. | Clients et horaires |
| Neuf magasins sur 25 sont à examiner. Québec Lebourgneuf et Ottawa Merivale font 57,9 % des reculs de ces magasins. | Alertes |

Dans le rapport, ces constats sont calculés par des mesures et changent avec les filtres.

## Page par page

### 01 · Accueil

<a href="captures/01-accueil.png"><img src="captures/01-accueil.png" alt="Accueil, V2" width="850"></a>


| Recommandation | Réponse |
|---|---|
| Mettre le sujet avant « Bienvenue » | Retenue. « Performance commerciale » devient le titre. Le réseau et la mention « Données simulées » passent dessous. |
| Poser une question par destination | Retenue, avec les cinq formulations de l'audit. |
| Unifier les cinq icônes | Retenue. Le jaune ne désigne plus que la page active. |
| Entourer le bouton survolé | Adaptée. La tuile entière passe en bleu et sa flèche avance. |
| *Ajout* | Une illustration redessinée pour le projet : un supercentre ouvert, avec ses rayons, ses caisses, son stationnement et son camion. |
| *Ajout* | Une sixième carte mène aux alertes des magasins. |
| *Ajout* | La date d'actualisation est affichée. « [Comment actualiser ?](#actualisation) » donne les trois dates utiles et les gestes à faire. |

### 02 · Ventes

<a href="captures/02-ventes.png"><img src="captures/02-ventes.png" alt="Ventes, V2" width="850"></a>


| Recommandation | Réponse |
|---|---|
| Réunir le CA, l'écart en dollars et le pourcentage | Retenue. La carte donne aussi le résultat de chaque canal. |
| Dater la période de comparaison | Retenue sur toutes les pages, sous le titre. La légende montre le trait plein et le trait pointillé. |
| Donner un titre exact au classement | Retenue. Si une hausse entre dans les cinq lignes, le titre devient « Magasins classés par variation de CA, en dollars ». |
| Ajouter la province et raccourcir les noms | Retenue, avec une barre d'écart et une courbe des semaines dans chaque ligne. |
| *Ajout* | Les écarts de chaque semaine sous la courbe, et le pourcentage à côté de l'écart de chaque province. |

### 03 · Écarts

<a href="captures/03-ecarts.png"><img src="captures/03-ecarts.png" alt="Écarts, V2" width="850"></a>


| Recommandation | Réponse |
|---|---|
| Parler de commandes et de panier au lieu de volume | Retenue. Le bandeau se lit comme une équation, avec les valeurs avant et après et la part de chaque effet. Si les deux effets s'opposent, il dit combien l'un compense de l'autre. |
| Ouvrir une branche de l'arbre | Adaptée. La branche ouverte est Canal puis Catégorie, car la baisse vient du canal en ligne. Les provinces sont déjà dans la matrice. |
| Réduire l'aide à une ligne | Retenue. |
| Ordonner la matrice comme l'arbre | Adaptée. Elle va de la plus forte baisse à la plus forte hausse, avec les totaux des deux côtés. |
| Comparer deux provinces dans une phrase | Retenue : « Électronique : Ontario −1 707 $, Québec +1 443 $ ». |
| *Ajout* | Les effets des commandes et du panier par canal et par catégorie. L'électronique perd des commandes, le canal en ligne perd du panier. |

### 04 · Magasins

<a href="captures/04-magasins.png"><img src="captures/04-magasins.png" alt="Magasins, V2" width="850"></a>

<a href="captures/04-magasins-fiche-trois-rivieres.png"><img src="captures/04-magasins-fiche-trois-rivieres.png" alt="Fiche magasin, V2" width="850"></a>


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

<a href="captures/05-produits.png"><img src="captures/05-produits.png" alt="Produits par CA net, V2" width="850"></a>

| | <a href="captures/05-produits-quantites.png"><img src="captures/05-produits-quantites.png" alt="Produits par quantité, V2" width="400"></a> |

| Recommandation | Réponse |
|---|---|
| Donner la première place au classement | Retenue. |
| Afficher les quantités et le prix moyen | Retenue, avec l'évolution du CA de chaque produit. |
| Choisir entre CA net et quantités | Retenue. Le tri, le titre et la phrase changent ensemble. |
| Raccourcir les libellés | Adaptée. La marque passe en premier et « 1 un. » disparaît. |
| Remplacer l'anneau par les marques | Retenue, avec huit marques. Les marques maison sont en bleu marine et portent la mention « maison ». Les produits frais sans marque sont exclus (5 693 $). |
| Remplacer le ruban par une grille de rangs | Retenue. Avec une seule catégorie, la grille affiche son CA mensuel. |
| *Ajout* | Le dernier mois complet comparé au mois précédent. |
| *Allègement* | Les quatre panneaux gardent leur titre. Leurs sous-titres ont été retirés. |

### 06 · Clients et horaires

<a href="captures/06-clients-horaires.png"><img src="captures/06-clients-horaires.png" alt="Clients et horaires, V2" width="850"></a>


| Recommandation | Réponse |
|---|---|
| Dire ce que contient chaque case | Retenue : « Cumul sur 13 semaines », puis « samedi à 19 h (48 commandes, 3,7 par samedi) ». La moyenne est visible sans survol. |
| Masquer la colonne « N° » et alléger les zéros | Retenue. |
| Distinguer la première barre de fréquence | Retenue. |
| Expliquer les 61,3 % | Adaptée. « 566 sur 924 » est dans la carte. Le graphique dit ce que pèsent les acheteurs les plus fréquents. |
| Suivre la part mensuelle du canal en ligne | Retenue : 6,2 % en septembre 2026, au bout du trait. |
| Garder « Hors périmètre » pour les indicateurs web | Retenue. |
| *Ajout* | Les moments de la journée au-dessus des heures, les totaux et la comparaison des deux canaux. |

### 07 · Alertes

| Page d'ouverture | Réglage des seuils |
|---|---|
| <a href="captures/07-alertes.png"><img src="captures/07-alertes.png" alt="Alertes, neuf magasins à examiner sur 25" width="400"></a> | <a href="captures/07-alertes-seuils.png"><img src="captures/07-alertes-seuils.png" alt="Panneau de réglage des trois seuils" width="400"></a> |

| Choix | Ce qu'il apporte |
|---|---|
| Quatre nombres et une barre de répartition | On voit d'abord combien de magasins demandent une vérification : 4 critiques, 5 à surveiller, 16 sans alerte. |
| Une liste triée par priorité | Les magasins critiques viennent en premier, puis les plus fortes baisses. |
| Le motif écrit dans le détail | Une baisse du CA et un taux de retour élevé ne demandent pas la même vérification. |
| L'effet du panier et celui des commandes | À Québec Lebourgneuf, 3 519 $ de la baisse viennent du panier et 1 229 $ du nombre de commandes. |
| Des seuils réglables | 30 %, 20 % et 5 % au départ. Un réglage incohérent est refusé, avec une explication. |
| Une icône et un mot avec chaque couleur | Le statut se lit sans la couleur. |
| Un bouton vers la fiche du magasin | Le même magasin s'affiche dans les deux vues. |

[Le calcul des alertes](../../../Docs/ALERTES_MAGASINS.md) · [La démonstration des trois rôles](../sept-pages/DEMONSTRATION.md)

## Choix de conception

- **Une conclusion par graphique.** Le titre dit ce qui est mesuré, le sous-titre dit ce qu'il faut en retenir. Sur Produits, les titres suffisent. Quand la comparaison est impossible, le sous-titre l'indique au lieu d'afficher zéro.
- **Un chiffre dominant différent sur chaque page.** Le CA net n'occupe plus la carte bleue que sur Ventes et sur la fiche magasin.
- **Des couleurs qui ont un sens.** Bleu pour une hausse, noir pour une baisse, jaune pour la page active. Le rouge, l'orange et le vert sont réservés aux statuts de la page Alertes. Les montants portent aussi un signe ou une flèche, pour se lire sans la couleur.
- **Une grille unique.** La navigation, le titre, les filtres et les indicateurs gardent la même place sur les six analyses. Les marges sont de 24 unités et les espaces de 16, sur un canevas de 1 440 × 810.
- **Des visuels natifs.** Les fonds dessinent les cadres. Tous les chiffres viennent de visuels Power BI qui réagissent aux filtres.

## Mesures

Le rapport contient 229 mesures, toutes dans la table `fact_orders`.

| Fichier | Dossiers du modèle | Nombre |
|---|---|---:|
| [mesures-ajoutees.dax](../mesures-ajoutees.dax) | Mesures de base : ventes, commandes, panier, retours, clients | 66 |
| [mesures-v2.dax](mesures-v2.dax) | Commun (4), Ventes (14), Écarts (7), Magasins (13), Fiche magasin (13), Produits (26), Clients et horaires (19), Actualisation (4) | 100 |
| [mesures-alertes.dax](../sept-pages/mesures-alertes.dax) | Seuils (7), Règle (6), Synthèse (13), Liste (3), Statuts (4), Détail (27), Périmètre du compte (3) | 63 |

Aucune relation n'a été ajoutée ou modifiée. Quatre petites tables sans relation portent les réglages de la page Alertes.

<details>
<summary>Dix-sept mesures ne servent plus à aucun visuel</summary>

`CA autres marques`, `Fiche retours`, `Fiche évolution CA`, `Fiche évolution commandes`, `Fiche évolution panier`, `Message marques`, `Message premiers produits`, `Message premières quantités`, `Message rang catégories`, `Mois couverts`, `Pied dernière commande`, `Portée historique`, `Province du magasin`, `Période affichée`, `Sous-titre rangs`, `Titre plus faibles écarts` et `Total écart affiché`. Elles restent dans le modèle sans ralentir les pages, car aucun visuel ne les calcule.

</details>

## Actualisation

Le rapport garde une copie des tables Gold. La fin du DAG Airflow ne le met pas à jour. Un bouton Power BI ne peut pas non plus recharger un modèle importé. L'accueil le dit et donne les gestes à faire, au lieu de proposer un faux bouton.

[![Accueil, panneau « Comment actualiser ? »](captures/01-accueil-actualiser.png)](captures/01-accueil-actualiser.png)

Le modèle ne charge plus 21 colonnes inutiles au rapport, dont les noms, courriels, téléphones et salaires. Les tables de dates automatiques de Power BI ont été retirées.

| Mesure, médiane de six essais | Avant | Après | Écart |
|---|---:|---:|---:|
| Lecture de Gold et chargement | 8,55 s | 5,36 s | −37 % |
| Mémoire du modèle | 54,3 Mo | 38,5 Mo | −29 % |
| Tables du modèle | 24 | 12 | −12 |

Ces durées viennent du moteur, avec un entrepôt déjà démarré. À l'écran, avec le bouton **Refresh**, le premier essai a pris 18 à 32 s et les suivants environ 11 s. Un premier essai sur quatre s'est arrêté sur une erreur du connecteur Databricks (« A cyclic reference was encountered during evaluation »). L'essai suivant a réussi.

## Version web

[`Walmart_Streaming_Flow_V2.html`](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow_V2.html) reprend les sept pages dans un fichier de 1,2 Mo. Il s'ouvre d'un double clic, sans Power BI, sans installation et sans connexion.

- **Partager.** Envoyer l'[archive](../partage/Walmart_Streaming_Flow_V2.zip), qui contient aussi le PDF et un mode d'emploi. GitHub montre le code d'une page HTML, pas la page.
- **Explorer.** Trois filtres (province, canal, catégorie), des graphiques cliquables, un tri sur la liste des magasins, les seuils des alertes et un bouton « Tableau » pour lire les valeurs d'un graphique.
- **Dater les chiffres.** Sur l'accueil, « Données de l'export » donne les mêmes trois dates que Power BI.
- **Retrouver une vue.** L'adresse garde la page et les filtres. Le bouton Retour du navigateur fonctionne.
- **Lire sur téléphone.** Les pages passent en une colonne. L'ouvrir dans un navigateur, car l'aperçu des messageries peut bloquer le script.

Le **[PDF](../partage/Walmart_Streaming_Flow_V2.pdf)** contient les pages et les 25 fiches magasin, reliées par un sommaire, les onglets et les noms de magasins. Les filtres restent propres à la version web.

Les chiffres sont ceux du modèle. Un [script en lecture seule](site/exporter-donnees.ps1) a relevé les totaux avec les mesures du rapport pour 285 combinaisons de filtres. Le fichier ne contient ni commande individuelle ni information sur un client. La période est fixe et aucun filtre de date n'est proposé.

## Vérifications

| Contrôle de livraison | Résultat |
|---|---|
| Fichier PBIX enregistré, fermé, puis rouvert | 229 mesures sans erreur, 7 relations, 3 rôles, sept pages affichées |
| 11 554 valeurs de contrôle, avant et après l'allègement du modèle | Identiques |
| 19 associations de compte et de rôle | Chaque compte voit ses magasins, les autres n'en voient aucun |
| Phrases et montants de 285 combinaisons de filtres | Aucune phrase inexacte |
| Page Alertes web comparée au modèle, sur 150 cas | 7 685 valeurs et textes, aucun écart |
| Page Alertes web : souris, clavier, seuils et 154 vues de 320 à 1 920 pixels | 379 essais réussis, rien ne déborde |
| Six autres pages web : navigation, filtres, clavier et adresses | 131 essais réussis, aucun appel à Internet |
| PDF de 35 feuilles : liens, titres et chiffres | 633 contrôles réussis |

Les étapes du calcul, des achats à la version web, sont dans [les contrôles du rapport](../controles.md).

## Limites connues

- Les listes affichent « All » quand Power BI Desktop est en anglais. Le mot suit la langue du logiciel.
- La remise à zéro rétablit les dates du 13 juillet au 11 octobre 2026.
- Dans Power BI, un clic sur une ligne du tableau des magasins ne change pas la fiche. Le magasin se choisit dans la fiche ou depuis Alertes. Dans la version web, un clic sur le nom ouvre la fiche.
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

Sans argument, `node construire.mjs` part de [`donnees.json`](site/donnees.json).

Le PDF, depuis le même dossier (Node.js, `playwright-core` et Microsoft Edge) :

```powershell
$env:NODE_PATH = "<dossier node_modules>"; node pdf.mjs
```

L'archive à transmettre se refait ensuite avec la commande donnée dans [le guide de la version web](site/README.md#reconstruire-les-fichiers).
