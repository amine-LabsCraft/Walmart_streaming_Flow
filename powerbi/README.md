[Magasin](../README.md) / **powerbi**

# La vitrine Power BI

Le rapport part d’une question simple. Quand les ventes bougent, faut-il regarder le nombre de commandes, le panier moyen ou les deux ? L’accueil ouvre six analyses alimentées par les lignes de vente de Gold.

[![Allée 7 · Analyser — Modèle Gold → Mesures DAX → 6 analyses](../Docs/images/dossiers/visite-power.svg)](../README.md#7-analyser-dans-power-bi)

<!-- visite:power -->

**[▶ Film · 1 min 24 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#power)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#power) · [Dossier suivant →](../.claude/README.md)

> **[Chapitre 5 · Ce que le rapport raconte](../Docs/README.md#chapitre-5)** · Étape 1 sur 10
>
> La date de la commande est restée celle du lundi. Après actualisation, son statut est « retournée ». Pour cette commande, le chiffre d’affaires net du lundi passe de 42 $ à 0 $.

### Du réseau au magasin

Ouvrez Ventes et relevez le chiffre d’affaires net. Passez à Écarts pour séparer l’effet du nombre de commandes de celui du panier moyen.

<details>
<summary><b>Une décision à prendre</b></summary>

Dans Alertes, choisissez un magasin. Vérifiez si la baisse des ventes ou les retours expliquent son classement.

</details>

<details>
<summary>Explorer le sous-dossier</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [rapport](rapport/README.md) | Le rapport Power BI de référence |

</details>

[Ouvrir `base.dax`](rapport/mesures/base.dax) · [Parcourir les sept pages](rapport/captures/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Le chiffre d’affaires baisse. Quelle page ouvrir après les ventes ?</b></summary>

Ouvrez Écarts pour séparer l’effet du volume et celui du panier. Comparez ensuite les magasins ou les catégories sur le même périmètre de dates et de canal.

[Consulter `base.dax`](rapport/mesures/base.dax)

</details>

[![Accueil du rapport Power BI et accès aux six analyses](rapport/captures/01-accueil.png)](rapport/captures/README.md)

**Parcourir le rapport** · [Sept pages en images](rapport/captures/README.md) · [Choix page par page](rapport/conception.md)

## Du réseau au magasin

**[Télécharger le rapport interactif · 7 pages avec Alertes](rapport/partage/Walmart_Streaming_Flow.zip?raw=true)** · [Page web](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow.html) · [PDF aux onglets cliquables](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/partage/Walmart_Streaming_Flow.pdf)

Sur la page Alertes, partez des **9 alertes sur 25 magasins**, choisissez le Québec et ouvrez Québec Lebourgneuf. Le panier moyen pèse davantage que le nombre de commandes dans son recul. Le [calcul détaillé](../Docs/ALERTES_MAGASINS.md) explique la différence entre une baisse locale et la variation nette du réseau.

Dans Power BI Desktop, trois rôles limitent chaque responsable à ses magasins. Ce fichier reste local, car il contient les données importées. La [fiche de démonstration](rapport/alertes/demonstration.md) donne les gestes, les résultats par responsable et ce qui reste à prouver. Les filtres de la page web ne remplacent pas ces rôles.

## Six analyses depuis l’accueil

| Destination | Question métier | À comparer |
|---|---|---|
| Ventes | Le réseau vend-il davantage ? | CA net, commandes payées et panier moyen |
| Écarts | La variation vient-elle du volume ou du panier ? | Les deux effets en dollars et leur somme |
| Magasins | Quels points de vente expliquent l’écart ? | CA, volume et retours, avec un détail intégré par magasin |
| Produits | Quels rayons et quelles marques pèsent le plus ? | Ventes, quantités, prix pondéré et part des marques maison |
| Clients et horaires | Quels clients reviennent et à quels moments ? | Fréquence, commandes par heure locale et part en ligne |
| Alertes | Quel magasin examiner en premier ? | Recul du CA, taux de retour, effet du panier et des commandes |

[Modèle Gold](../airflow/walmart_dbt/models/gold/README.md) · [Guide Power BI](../Docs/POWER_BI.md)


---

[Plan des allées](../Docs/README.md#visiter-les-dossiers) · [Le rapport](rapport/README.md)

<!-- histoire -->

## La suite du ticket

Les règles locales suffisent-elles pour agir sur Power BI ?

**[Suite · Les aides locales du projet →](../.claude/README.md)**

[← Quatre tableaux pour un diagnostic](../airflow/monitoring/grafana/dashboards/README.md) · [Sommaire du chapitre](../Docs/README.md#chapitre-5) · [Racine](../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../Docs/films/README.md)

</details>

<!-- /histoire -->
