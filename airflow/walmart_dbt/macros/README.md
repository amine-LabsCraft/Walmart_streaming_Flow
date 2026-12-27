[Magasin](../../../README.md) / [airflow](../../README.md) / [walmart_dbt](../README.md) / **macros**

# Les règles SQL partagées

Les six modèles Silver utilisent le même filtre incrémental. Une seule macro exprime la marge de relecture pour les versions et pour les dates.

[![Allée 3 · Transformer — Repère → Marge de reprise → Lignes à relire](../../../Docs/images/dossiers/visite-macros.svg)](../../../README.md#3-transformer-avec-dbt)

<!-- visite:macros -->

**[▶ Film · 1 min 31 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#macros)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#macros) · [Dossier suivant →](../models/silver_t/README.md)

> **[Chapitre 3 · Un ticket, plusieurs lignes](../../../Docs/README.md#chapitre-3)** · Étape 3 sur 14
>
> Les commandes portent un numéro de version. Pour les produits, on regarde l’heure de modification. Une règle commune évite que les modèles oublient la marge de reprise.

### Deux façons de relire

La macro de sélection incrémentale garde une marge de 1 000 versions pour les commandes et les lignes. Pour les quatre autres tables, elle reprend dix minutes autour du repère temporel.

<details>
<summary><b>Nommer les résultats</b></summary>

Une autre macro fixe les noms des schémas pour que le résultat attendu arrive dans Gold. Les macros de suppression sont des outils manuels de maintenance. Elles n’interviennent pas dans le trajet normal du ticket.

</details>

[Ouvrir `incremental_cdc_filter.sql`](incremental_cdc_filter.sql) · [Comparer le filtre en amont](../../dags/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Avec une version maximale de 5 000 et une marge de 1 000, la version 4 000 est-elle relue ?</b></summary>

Non. Le filtre sur les versions est strictement supérieur à 4 000. Pour les horodatages, la borne de dix minutes est incluse. Ces deux comparaisons sont visibles dans la macro.

[Consulter `incremental_cdc_filter.sql`](incremental_cdc_filter.sql)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Macros dbt](../../../Docs/images/dossiers/macros.png)

</details>

Une macro est un morceau de SQL que plusieurs modèles peuvent réutiliser.

| Macro | Rôle | Utilisation |
|---|---|---|
| [incremental_cdc_filter](incremental_cdc_filter.sql) | Garde les lignes récentes, avec une marge de 1 000 versions ou 10 minutes | Les 6 modèles Silver |
| [generate_schema_name](generate_schema_name.sql) | Donne aux schémas leur nom exact, comme `gold` | Automatique |
| [drop_legacy_gold_tables](drop_legacy_gold_tables.sql) | Liste les anciennes tables Gold, et les supprime sur demande | Manuelle |
| [drop_dbt_schema](drop_dbt_schema.sql) | Supprime le schéma `walmart.dbt_schema` | Manuelle |

> `drop_dbt_schema` supprime immédiatement, sans confirmation. `drop_legacy_gold_tables` ne supprime rien sans `apply: true`.

La marge doit rester identique dans [dbt_project.yml](../dbt_project.yml) et dans [walmart_ingestion.py](../../dags/walmart_ingestion.py).

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers)

<!-- histoire -->

## La suite du ticket

Une ligne a un nouveau processed_at. A-t-elle forcément changé à la caisse ?

**[Suite · Une version par clé →](../models/silver_t/README.md)**

[← La porte d’entrée de dbt](../models/sources/README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-3) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
