[Projet](../../../../README.md) / [airflow](../../..) / [walmart_dbt](../..) / [models](..) / **silver_b**

# Silver métier

![Silver métier](../../../../Docs/images/dossiers/silver-b.png)

[obt_b.sql](obt_b.sql) réunit la commande, le client, le produit, l'employé et le magasin dans une seule grande table.

- **Grain :** une ligne par `order_item_id`.
- **Construction :** la table est entièrement refaite à chaque exécution.
- **Jointures :** une boucle Jinja les écrit à partir d'une liste de tables.
- **Lignes sans correspondance :** les `LEFT JOIN` les gardent, et les tests signalent un client, un produit ou un magasin manquant.

Les 6 tests sont décrits dans [obt_b.yml](obt_b.yml).

Étape suivante : [table de faits](../gold/fact)
