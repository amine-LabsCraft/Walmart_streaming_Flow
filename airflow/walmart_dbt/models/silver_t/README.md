[Magasin](../../../../README.md) / [airflow](../../../README.md) / [walmart_dbt](../../README.md) / [models](../README.md) / **silver_t**

# Une version par clé

Chaque modèle conserve la dernière version connue de ses lignes. Le premier passage charge la table, les suivants fusionnent les changements récents.

[![Allée 3 · Transformer — Source Bronze → Filtre commun → Fusion Silver](../../../../Docs/images/dossiers/visite-tech.svg)](../../../../README.md#3-transformer-avec-dbt)

<!-- visite:tech -->

**[▶ Film · 1 min 20 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#tech)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#tech) · [Dossier suivant →](../../seeds/README.md)

> **[Chapitre 3 · Un ticket, plusieurs lignes](../../../../Docs/README.md#chapitre-3)** · Étape 4 sur 14
>
> Les lignes de Camille ont traversé la reprise. Chacune garde son propre identifiant. Toutes portent le même numéro de commande.

### Une ligne par clé

Les modèles de commandes et d’articles utilisent leurs identifiants respectifs. Les modèles clients, magasins, produits et employés utilisent chacun leur propre clé et l’heure de modification.

<details>
<summary><b>Premier lot et lots suivants</b></summary>

Le premier passage charge l’ensemble. Les suivants sélectionnent une partie récente. Une clé connue met à jour la ligne existante et une clé nouvelle ajoute une ligne. Les tests vérifient notamment leur unicité.

</details>

[Ouvrir `orders_t.sql`](orders_t.sql) · [Examiner la fenêtre de reprise](../../macros/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Une ligne a un nouveau processed_at. A-t-elle forcément changé à la caisse ?</b></summary>

Non. Le traitement peut relire une ligne inchangée dans sa marge de reprise. Pour établir une modification métier, comparez `change_version` ou `updated_timestamp` selon la table.

[Consulter `orders_t.sql`](orders_t.sql)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Silver technique](../../../../Docs/images/dossiers/silver-t.png)

</details>

Six modèles tiennent à jour une copie contrôlée de chaque table, avec une ligne par clé.

| Modèle | Clé | Repère |
|---|---|---|
| [orders_t](orders_t.sql) | `order_id` | `change_version` |
| [order_items_t](order_items_t.sql) | `order_item_id` | `change_version` |
| [customers_t](customers_t.sql) | `customer_id` | `updated_timestamp` |
| [products_t](products_t.sql) | `product_id` | `updated_timestamp` |
| [stores_t](stores_t.sql) | `store_id` | `updated_timestamp` |
| [employees_t](employees_t.sql) | `employee_id` | `updated_timestamp` |

- La première exécution charge tout. Les suivantes ne traitent que les lignes récentes.
- La colonne `processed_at` indique quand dbt a traité la ligne.
- Les tests sont décrits dans [silver_t.yml](silver_t.yml). Un test bloquant en échec arrête le DAG avant Gold.

Filtre commun : [macros](../../macros) · Étape suivante : [silver_b](../silver_b)

---

[Plan des allées](../../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Le panier et son contexte](../silver_b/README.md)

<!-- histoire -->

## La suite du ticket

Où sont les données de départ des magasins ?

**[Suite · Les référentiels dbt →](../../seeds/README.md)**

[← Les règles SQL partagées](../../macros/README.md) · [Sommaire du chapitre](../../../../Docs/README.md#chapitre-3) · [Racine](../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../Docs/films/README.md)

</details>

<!-- /histoire -->
