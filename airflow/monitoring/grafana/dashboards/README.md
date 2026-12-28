[Magasin](../../../../README.md) / [airflow](../../../README.md) / [monitoring](../../README.md) / [grafana](../README.md) / **dashboards**

# Quatre tableaux pour un diagnostic

Commencez par les services. Remontez ensuite de la fraîcheur du rapport vers le dernier traitement et la dernière vente pour localiser une interruption.

[![Allée 6 · Superviser — Disponibilité → Exécutions → Fraîcheur](../../../../Docs/images/dossiers/visite-dash.svg)](../../../../README.md#6-superviser-la-plateforme)

<!-- visite:dash -->

**[▶ Film · 1 min 49 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#dash)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#dash) · [Dossier suivant →](../../../../powerbi/README.md)

> **[Chapitre 4 · Les 42 $ disparus](../../../../Docs/README.md#chapitre-4)** · Étape 16 sur 16
>
> Dans notre scénario, le lot de 11 h a réussi. Le retour de Camille a bien été transmis. Reste à expliquer pourquoi une opération du mardi change un chiffre du lundi.

### La plateforme et la caisse

La vue d’ensemble vérifie la disponibilité des services. L’écran du générateur suit les écritures dans PostgreSQL. Ensemble, ils disent si le magasin fonctionne et si des commandes arrivent.

<details>
<summary><b>Le pipeline et la qualité</b></summary>

Le tableau Airflow situe le dernier succès et sa durée. Le tableau de fraîcheur et de qualité complète cette vérification avec les signaux disponibles sur les données.

</details>

<details>
<summary><b>Notre scénario</b></summary>

Le traitement du mardi a abouti. Pour trouver les 42 $, quittons l’écran technique et regardons le calcul des ventes. Le jour choisi pour ce calcul est décisif.

</details>

[Ouvrir `airflow-pipeline.json`](airflow-pipeline.json) · [Rechercher une alerte liée au retard](../../prometheus/rules/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Le générateur produit des ventes mais Gold ne bouge plus. Quel tableau ouvrir ensuite ?</b></summary>

Ouvrez Airflow Pipeline pour vérifier l’heure du dernier succès et les tâches en erreur. Revenez à Data Freshness & Quality pour mesurer le retard si la collecte Gold est active.

[Consulter `airflow-pipeline.json`](airflow-pipeline.json)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Tableaux de bord](../../../../Docs/images/dossiers/dashboards.png)

</details>

| Fichier | Panneaux | Question |
|---|---:|---|
| [platform-overview.json](platform-overview.json) | 6 | Les services répondent-ils ? |
| [airflow-pipeline.json](airflow-pipeline.json) | 5 | Le DAG réussit-il, et en combien de temps ? |
| [generator-source.json](generator-source.json) | 9 | Les ventes arrivent-elles dans PostgreSQL ? |
| [data-freshness-quality.json](data-freshness-quality.json) | 8 | Les données sont-elles récentes et complètes ? |

## Quatre vues pendant une vente réelle

Le 28 décembre 2026, un client s’inscrit dans Order Pulse à 10 h 30 min 15 s. Une commande de 96,95 $ suit à 10 h 30 min 39 s, puis un lot démarre à 10 h 31. Les heures sont en UTC. Cliquez sur une image pour l’ouvrir en taille réelle.

### 1. Les services répondent-ils ?

[![Platform Overview : quatre services disponibles, mémoire des conteneurs et journaux Docker](../../../../Docs/images/essai-grafana-1-plateforme.png)](../../../../Docs/images/essai-grafana-1-plateforme.png)

Oui, les quatre restent disponibles. La mémoire monte pendant le lot, de 10 h 31 à 10 h 41, puis redescend.

### 2. Le lot a-t-il réussi, et où passe le temps ?

[![Airflow Pipeline : 15,4 minutes depuis le dernier succès, aucun lot en cours, durée des tâches](../../../../Docs/images/essai-grafana-2-pipeline.png)](../../../../Docs/images/essai-grafana-2-pipeline.png)

Le lot se termine en 9 min 42 s. Le contrôle de Silver technique en prend 3 min 16 s, soit un tiers. L’échec en rouge appartient à un lot précédent, coupé par la mise en veille du PC.

### 3. La vente est-elle dans PostgreSQL ?

[![Generator & Source : une commande, une inscription, 10 150 commandes et 30 485 lignes dans la source](../../../../Docs/images/essai-grafana-3-generateur.png)](../../../../Docs/images/essai-grafana-3-generateur.png)

Oui. Une commande et une inscription apparaissent à 10 h 31. La base compte alors 10 150 commandes, 30 485 lignes et 2 006 clients. L’âge de la dernière commande passe au rouge après cinq minutes : ici, la génération était arrêtée volontairement.

### 4. Gold a-t-elle rattrapé la source ?

[![Data Freshness & Quality : aucun retard de Gold, 30 485 lignes dans la source et dans Gold](../../../../Docs/images/essai-grafana-4-fraicheur.png)](../../../../Docs/images/essai-grafana-4-fraicheur.png)

Oui. Les deux côtés comptent 30 485 lignes et le retard vaut zéro. Le tableau ne l’affiche qu’à 10 h 55, car il relit Gold toutes les 15 minutes au plus. Le trou à 10 h 55 vient d’un relevé perdu pendant le réveil de l’entrepôt. L’exporteur a été corrigé depuis.

[**Lire les délais mesurés, de PostgreSQL à Power BI**](../../../../Docs/MONITORING.md#une-vente-suivie-de-bout-en-bout)

## Par où commencer en cas de problème

1. **Platform Overview** : un service est-il arrêté ?
2. **Generator & Source** : la source reçoit-elle des ventes ?
3. **Airflow Pipeline** : quelle tâche a échoué ? Les journaux sont en bas de la page.
4. **Data Freshness & Quality** : quel est le retard ?

Les panneaux Gold restent vides tant que le suivi de Gold n'est pas activé. Voir [supervision](../..).

---

[Plan des allées](../../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Retrouver la ligne d’erreur](../../loki/README.md)

<!-- histoire -->

## Chapitre 5 · Ce que le rapport raconte

Pourquoi le chiffre du lundi a-t-il changé ?

**[Suite · La vitrine Power BI →](../../../../powerbi/README.md)**

[← Les écrans de supervision](../README.md) · [Sommaire du chapitre](../../../../Docs/README.md#chapitre-4) · [Racine](../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../Docs/films/README.md)

</details>

<!-- /histoire -->
