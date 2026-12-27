[Magasin](../../../../README.md) / [airflow](../../../README.md) / [monitoring](../../README.md) / [grafana](../README.md) / **provisioning**

# Grafana au démarrage

Deux configurations travaillent ensemble. L’une indique où lire les données, l’autre où chercher les définitions JSON des tableaux de bord.

[![Allée 6 · Superviser — Fichiers YAML → Chargement → Grafana prêt](../../../../Docs/images/dossiers/visite-provision.svg)](../../../../README.md#6-superviser-la-plateforme)

<!-- visite:provision -->

**[▶ Film · 1 min 20 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#provision)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#provision) · [Dossier suivant →](dashboards/README.md)

> **[Chapitre 4 · Les 42 $ disparus](../../../../Docs/README.md#chapitre-4)** · Étape 12 sur 16
>
> Rassemblons les indices dans Grafana. À son démarrage, deux configurations lui indiquent où trouver les tableaux et leurs données.

### Ce qui apparaît au démarrage

Grafana lit les configurations fournies avec le projet. Une partie indique les connexions aux données. Une autre indique où charger les tableaux de bord.

<details>
<summary><b>Un écran vide ou absent ?</b></summary>

Un tableau absent oriente vers le chargement des fichiers. Un tableau présent avec des courbes vides invite à vérifier les sources, la période et les requêtes. Chaque cas mène à un dossier différent.

</details>

<details>
<summary>Explorer les 2 sous-dossiers</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [dashboards](dashboards/README.md) | Le chargement des tableaux |
| [datasources](datasources/README.md) | Deux sources pour Grafana |

</details>

[Ouvrir `provider.yml`](dashboards/provider.yml) · [Identifier la source d’un panneau](datasources/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Les tableaux sont absents du menu. Faut-il changer l’adresse de Loki ?</b></summary>

Vérifiez le fournisseur de tableaux et le montage du dossier JSON. L’adresse de Loki concerne les requêtes de journaux dans un tableau déjà chargé.

[Consulter `provider.yml`](dashboards/provider.yml)

</details>

**Dans ce dossier** · [Le chargement des tableaux](dashboards/README.md) · [Deux sources pour Grafana](datasources/README.md)

---

[Plan des allées](../../../../Docs/README.md#visiter-les-dossiers)

<!-- histoire -->

## La suite du ticket

Pourquoi une modification dans l’interface ne remplace-t-elle pas le fichier ?

**[Suite · Le chargement des tableaux →](dashboards/README.md)**

[← Retrouver la ligne d’erreur](../../loki/README.md) · [Sommaire du chapitre](../../../../Docs/README.md#chapitre-4) · [Racine](../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../Docs/films/README.md)

</details>

<!-- /histoire -->
