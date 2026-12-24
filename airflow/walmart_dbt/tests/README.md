[Projet](../../../README.md) / [airflow](../..) / [walmart_dbt](..) / **tests**

# Tests de qualité

![Tests de qualité](../../../Docs/images/dossiers/tests.png)

Le projet compte 151 tests. La plupart sont déclarés dans les fichiers `.yml` des [modèles](../models). Ce dossier contient les règles propres au supermarché.

| Test | Ce qu'il vérifie | En cas d'échec |
|---|---|---|
| [assert_fact_order_totals](assert_fact_order_totals.sql) | Le total d'une commande est égal à la somme de ses lignes | Erreur |
| [assert_order_employee_store](assert_order_employee_store.sql) | L'employé travaille dans le magasin de la commande | Erreur |
| [assert_in_store_orders_within_opening_hours](assert_in_store_orders_within_opening_hours.sql) | Une vente en magasin a lieu entre 7 h et 23 h | Avertissement |
| [assert_order_handled_by_right_role](assert_order_handled_by_right_role.sql) | Un caissier ou un préparateur a traité la commande | Avertissement |
| [generic](generic) | Trois tests réutilisables | Selon la colonne |

`assert_fact_order_totals` utilise une table Silver et une table Gold : il est donc lancé aux deux étapes.

Répartition complète : [DATA_MODEL.md](../../../Docs/DATA_MODEL.md#tests-de-qualité)
