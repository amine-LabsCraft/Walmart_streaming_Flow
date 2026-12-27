[Magasin](../../../README.md) / [airflow](../../README.md) / [monitoring](../README.md) / **grafana**

# Les écrans de supervision

Les sources de données fournissent les mesures et les journaux. Les fichiers de tableaux de bord choisissent les questions à afficher et les requêtes à poser.

[![Allée 6 · Superviser — Sources → Requêtes → Panneaux](../../../Docs/images/dossiers/visite-grafana.svg)](../../../README.md#6-superviser-la-plateforme)

<!-- visite:grafana -->

**[▶ Film · 1 min 25 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#grafana)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#grafana) · [Dossier suivant →](dashboards/README.md)

> **[Chapitre 4 · Les 42 $ disparus](../../../Docs/README.md#chapitre-4)** · Étape 15 sur 16
>
> Plaçons les écrans sur la matinée du mardi. Le graphique des ventes du lundi et le journal du traitement du mardi racontent deux moments différents.

### Retrouver la même matinée

Placez tous les tableaux sur le mardi, autour du passage de 11 h. Conservez cette fenêtre pendant le diagnostic. Vous pourrez rapprocher la santé du service, le démarrage du lot et son résultat.

<details>
<summary><b>Les deux dossiers à reconnaître</b></summary>

Les fichiers JSON décrivent les panneaux. Les fichiers de configuration les chargent et les relient aux données. Ce découpage permet de distinguer un problème de présentation d’un problème de collecte.

</details>

<details>
<summary>Explorer les 2 sous-dossiers</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [provisioning](provisioning/README.md) | Grafana au démarrage |
| [dashboards](dashboards/README.md) | Quatre tableaux pour un diagnostic |

</details>

[Ouvrir `datasources.yml`](provisioning/datasources/datasources.yml) · [Voir le chargement de Grafana](provisioning/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Le tableau existe mais ses courbes restent vides. Où commencer ?</b></summary>

Comparez la période choisie et l’identifiant de la source dans le JSON avec celui déclaré au démarrage. Vérifiez ensuite que la métrique existe réellement dans Prometheus.

[Consulter `datasources.yml`](provisioning/datasources/datasources.yml)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Grafana](../../../Docs/images/dossiers/grafana.png)

</details>

Grafana démarre avec ses sources de données et ses tableaux de bord déjà installés.

| Élément | Rôle |
|---|---|
| [dashboards](dashboards) | Les 4 tableaux de bord, en JSON |
| [provisioning](provisioning/README.md) | Configuration automatique des sources et tableaux |
| [datasources.yml](provisioning/datasources/datasources.yml) | Connexions à Prometheus et à Loki |
| [provider.yml](provisioning/dashboards/provider.yml) | Chargement des tableaux, relus toutes les 30 secondes |

Les tableaux ne sont pas modifiables depuis l'interface. Pour en changer un, modifiez son fichier JSON.

Interface : <http://127.0.0.1:3000>. Les identifiants viennent de `airflow/monitoring/.env.monitoring`.

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers)

<!-- histoire -->

## La suite du ticket

Le générateur produit des ventes mais Gold ne bouge plus. Quel tableau ouvrir ensuite ?

**[Suite · Quatre tableaux pour un diagnostic →](dashboards/README.md)**

[← Deux sources pour Grafana](provisioning/datasources/README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-4) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
