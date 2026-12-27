[Magasin](../../../../README.md) / [airflow](../../../README.md) / [walmart_dbt](../../README.md) / [models](../README.md) / **silver_b**

# Le panier et son contexte

La table `obt_b` réunit les informations d’une ligne de panier avant de les répartir entre faits et dimensions. La clé de lecture reste `order_item_id`.

[![Allée 3 · Transformer — Une ligne → Jointures → Table obt_b](../../../../Docs/images/dossiers/visite-metier.svg)](../../../../README.md#3-transformer-avec-dbt)

<!-- visite:metier -->

**[▶ Film · 1 min 42 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#metier)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#metier) · [Dossier suivant →](../../tests/generic/README.md)

> **[Chapitre 3 · Un ticket, plusieurs lignes](../../../../Docs/README.md#chapitre-3)** · Étape 7 sur 14
>
> Dans obt_b, chaque article retrouve son magasin et sa commande. Si l’on répétait les 42 $ du panier sur trois lignes avant de les additionner, on annoncerait à tort 126 $.

### La taille d’une ligne

Dans obt_b, une ligne représente un article du ticket avec sa quantité. Le modèle lui ajoute les renseignements du client, du magasin, du produit, de l’employé et de la commande.

<details>
<summary><b>Conserver les cas incomplets</b></summary>

Une jointure à gauche conserve la ligne d’achat même si une fiche liée manque. On peut alors repérer le renseignement vide au contrôle. Une disparition silencieuse de la ligne ferait baisser les ventes.

</details>

<details>
<summary><b>Le piège du total</b></summary>

Additionnez 12,94 $, 19,90 $ et 9,16 $. Vous obtenez 42 $. Répéter le total du ticket à côté de chaque ligne puis l’additionner donnerait trois fois ce montant.

</details>

[Ouvrir `obt_b.sql`](obt_b.sql) · [Retrouver les clés en amont](../silver_t/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Une référence client manque. La ligne de vente disparaît-elle ?</b></summary>

Une jointure à gauche conserve la ligne de départ. Les attributs du client peuvent rester vides. Les tests associés permettent de repérer cette anomalie avant son utilisation.

[Consulter `obt_b.sql`](obt_b.sql)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Silver métier](../../../../Docs/images/dossiers/silver-b.png)

</details>

[obt_b.sql](obt_b.sql) réunit la commande, le client, le produit, l'employé et le magasin dans une seule grande table.

- **Grain :** une ligne par `order_item_id`.
- **Construction :** la table est entièrement refaite à chaque exécution.
- **Jointures :** une boucle Jinja les écrit à partir d'une liste de tables.
- **Lignes sans correspondance :** les `LEFT JOIN` les gardent, et les tests signalent un client, un produit ou un magasin manquant.

Les 6 tests sont décrits dans [obt_b.yml](obt_b.yml).

Étape suivante : [table de faits](../gold/fact)

---

[Plan des allées](../../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [L’étoile des ventes](../gold/README.md)

<!-- histoire -->

## La suite du ticket

Un montant de 12,95 $ au lieu de 12,94 $ déclenche-t-il le test de cohérence ?

**[Suite · Les tests réutilisables →](../../tests/generic/README.md)**

[← Le parcours des modèles](../README.md) · [Sommaire du chapitre](../../../../Docs/README.md#chapitre-3) · [Racine](../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../Docs/films/README.md)

</details>

<!-- /histoire -->
