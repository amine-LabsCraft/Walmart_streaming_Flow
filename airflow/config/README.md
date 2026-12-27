[Magasin](../../README.md) / [airflow](../README.md) / **config**

# La configuration locale

Docker monte ce dossier dans le conteneur Airflow. L’initialisation prépare la configuration locale que les services utilisent ensuite.

[![Allée 5 · Orchestrer — Docker Compose → Dossier monté → Airflow](../../Docs/images/dossiers/visite-config.svg)](../../README.md#5-orchestrer-avec-airflow)

<!-- visite:config -->

**[▶ Film · 1 min 20 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#config)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#config) · [Dossier suivant →](../plugins/README.md)

> **[Chapitre 2 · La livraison de 15 h](../../Docs/README.md#chapitre-2)** · Étape 2 sur 6
>
> Avant de suivre le lot, regardons où le planificateur trouve ses réglages. Le chemin vu depuis le conteneur mène au dossier monté sur le poste.

### Un fichier, deux chemins

Docker rend le répertoire local accessible aux services. À l’intérieur du conteneur, Airflow voit son fichier sous /opt/airflow/config/airflow.cfg. Le montage relie ce chemin au dossier du poste.

<details>
<summary><b>Retrouver le bon réglage</b></summary>

En cas de comportement inattendu, vérifiez le montage et les variables déclarées par le service dans Docker Compose. Un fichier présent sur le disque peut être différent de la configuration réellement utilisée.

</details>

[Ouvrir `docker-compose.yaml`](../docker-compose.yaml) · [Explorer les autres montages](../plugins/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Où vérifier le chemin de configuration sans partager le fichier local ?</b></summary>

Consultez `AIRFLOW_CONFIG` et le montage de `config` dans le fichier Compose. Le fichier `airflow.cfg` généré reste local et peut contenir des paramètres propres au poste.

[Consulter `docker-compose.yaml`](../docker-compose.yaml)

</details>

Le chemin interne du fichier est `/opt/airflow/config/airflow.cfg`. Pour préparer le poste, suivez le [guide de démarrage](../../Docs/RUNBOOK.md).

---

[Plan des allées](../../Docs/README.md#visiter-les-dossiers)

<!-- histoire -->

## La suite du ticket

L’absence de module ici explique-t-elle un DAG manquant ?

**[Suite · Les extensions Airflow →](../plugins/README.md)**

[← Le quai de livraison](../README.md) · [Sommaire du chapitre](../../Docs/README.md#chapitre-2) · [Racine](../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../Docs/films/README.md)

</details>

<!-- /histoire -->
