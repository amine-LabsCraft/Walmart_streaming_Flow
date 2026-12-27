---
name: walmart-controle
description: "Vérifier dans Power BI Desktop les chiffres, la navigation et la qualité visuelle des sept pages Walmart avant de remettre le PBIX local."
---

# Contrôles avant livraison

Vérifie les sept pages, y compris Alertes. Applique les règles de `powerbi/rapport/controles.md` et range les captures dans `powerbi/rapport/v2/captures/`.

Travaille sur la copie du rapport préparé par Amine. Vérifie son identité après tout changement de fenêtre. N'exporte pas de lignes individuelles. Ne photographie que le canevas du rapport, hors fenêtres de connexion, informations de compte et barres du bureau.

## Vérifier les valeurs

Utilise la vue Requête DAX pour des résultats agrégés. Si disponible, le script suivant permet de lire le moteur local avec le titre exact de la fenêtre. Remplace le titre après vérification. N'utilise jamais l'option de rafraîchissement.

```powershell
& "$HOME/.claude/skills/khalead-powerbi/scripts/Tester-Dax.ps1" -Rapport "<titre exact de la copie>" -Requete 'EVALUATE ROW("Début", MIN(fact_orders[order_timestamp]), "Fin", MAX(fact_orders[order_timestamp]))'
```

Dans `references/temoin.dax` de ce dossier, adapte les noms et reproduis les mêmes filtres que le visuel. Une requête indépendante ne reçoit pas spontanément les segments du rapport. Commence par les résultats sans filtre, puis compare deux intervalles et une intersection province × catégorie, en appliquant exactement les mêmes dates. Vérifie aussi un canal isolé et un cas sans vente. Contrôle les nombres exacts avant arrondi. Note dans `powerbi/rapport/controles.md` la période, les filtres, les valeurs lues à l'écran et leurs témoins.

| Test | Résultat attendu |
|---|---|
| Total, province, catégorie, web | Les CA, volumes, clients et montants de retour concordent. Les montants sont identiques au cent près. Les effectifs concordent à l'unité |
| Calendrier | Le total P−1 retrouve le calcul direct sur les dates antérieures. Le décalage est le même à chaque extrémité de l'axe |
| Décomposition | Écart en dollars égal à la somme des deux effets calculés sans arrondi, si les deux paniers existent |
| Cascade | Les contributions géographiques signées retrouvent l'écart total du périmètre, même si une province ne vend que sur une des périodes |
| Produit et magasin | Les catégories additionnées retrouvent le CA. Les nombres distincts ne se somment pas. La part de chaque ensemble complet de rayons totalise 100 % avant arrondi |
| Fréquence | Les six groupes exclusifs totalisent les acheteurs. Les groupes de 2 à 6+ retrouvent le numérateur de récurrence |
| Filtres sans résultat | Les visuels n'ont aucune erreur. Les montants absents sont distingués des zéros réels, les taux sans base restent vides |
| Chiffres entre pages | Pour la même période et les mêmes filtres, une mesure commune garde la même valeur. La courbe mensuelle hors sélection est explicitement identifiée |

Si un écart persiste, isole le filtre, la population ou le grain responsable, puis corrige la mesure locale ou l'interaction et reteste. N'altère jamais le modèle source. Laisse de côté l'indicateur non démontré et avance sur les autres éléments.

## Tester le parcours dans Desktop

1. Synchronise Période, Province, Canal et Catégorie sur les pages 2 à 6. L’accueil reste sans filtre. Dans la fiche intégrée à Magasins, évite les filtres invisibles en conservant les segments actifs visibles ou en neutralisant leurs interactions sur le détail. Vérifie une sélection, deux sélections conjointes et une remise à zéro.
2. Teste chacun des cinq boutons de l’accueil, puis le retour à l’accueil et la réinitialisation depuis chacune des cinq analyses. Vérifie également les six destinations du navigateur. Le bouton doit rétablir la période initiale et les sélections de départ. Une sélection vide de dates pourrait inclure le futur du calendrier.
3. Depuis Ventes, sélectionne une province puis ouvre un magasin par extraction. Sur Magasins, bascule entre le comparatif et le détail, puis ouvre un deuxième magasin, en ayant sélectionné manuellement le premier auparavant. Utilise le même champ magasin en source et en cible, et désactive la conservation de tous les filtres si elle fait entrer Province ou Catégorie sur la fiche. Vérifie le retour et l'absence de filtre résiduel.
4. Vérifie les clics croisés catégorie, magasin et produit, le retour à l'état initial et les infobulles. La référence réseau doit rester stable quand seul le magasin change. Teste une catégorie où une commande contient plusieurs produits.
5. Teste les deux graphiques mensuels hors segment Période. Une variation du segment ne déplace pas ces fenêtres. Un changement de géographie doit continuer de les filtrer. Vérifie aussi les libellés sur une sélection d'un seul canal.
6. En cas de contrainte d'outil, marque l'essai « non effectué » et précise pourquoi. Ne transforme pas la présence d'un bouton ou d'une formule en preuve d'exécution.

## Revoir chaque rendu

- À taille de fenêtre, la valeur dominante, la comparaison et le prochain détail se repèrent immédiatement. À 100 %, aucun titre rogné, `…` inutile, libellé coupé, point recouvert, doublon d'unité ou élément hors grille.
- Essaie le nom de magasin le plus long disponible et une valeur à plusieurs chiffres. Vérifie la lisibilité des axes et des totaux, du titre dynamique, des cartes et des info-bulles. Sur la fiche, vérifie l'état avec un magasin sélectionné et celui sans sélection.
- Contraste minimal visé de 4,5:1 pour le texte courant et 3:1 pour les grands caractères et repères graphiques essentiels. Ajoute un signe ou un libellé indépendant de la couleur. Fournis un texte de remplacement par visuel informatif et ordonne les zones au clavier de la navigation au détail.
- Compare les captures côte à côte. Aligne les onglets, la première valeur et les marges. Vérifie le bon fond de chaque page. Corrige toute page trop dense en retirant des étiquettes accessoires avant de réduire les caractères.
- Enregistre les sept captures définitives sous `powerbi/rapport/v2/captures/01-accueil.png` à `07-alertes.png`. Ajoute une capture du détail intégré en page 4, avec un magasin réel identifié dans le titre. Ne remplace jamais une capture par une maquette ou un fond.

## Clôture

Enregistre sur la copie, vérifie le fichier et l'absence de changements en attente. Si possible, rouvre uniquement la copie enregistrée sans toucher à l'original, sans actualiser et sans ignorer d'invite de sauvegarde. Confirme que les six pages, les filtres et la navigation persistent. Laisse l’accueil ouvert. Inscris le chemin, l'état de chaque page, les contrôles réellement faits, les éventuels obstacles et la prochaine action dans le journal. Distingue explicitement l'enregistrement du test de réouverture.
