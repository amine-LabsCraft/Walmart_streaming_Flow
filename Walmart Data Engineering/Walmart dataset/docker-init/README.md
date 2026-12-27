[Magasin](../../../README.md) / [Walmart Data Engineering](../../README.md) / [Walmart dataset](../README.md) / **docker-init**

# Le premier remplissage

Au premier démarrage, PostgreSQL lit le script, crée les tables et charge les fichiers de départ dans le schéma `raw`.

[![Allée 1 · Générer — Volume vide → Copie des CSV → Index et suivi](../../../Docs/images/dossiers/visite-init.svg)](../../../README.md#1-générer-les-ventes)

<!-- visite:init -->

**[▶ Film · 1 min 39 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#init)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#init) · [Dossier suivant →](../templates/README.md)

> **[Chapitre 1 · Un panier de 42 $](../../../Docs/README.md#chapitre-1)** · Étape 3 sur 7
>
> Au premier démarrage, PostgreSQL a chargé le catalogue. Désormais, même si le prix d’un article change en base, le fichier de départ peut garder son ancien prix.

### Le premier démarrage

Quand le volume de la base est vide, le script d’initialisation crée les tables dans le schéma raw. Il copie les six fichiers, active le suivi des changements et prépare les index pour retrouver les lignes.

<details>
<summary><b>Le deuxième démarrage</b></summary>

Le volume contient déjà les données. Un redémarrage simple les conserve. Corriger un prix dans un fichier de départ ne change donc pas les achats que la base a déjà enregistrés.

</details>

<details>
<summary><b>Un risque à reconnaître</b></summary>

Si la base est recréée, ses numéros de changement peuvent redevenir inférieurs à ceux de l’entrepôt. La copie dispose d’une protection pour détecter ce décalage.

</details>

[Ouvrir `01_init_raw_source.sql`](01_init_raw_source.sql) · [Voir comment les écritures sont suivies](../ddl/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Je modifie un prix dans un CSV puis je redémarre Docker. Quel prix reste en base ?</b></summary>

Avec le même volume, PostgreSQL conserve le prix déjà enregistré. Le script d’initialisation ne rejoue pas les imports à chaque démarrage.

[Consulter `01_init_raw_source.sql`](01_init_raw_source.sql)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Premier démarrage de la base](../../../Docs/images/dossiers/docker-init.png)

</details>

PostgreSQL exécute [01_init_raw_source.sql](01_init_raw_source.sql) automatiquement, mais seulement si son volume Docker est vide.

Le script crée le schéma `raw`, puis les tables, copie les six CSV, active le suivi des changements et ajoute les index utiles à l'ingestion. Il s'arrête à la première erreur.

> Recréer le volume remet `change_version` à zéro, alors que Bronze garde les anciens numéros. L'ingestion s'arrête alors pour protéger les données. Suivez la procédure du [RUNBOOK](../../../Docs/RUNBOOK.md#réinitialiser-la-base-source).

Fichiers utilisés : [ddl](../ddl) et [data](../data)

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Une commande dans Order Pulse](../README.md)

<!-- histoire -->

## La suite du ticket

Où regarder si le bouton existe mais ne réagit plus ?

**[Suite · La façade d’Order Pulse →](../templates/README.md)**

[← Les six fichiers de départ](../data/README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-1) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
