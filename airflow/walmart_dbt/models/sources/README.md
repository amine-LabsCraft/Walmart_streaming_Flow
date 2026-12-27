[Magasin](../../../../README.md) / [airflow](../../../README.md) / [walmart_dbt](../../README.md) / [models](../README.md) / **sources**

# La porte d’entrée de dbt

Le fichier YAML relie les noms utilisés par dbt aux six tables Bronze. Il définit aussi comment mesurer l’âge de la dernière mise à jour des commandes.

[![Allée 3 · Transformer — Bronze → Déclaration YAML → Fraîcheur](../../../../Docs/images/dossiers/visite-sources.svg)](../../../../README.md#3-transformer-avec-dbt)

<!-- visite:sources -->

**[▶ Film · 1 min 23 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#sources)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#sources) · [Dossier suivant →](../../macros/README.md)

> **[Chapitre 3 · Un ticket, plusieurs lignes](../../../../Docs/README.md#chapitre-3)** · Étape 2 sur 14
>
> La déclaration de source indique à dbt où trouver les commandes dans Databricks. Une question demeure. Quand le dernier achat est-il arrivé ?

### Où commence le calcul ?

Le fichier sources.yml nomme les six tables déjà livrées. Une déclaration dit à dbt où les lire. Par défaut, le projet les cherche dans le schéma bronze_local.

<details>
<summary><b>Le dernier signe de vie</b></summary>

La fraîcheur compare une date récente à l’heure du contrôle. Une commande trop ancienne mérite une vérification. Ce signal seul ne distingue pas un magasin calme d’une livraison en retard.

</details>

[Ouvrir `sources.yml`](sources.yml) · [Comparer avec les alertes du DAG](../../../monitoring/prometheus/rules/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Deux heures sans commande suffisent-elles à arrêter le DAG ?</b></summary>

La règle de fraîcheur de `orders` émet un avertissement au-delà de deux heures. Regardez si le générateur était actif avant de conclure à une panne de copie.

[Consulter `sources.yml`](sources.yml)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Sources dbt](../../../../Docs/images/dossiers/sources.png)

</details>

[sources.yml](sources.yml) déclare les 6 tables Bronze que dbt a le droit de lire.

| Table | Repère de changement |
|---|---|
| `orders`, `order_items` | `change_version` |
| `customers`, `products`, `stores`, `employees` | `updated_timestamp` |

La fraîcheur n'est contrôlée que sur `orders`. Au-delà de 2 heures, dbt avertit sans arrêter le DAG, car le générateur ne tourne pas en permanence.

Le schéma lu est `bronze_local`. La variable `WALMART_BRONZE_SCHEMA` permet d'en choisir un autre.

Étape suivante : [silver_t](../silver_t)

---

[Plan des allées](../../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Une version par clé](../silver_t/README.md)

<!-- histoire -->

## La suite du ticket

Avec une version maximale de 5 000 et une marge de 1 000, la version 4 000 est-elle relue ?

**[Suite · Les règles SQL partagées →](../../macros/README.md)**

[← L’entrepôt dbt](../../README.md) · [Sommaire du chapitre](../../../../Docs/README.md#chapitre-3) · [Racine](../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../Docs/films/README.md)

</details>

<!-- /histoire -->
