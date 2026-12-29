[Magasin](../../../README.md) / [Walmart Data Engineering](../../README.md) / [Walmart dataset](../README.md) / **data**

# Les six fichiers de départ

Pour lire un ticket, retrouvez son numéro dans les commandes, puis cherchez toutes ses occurrences dans les lignes d’articles.

[![Allée 1 · Générer — 10 000 tickets → 30 021 lignes → 6 fichiers CSV](../../../Docs/images/dossiers/visite-csv.svg)](../../../README.md#1-générer-les-ventes)

<!-- visite:csv -->

**[▶ Film · 1 min 53 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#csv)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#csv) · [Dossier suivant →](../docker-init/README.md)

> **[Chapitre 1 · Un panier de 42 $](../../../Docs/README.md#chapitre-1)** · Étape 2 sur 7
>
> Avant la première vente simulée, il y avait déjà 10 000 commandes dans six fichiers. Le ticket de Camille est notre exemple pour la suite. Inutile de le chercher dans ces CSV.

### Quatre listes pour décrire le magasin

Les fichiers stores et employees décrivent 25 magasins et 250 employés. Les fichiers products et customers ajoutent 500 produits et 2 000 clients. Leurs identifiants relient ces listes aux ventes.

<details>
<summary><b>Deux fichiers pour un achat</b></summary>

Cherchez la commande 1 dans orders.csv. Son numéro se retrouve cinq fois dans order_items.csv. Ces cinq lignes désignent les articles associés à la même commande.

</details>

<details>
<summary><b>Lisez les quantités</b></summary>

Les quantités du premier ticket sont 3, 4, 3, 1 et 2. En les additionnant, on obtient 13 unités pour 4 202,65 $. Une commande, cinq lignes et treize unités répondent à trois questions différentes.

</details>

<details>
<summary><b>Le point de départ</b></summary>

L’ensemble contient 10 000 commandes et 30 021 lignes. Camille est un exemple inventé pour suivre le fonctionnement du système après cette première importation.

</details>

[Ouvrir `order_items.csv`](order_items.csv?raw=true) · [Compter les tickets dans Gold](../../../airflow/walmart_dbt/models/gold/fact/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Pourquoi trouve-t-on trois fois plus de lignes que de commandes ?</b></summary>

Une ligne décrit un produit dans un panier. Un panier de trois produits différents donne un seul `order_id` et trois `order_item_id`. La quantité peut encore dépasser trois.

[Consulter `order_items.csv`](order_items.csv?raw=true)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Données de départ](../../../Docs/images/dossiers/data.png)

</details>

Ces six fichiers CSV forment un jeu de données local. Ils sont conservés dans ce dossier et remplissent la base source à sa création, sans service externe. Toutes les données sont synthétiques.

## Reconstituer le premier ticket

Dans [orders.csv](orders.csv), la commande 1 affiche **4 202,65 $**. Retrouvez-la dans les cinq premières lignes de [order_items.csv](order_items.csv?raw=true) et essayez de compter les articles avant d’ouvrir la réponse.

<details>
<summary><b>Un ticket, cinq lignes… combien d’unités ?</b></summary>

| Produit | Quantité | Prix unitaire | Montant |
|---|---:|---:|---:|
| 214 | 3 | 9,23 $ | 27,69 $ |
| 69 | 4 | 441,62 $ | 1 766,48 $ |
| 471 | 3 | 470,71 $ | 1 412,13 $ |
| 263 | 1 | 269,23 $ | 269,23 $ |
| 328 | 2 | 363,56 $ | 727,12 $ |
| **Total** | **13** | | **4 202,65 $** |

Dans le fichier de départ, la commande porte le statut `Pending`. Son montant est connu avant l’encaissement. Pour comprendre ce que cette distinction change dans le rapport, consultez [les règles de vente nette](../../../airflow/walmart_dbt/models/gold/fact/README.md).

</details>

## Les fichiers de la source

| Fichier | Lignes | Clé | Contenu |
|---|---:|---|---|
| [stores.csv](stores.csv) | 25 | `store_id` | Magasins |
| [employees.csv](employees.csv) | 250 | `employee_id` | Employés, poste, salaire et magasin |
| [products.csv](products.csv) | 500 | `product_id` | Produits, catégorie, marque et prix |
| [customers.csv](customers.csv) | 2 000 | `customer_id` | Clients et leur ville |
| [orders.csv](orders.csv) | 10 000 | `order_id` | En-têtes de commandes |
| [order_items.csv](order_items.csv?raw=true) | 30 021 | `order_item_id` | Produits de chaque commande |

Modifier un CSV ne change pas une base déjà créée : ces fichiers ne sont lus qu'au premier démarrage. Recréer la base demande une procédure précise, décrite dans le [RUNBOOK](../../../Docs/RUNBOOK.md#réinitialiser-la-base-source).

Chargement : [docker-init](../docker-init)

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers)

<!-- histoire -->

## La suite du ticket

Je modifie un prix dans un CSV puis je redémarre Docker. Quel prix reste en base ?

**[Suite · Le premier remplissage →](../docker-init/README.md)**

[← La caisse du magasin](../../README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-1) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
