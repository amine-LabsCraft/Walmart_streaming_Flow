[Magasin](../../README.md) / [powerbi](../README.md) / [rapport](README.md) / **contrôles**

# D’où viennent les chiffres du rapport

Un montant passe par quatre endroits : les lignes d’achat, les tables Gold, les mesures DAX, puis la version web. Cette page dit comment vérifier qu’il reste le même.

**Résultat.** Aucun montant faux n’a été trouvé. Dans 24 sélections sur 285, une phrase donnait une mauvaise raison. Ces phrases sont corrigées dans le rapport actuel, et les 285 sélections ont été relues.

## Quel fichier fait référence

| Version | Référence pour les chiffres | Référence pour l’affichage |
|---|---|---|
| Rapport Power BI, V2 à sept pages | 229 mesures : [66 de base](mesures-ajoutees.dax), [100 des pages](v2/mesures-v2.dax) et [63 de la page Alertes](sept-pages/mesures-alertes.dax) | [Captures](v2/captures/README.md) et [projet sans données](v2/projet/README.md) |
| Version web et PDF | [Totaux exportés](v2/site/donnees.json) du rapport | [Page HTML](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow_V2.html) |

Le modèle contient exactement les 229 mesures de ces trois fichiers.

## Lire les chiffres

| Sujet | Règle |
|---|---|
| Données | Simulées. Dernière commande le 18 octobre 2026 à 7 h 27 |
| Période d’ouverture | Du 13 juillet au 11 octobre 2026, comparée aux 91 jours précédents, du 13 avril au 12 juillet |
| Devise | Dollars canadiens |
| CA net | Commandes complétées. Les retours, les annulations et les commandes en préparation n’y comptent pas |
| Taux de retour | Montant retourné, divisé par le CA net augmenté du montant retourné |
| Magasin critique | Le CA net recule de plus de 30 % |
| Magasin à surveiller | Le CA net recule d’au moins 20 %, ou les retours dépassent 5 % |
| Baisses cumulées | Somme des reculs des magasins en alerte. Les hausses n’y sont pas déduites |
| Marques | Les produits frais sans marque sont exclus du classement (5 693 $). Les marques maison sont en bleu marine |
| Visuels par mois | Mois complets seulement. Le dernier est septembre 2026 |

**Un dollar d’écart entre Power BI et la version web.** Montréal Marché Central fait exactement 6 696,50 $. Power BI affiche 6 696 $, la version web 6 697 $. Les deux arrondis sont corrects.

## Ce que le rapport doit garder

Ces règles viennent des cahiers des charges du rapport. Une modification qui en casse une est à corriger avant toute remise.

| Sujet | Règle | Vérifié par |
|---|---|---|
| Pages | Accueil, Ventes, Écarts, Magasins, Produits, Clients et horaires, Alertes. La fiche magasin est un état de la page Magasins | `test_power_bi_measures.py`, `test_web_report.py` |
| Ouverture | Le rapport s’ouvre sur l’Accueil. Chaque analyse y ramène en un clic | Parcours à l’écran |
| Chiffres | Chaque montant vient d’une mesure. Aucun montant dans une image ou un texte fixe | `test_web_report.py`, relecture des fonds |
| Visuels | Visuels fournis avec Power BI seulement. Ni visuel externe, ni carte en ligne | Fichiers du projet |
| Personnes | Aucun nom, aucune adresse, aucun salaire, aucun classement d’employés | `test_power_bi_measures.py` |
| Seuils exacts | À −30 % et à −20 % : à surveiller. À 5 % de retours : pas d’alerte. Deux motifs : un seul magasin compté | `test_alert_page.py` |
| Rôles | Direction 25 magasins, Québec 7, Lebourgneuf 1. Un autre compte n’en voit aucun | `test_alert_page.py`, [démonstration](sept-pages/DEMONSTRATION.md) |
| Modèle | Le travail sur les pages ne change ni les relations, ni les tables, ni les règles de calcul de Gold | `test_power_bi_measures.py` |
| Fichiers partagés | Aucun compte réel, aucun serveur, aucune donnée importée | `test_alert_page.py`, `test_power_bi_measures.py` |

## Ce que compte chaque indicateur

| Indicateur | Mesure | Calcul | Commande inactive | Rien à mesurer |
|---|---|---|---|---|
| Ventes nettes | CA net | Somme de `net_sales_amount` | 0 $ | Vide |
| Commandes distinctes | Commandes passées | Numéros de commande différents, tous statuts | Comptée | Vide |
| Commandes payées | Commandes payées | Les mêmes, avec un net positif | Non comptée | Vide |
| Quantités | Articles vendus | Unités des lignes au net positif | Non comptée | Vide |
| Panier moyen | Panier moyen | Ventes nettes ÷ commandes payées | Sans effet | Vide, sans erreur |
| Retours | Montant retourné | Somme de `returned_amount` | Comptée si elle est retournée | Vide |
| Taux de retour | Taux de retour en valeur | Retours ÷ (ventes nettes + retours) | Comptée si elle est retournée | Vide, sans erreur |

Le net exclut déjà les retours. Il ne faut donc jamais les soustraire du CA net.

Une **case vide** veut dire qu’il n’y a aucune commande dans la sélection. Un **0** veut dire qu’il y en a, mais qu’aucune n’est payée. Le rapport affiche ces deux cas différemment.

La source écrit toujours `is_active = 'Y'`. Les commandes inactives n’existent donc que dans les données de test.

## Le ticket de Camille

Trois lignes : deux articles à 6,47 $, un à 19,90 $ et un à 9,16 $. Total : 42 $.

| État de la commande | Net | Passée | Payée | Unités | Panier | Retours | Taux |
|---|---:|---:|---:|---:|---:|---:|---:|
| Payée | 42 $ | 1 | 1 | 4 | 42 $ | 0 $ | 0 % |
| Retournée | 0 $ | 1 | 0 | 0 | vide | 42 $ | 100 % |
| En attente ou annulée | 0 $ | 1 | 0 | 0 | vide | 0 $ | vide |
| Payée, commande inactive | 0 $ | 1 | 0 | 0 | vide | 0 $ | vide |
| Payée, première ligne inactive | 29,06 $ | 1 | 1 | 2 | 29,06 $ | 0 $ | 0 % |

Les lignes d’achat, le SQL de Gold et les mesures DAX donnent tous ces valeurs.

Après le retour du mardi, le net du lundi baisse de 42 $ et les retours du lundi montent de 42 $. Rien n’apparaît le mardi.

## Les mêmes filtres, quatre calculs

**Sur un réseau inventé.** Du 13 juillet au 11 octobre 2026, avant tout arrondi d’affichage. Chaque ligne a été calculée depuis les achats, en SQL dans Gold et par les mesures DAX. Les trois résultats sont égaux.

| Filtre | Net | Passées | Payées | Unités | Panier | Retours | Taux |
|---|---:|---:|---:|---:|---:|---:|---:|
| Réseau | 369 801,41 | 988 | 780 | 5 644 | 474,1044 | 30 679,47 | 0,076607 |
| Ontario | 98 823,19 | 252 | 202 | 1 478 | 489,2237 | 6 263,35 | 0,059602 |
| Laval | 13 326,20 | 34 | 25 | 165 | 533,0480 | 625,34 | 0,044822 |
| En ligne | 37 969,36 | 122 | 88 | 611 | 431,4700 | 5 177,87 | 0,120005 |
| Jouets | 31 919,75 | 397 | 316 | 945 | 101,0119 | 1 918,53 | 0,056697 |
| Québec, épicerie | 3 441,75 | 65 | 50 | 139 | 68,8350 | 227,03 | 0,061882 |
| Québec, épicerie, en magasin | 2 992,46 | 54 | 43 | 126 | 69,5921 | 204,93 | 0,064093 |

**Sur les données du rapport.** Même période, sans filtre. Les témoins viennent du suivi, l’export est celui de la version web actuelle.

| Indicateur | Témoins du modèle | Export web |
|---|---:|---:|
| Ventes nettes | 132 118,82 $ | 132 118,82 $ |
| Commandes payées | 2 343 | 2 343 |
| Quantités | 10 606 | 10 606 |
| Panier moyen | 56,389 $ | 56,38874 $ |
| Retours | 3 248,41 $ | 3 248 $ |
| Taux de retour | 2,400 % | 2,400 % |

La version web contient 210 sélections du réseau et 75 fiches magasin. Pour chacune, les totaux des canaux, provinces, catégories, magasins, semaines et heures ont été additionnés. Une commande de plusieurs catégories compte une fois pour le réseau et une fois dans chaque catégorie : la somme des catégories dépasse donc le total.

## Quatre dates différentes

| Date | Où la trouver | Ce qu’elle prouve |
|---|---|---|
| Achat | `order_timestamp`, `date_key`, et « Dernière commande » : 18 octobre 2026, 7 h 27 | Le jour et l’heure de la commande. Un retour garde cette date |
| Changement vu par le traitement | `updated_timestamp` dans la source, `processed_at` dans Silver et Gold, et horodatage « Dernier lot Gold » | La ligne a changé dans la source, ou les tables ont été recalculées |
| Actualisation du rapport | Horodatage de la dernière actualisation sur Accueil | Le moment où Power BI a lu Gold |
| Export web | Accueil de la page web, bouton « Données de l’export » | L’actualisation du rapport dont les totaux ont été copiés |

Dans Power BI, le bouton « Comment actualiser ? » de l’accueil affiche les trois premières dates.

Aucune de ces dates n’est celle du retour. La source ne l’enregistre pas : elle change seulement le statut de la commande.

La version web ne se met pas à jour seule. Un retour traité après l’export n’y apparaît pas.

## Refaire les contrôles

```powershell
.venv\Scripts\python.exe -m pytest tests\test_power_bi_measures.py tests\test_alert_page.py tests\test_web_report.py
```

Ces tests n’ouvrent pas Power BI Desktop et ne modifient aucun fichier du rapport. Les deux premiers ont besoin d’un [moteur DAX local](../../tests/README.md#moteur-dax).

## Ce qui reste à vérifier

- Les mesures ont été testées dans SQL Server Analysis Services 2022. Le moteur de Power BI Desktop est plus récent.
- Les tables Gold réelles ont été relues lors de l’actualisation du modèle : 11 554 valeurs de contrôle sont restées identiques. Elles n’ont pas été comparées à un calcul SQL séparé dans Databricks.
- Les données du réseau inventé vérifient les calculs. Elles ne disent rien des ventes.
