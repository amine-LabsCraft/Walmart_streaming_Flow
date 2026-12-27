[Magasin](../../README.md) / [airflow](../README.md) / **plugins**

# Les extensions Airflow

Ce dossier monté dans les services réserve un emplacement aux extensions Airflow. Le projet définit son parcours horaire dans le dossier voisin des DAG.

[![Allée 5 · Orchestrer — Point de montage → Extensions → Services Airflow](../../Docs/images/dossiers/visite-plugins.svg)](../../README.md#5-orchestrer-avec-airflow)

<!-- visite:plugins -->

**[▶ Film · 1 min 18 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#plugins)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#plugins) · [Dossier suivant →](../tools/README.md)

> **[Chapitre 2 · La livraison de 15 h](../../Docs/README.md#chapitre-2)** · Étape 3 sur 6
>
> Le répertoire des extensions peut être vide. Le programme qui va chercher la commande de Camille se trouve dans le dossier des DAG.

### Le rôle de cet emplacement

Une extension peut ajouter une fonctionnalité à Airflow. Le projet garde le point de montage disponible, sans y installer de code particulier. Un dossier vide est donc prévu ici.

<details>
<summary><b>Où chercher la livraison ?</b></summary>

Pour retrouver le plan du traitement horaire, ouvrez le dossier des DAG. Le fichier orchestration.py énumère les tâches que le planificateur doit connaître.

</details>

[Ouvrir `docker-compose.yaml`](../docker-compose.yaml) · [Distinguer la configuration locale](../config/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>L’absence de module ici explique-t-elle un DAG manquant ?</b></summary>

Le projet ne fournit pas d’extension personnalisée ici. Pour retrouver le DAG, ouvrez `orchestration.py` et vérifiez que le processeur de DAG le lit.

[Consulter `docker-compose.yaml`](../docker-compose.yaml)

</details>

---

[Plan des allées](../../Docs/README.md#visiter-les-dossiers) · Voir aussi [La livraison des changements](../dags/README.md)

<!-- histoire -->

## La suite du ticket

Que se passe-t-il si le capot est fermé ?

**[Suite · Un poste disponible pour Airflow →](../tools/README.md)**

[← La configuration locale](../config/README.md) · [Sommaire du chapitre](../../Docs/README.md#chapitre-2) · [Racine](../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../Docs/films/README.md)

</details>

<!-- /histoire -->
