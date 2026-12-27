[Magasin](../../../README.md) / [airflow](../../README.md) / [walmart_dbt](../README.md) / **snapshots**

# L’historique des versions

Quand la source change, le prochain snapshot peut fermer la version précédente et ouvrir la nouvelle. Les bornes de validité permettent de retrouver l’état observé à une date donnée.

[![Allée 3 · Transformer — Prix observé → Changement → Nouvelle version](../../../Docs/images/dossiers/visite-snap.svg)](../../../README.md#3-transformer-avec-dbt)

<!-- visite:snap -->

**[▶ Film · 1 min 32 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#snap)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#snap) · [Dossier suivant →](../models/gold/dim/README.md)

> **[Chapitre 3 · Un ticket, plusieurs lignes](../../../Docs/README.md#chapitre-3)** · Étape 11 sur 14
>
> Entre 14 h 05 et 14 h 09, la commande était en attente. Le passage de 15 h la découvre payée. L’historique ne pourra pas reconstituer ces quatre minutes.

### Une fiche avec une période de validité

Le fichier history_snapshots.yml organise cinq historiques. Lorsqu’un changement est observé, le système ferme la période de l’ancienne version et en ouvre une nouvelle. On appelle ce principe SCD de type 2.

<details>
<summary><b>Ce que le système peut savoir</b></summary>

Un achat peut avoir été en attente puis payé entre deux passages. Le système connaît les états lus à ses passages. Il ne peut pas déduire les états intermédiaires qui lui ont échappé.

</details>

[Ouvrir `history_snapshots.yml`](history_snapshots.yml) · [Voir les colonnes suivies](../models/gold/ephemeral/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Un prix bouge deux fois entre deux passages. Combien de nouveaux prix sont visibles au passage suivant ?</b></summary>

Seul le dernier état observé est disponible. L’historique horaire ne permet donc pas de reconstituer avec certitude un prix intermédiaire jamais lu.

[Consulter `history_snapshots.yml`](history_snapshots.yml)

</details>

<details>
<summary><b>Comparer le prix affiché et celui du ticket</b></summary>

![Étiquettes de prix successives et dates de validité](../../../Docs/images/accueil/etiquettes.svg)

Cherchez le prix valide au moment de la vente. Le ticket permet de retrouver le montant facturé même si le tarif du jour est différent.

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Historique des changements](../../../Docs/images/dossiers/snapshots.png)

</details>

[history_snapshots.yml](history_snapshots.yml) définit cinq tables qui conservent les anciennes versions des données. Cette méthode s'appelle **SCD2**.

| Snapshot | Ce qu'il permet de retrouver |
|---|---|
| `customers_snapshot` | L'ancienne adresse d'un client |
| `products_snapshot` | L'évolution d'un prix |
| `stores_snapshot` | Les changements d'un magasin |
| `employees_snapshot` | Les changements de poste, de salaire ou de magasin |
| `orders_snapshot` | Le passage d'une commande de payée à retournée |

## Lire l'historique d'un prix

```sql
SELECT product_name, price, dbt_valid_from, dbt_valid_to
FROM walmart.snapshots.products_snapshot
WHERE product_id = 1
ORDER BY dbt_valid_from;
```

La version courante est celle dont `dbt_valid_to` vaut `9999-12-31`.

Les snapshots sont pris une fois par heure. Si une valeur change deux fois entre deux exécutions, seule la dernière est enregistrée.

Utilisation : [dimensions Gold](../models/gold/dim)

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers)

<!-- histoire -->

## La suite du ticket

Un produit change de prix. Faut-il recalculer les anciennes ventes avec son prix courant ?

**[Suite · Sept façons de lire une vente →](../models/gold/dim/README.md)**

[← Avant la prise d’historique](../models/gold/ephemeral/README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-3) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
