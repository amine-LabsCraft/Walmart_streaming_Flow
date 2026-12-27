[Magasin](../../../README.md) / [airflow](../../README.md) / [walmart_dbt](../README.md) / **tests**

# Le contrôle des tickets

Chaque test SQL cherche des anomalies. Les lignes renvoyées indiquent ce qui enfreint la règle. La sévérité détermine si l’exécution doit s’arrêter.

[![Allée 4 · Contrôler — Règle SQL → Lignes en défaut → Décision](../../../Docs/images/dossiers/visite-tests.svg)](../../../README.md#4-contrôler-la-qualité)

<!-- visite:tests -->

**[▶ Film · 1 min 59 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#tests)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#tests) · [Dossier suivant →](../models/gold/ephemeral/README.md)

> **[Chapitre 3 · Un ticket, plusieurs lignes](../../../Docs/README.md#chapitre-3)** · Étape 9 sur 14
>
> Les montants concordent. Les contrôles Silver laissent passer le lot. Avant de publier les ventes, une autre question se pose. Quel état de la commande gardera-t-on en mémoire ?

### Que renvoie un test ?

La requête recherche les cas qui contredisent la règle. Une réponse vide est bon signe. Si elle retrouve un ticket, son numéro donne un point de départ pour comprendre le défaut.

<details>
<summary><b>Suivre les trois sélections</b></summary>

Le projet déclare 106 tests sur Silver technique, 6 sur Silver métier et 41 sur Gold. Un rapprochement entre Gold et Silver est sélectionné au stade Gold. Pour connaître les résultats du dernier lot, ouvrez son journal.

</details>

<details>
<summary><b>Deux niveaux de gravité</b></summary>

Un total incohérent ou un employé rattaché au mauvais magasin provoque une erreur. Une heure de vente en magasin inhabituelle ou un rôle inattendu peut produire un avertissement.

</details>

<details>
<summary><b>Où sont les autres tests ?</b></summary>

Ce dossier garde les règles particulières et les tests réutilisables. De nombreux contrôles plus simples sont déclarés à côté des modèles, dans leurs fichiers YAML.

</details>

<details>
<summary>Explorer le sous-dossier</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [generic](generic/README.md) | Les tests réutilisables |

</details>

[Ouvrir `assert_fact_order_totals.sql`](assert_fact_order_totals.sql) · [Identifier les contrôles avant Gold](../../dags/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Pourquoi la vérification des totaux ne passe-t-elle qu’une fois ?</b></summary>

Le rapprochement exige les deux côtés de la comparaison. La sélection Gold le lance après la construction des faits. On compte 106 tests techniques, 6 tests métier et 41 tests Gold, soit 153 règles distinctes.

[Consulter `assert_fact_order_totals.sql`](assert_fact_order_totals.sql)

</details>

<details>
<summary><b>Scanner les trois étapes de contrôle</b></summary>

![Code-barres des 106, 6 et 41 contrôles déclarés](../../../Docs/images/accueil/code_barres.svg)

Repérez les 41 contrôles Gold. En mode direct, une erreur peut concerner des tables déjà visibles. Avec un schéma candidat, elle empêche la copie vers la destination prévue.

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Tests de qualité](../../../Docs/images/dossiers/tests.png)

</details>

Le projet déclare 153 tests. La plupart sont déclarés dans les fichiers `.yml` des [modèles](../models). Ce dossier contient les règles propres au supermarché.

| Test | Ce qu'il vérifie | En cas d'échec |
|---|---|---|
| [assert_fact_order_totals](assert_fact_order_totals.sql) | Aucune commande manquante ou en trop entre Silver et Gold. Aucun montant nul au sens SQL. Le total brut et la somme des lignes diffèrent d’au plus un centime | Erreur |
| [assert_fact_lines_match_silver](assert_fact_lines_match_silver.sql) | Une ligne absente, en double, déplacée ou dont la quantité a changé | Erreur |
| [assert_fact_amounts_match_silver](assert_fact_amounts_match_silver.sql) | Les montants brut, net et retourné recalculés indépendamment de Gold | Erreur |
| [assert_order_employee_store](assert_order_employee_store.sql) | L'employé travaille dans le magasin de la commande | Erreur |
| [assert_in_store_orders_within_opening_hours](assert_in_store_orders_within_opening_hours.sql) | Une vente en magasin a lieu entre 7 h et 23 h | Avertissement |
| [assert_order_handled_by_right_role](assert_order_handled_by_right_role.sql) | Un caissier ou un préparateur a traité la commande | Avertissement |
| [generic](generic) | Trois tests réutilisables | Selon la colonne |

Les [scénarios locaux](../../../tests/README.md) introduisent volontairement des écarts. Les tests dbt, eux, examinent les tables du lot.

Répartition complète : [DATA_MODEL.md](../../../Docs/DATA_MODEL.md#tests-de-qualité)

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers)

<!-- histoire -->

## La suite du ticket

Un client inscrit sans achat peut-il figurer dans son historique ?

**[Suite · Avant la prise d’historique →](../models/gold/ephemeral/README.md)**

[← Les tests réutilisables](generic/README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-3) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
