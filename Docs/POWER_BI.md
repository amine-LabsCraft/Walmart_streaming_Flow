[Accueil](../README.md) / [Documentation](README.md) / **Power BI**

# Lire et présenter le rapport Power BI

[Rapport web](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow.html) · [Galerie](../powerbi/rapport/captures/README.md) · [Alertes et RLS](ALERTES_MAGASINS.md) · [Film du projet](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#power)

## Quel support ouvrir ?

| Support | Usage | Limite |
|---|---|---|
| [Rapport Power BI](../powerbi/rapport/conception.md) | Examiner sept pages en mode Import, avec une fiche accessible depuis Magasins | Les chiffres dépendent du dernier chargement du modèle |
| [Version web](../powerbi/rapport/site/README.md) | Parcourir les sept pages hors ligne, sans Desktop | Les 285 sélections proviennent de l’export. La page montre les 25 magasins à toute personne qui l’ouvre |
| [PDF navigable](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/partage/Walmart_Streaming_Flow.pdf) | Imprimer ou feuilleter les pages et les fiches des magasins | Une période fixe, sans filtre |
| [Page Alertes](../powerbi/rapport/alertes/README.md) | Essayer les seuils et comprendre la règle | La page web montre tous les magasins simulés |
| [Démonstration des trois rôles](../powerbi/rapport/alertes/demonstration.md) | Montrer dans Desktop ce que voient la direction, la région et le magasin | Le fichier Power BI reste sur le poste. Rien n’est publié dans le Service |

Pour naviguer dans les fichiers HTML, ouvrez-les depuis une copie locale en conservant l’arborescence. Sur GitHub, utilisez les captures et les explications en ligne.

## De la vente à la décision

| Page | Question à poser | Vérification |
|---|---|---|
| Accueil | Où commencer ? | Ouvrir Ventes puis revenir à l’accueil |
| Ventes | Comment évolue le réseau ? | 2 343 commandes payées et 132 118,82 $ de CA net sur la période témoin |
| Écarts | La variation vient-elle du volume ou du panier ? | La somme des deux effets doit retrouver la variation en dollars |
| Magasins | Qui contribue à la baisse ? | Comparer les magasins puis ouvrir la fiche de Québec Lebourgneuf |
| Produits | Les meilleures ventes en dollars sont-elles aussi les plus vendues ? | Basculer entre CA net et quantités |
| Clients et horaires | À quel moment les achats se concentrent-ils ? | Vérifier la durée couverte par chaque créneau |
| [Alertes](ALERTES_MAGASINS.md) | Où intervenir en premier ? | Reproduire les 4 cas critiques et les 5 cas à surveiller |

La période témoin va du **13 juillet au 11 octobre 2026**, comparée aux 91 jours précédents. Les chiffres concernent les données simulées agrégées du rapport. Le panier de Camille à 42 $ est un exemple pédagogique indépendant.

## Du modèle à l’écran

`fact_orders` contient une ligne par article de commande. Les sept dimensions métier permettent de filtrer par date, heure, magasin, produit, client, employé et profil de commande. Voir le [modèle de données](DATA_MODEL.md) et les [mesures du rapport](../powerbi/rapport/mesures/README.md).

- **Commandes passées.** Compter les numéros de commande distincts. Additionner les lignes gonflerait le résultat.
- **Ventes nettes.** Additionner `net_sales_amount`. Un retour intégral a déjà ramené cette contribution à zéro.
- **Panier moyen.** Diviser le CA net par les commandes payées sur le même périmètre. Utiliser les valeurs non arrondies pour les comparaisons.
- **Retours en valeur.** Diviser les montants retournés par la somme du CA net et des montants retournés. Un dénominateur nul ne donne pas un taux de 0 %.

<a id="actualisation-fiable"></a>

### Quand les chiffres changent-ils ?

Le DAG horaire met à jour les tables lorsque la plateforme fonctionne. Desktop lit un **import**. Après une publication réussie, l’actualisation du modèle reste une opération distincte. Les pages web, le PDF et les captures conservent les chiffres de leur propre export. Pour comparer deux supports, alignez d’abord la période et les filtres, puis la date du dernier chargement et le périmètre du lecteur.

En mode direct, attendez le succès de tous les contrôles. En mode `publish`, attendez la fin de `publish_gold`. En mode `rehearsal`, les lecteurs de `gold` ne voient pas la répétition. [Détail des modes](RUNBOOK.md#publier-gold-après-validation-facultatif)

### Que démontre la sécurité par rôle ?

Le [scénario de soutenance](ALERTES_MAGASINS.md#vérifier-le-périmètre-dans-power-bi) donne les résultats attendus par profil et les limites des essais. Vérifiez dans Desktop que le lecteur magasin reste sur son établissement après réinitialisation. L’affichage de toutes les provinces par l’auteur sert de témoin. Le HTML et le PDF exposent les 25 magasins simulés.
