[Magasin](../../../../../README.md) / [airflow](../../../../README.md) / [walmart_dbt](../../../README.md) / [models](../../README.md) / [gold](../README.md) / **ephemeral**

# Avant la prise d’historique

Ces cinq requêtes choisissent les colonnes à suivre à partir de Silver technique. dbt incorpore leur SQL aux requêtes qui construisent les historiques.

[![Allée 3 · Transformer — Silver technique → SQL intégré → Historique](../../../../../Docs/images/dossiers/visite-eph.svg)](../../../../../README.md#3-transformer-avec-dbt)

<!-- visite:eph -->

**[▶ Film · 1 min 17 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#eph)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#eph) · [Dossier suivant →](../../../snapshots/README.md)

> **[Chapitre 3 · Un ticket, plusieurs lignes](../../../../../Docs/README.md#chapitre-3)** · Étape 10 sur 14
>
> Cinq requêtes préparent les informations à conserver. La commande a déjà été payée lorsque dbt vient la lire.

### Cinq préparations discrètes

Les requêtes préparent les commandes, les produits, les clients, les magasins et les employés. dbt intègre chacune à la requête qui enregistre son historique.

<details>
<summary><b>Pourquoi repartir de Silver ?</b></summary>

Un produit qui n’a jamais été vendu peut déjà avoir changé de prix. En lisant la table des produits directement, on peut en conserver la trace même si aucune ligne de vente ne le mentionne.

</details>

[Ouvrir `eph_customers.sql`](eph_customers.sql) · [Remonter à Silver technique](../../silver_t/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Un client inscrit sans achat peut-il figurer dans son historique ?</b></summary>

Oui. Le modèle client lit directement `customers_t`. Il ne dépend pas d’une jointure avec les lignes d’articles d’une commande.

[Consulter `eph_customers.sql`](eph_customers.sql)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Requêtes éphémères](../../../../../Docs/images/dossiers/gold-ephemeral.png)

</details>

Un modèle éphémère ne crée aucune table dans Databricks. dbt insère son code dans la requête qui l'utilise.

| Modèle | Lit | Alimente |
|---|---|---|
| [eph_customers](eph_customers.sql) | `customers_t` | `customers_snapshot` |
| [eph_products](eph_products.sql) | `products_t` | `products_snapshot` |
| [eph_stores](eph_stores.sql) | `stores_t` | `stores_snapshot` |
| [eph_employees](eph_employees.sql) | `employees_t` | `employees_snapshot` |
| [eph_orders](eph_orders.sql) | `orders_t` | `orders_snapshot` |

Ces requêtes lisent `silver_t`, et non `obt_b`. Un client ou un produit sans aucune commande est ainsi conservé.

Étape suivante : [snapshots](../../../snapshots)

---

[Plan des allées](../../../../../Docs/README.md#visiter-les-dossiers)

<!-- histoire -->

## La suite du ticket

Un prix bouge deux fois entre deux passages. Combien de nouveaux prix sont visibles au passage suivant ?

**[Suite · L’historique des versions →](../../../snapshots/README.md)**

[← Le contrôle des tickets](../../../tests/README.md) · [Sommaire du chapitre](../../../../../Docs/README.md#chapitre-3) · [Racine](../../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../../Docs/films/README.md)

</details>

<!-- /histoire -->
