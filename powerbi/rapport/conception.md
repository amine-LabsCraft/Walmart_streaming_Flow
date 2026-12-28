[Magasin](../../README.md) / [powerbi](../README.md) / [rapport](README.md) / **conception**

# Choix de conception du rapport

L’accueil donne accès à six analyses. Pour chaque page, cette fiche montre la capture et les choix qui aident le lecteur à répondre à sa question.

Les chiffres cités portent sur la période d’ouverture du rapport, du 13 juillet au 11 octobre 2026, comparée aux 91 jours précédents. Les montants sont en dollars canadiens et **les données sont simulées**.

| À ouvrir | Contenu |
|---|---|
| [Version web](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow.html) | Les sept pages dans un seul fichier, à ouvrir dans un navigateur |
| [PDF](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/partage/Walmart_Streaming_Flow.pdf) | Les mêmes vues et les 25 fiches magasin, en 35 feuilles reliées par des liens |
| [Dossier de remise](partage/Walmart_Streaming_Flow.zip?raw=true) | La version web, le PDF et un mode d’emploi |
| [Captures](captures/README.md) | Les sept pages dans Power BI Desktop |
| [Mesures DAX](mesures/README.md) | Les 235 mesures, en trois fichiers |
| [Projet Power BI](projet/README.md) | Les pages, le modèle et les rôles, sans données |
| [Thème](ressources/Walmart-Canada.json) et [ressources graphiques](ressources/README.md) | Couleurs, polices, fonds et tuiles, avec le code qui les fabrique |
| [Code de la version web](site/README.md) | Export des données, gabarit, style et script |

Le fichier `Walmart_Streaming_Flow.pbix` reste hors du dépôt. Il contient les données importées et l’adresse de l’espace Databricks.

## Ce que le rapport fait voir en premier

| Constat | Page |
|---|---|
| Toute la baisse vient du canal en ligne, qui perd 2 598 $ pendant que les ventes en magasin gagnent 356 $. | Écarts |
| Une seule semaine fait basculer le résultat : −4 264 $ du 5 au 11 octobre, contre +2 022 $ pour les douze autres réunies. | Ventes |
| Québec Lebourgneuf perd 4 748 $ dans une province qui en gagne 1 074. | Ventes |
| Toronto Stockyards et Trois-Rivières ont un CA proche avec des profils opposés : 133 commandes à 58,93 $ pour l’un, 93 à 80,92 $ pour l’autre. | Magasins |
| Trois téléviseurs font 12,2 % du CA net, soit 16 061 $. | Produits |
| 7 % des acheteurs, ceux qui ont commandé six fois ou plus, font 20 % du CA net. | Clients et horaires |
| Neuf magasins sur 25 sont à examiner. Québec Lebourgneuf et Ottawa Merivale font 57,9 % des reculs de ces magasins. | Alertes |

Dans le rapport, ces constats sont calculés par des mesures et changent avec les filtres.

## Page par page

### 01 · Accueil

<a href="captures/01-accueil.png"><img src="captures/01-accueil.png" alt="Accueil : les six analyses et la date des données" width="850"></a>

| Choix | Ce qu’il apporte |
|---|---|
| « Performance commerciale » en titre, puis « Données simulées » | Le sujet se lit avant la marque |
| Une question sur chaque carte | Le lecteur choisit ce qu’il cherche, sans connaître le nom des pages |
| La carte entière change de couleur au survol | La zone cliquable se voit |
| La date d’actualisation et l’heure de la dernière commande | On sait de quand datent les chiffres avant de les lire. « [Comment actualiser ?](#actualisation) » donne les trois dates utiles et les gestes à faire |
| Le bouton « Voir les ventes récentes » | Il ouvre Ventes du 12 octobre au 31 décembre 2026, après la période de référence |

### 02 · Ventes

<a href="captures/02-ventes.png"><img src="captures/02-ventes.png" alt="Ventes : le CA net, la courbe des semaines et les écarts" width="850"></a>

| Choix | Ce qu’il apporte |
|---|---|
| Le CA net, l’écart en dollars et le pourcentage dans la même carte | Un montant se lit avec sa comparaison. La carte donne aussi le résultat de chaque canal |
| La période comparée, sous le titre | Le trait plein montre la période choisie, le trait pointillé la précédente |
| Les cinq plus fortes baisses, avec la province et la courbe des semaines | On sait où chercher. Si une hausse entre dans les cinq lignes, le titre le dit |
| L’écart de chaque semaine sous la courbe | La semaine qui change le résultat se repère tout de suite |
| Le montant au centime dans l’infobulle de la carte | On peut le comparer à la source sans perdre l’arrondi |

### 03 · Écarts

<a href="captures/03-ecarts.png"><img src="captures/03-ecarts.png" alt="Écarts : l’effet des commandes et l’effet du panier" width="850"></a>

| Choix | Ce qu’il apporte |
|---|---|
| Un bandeau qui se lit comme une équation | L’écart se partage entre le nombre de commandes et le panier. Si les deux s’opposent, il dit combien l’un compense de l’autre |
| Un arbre ouvert sur le canal, puis la catégorie | La baisse vient du canal en ligne. Les provinces sont déjà dans la matrice |
| Une matrice triée de la plus forte baisse à la plus forte hausse | Les totaux restent visibles des deux côtés |
| Une phrase qui compare deux provinces | « Électronique : Ontario −1 707 $, Québec +1 443 $ » |
| Les deux effets par canal et par catégorie | L’électronique perd des commandes, le canal en ligne perd du panier |

### 04 · Magasins

<a href="captures/04-magasins.png"><img src="captures/04-magasins.png" alt="Magasins : la comparaison des 25 points de vente" width="850"></a>

<a href="captures/04-magasins-fiche-trois-rivieres.png"><img src="captures/04-magasins-fiche-trois-rivieres.png" alt="Magasins : la fiche de Trois-Rivières" width="850"></a>

| Choix | Ce qu’il apporte |
|---|---|
| « Réseau » et « Fiche magasin » au même endroit | On passe de la comparaison au détail sans changer de page |
| Deux magasins cités sous le nuage de points | L’exemple suit les filtres. La version web les nomme sur le graphique |
| « Magasins en croissance », 14 sur 25 | Les gains et les pertes cumulés complètent le compte |
| Le CA moyen par magasin dans chaque province | Le total d’une province dépend surtout de son nombre de magasins |
| L’écart au réseau pour chaque catégorie, en points | On voit ce qui distingue le magasin. À Trois-Rivières, un téléviseur OLED fait 19,9 % du CA |
| Un message quand deux magasins sont demandés à la fois | « Cliquez sur « Effacer » pour continuer » évite une fiche vide sans explication |

### 05 · Produits

<a href="captures/05-produits.png"><img src="captures/05-produits.png" alt="Produits : le classement par CA net" width="850"></a>

<a href="captures/05-produits-quantites.png"><img src="captures/05-produits-quantites.png" alt="Produits : le classement par quantité" width="400"></a>

| Choix | Ce qu’il apporte |
|---|---|
| Un classement par CA net ou par quantité | Le tri, le titre et la phrase changent ensemble |
| Les quantités, le prix moyen et l’évolution de chaque produit | Un article cher et un article très vendu ne se confondent pas |
| Les huit premières marques | Les marques maison sont en bleu marine et portent la mention « maison ». Les produits frais sans marque sont exclus (5 693 $) |
| Une grille des rangs, mois par mois | Avec une seule catégorie, elle affiche son CA mensuel |
| Le dernier mois complet comparé au précédent | Un mois entamé ne fait pas croire à une chute des ventes |

### 06 · Clients et horaires

<a href="captures/06-clients-horaires.png"><img src="captures/06-clients-horaires.png" alt="Clients et horaires : inscrits, acheteurs et heures d’achat" width="850"></a>

| Choix | Ce qu’il apporte |
|---|---|
| Les inscrits et les acheteurs dans deux cartes | Un client inscrit n’a pas forcément acheté. Les inscrits s’affichent seulement avec la vue du réseau entier, car une inscription n’appartient à aucun magasin |
| Le contenu d’une case, écrit en toutes lettres | « Cumul sur 13 semaines », puis « samedi à 19 h (48 commandes, 3,7 par samedi) » |
| Les moments de la journée au-dessus des heures | On lit le matin, le midi et la soirée avant l’heure exacte |
| « 566 sur 924 » à côté du pourcentage | Une part garde toujours sa base |
| La part en ligne de chaque mois | 6,2 % en septembre 2026, au bout du trait |
| « Hors périmètre » quand le canal en ligne est exclu | Une absence de calcul ne ressemble pas à un zéro |

### 07 · Alertes

| Page d’ouverture | Réglage des seuils |
|---|---|
| <a href="captures/07-alertes.png"><img src="captures/07-alertes.png" alt="Alertes, neuf magasins à examiner sur 25" width="400"></a> | <a href="captures/07-alertes-seuils.png"><img src="captures/07-alertes-seuils.png" alt="Panneau de réglage des trois seuils" width="400"></a> |

| Choix | Ce qu’il apporte |
|---|---|
| Quatre nombres et une barre de répartition | On voit d’abord combien de magasins demandent une vérification : 4 critiques, 5 à surveiller, 16 sans alerte. |
| Une liste triée par priorité | Les magasins critiques viennent en premier, puis les plus fortes baisses. |
| Le motif écrit dans le détail | Une baisse du CA et un taux de retour élevé ne demandent pas la même vérification. |
| L’effet du panier et celui des commandes | À Québec Lebourgneuf, 3 519 $ de la baisse viennent du panier et 1 229 $ du nombre de commandes. |
| Des seuils réglables | 30 %, 20 % et 5 % au départ. Un réglage incohérent est refusé, avec une explication. |
| Une icône et un mot avec chaque couleur | Le statut se lit sans la couleur. |
| Un bouton vers la fiche du magasin | Le même magasin s’affiche dans les deux vues. |

[Le calcul des alertes](../../Docs/ALERTES_MAGASINS.md) · [La démonstration des trois rôles](alertes/demonstration.md)

## Règles communes

- **Une conclusion par graphique.** Le titre dit ce qui est mesuré, le sous-titre ce qu’il faut en retenir. Quand la comparaison est impossible, le sous-titre l’indique au lieu d’afficher zéro.
- **Un chiffre dominant différent sur chaque page.** Le CA net n’occupe la carte bleue que sur Ventes et sur la fiche magasin.
- **Des couleurs qui ont un sens.** Bleu pour une hausse, noir pour une baisse, jaune pour l’action ou la page active. Le rouge, l’orange et le vert sont réservés aux statuts de la page Alertes. Les montants portent aussi un signe ou une flèche, pour se lire sans la couleur.
- **Une grille unique.** La navigation, le titre, les filtres et les indicateurs gardent la même place sur les six analyses. Les marges sont de 24 unités et les espaces de 16, sur un canevas de 1 440 × 810.
- **Des visuels natifs.** Les fonds dessinent les cadres. Tous les chiffres viennent de visuels Power BI qui réagissent aux filtres.

## Mesures

Le rapport contient 235 mesures, toutes dans la table `fact_orders`. Le [guide des mesures](mesures/README.md) suit un chiffre de l’écran à sa formule.

| Fichier | Dossiers du modèle | Nombre |
|---|---|---:|
| [base.dax](mesures/base.dax) | Mesures de base : ventes, commandes, panier, retours, clients | 66 |
| [pages.dax](mesures/pages.dax) | Commun (6), Ventes (15), Écarts (7), Magasins (13), Fiche magasin (13), Produits (26), Clients et horaires (21), Actualisation (4) | 105 |
| [alertes.dax](mesures/alertes.dax) | Seuils (7), Règle (6), Synthèse (13), Liste (3), Statuts (4), Détail (27), Périmètre du compte (4) | 64 |

Quatre petites tables sans relation portent les réglages de la page Alertes.

<details>
<summary>Dix-sept mesures ne servent plus à aucun visuel</summary>

`CA autres marques`, `Fiche retours`, `Fiche évolution CA`, `Fiche évolution commandes`, `Fiche évolution panier`, `Message marques`, `Message premiers produits`, `Message premières quantités`, `Message rang catégories`, `Mois couverts`, `Pied dernière commande`, `Portée historique`, `Province du magasin`, `Période affichée`, `Sous-titre rangs`, `Titre plus faibles écarts` et `Total écart affiché`. Elles restent dans le modèle sans ralentir les pages, car aucun visuel ne les calcule.

</details>

## Actualisation

Le rapport garde une copie des tables Gold. La fin du DAG Airflow ne le met pas à jour. Un bouton Power BI ne peut pas non plus recharger un modèle importé. L’accueil le dit et donne les gestes à faire, au lieu de proposer un faux bouton.

[![Accueil, panneau « Comment actualiser ? »](captures/01-accueil-actualiser.png)](captures/01-accueil-actualiser.png)

Le modèle charge seulement les colonnes utiles. Les noms, courriels, téléphones et salaires restent dans Gold.

| Médiane de six essais | Toutes les colonnes | Colonnes utiles | Écart |
|---|---:|---:|---:|
| Lecture de Gold et chargement | 8,55 s | 5,36 s | −37 % |
| Mémoire du modèle | 54,3 Mo | 38,5 Mo | −29 % |

Ces durées viennent du moteur, avec un entrepôt déjà démarré. À l’écran, avec le bouton **Refresh**, le premier essai a pris 18 à 32 s et les suivants environ 11 s. Le premier essai peut s’arrêter sur une erreur du connecteur Databricks (« A cyclic reference was encountered during evaluation »). Il suffit de recommencer.

## Version web

[`Walmart_Streaming_Flow.html`](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow.html) reprend les sept pages dans un fichier de 1,2 Mo. Il s’ouvre d’un double clic, sans Power BI, sans installation et sans connexion.

- **Partager.** Envoyer l’[archive](partage/Walmart_Streaming_Flow.zip?raw=true), qui contient aussi le PDF et un mode d’emploi. GitHub montre le code d’une page HTML, pas la page.
- **Explorer.** Trois filtres (province, canal, catégorie), des graphiques cliquables, un tri sur la liste des magasins, les seuils des alertes et un bouton « Tableau » pour lire les valeurs d’un graphique.
- **Dater les chiffres.** Sur l’accueil, « Données de l’export » donne les mêmes trois dates que Power BI.
- **Retrouver une vue.** L’adresse garde la page et les filtres. Le bouton Retour du navigateur fonctionne.
- **Lire sur téléphone.** Les pages passent en une colonne. L’ouvrir dans un navigateur, car l’aperçu des messageries peut bloquer le script.

Le **[PDF](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/partage/Walmart_Streaming_Flow.pdf)** contient les pages et les 25 fiches magasin, reliées par un sommaire, les onglets et les noms de magasins. Les filtres restent propres à la version web.

Les chiffres sont ceux du modèle. Un [script en lecture seule](site/exporter-donnees.ps1) relève les totaux avec les mesures du rapport pour 285 combinaisons de filtres. Le fichier ne contient ni commande individuelle ni information sur un client. La période est fixe et aucun filtre de date n’est proposé. Les ventes postérieures au 11 octobre 2026 se consultent donc dans Power BI.

## Vérifications

| Contrôle de livraison | Résultat |
|---|---|
| Fichier PBIX enregistré, fermé, puis rouvert le 28 décembre 2026 | 235 mesures sans erreur, sept pages affichées |
| 11 554 valeurs de contrôle, avant et après l’allègement du modèle | Identiques |
| 19 associations de compte et de rôle | Chaque compte voit ses magasins, les autres n’en voient aucun |
| Phrases et montants de 285 combinaisons de filtres | Aucune phrase inexacte |
| Page Alertes web comparée au modèle, sur 150 cas | 7 685 valeurs et textes, aucun écart |
| Page Alertes web : souris, clavier, seuils et 154 vues de 320 à 1 920 pixels | 379 essais réussis, rien ne déborde |
| Six autres pages web : navigation, filtres, clavier et adresses | 131 essais réussis, aucun appel à Internet |
| PDF de 35 feuilles : liens, titres et chiffres | 633 contrôles réussis |

Les étapes du calcul, des achats à la version web, sont dans [les contrôles du rapport](controles.md).

## Limites connues

- Les listes affichent « All » quand Power BI Desktop est en anglais. Le mot suit la langue du logiciel.
- La remise à zéro rétablit les dates du 13 juillet au 11 octobre 2026.
- Dans Power BI, un clic sur une ligne du tableau des magasins ne change pas la fiche. Le magasin se choisit dans la fiche ou depuis Alertes. Dans la version web, un clic sur le nom ouvre la fiche.
- Les branches ouvertes dans l’arbre ne reviennent pas à leur état de départ avec « Réinitialiser ».
- Le graphique de fréquence repose sur six mesures, une par barre.
- Le parcours au clavier a été testé dans la version web, pas dans Power BI.

## Refaire les fichiers

Les fonds et les tuiles, depuis `ressources/sources` (Node.js et `playwright-core`) :

```powershell
$env:OUTILS = "<dossier node_modules>"; node generer.mjs
```

La version web, le PDF et l’archive se refont depuis `site`, avec les commandes du [guide de la version web](site/README.md#reconstruire-les-fichiers).
