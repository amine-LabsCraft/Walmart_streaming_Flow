[Projet](../../../README.md) / [airflow](../..) / [walmart_dbt](..) / **snapshots**

# Historique des changements

![Historique des changements](../../../Docs/images/dossiers/snapshots.png)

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
