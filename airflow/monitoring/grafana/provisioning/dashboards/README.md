[Magasin](../../../../../README.md) / [airflow](../../../../README.md) / [monitoring](../../../README.md) / [grafana](../../README.md) / [provisioning](../README.md) / **dashboards**

# Le chargement des tableaux

Le fournisseur de type fichier lit les JSON dans le conteneur et les regroupe sous le nom Walmart Streaming Flow. Il vérifie ce dossier toutes les 30 secondes.

[![Allée 6 · Superviser — JSON montés → Lecture à 30 s → Dossier Grafana](../../../../../Docs/images/dossiers/visite-provider.svg)](../../../../../README.md#6-superviser-la-plateforme)

<!-- visite:provider -->

**[▶ Film · 1 min 16 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#provider)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#provider) · [Dossier suivant →](../datasources/README.md)

> **[Chapitre 4 · Les 42 $ disparus](../../../../../Docs/README.md#chapitre-4)** · Étape 13 sur 16
>
> Les tableaux sont décrits en JSON. Repérons celui du pipeline pour rapprocher l’heure de départ de l’heure de fin.

### Du dépôt au conteneur

Le fournisseur lit les fichiers de tableaux de bord à l’emplacement monté dans Grafana. Docker relie ce chemin interne au dossier dashboards du projet.

<details>
<summary><b>Distinguer les deux rythmes</b></summary>

Le fournisseur relit les définitions toutes les trente secondes. Cette fréquence concerne la disposition des écrans. Les mesures ont leur propre cadence de collecte.

</details>

[Ouvrir `provider.yml`](provider.yml) · [Revenir aux écrans de supervision](../../README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Pourquoi une modification dans l’interface ne remplace-t-elle pas le fichier ?</b></summary>

Le fournisseur déclare `editable: false`. Les définitions à maintenir sont les JSON du dossier voisin. Contrôlez le montage sur `/var/lib/grafana/dashboards` si un fichier manque.

[Consulter `provider.yml`](provider.yml)

</details>

## Deux chemins pour les mêmes écrans

Dans le dépôt, les tableaux se trouvent dans [grafana/dashboards](../../dashboards/README.md). Dans le conteneur, le fournisseur les lit sous `/var/lib/grafana/dashboards`. Le [montage Compose](../../../docker-compose.monitoring.yml) relie ces deux chemins.

---

[Plan des allées](../../../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Quatre tableaux pour un diagnostic](../../dashboards/README.md)

<!-- histoire -->

## La suite du ticket

Où trouver le texte d’une erreur si une courbe chute ?

**[Suite · Deux sources pour Grafana →](../datasources/README.md)**

[← Grafana au démarrage](../README.md) · [Sommaire du chapitre](../../../../../Docs/README.md#chapitre-4) · [Racine](../../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../../Docs/films/README.md)

</details>

<!-- /histoire -->
