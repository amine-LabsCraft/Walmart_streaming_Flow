[Magasin](../../../../../README.md) / [airflow](../../../../README.md) / [walmart_dbt](../../../README.md) / [models](../../README.md) / [gold](../README.md) / **fact**

# Du ticket au chiffre d’affaires

Un ticket de 42 $ peut occuper trois lignes. Sa valeur nette dépend du statut et de l’activité de la commande et de ses lignes.

[![Allée 3 · Transformer — Ticket de 42 $ → Retour intégral → 0 $ net](../../../../../Docs/images/dossiers/visite-fact.svg)](../../../../../README.md#3-transformer-avec-dbt)

<!-- visite:fact -->

**[▶ Film · 2 min 14 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#fact)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#fact) · [Dossier suivant →](../../../analyses/README.md)

> **[Chapitre 3 · Un ticket, plusieurs lignes](../../../../../Docs/README.md#chapitre-3)** · Étape 14 sur 14
>
> Lundi soir, le calcul est juste. Une commande payée, 42 $ de ventes nettes. Mardi à 10 h 20, Camille retourne la totalité du panier. Que doit afficher le rapport pour lundi ?

### Trois montants pour une ligne

Le montant initial garde la valeur facturée. Le montant net mesure la contribution actuelle aux ventes. Le montant retourné isole ce qui a été rendu. Ces colonnes répondent à des questions différentes.

<details>
<summary><b>Lundi, après paiement</b></summary>

La commande et ses lignes sont actives. Les trois montants nets des articles s’additionnent pour donner 42 $. Le montant retourné vaut encore zéro. La quantité de chaque ligne est déjà intégrée à son montant.

</details>

<details>
<summary><b>Mardi, après le retour</b></summary>

Les trois lignes sont encore présentes. Leur montant initial cumulé reste de 42 $. Elles contribuent désormais pour zéro au net et pour 42 $ aux retours. Le jour de commande reste le lundi.

</details>

<details>
<summary><b>Et si la commande était annulée ?</b></summary>

Un panier en attente ou annulé ne participe pas aux ventes nettes. Un montant net nul ne prouve donc pas un retour. Il faut aussi examiner le statut et la colonne des retours.

</details>

[Ouvrir `fact_orders.sql`](fact_orders.sql) · [Voir le calcul dans Power BI](../../../../../powerbi/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Le ticket de 42 $ est retourné. Que reste-t-il à compter ?</b></summary>

Une commande distincte, 42 $ de montant retourné et 0 $ de vente nette. Le montant initial reste dans `sales_amount`. Déduire encore les retours du net compterait la perte deux fois.

[Consulter `fact_orders.sql`](fact_orders.sql)

</details>

<details>
<summary><b>Suivre le même ticket du lundi au mardi</b></summary>

![Commande de 42 dollars en attente puis payée et retournée](../../../../../Docs/images/accueil/vie_commande.svg)

Ce qui change le mardi est le statut. La date de commande reste celle du lundi. Quand le fait est reconstruit, le total net du lundi tient compte du retour.

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Table de faits](../../../../../Docs/images/dossiers/gold-fact.png)

</details>

[fact_orders.sql](fact_orders.sql) produit une ligne par `order_item_id`. Pour un article acheté en trois exemplaires sur une même ligne, `quantity` vaut 3.

## Colonnes

| Type | Colonnes |
|---|---|
| Identifiants | `order_item_id`, `order_id` |
| Clés des dimensions | `date_key`, `time_key`, `customer_id`, `product_id`, `store_id`, `employee_id`, `order_profile_key` |
| Mesures | `quantity`, `unit_price`, `sales_amount`, `net_sales_amount`, `returned_amount` |
| Horodatages | `order_timestamp`, `processed_at` |

## Quel montant utiliser ?

| Statut | `sales_amount` | `net_sales_amount` | `returned_amount` |
|---|---:|---:|---:|
| Payée, commande et ligne actives | 42 | 42 | 0 |
| Payée, commande ou ligne inactive | 42 | 0 | 0 |
| En attente ou annulée | 42 | 0 | 0 |
| Retournée | 42 | 0 | 42 |

Le revenu se calcule avec `net_sales_amount`. Une commande peut occuper plusieurs lignes : comptez donc les `order_id` distincts. Le prix unitaire ne s'additionne pas.

Tests : [fact_orders.yml](fact_orders.yml)

---

[Plan des allées](../../../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Le contrôle des tickets](../../../tests/README.md)

<!-- histoire -->

## Chapitre 4 · Les 42 $ disparus

Comment savoir si la livraison a pris du retard ?

**[Suite · Les questions ponctuelles →](../../../analyses/README.md)**

[← L’étoile des ventes](../README.md) · [Sommaire du chapitre](../../../../../Docs/README.md#chapitre-3) · [Racine](../../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../../Docs/films/README.md)

</details>

<!-- /histoire -->
