[Projet](../../../../README.md) / [airflow](../../..) / [walmart_dbt](../..) / [tests](..) / **generic**

# Tests réutilisables

![Tests réutilisables](../../../../Docs/images/dossiers/tests-generic.png)

| Test | Échoue si | Exemple |
|---|---|---|
| [greater_than](greater_than.sql) | La valeur est inférieure ou égale au seuil | Un prix doit dépasser 0 |
| [line_amount_consistency](test_line_amount_consistency.sql) | Le montant diffère de quantité × prix de plus de 0,01 | 2 × 6,47 = 12,94 |
| [valid_timestamp_order](test_valid_timestamp_order.sql) | La modification précède la création | `updated_timestamp` après `created_timestamp` |

Ces tests ignorent les valeurs vides. Le test `not_null` les détecte séparément.

## Utilisation

Dans le fichier `.yml` d'un modèle :

```yaml
- name: price
  data_tests:
    - greater_than:
        arguments:
          value: 0
```

Exemples : [silver_t.yml](../../models/silver_t/silver_t.yml)
