[Magasin](../../../README.md) / [powerbi](../../README.md) / [rapport](../README.md) / [alertes](README.md) / **démonstration**

# Présenter les alertes et les trois périmètres

Cette fiche donne les gestes, les chiffres attendus et les preuves disponibles. Les trois comptes sont fictifs : `direction@exemple.test`, `quebec@exemple.test` et `lebourgneuf@exemple.test`.

## Avant de commencer

1. Ouvrir le fichier local `Walmart_Streaming_Flow.pbix` dans Power BI Desktop. Les données y sont déjà. Il n’est pas nécessaire de cliquer sur « Refresh ».
2. Si un bandeau noir propose des fichiers récupérés, choisir **Yes, I want to view the files later**. L’autre choix les supprime.
3. Aller sur **Alertes** et cliquer sur **Réinitialiser**.
4. Garder les [captures](../captures/README.md) ouvertes en secours.

Pour changer de lecteur : onglet **Modeling**, bouton **View as**, cocher **Other user** et saisir le compte, cocher **un seul rôle**, puis **OK**. Pour revenir à la vue nationale : **Stop viewing**, dans le bandeau orange.

> Cliquer sur **Réinitialiser** avant de changer de compte. Sinon, le nom d’un magasin choisi sous le compte précédent peut rester affiché dans un filtre, sans aucun chiffre.

## Le parcours en 90 secondes

| Temps | Gestes | Ce que l’écran montre | À dire |
|---|---|---|---|
| 0 à 20 s | Page Alertes, sans simulation | 9 magasins en alerte sur 25, dont 4 critiques. 15 917 $ de baisses cumulées | « Neuf magasins sur 25 sont à examiner. Québec Lebourgneuf et Ottawa Merivale font à eux deux 57,9 % du recul. » |
| 20 à 40 s | **View as** : compte du Québec, rôle `Responsable_Quebec`. Cliquer sur Montréal Marché Central | 2 alertes sur 7. Le CA du magasin progresse de 12,5 %, ses retours atteignent 5,6 % | « Le responsable du Québec voit seulement ses sept magasins. Un magasin en croissance peut aussi être à surveiller, ici pour ses retours. » |
| 40 à 65 s | **View as** : compte du magasin, rôle `Responsable_Lebourgneuf`. Cliquer sur **Réinitialiser**, puis ouvrir la liste des magasins sur la page Magasins | 1 alerte sur 1. −4 748 $, dont 3 519 $ par le panier moyen et 1 229 $ par le nombre de commandes. Laval n’est pas dans la liste | « Le recul vient surtout du panier moyen. Même en retirant tous les filtres, ce responsable ne peut pas atteindre un autre magasin. » |
| 65 à 90 s | **Seuils d’alerte**, baisse critique à 60, puis **Rétablir**. Enfin, **View as** : compte du magasin, rôle `Responsable_Quebec` | Le magasin passe de « Critique » à « À surveiller », puis revient. Avec le mauvais compte : « Aucun magasin visible » | « Un seuil change la lecture, pas les données. Et un rôle ne montre rien à un compte qui n’est pas le sien. » |

Le rôle `Direction_Reseau` a désormais un titulaire. Avec son compte, il voit les 25 magasins, comme la vue sans simulation. Il peut remplacer la première étape si le jury demande une vue nationale protégée.

## Ce que chaque lecteur doit voir

Du 13 juillet au 11 octobre 2026, tous canaux, seuils 30, 20 et 5.

| Lecteur | Magasins | Commandes payées | CA net | Critiques, à surveiller, sans alerte | Baisses cumulées | Résultat observé |
|---|---:|---:|---:|---|---:|---|
| Auteur, sans simulation | 25 | 2 343 | 132 118,82 $ | 4, 5, 16 | 15 916,93 $ | Identique |
| `Direction_Reseau`, son titulaire | 25 | 2 343 | 132 118,82 $ | 4, 5, 16 | 15 916,93 $ | Identique |
| `Responsable_Quebec`, son titulaire | 7 | 683 | 40 586,15 $ | 1, 1, 5 | 4 748,10 $ | Identique |
| `Responsable_Lebourgneuf`, son titulaire | 1 | 78 | 3 327,24 $ | 1, 0, 0 | 4 748,10 $ | Identique |
| Un titulaire sous le rôle d’un autre | 0 | – | – | – | – | « Aucun magasin visible » |
| Un compte inconnu, sous chaque rôle | 0 | – | – | – | – | « Aucun magasin visible » |

| Québec | Magasin de Lebourgneuf |
|---|---|
| [![Rôle Québec : deux magasins à examiner sur sept](../captures/role-quebec.png)](../captures/role-quebec.png) | [![Rôle magasin : un seul magasin visible](../captures/role-lebourgneuf.png)](../captures/role-lebourgneuf.png) |
| **Direction** | **Compte non autorisé** |
| [![Rôle Direction : neuf magasins à examiner sur 25](../captures/role-direction.png)](../captures/role-direction.png) | [![Compte non autorisé : aucun magasin visible](../captures/role-refus.png)](../captures/role-refus.png) |

## Questions probables

**Pourquoi voyez-vous 25 magasins sans choisir de rôle ?**
Power BI Desktop n’applique pas les rôles à l’auteur du fichier. Cette vue sert de témoin. C’est la simulation qui montre ce que verra un lecteur.

**Comment le rôle protège-t-il les ventes ?**
Il compare le compte connecté à celui du titulaire et filtre la table des magasins. La relation sur `store_id` transmet ce filtre aux lignes de vente. Tous les calculs partent donc des seuls magasins autorisés.

**Peut-on contourner la protection en retirant un filtre ?**
Non. Des requêtes ont tenté de retirer tous les filtres, de demander Laval par son nom, puis par son identifiant. Le compte du magasin n’obtient rien.

**Pourquoi 15 917 $ de baisses alors que le réseau ne perd que 2 242 $ ?**
Les 15 917 $ additionnent les reculs des six magasins en alerte qui baissent. À l’échelle du réseau, les hausses d’autres magasins compensent une grande partie de ces reculs.

**La baisse de Québec Lebourgneuf a-t-elle une cause connue ?**
Les données situent l’écart : 3 519 $ viennent du panier moyen, 1 229 $ du nombre de commandes. Elles ne disent pas pourquoi. Les pistes affichées sont des vérifications à faire.

**La version web est-elle protégée ?**
Non. Elle contient les agrégats des 25 magasins. Elle sert à parcourir le rapport, pas à prouver les rôles.

**Ces alertes partent-elles par e-mail ?**
Non. Elles restent dans la page. Les [alertes techniques](../../../Docs/MONITORING.md) de la plateforme sont un système distinct.

## Ce qui est prouvé

### À l’écran, dans Power BI Desktop

| Essai | Résultat attendu | Statut |
|---|---|---|
| Liste, tuiles, bascule « En alerte » et « Tous » | Les totaux du haut ne changent pas | Réussi |
| Magasin choisi, puis masqué par un statut | Le premier de la liste s’affiche, le bouton de la fiche est désactivé | Réussi |
| Aller-retour entre Alertes et la fiche magasin | Même magasin, mêmes chiffres | Réussi |
| Extraction depuis Ventes vers un magasin | Fiche du magasin demandé, conflit signalé si un autre est déjà choisi | Réussi |
| Seuils incohérents, par exemple critique sous surveillance | Refus expliqué, aucun statut calculé | Réussi |
| Seuils très hauts | Liste vide avec une phrase claire | Réussi |
| « Rétablir » et « Réinitialiser » | Retour à 30, 20 et 5, filtres retirés | Réussi |
| Menu, accueil et onglets des sept pages | Chaque bouton ouvre la bonne page | Réussi |
| Les trois rôles avec leur titulaire | Le tableau précédent | Réussi |
| Mauvais compte sous un rôle, compte inconnu | Aucun chiffre, sur toutes les pages contrôlées | Réussi |
| Recherche de Laval sous le compte du magasin | Absent de la liste | Réussi |
| Temps d’affichage de la page Alertes, lu dans l’analyseur de performances | Aucune cible fixée | Mesuré : 2,2 s pour 31 visuels, avant les dernières retouches de texte |

### Dans le moteur du rapport, par requêtes DAX

| Essai | Résultat attendu | Statut |
|---|---|---|
| 19 cas : la vue auteur et 18 associations de compte et de rôle, dont les adresses en majuscules et un compte fictif | Seules les bonnes associations voient des magasins | Réussi |
| Contournement par formule, par nom ou par identifiant | Aucune donnée hors périmètre | Réussi |
| 20 cas aux limites de la règle, par exemple −30,0 % et −30,1 % | À surveiller, puis Critique | Réussi |
| Fichier PBIX rouvert depuis le disque, le 27 décembre 2026 | Mesures sans erreur, mêmes 11 554 valeurs et mêmes 19 cas | Réussi |
| Fichier PBIX actuel rouvert le 28 décembre 2026 | 235 mesures sans erreur, valeurs de référence inchangées | Réussi |
| 285 sélections comparées à la version sans alertes | Mêmes montants | Réussi |
| Données actualisées depuis Power BI Desktop | 11 554 valeurs de contrôle inchangées, car aucune vente n’a été ajoutée | Réussi |

### Dans la version web

La page Alertes donne les mêmes statuts, montants et phrases que le modèle sur 150 cas. Cela prouve l’affichage et les calculs. Cela ne prouve rien sur les rôles.

### Non exécuté

| Essai | Pourquoi |
|---|---|
| Connexion réelle des trois titulaires dans Power BI Service | Le rapport n’est pas publié. Aucune affectation n’existe dans le Service |
| Droits d’export et analyse dans Excel sous un rôle | Demandent aussi le Service |
| Actualisation planifiée | Demande une publication dans le Service. Dans Desktop, l’actualisation se lance à la main |
| Bouton « Ouvrir la fiche magasin » dans le Service | Sa destination dépend d’une mesure. Vérifié dans Desktop seulement |

## Ce que contient la page

[64 mesures](../mesures/alertes.dax), rangées par dossier dans le modèle :

| Dossier | Mesures | Rôle |
|---|---:|---|
| Seuils | 7 | Lire les trois réglages et refuser un réglage incohérent |
| Règle | 6 | Donner un statut, un motif et une priorité à chaque magasin |
| Synthèse | 13 | Compter les statuts et cumuler les baisses |
| Liste | 3 | Dessiner les lignes, le titre et le message d’une liste vide |
| Statuts | 4 | Alimenter les tuiles et la barre de répartition |
| Détail | 27 | Décrire le magasin choisi et séparer l’effet du panier de celui des commandes |
| Périmètre du compte | 4 | Adapter les textes et les cartes aux magasins visibles |

Quatre petites tables portent les réglages. Elles n’ont aucune relation avec les tables métier.

## Limites à connaître

- **Clients et employés.** Les rôles filtrent les magasins et les ventes. Les tables des 2 006 clients et des 250 employés ne sont pas filtrées. Leurs noms, courriels, téléphones et salaires ne sont pas chargés dans le modèle. Il faudrait tout de même restreindre ces tables avant une diffusion réelle.
- **Comparaison de périodes sous un rôle.** Le dernier jour connu est celui des magasins visibles. Un magasin sans commande récente peut donc afficher une comparaison indisponible.
- **Saisie d’un seuil hors limites.** Power BI le ramène à la borne la plus proche, sans message.
- **Infobulle.** La liste des alertes n’en a pas. Le détail à droite donne les mêmes informations.
- **Diffusion réelle.** Il faudrait publier le rapport, vérifier les trois comptes, les affecter aux rôles et leur donner un simple accès en lecture. Les administrateurs, membres et contributeurs d’un espace de travail [ne sont pas limités par ces rôles](https://learn.microsoft.com/fr-fr/fabric/security/service-admin-row-level-security).

---

[Règles de lecture des chiffres](../controles.md#lire-les-chiffres) · [Comprendre le calcul des alertes](../../../Docs/ALERTES_MAGASINS.md)
