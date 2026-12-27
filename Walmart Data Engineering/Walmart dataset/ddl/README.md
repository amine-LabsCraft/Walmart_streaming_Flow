[Magasin](../../../README.md) / [Walmart Data Engineering](../../README.md) / [Walmart dataset](../README.md) / **ddl**

# La trace d’un changement

Une commande retournée garde son identifiant. La base lui attribue un nouveau numéro de version pour que la prochaine copie retrouve la modification.

[![Allée 2 · Copier — Même ticket → Nouveau statut → Nouvelle version](../../../Docs/images/dossiers/visite-schema.svg)](../../../README.md#2-copier-les-changements)

<!-- visite:schema -->

**[▶ Film · 1 min 45 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#schema)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#schema) · [Dossier suivant →](../../../airflow/README.md)

> **[Chapitre 1 · Un panier de 42 $](../../../Docs/README.md#chapitre-1)** · Étape 7 sur 7
>
> PostgreSQL donne un nouveau numéro de version à la commande. La prochaine livraison saura ainsi la retrouver, même si l’achat a déjà plusieurs minutes.

### Les identifiants stables

Le schéma définit six tables. Le numéro de commande identifie le panier entier. Un second identifiant distingue chaque ligne. Deux articles du même ticket partagent le premier numéro.

<details>
<summary><b>Le numéro qui bouge</b></summary>

Le script de mise à niveau ajoute la séquence et les déclencheurs. Une modification des commandes ou de leurs lignes reçoit une nouvelle version. Les autres tables utilisent leur date de mise à jour.

</details>

<details>
<summary><b>Un essai sur papier</b></summary>

Imaginez que la commande 81 soit en attente en version 500, puis payée en version 517. Le traitement cherchera les changements récents et retrouvera toujours la commande 81.

</details>

[Ouvrir `001_streaming_source_upgrade.sql`](001_streaming_source_upgrade.sql) · [Retrouver les états observés](../../../airflow/walmart_dbt/snapshots/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Un trou dans les numéros prouve-t-il qu’une vente manque ?</b></summary>

Non. La séquence sert aux commandes et aux lignes. Une transaction annulée peut aussi consommer un numéro. Pour vérifier une vente, suivez sa clé métier.

[Consulter `001_streaming_source_upgrade.sql`](001_streaming_source_upgrade.sql)

</details>

<details>
<summary><b>Voir comment les numéros changent à la caisse</b></summary>

![Attribution et relecture des numéros de version](../../../Docs/images/accueil/numeros.svg)

Après un changement de statut, cherchez le même numéro de commande. Le numéro de version permet de retrouver le changement, la clé de commande permet de mettre à jour le bon ticket.

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Schéma de la base source](../../../Docs/images/dossiers/ddl.png)

</details>

Ces scripts SQL créent les tables et ajoutent le suivi des changements.

| Fichier | Rôle |
|---|---|
| [walmart_schema.sql](walmart_schema.sql) | Crée les 6 tables et leurs clés primaires |
| [001_streaming_source_upgrade.sql](001_streaming_source_upgrade.sql) | Ajoute `employee_id`, `change_version`, la séquence et les déclencheurs |

## Pourquoi `change_version` ?

Chaque ajout ou modification dans `orders` et `order_items` reçoit le numéro suivant d'une séquence. L'ingestion peut ainsi demander « tout ce qui a changé depuis le numéro N ».

Les quatre autres tables utilisent `updated_timestamp`. Une suppression ne laisse aucune trace : elle n'est donc pas détectée.

Le second script prévoit une mise à niveau d’une base existante. Consultez les opérations de migration avant de le relancer.

Lecture des changements : [walmart_ingestion.py](../../../airflow/dags/walmart_ingestion.py)

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [La livraison des changements](../../../airflow/dags/README.md)

<!-- histoire -->

## Chapitre 2 · La livraison de 15 h

Quand la caisse transmet-elle un changement ?

**[Suite · Le quai de livraison →](../../../airflow/README.md)**

[← Une commande dans Order Pulse](../README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-1) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
