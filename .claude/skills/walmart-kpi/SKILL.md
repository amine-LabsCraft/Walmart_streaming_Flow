---
name: walmart-kpi
description: "Sélectionner, définir et contrôler les indicateurs commerciaux du rapport Walmart à partir des champs Gold déjà présents dans Power BI."
---

# Indicateurs de restitution

Consulte `references/mesures.dax` dans ce dossier. C'est une bibliothèque de formules, à valider sur le modèle ouvert. Ce fichier ne contient ni chargement, ni table à créer. Travaille uniquement sur la copie du rapport. Ne crée que ce qui est utile et absent. Préfère les mesures existantes si le sens et le contexte de filtre sont identiques. Définis une mesure à la fois avec son format, ou teste-la d'abord dans une requête locale `DEFINE MEASURE` puis `EVALUATE`. Les définitions de requête ne persistent pas. Ne remplace aucune table par TMDL.

## Définir le périmètre

- Une ligne de `fact_orders` représente un article de commande identifié par `order_item_id`. Une commande multiligne compte une fois par `order_id`. Les commandes passées incluent tous les statuts. La somme des commandes distinctes par catégorie peut dépasser le total.
- Le CA net additionne `net_sales_amount`, qui tient déjà compte du statut et de l'activité des commandes et lignes. Ne soustrais jamais deux fois les retours. Dans ce projet, les prix et quantités doivent être positifs. Vérifie les lignes de statut payé à zéro ou à montant négatif. Le critère de montant net positif du fichier DAX exclut les lignes inactives. Si des articles gratuits ou avoirs réels existent, cette hypothèse doit être revue avant de valider les volumes.
- Le panier moyen est le ratio CA net / commandes payées. Sous filtre produit, il s'agit de la dépense des lignes sélectionnées par commande concernée. Utilise `Libellé panier` comme titre conditionnel. Le prix moyen vendu est CA net / unités vendues. Ne fais jamais la moyenne des paniers de magasins pour afficher celui du réseau.
- Taux de retour **en valeur** = montant retourné / (CA net + montant retourné). La date est celle de la commande. Un retour récent pourra modifier une période passée. N'utilise pas l'intitulé « % de commandes retournées ».
- Les marques non identifiées comme maison sont dénommées « autres marques ». Vérifie la couverture du booléen `is_private_label` avant l'anneau. Ne rapporte pas une part à un montant nul.
- La récurrence compte les clients identifiés avec au moins deux commandes payées pendant la période, rapportés aux clients acheteurs. Sous filtre de rayon, le contexte restreint le comptage. Ce ratio ne mesure pas la rétention d'une cohorte.
- Annulations en ligne = commandes distinctes annulées du canal Online / commandes passées Online, y compris celles en préparation. La part du CA web compare le web à tous les canaux dans la sélection de dates, produits et géographie. Indique « sur le CA tous canaux » en infobulle. Si seul le magasin est choisi, affiche « Hors périmètre » et aucune valeur pour les deux cartes web. Avec un dénominateur nul, affiche un tiret ou « Aucune base ».
- La fiche compare le poids de chaque catégorie au sein du magasin au poids de la même catégorie au sein du réseau entier. Retire le contexte magasin uniquement sur le repère réseau. Les deux parts gardent les mêmes dates et le même canal.

## Temps et comparaisons

1. Utilise `dim_date[date]` sans hiérarchie automatique, pas la date système. Le calendrier va au-delà des ventes. Lis le minimum et le maximum de `fact_orders[order_timestamp]` sur le modèle disponible. La dernière commande ne prouve pas l'heure de rafraîchissement.
2. Par défaut, choisis les 13 dernières semaines complètes, du lundi au dimanche, terminées avant le jour de la dernière commande. Le dernier dimanche retenu est le jour de cette commande moins son numéro de jour ISO (lundi = 1, dimanche = 7). Pour N semaines, le début vaut ce dimanche moins 7N + 1 jour. Vérifie que les N semaines précédentes existent aussi. Raccourcis les deux fenêtres de manière symétrique si nécessaire. Vérifie les éventuels trous temporels et jours de fermeture avant d’interpréter un zéro.
3. Si deux semaines complètes ne sont pas disponibles, utilise deux intervalles de jours consécutifs de même longueur quand c’est possible. Sinon affiche les niveaux seuls et « Historique insuffisant ». Un intervalle discontinu ou comportant des dates hors couverture ne donne pas une croissance comparable.
4. Utilise une date de début de semaine déjà disponible pour l'axe. Sinon, utilise le numéro de semaine ISO uniquement si la sélection reste dans une seule année ISO, sans ambiguïté de tri. Pour un rapport dont l'utilisateur peut franchir le Nouvel An, préfère la date au jour avec un axe continu et le titre « CA net par jour ». Ne crée ni colonne ni table pour changer le grain.
5. Le décalage de période doit rester constant à chaque point. Teste la première date, la dernière et le total contre les dates précédentes explicites. La mesure `Jours de comparaison` utilise la largeur de la sélection externe. Si une interaction découpe cette fenêtre, retire l'interaction temporelle fautive ou indique « Période non comparable ».
6. Sur les deux graphiques mensuels des pages 5 et 6, désactive l'interaction du segment Période et vérifie que les filtres synchronisés ne réduisent pas l'axe. Applique `Mois complet à afficher = 1` au niveau du visuel uniquement. Affiche les mois réellement couverts en sous-titre. Le calcul exclut par prudence les mois des première et dernière commandes. S'il n'y a aucun mois complet, utilise les jours de la sélection avec un titre adapté. Si l'isolation du segment est impossible, garde la période choisie et indique les mois partiels.
7. Vérifie l'identité **ΔCA = (Q₁ − Q₀) × P₀ + Q₁ × (P₁ − P₀)**. Q est le nombre de commandes payées, P le panier moyen non arrondi. Évite les effets par magasin additionnés. Si l'une des périodes est sans commande payée, conserve le montant de l’écart lorsque la couverture est connue et masque la décomposition.

## Formats et limites

Affiche les montants en CAD sans décimale pour les totaux, à deux décimales pour les prix et paniers, les quantités en entiers, les taux en pourcentage à une décimale, et les différences entre taux en points. Distingue les formats positifs, négatifs et nuls. Les mesures numériques restent numériques. Réserve `FORMAT` aux libellés.

Le projet simule un réseau canadien. Distingue constats et hypothèses. N’infère ni marge, stock, trafic en magasin, conversion, objectif, causalité ni performance individuelle. En particulier, quelques commandes supplémentaires ne suffisent pas pour conclure à un besoin d’embauche.
