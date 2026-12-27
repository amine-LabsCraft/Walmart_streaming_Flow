[Magasin](../../../README.md) / [airflow](../../README.md) / [walmart_dbt](../README.md) / **seeds**

# Les référentiels dbt

Ce dossier est prévu pour de petits fichiers de référence que dbt pourrait charger. Il ne contient actuellement aucun CSV.

[![Allée 3 · Transformer — CSV éventuel → Chargement dbt → Référentiel](../../../Docs/images/dossiers/visite-seeds.svg)](../../../README.md#3-transformer-avec-dbt)

<!-- visite:seeds -->

**[▶ Film · 1 min 27 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#seeds)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#seeds) · [Dossier suivant →](../models/README.md)

> **[Chapitre 3 · Un ticket, plusieurs lignes](../../../Docs/README.md#chapitre-3)** · Étape 5 sur 14
>
> Où retrouver le magasin associé à ce panier ? Les magasins ont suivi le même chemin que les produits depuis PostgreSQL. Le dossier des référentiels dbt est encore vide.

### Quand utiliser un référentiel ?

Imaginez une petite liste stable qui associe un code à un libellé. dbt pourrait charger un fichier de référence depuis ce dossier. Aucun chargement de ce type n’est nécessaire dans ce projet.

<details>
<summary><b>Le bon chemin pour les magasins</b></summary>

Les magasins font partie des six fichiers d’initialisation de PostgreSQL. Leurs modifications passent ensuite par Bronze puis Silver. Ajouter une deuxième liste ici créerait deux sources à comparer.

</details>

[Ouvrir `dbt_project.yml`](../dbt_project.yml) · [Voir le chargement réel des CSV](../../../Walmart%20Data%20Engineering/Walmart%20dataset/docker-init/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Où sont les données de départ des magasins ?</b></summary>

Les six CSV du projet sont lus au premier démarrage de PostgreSQL. La base source les fournit ensuite à l’ingestion. Le pipeline ne dépend pas de la commande `dbt seed` pour ces fichiers.

[Consulter `dbt_project.yml`](../dbt_project.yml)

</details>

Pour retrouver le chemin réel des données, suivez les [CSV de départ](../../../Walmart%20Data%20Engineering/Walmart%20dataset/data/README.md) puis le [script de chargement](../../../Walmart%20Data%20Engineering/Walmart%20dataset/docker-init/README.md).

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Les six fichiers de départ](../../../Walmart%20Data%20Engineering/Walmart%20dataset/data/README.md)

<!-- histoire -->

## La suite du ticket

Où chercher si la ligne existe mais que son magasin manque ?

**[Suite · Le parcours des modèles →](../models/README.md)**

[← Une version par clé](../models/silver_t/README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-3) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
