[Accueil](../README.md) / [Documentation](README.md) / **Alertes magasins**

# Quel magasin examiner en premier ?

[![Les magasins signalés sur la page Alertes](../powerbi/rapport/v2/captures/07-alertes.png)](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/v2/maquette-alertes/Alertes.html)

[Ouvrir la page Alertes](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/v2/maquette-alertes/Alertes.html) · [Voir la page Power BI](../powerbi/rapport/sept-pages/README.md) · [Présenter en 90 secondes](../powerbi/rapport/sept-pages/DEMONSTRATION.md) · [Reprendre le film](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#alertes) · [Revoir les sept pages](../powerbi/rapport/v2/AMELIORATIONS.md)

Le ticket de Camille explique comment un retour peut modifier les ventes d’une journée passée. Ici, on change d’échelle. Le responsable compare 25 magasins sur treize semaines. Les montants proviennent des agrégats simulés de la V2. Aucune ligne ne permet d’attribuer une baisse au ticket pédagogique de 42 $.

> **Démonstration.** La page Alertes existe dans Power BI, dans une copie privée à sept pages. Les trois rôles y ont été essayés à l’écran. La [version web à sept pages](../powerbi/rapport/sept-pages/README.md) fonctionne hors ligne. Le fichier HTML contient les agrégats du réseau. Un filtre de province peut y être retiré par le lecteur.

## Neuf magasins à examiner

Du **13 juillet au 11 octobre 2026**, le réseau enregistre **132 118,82 $ CA** et **2 343 commandes payées**. La référence couvre les 91 jours précédents, du 13 avril au 12 juillet. Les baisses sont évaluées par magasin avant de compter les statuts.

| Niveau | Règle initiale | Magasins |
|---|---|---:|
| Critique | Le CA net recule de plus de 30 % | 4 |
| À surveiller | Hors cas critique, le CA recule d’au moins 20 % ou le taux de retour dépasse 5 % | 5 |
| Sans alerte | Les deux indicateurs sont disponibles et aucun seuil n’est franchi | 16 |
| Ensemble | Un seul statut par magasin | **25** |

Le bouton **Seuils d’alerte** règle les trois limites. Les baisses se saisissent en valeurs positives. Pour reproduire la démonstration, rétablir **30, 20 et 5**. Ni le rapport web ni la page Power BI n’envoient de message.

<details>
<summary><b>À quelles valeurs le statut change-t-il ?</b></summary>

| Évolution du CA | Taux de retour | Statut attendu |
|---:|---:|---|
| −30,1 % | 6 % | Critique, même si les deux motifs sont présents |
| −30,0 % | 5 % | À surveiller |
| −20,0 % | 0 % | À surveiller |
| −19,9 % | 5 % | Sans alerte |
| +12,5 % | 5,6 % | À surveiller pour les retours |

Évaluer les valeurs avant arrondi. Dans la page Power BI, une période de référence vide ou égale à zéro rend la variation relative non comparable. Si les retours donnent un signal valide, le conserver. Sinon afficher « Non comparable » quand les informations sont insuffisantes. Les 25 magasins de cet instantané disposent des valeurs nécessaires.

</details>

## Pourquoi 15 917 $ de baisses quand le réseau recule de 2 242 $ ?

Les six magasins en alerte dont les ventes reculent cumulent **15 916,93 $** de baisses. À l’échelle du réseau, les hausses des autres magasins compensent une partie des pertes. Le recul net s’établit alors à **2 242 $** après arrondi.

| Magasin | Écart du CA net | Lecture |
|---|---:|---|
| Québec Lebourgneuf | −4 748,10 $ | Première baisse en valeur |
| Ottawa Merivale | −4 473,61 $ | Deuxième baisse en valeur |
| Quatre autres magasins en alerte et en recul | −6 695,22 $ | Ensemble des autres écarts négatifs retenus |

À eux deux, Québec Lebourgneuf et Ottawa Merivale représentent **57,9 %** des baisses cumulées. Un magasin en croissance peut aussi déclencher une alerte. Montréal Marché Central progresse de 12,5 %, mais affiche un taux de retour de 5,6 %.

## Dans le détail de Québec Lebourgneuf

1. Choisir **Québec** dans le filtre. Deux magasins sur sept demandent une vérification.
2. Sélectionner **Québec Lebourgneuf**. Le panneau compare les mêmes treize semaines des deux périodes en les alignant par rang.
3. Lire **3 327,24 $** de CA, contre **8 075,34 $** auparavant. Les commandes passent de 92 à 78 et le panier moyen de 87,78 $ à 42,66 $.
4. Ouvrir la [fiche du magasin](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow_V2.html#magasins/quebec-lebourgneuf) pour chercher quels produits ou créneaux méritent une analyse.

| Calcul | Formule au niveau du magasin | Contribution |
|---|---|---:|
| Effet volume | Variation du nombre de commandes payées × panier moyen précédent | −1 228,86 $ |
| Effet panier | Commandes payées actuelles × variation du panier moyen | −3 519,24 $ |
| Variation du CA net | Somme des deux contributions | **−4 748,10 $** |

Les calculs utilisent les paniers non arrondis. La décomposition situe l’écart. Elle ne permet pas d’affirmer qu’il y a eu rupture de stock ou changement de prix.

## Vérifier le périmètre dans Power BI

Le tableau donne les résultats de référence du modèle local. Ils ont été retrouvés à l’écran dans Power BI Desktop, en simulant chaque lecteur.

| Profil | Magasins | Commandes payées | CA net | Alertes |
|---|---:|---:|---:|---|
| Auteur, sans simulation | 25 | 2 343 | 132 118,82 $ | 4 critiques et 5 à surveiller |
| Direction du réseau | 25 | 2 343 | 132 118,82 $ | 4 critiques et 5 à surveiller |
| Responsable du Québec | 7 | 683 | 40 586,15 $ | 1 critique et 1 à surveiller |
| Responsable de Québec Lebourgneuf | 1 | 78 | 3 327,24 $ | 1 critique |
| Compte inconnu, ou placé sous le rôle d’un autre | 0 | — | — | Aucun magasin visible |

Dans la **copie locale RLS**, les règles de sécurité sur les lignes comparent l’identité de connexion à celle du rôle et filtrent `dim_store`. La relation sur `store_id` propage ce filtre à `fact_orders`. Chaque rôle a un seul titulaire. Le rôle Direction voit les 25 magasins. La vue auteur sert de témoin : Power BI Desktop n’applique pas les rôles à l’auteur du fichier.

- **Contrôlé dans le moteur.** Dix-huit associations de compte et de rôle ont été interrogées, dont un compte fictif. Seules les trois associations prévues retournent des magasins. Retirer les filtres ou demander Laval par son identifiant ne montre rien de plus.
- **Contrôlé à l’écran.** Dans *Modeling → View as*, un seul rôle et *Other user*. Les trois titulaires, les comptes inversés et un compte fictif ont été essayés. Sous le rôle magasin, effacer les filtres ne fait jamais réapparaître Laval. Le [déroulé et le statut de chaque essai](../powerbi/rapport/sept-pages/DEMONSTRATION.md) sont dans la fiche de démonstration.
- **À distinguer.** Une simulation ne prouve pas une connexion réelle avec les comptes universitaires. Aucun accès au Service n’a été accordé. Les tables des clients et des employés ne sont pas filtrées par ces rôles. La copie privée et ses identifiants ne sont pas distribués avec ce guide. Les rôles d’espace de travail et les autorisations d’export sont distincts de la [sécurité des lignes](https://learn.microsoft.com/fr-fr/fabric/security/service-admin-row-level-security).

## Quel type d’alerte cherchez-vous ?

| Situation | Point de départ |
|---|---|
| Le panier moyen baisse ou les retours augmentent | [Alertes commerciales](../powerbi/rapport/v2/maquette-alertes/README.md) |
| Les données sont anciennes ou le DAG a échoué | [Supervision technique](MONITORING.md) |
| La plateforme est arrêtée volontairement | [Sessions et notifications](RUNBOOK.md#alertes-et-e-mails-facultatif) |
| Les chiffres web diffèrent de Desktop | [Rapport et contrôles](POWER_BI.md) |

[Retour au chapitre 6](README.md#chapitre-6) · [Suite du parcours](../powerbi/rapport/v2/captures/README.md)
