[Magasin](../../../../README.md) / [airflow](../../../README.md) / [walmart_dbt](../../README.md) / [models](../README.md) / **gold**

# L’étoile des ventes

Le montant d’une ligne se trouve dans la table de faits. Pour le ventiler par province ou par mois, suivez les clés vers les dimensions magasin et date.

[![Allée 3 · Transformer — 7 dimensions → Faits de vente → Analyse](../../../../Docs/images/dossiers/visite-gold.svg)](../../../../README.md#3-transformer-avec-dbt)

<!-- visite:gold -->

**[▶ Film · 1 min 26 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#gold)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#gold) · [Dossier suivant →](fact/README.md)

> **[Chapitre 3 · Un ticket, plusieurs lignes](../../../../Docs/README.md#chapitre-3)** · Étape 13 sur 14
>
> Les sept dimensions entourent les lignes de vente. Qu’on regarde la province ou le produit, l’ensemble du panier doit toujours rapporter 42 $ ce lundi.

### Pourquoi une étoile ?

Au centre, les faits portent les montants et les quantités. Tout autour, les dimensions donnent un sens à ces chiffres. Une sélection de mois, de province ou de produit limite les lignes qui participent au calcul.

<details>
<summary><b>Choisir le bon calcul</b></summary>

Pour obtenir les ventes du mois, filtrez les dates puis additionnez les montants nets. Pour obtenir le nombre de paniers, comptez les numéros de commande distincts dans ce même ensemble.

</details>

<details>
<summary>Explorer les 3 sous-dossiers</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [ephemeral](ephemeral/README.md) | Avant la prise d’historique |
| [dim](dim/README.md) | Sept façons de lire une vente |
| [fact](fact/README.md) | Du ticket au chiffre d’affaires |

</details>

[Ouvrir `fact_orders.sql`](fact/fact_orders.sql) · [Voir les analyses Power BI](../../../../powerbi/rapport/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Comment calculer le CA net par province sans multiplier les lignes ?</b></summary>

Reliez chaque `store_id` à une seule ligne de `dim_store`, puis sommez `net_sales_amount` par province. Le total toutes provinces doit retrouver celui du fait.

[Consulter `fact_orders.sql`](fact/fact_orders.sql)

</details>

<details>
<summary><b>Relier les mentions du ticket aux dimensions</b></summary>

![Ticket de caisse relié aux sept dimensions Gold](../../../../Docs/images/accueil/ticket_etoile.svg)

Pour analyser le montant par province, partez du magasin. Pour comparer le prix payé et le prix courant, partez de la ligne d’achat puis cherchez le produit. Ces deux questions ne mobilisent pas la même dimension.

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Modèle Gold](../../../../Docs/images/star_schema.png)

</details>

Gold est la couche lue par Power BI : une table de faits entourée de sept dimensions.

| Dossier | Contenu |
|---|---|
| [fact](fact) | `fact_orders`, les ventes |
| [dim](dim) | 7 dimensions, le contexte des ventes |
| [ephemeral](ephemeral) | 5 requêtes qui préparent l'historique |

## Répondre à une question

| Question | Mesure | Dimension |
|---|---|---|
| Quel revenu par mois ? | `SUM(net_sales_amount)` | `dim_date` |
| Combien de commandes en ligne ? | `COUNT(DISTINCT order_id)` | `dim_order_profile` |
| Quelle catégorie se vend le mieux ? | `SUM(quantity)` | `dim_product` |

`SUM(quantity)` compte aussi les commandes annulées ou retournées. Filtrez sur `is_net_sale` pour garder les commandes payées. Pour exclure aussi les lignes inactives, vérifiez les règles de [fact_orders](fact/README.md).

Rapport : [POWER_BI.md](../../../../Docs/POWER_BI.md) · Détails : [DATA_MODEL.md](../../../../Docs/DATA_MODEL.md)

---

[Plan des allées](../../../../Docs/README.md#visiter-les-dossiers)

<!-- histoire -->

## La suite du ticket

Le ticket de 42 $ est retourné. Que reste-t-il à compter ?

**[Suite · Du ticket au chiffre d’affaires →](fact/README.md)**

[← Sept façons de lire une vente](dim/README.md) · [Sommaire du chapitre](../../../../Docs/README.md#chapitre-3) · [Racine](../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../Docs/films/README.md)

</details>

<!-- /histoire -->
