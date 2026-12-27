[Magasin](../../../../README.md) / [airflow](../../../README.md) / [walmart_dbt](../../README.md) / [tests](../README.md) / **generic**

# Les tests réutilisables

La règle est définie une seule fois en SQL. Un modèle lui fournit les noms de colonnes, le seuil et, selon le test, la tolérance à appliquer.

[![Allée 4 · Contrôler — 2 × 6,47 $ → 12,94 $ attendus → Écart contrôlé](../../../../Docs/images/dossiers/visite-generic.svg)](../../../../README.md#4-contrôler-la-qualité)

<!-- visite:generic -->

**[▶ Film · 1 min 26 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#generic)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#generic) · [Dossier suivant →](../README.md)

> **[Chapitre 3 · Un ticket, plusieurs lignes](../../../../Docs/README.md#chapitre-3)** · Étape 8 sur 14
>
> Pour éviter cette erreur, on repart de chaque ligne. Deux unités à 6,47 $ donnent 12,94 $. Les autres lignes de notre exemple doivent ensemble représenter 29,06 $.

### Trois contrôles réutilisables

Le premier compare une valeur à un seuil. Le deuxième rapproche le montant de la quantité multipliée par le prix. Le troisième vérifie que la modification suit la création.

<details>
<summary><b>Un centime de tolérance</b></summary>

Pour deux unités à 6,47 $, le montant attendu est 12,94 $. Une valeur de 12,97 $ s’écarte de trois centimes et échoue. Une valeur absente relève du test de présence.

</details>

[Ouvrir `test_line_amount_consistency.sql`](test_line_amount_consistency.sql) · [Voir les règles appliquées à Silver](../../models/silver_t/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Un montant de 12,95 $ au lieu de 12,94 $ déclenche-t-il le test de cohérence ?</b></summary>

Avec des valeurs décimales exactes, l’écart vaut un centime. La condition par défaut exige un écart strictement supérieur à 0,01. Un montant de 12,96 $ échouerait.

[Consulter `test_line_amount_consistency.sql`](test_line_amount_consistency.sql)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Tests réutilisables](../../../../Docs/images/dossiers/tests-generic.png)

</details>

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

---

[Plan des allées](../../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [La vitrine Power BI](../../../../powerbi/README.md)

<!-- histoire -->

## La suite du ticket

Pourquoi la vérification des totaux ne passe-t-elle qu’une fois ?

**[Suite · Le contrôle des tickets →](../README.md)**

[← Le panier et son contexte](../../models/silver_b/README.md) · [Sommaire du chapitre](../../../../Docs/README.md#chapitre-3) · [Racine](../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../Docs/films/README.md)

</details>

<!-- /histoire -->
