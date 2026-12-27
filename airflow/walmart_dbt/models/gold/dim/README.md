[Magasin](../../../../../README.md) / [airflow](../../../../README.md) / [walmart_dbt](../../../README.md) / [models](../../README.md) / [gold](../README.md) / **dim**

# Sept façons de lire une vente

Date, heure locale, profil de commande, client, produit, magasin et employé donnent chacun un axe d’analyse au ticket.

[![Allée 3 · Transformer — Clé du fait → Dimension → Libellé lisible](../../../../../Docs/images/dossiers/visite-dim.svg)](../../../../../README.md#3-transformer-avec-dbt)

<!-- visite:dim -->

**[▶ Film · 1 min 26 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#dim)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#dim) · [Dossier suivant →](../README.md)

> **[Chapitre 3 · Un ticket, plusieurs lignes](../../../../../Docs/README.md#chapitre-3)** · Étape 12 sur 14
>
> Le prix en rayon pourra changer demain. La ligne d’achat, elle, conserve le prix facturé à Camille. On peut maintenant retrouver la date, le magasin et le produit.

### Les repères calculés

Une table décrit les jours, une autre les 24 heures de la journée. La dimension de profil regroupe les combinaisons utilisées pour décrire la commande. Les clés du fait relient ces repères à chaque ligne.

<details>
<summary><b>Les quatre fiches courantes</b></summary>

Les dimensions client, produit, magasin et employé retiennent les versions courantes. Consulter un ancien libellé demande de remonter à son historique. Pour le prix facturé, lisez la ligne du ticket.

</details>

[Ouvrir `dim_product.sql`](dim_product.sql) · [Retrouver les anciens prix](../../../snapshots/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Un produit change de prix. Faut-il recalculer les anciennes ventes avec son prix courant ?</b></summary>

Le prix courant décrit le catalogue. Le fait conserve le prix lors de l’achat et le montant de la ligne. Utilisez ces valeurs pour les ventes historiques.

[Consulter `dim_product.sql`](dim_product.sql)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Dimensions Gold](../../../../../Docs/images/dossiers/gold-dim.png)

</details>

| Dimension | Une ligne par | Origine |
|---|---|---|
| [dim_date](dim_date.sql) | Jour, de 2024 à la fin de l'année suivante | Calculée |
| [dim_time](dim_time.sql) | Heure de la journée, 24 lignes | Calculée |
| [dim_order_profile](dim_order_profile.sql) | Paiement et statut, 20 lignes | Calculée |
| [dim_customer](dim_customer.sql) | Client | `customers_snapshot` |
| [dim_product](dim_product.sql) | Produit | `products_snapshot` |
| [dim_store](dim_store.sql) | Magasin | `stores_snapshot` |
| [dim_employee](dim_employee.sql) | Employé | `employees_snapshot` |

Les quatre dernières ne gardent que la version courante. Les anciennes versions restent dans les [snapshots](../../../snapshots).

`dim_order_profile` regroupe le canal, le moyen de paiement et le statut. Elle évite de répéter ces textes sur chaque ligne de vente.

Chaque clé est testée unique et non vide dans [dims.yml](dims.yml).

---

[Plan des allées](../../../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Du ticket au chiffre d’affaires](../fact/README.md)

<!-- histoire -->

## La suite du ticket

Comment calculer le CA net par province sans multiplier les lignes ?

**[Suite · L’étoile des ventes →](../README.md)**

[← L’historique des versions](../../../snapshots/README.md) · [Sommaire du chapitre](../../../../../Docs/README.md#chapitre-3) · [Racine](../../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../../Docs/films/README.md)

</details>

<!-- /histoire -->
