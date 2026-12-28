[Magasin](../../../README.md) / [airflow](../../README.md) / [walmart_dbt](../README.md) / **models**

# Le parcours des modèles

Pour suivre une ligne de commande, partez de sa source Bronze. Retrouvez ensuite sa clé dans Silver et son montant net dans Gold.

[![Allée 3 · Transformer — 6 sources → 7 tables Silver → 8 tables Gold](../../../Docs/images/dossiers/visite-modeles.svg)](../../../README.md#3-transformer-avec-dbt)

<!-- visite:modeles -->

**[▶ Film · 1 min 25 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#modeles)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#modeles) · [Dossier suivant →](silver_b/README.md)

> **[Chapitre 3 · Un ticket, plusieurs lignes](../../../Docs/README.md#chapitre-3)** · Étape 6 sur 14
>
> Les six tables sont prêtes. Les lignes d’articles donnent les quantités et les prix. L’en-tête de la commande donne le statut du paiement.

### Lire le plan de gauche à droite

Les six sources alimentent six modèles techniques. Un modèle métier rassemble leurs informations dans Silver. Gold présente les données sous la forme d’une table de ventes et de sept tables de contexte.

<details>
<summary><b>Compter les modèles</b></summary>

Le projet compte aussi cinq requêtes éphémères. Leur SQL est inséré dans d’autres requêtes. Voilà pourquoi le nombre de modèles du projet dépasse celui des tables visibles dans l’entrepôt.

</details>

<details>
<summary>Explorer les 4 sous-dossiers</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [sources](sources/README.md) | La porte d’entrée de dbt |
| [silver_t](silver_t/README.md) | Une version par clé |
| [silver_b](silver_b/README.md) | Le panier et son contexte |
| [gold](gold/README.md) | L’étoile des ventes |

</details>

[Ouvrir `obt_b.sql`](silver_b/obt_b.sql) · [Passer au modèle en étoile](gold/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Où chercher si la ligne existe mais que son magasin manque ?</b></summary>

Vérifiez d’abord la clé dans Silver technique, puis la jointure de `obt_b`. Si la clé est présente, suivez le magasin dans son historique puis dans la dimension courante.

[Consulter `obt_b.sql`](silver_b/obt_b.sql)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Modèles dbt](../../../Docs/images/dossiers/models.png)

</details>

| Dossier | Schéma Databricks | Modèles | Construction |
|---|---|---:|---|
| [sources](sources) | `bronze_local` | 6 sources | Remplies par Airflow |
| [silver_t](silver_t) | `silver_t` | 6 | Incrémentale |
| [silver_b](silver_b) | `silver_b` | 1 | Reconstruite |
| [gold](gold) | `gold` | 8 tables et 5 requêtes éphémères | Reconstruite |

## Une commande, quatre couches

[![La commande 10150 : quatre lignes et 96,95 $ dans Bronze, Silver technique, Silver métier et Gold](../../../Docs/images/essai-databricks.png)](../../../Docs/images/essai-databricks.png)

La commande 10150 garde ses quatre lignes et son montant de 96,95 $ dans chaque couche. La requête a été lancée dans Databricks le 28 décembre 2026 à 10 h 40 UTC.

## Les dépendances

Le schéma montre les dépendances entre modèles. Les [snapshots](../snapshots) sont dans leur propre dossier : ils lisent `silver_t` et alimentent quatre dimensions.

Vue complète des dépendances : [projet dbt](..)

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [La porte d’entrée de dbt](sources/README.md)

<!-- histoire -->

## La suite du ticket

Une référence client manque. La ligne de vente disparaît-elle ?

**[Suite · Le panier et son contexte →](silver_b/README.md)**

[← Les référentiels dbt](../seeds/README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-3) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
