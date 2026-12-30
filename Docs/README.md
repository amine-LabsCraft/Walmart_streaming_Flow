[Magasin](../README.md) / **Docs**

# Le guide du magasin

Suivez une commande depuis la caisse jusqu’aux alertes. Pour la soutenance, ouvrez directement les documents de remise ou la démonstration à sept pages.

[![Allée 8 · Démarrer — Une question → Un guide → Le fichier utile](images/dossiers/visite-docs.svg)](../README.md#démarrer)

## Accès direct aux livrables

| Besoin | Document principal | Pour aller plus loin |
|---|---|---|
| Remettre le projet | [Rapport illustré · 96 pages](https://github.com/amine-LabsCraft/Walmart_streaming_Flow/raw/main/Docs/Rapport/Professionnel/a-remettre/rapport.pdf) | [Mémoire · 75 pages](https://github.com/amine-LabsCraft/Walmart_streaming_Flow/raw/main/Docs/Rapport/Final/Rapport/Walmart_Streaming_Flow_Rapport_PFE.pdf) |
| Présenter au jury | [Diapositives](https://github.com/amine-LabsCraft/Walmart_streaming_Flow/raw/main/Docs/Rapport/Final/Presentation/Walmart_Streaming_Flow_Soutenance.pdf) | [Notes orales](Rapport/Final/Presentation/Notes_Orales.md) |
| Montrer les sept pages | [Télécharger la démonstration](../powerbi/rapport/partage/Walmart_Streaming_Flow.zip?raw=true) | [Droits et alertes](ALERTES_MAGASINS.md) |
| Reproduire les résultats | [Recette](RECETTE_CORRECTIONS.md) | [Preuves](Rapport/Final/Audit/README.md) |
| Comprendre le pipeline | [Film de cinq minutes](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/presentation.mp4) | [Architecture](ARCHITECTURE.md) et [démarrage](RUNBOOK.md) |

<!-- visite:docs -->

**[▶ Film · 1 min 45 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#docs)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#docs) · [Dossier suivant →](../scripts/README.md)

> **[Chapitre 7 · Les preuves derrière le ticket](README.md#chapitre-7)** · Étape 1 sur 16
>
> Un lecteur demande où sont passés les 42 $. On peut lui montrer le calcul en quelques secondes. Pour qu’il puisse le vérifier lui-même, il faut aussi lui donner un chemin dans le dépôt.

### Trouver la bonne explication

Pour une question de statut, ouvrez les règles métier. Pour comprendre une jointure, consultez le modèle de données. Pour retrouver les services impliqués, partez du guide d’architecture.

<details>
<summary><b>Choisir la bonne preuve</b></summary>

Le guide de supervision indique les signaux à regarder. Le guide d’exploitation décrit les démarches en cas d’incident. Le guide Power BI relie les mesures aux analyses visibles dans le rapport.

</details>

<details>
<summary><b>Comment le récit est fabriqué</b></summary>

Le plan relie les dossiers, le récit les place dans l’ordre et les séquences expliquent les mécanismes. Le programme de mise à jour rassemble ces éléments dans les README et les deux lecteurs hors ligne.

</details>

<details>
<summary>Explorer les 2 sous-dossiers</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [images](images/README.md) | Les illustrations du projet |
| [Rapport](Rapport/README.md) | Du projet à la soutenance |

</details>

[Ouvrir `DATA_MODEL.md`](DATA_MODEL.md) · [Consulter le mémoire et la soutenance](Rapport/Final/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Une commande s’affiche deux fois. Est-ce un défaut de copie ?</b></summary>

Comparez `order_id` et `order_item_id`. Plusieurs articles partagent normalement le même numéro de commande. Si la même ligne se répète, examinez les clés et les jointures dans le modèle de données.

[Consulter `DATA_MODEL.md`](DATA_MODEL.md)

</details>

## Ouvrir la médiathèque

Ouvrez la **[médiathèque](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/index.html)** dans votre navigateur. Vous pouvez y chercher un sujet, feuilleter les guides, agrandir un schéma et regarder ou écouter le récit. La consultation fonctionne même quand les deux terminaux sont arrêtés.

| Votre objectif | Point de départ | Pour approfondir |
|---|---|---|
| Présenter le projet | [Rapport professionnel · 96 pages](https://github.com/amine-LabsCraft/Walmart_streaming_Flow/raw/main/Docs/Rapport/Professionnel/a-remettre/rapport.pdf) · [Mémoire · 75 pages](https://github.com/amine-LabsCraft/Walmart_streaming_Flow/raw/main/Docs/Rapport/Final/Rapport/Walmart_Streaming_Flow_Rapport_PFE.pdf) · [Soutenance · 27 diapositives](https://github.com/amine-LabsCraft/Walmart_streaming_Flow/raw/main/Docs/Rapport/Final/Presentation/Walmart_Streaming_Flow_Soutenance.pdf) · [Recette finale](RECETTE_CORRECTIONS.md) |
| Expliquer un résultat | [Rapport à sept pages](../powerbi/rapport/README.md) | [Démonstration des rôles](../powerbi/rapport/alertes/demonstration.md) |
| Illustrer une étape | [Schémas SVG et captures PNG](images/README.md) | [Vidéos, audio et transcription](films/README.md) |
| Reproduire une vérification | [Sources et contrôles des rapports](Rapport/README.md) | [Organisation et mise à jour de Docs](ORGANISATION.md) |

## Trois chemins pour la démonstration

| Si vous avez… | Essayez ce parcours |
|---|---|
| Une minute | [Le ticket de 42 $](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42.mp4) puis [le calcul du retour](BUSINESS_RULES.md) |
| Trois minutes | [Ventes](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow.html#ventes), [Alertes magasins](ALERTES_MAGASINS.md), puis [les périmètres RLS](ALERTES_MAGASINS.md#vérifier-le-périmètre-dans-power-bi) |
| Une question sur la fiabilité | [Les contrôles dbt](DATA_MODEL.md#tests-de-qualité), [les essais locaux](../tests/README.md) et [le mode de publication](RUNBOOK.md#publier-gold-après-validation-facultatif) |

La [version web à sept pages](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow.html) montre tout le réseau hors ligne. Pour voir les périmètres du Québec et du magasin, utilisez la [démonstration dans Power BI Desktop](../powerbi/rapport/alertes/demonstration.md). Pour produire de nouvelles données, ouvrez le [guide des deux terminaux](RUNBOOK.md). Les notifications d’exploitation et les seuils commerciaux suivent des circuits séparés.

## Visiter les dossiers

**[Lire le prologue](../README.md#le-ticket-de-42-dollars)** · [Choisir un chapitre](#le-récit-par-chapitre) · [Explorer par sujet](#les-huit-allées) · [Ouvrir le guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#source)

Les **chapitres** suivent la commande de Camille, de la caisse à la soutenance. Les **allées** rapprochent les dossiers qui traitent du même sujet, quel que soit leur emplacement dans le récit.

**[▶ Le film en treize scènes · 2 min 26](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4)** · [Récit audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription et extraits](films/README.md) · [Sous-titres](ticket-42-parcours.vtt)

À la fermeture, [la caisse cesse d’être attendue](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#session). Dans le rapport, [les retours de Montréal](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#alertes) attirent l’attention. Pour vérifier les chiffres devant le jury, [lancez les scripts](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#scripts), [cherchez les deux erreurs](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#locaux) et [comparez la copie au ticket témoin](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#fixtures).

<details>
<summary><b>Utiliser le film, le résumé et la lecture vocale</b></summary>

Ouvrez le [film continu](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#prologue) dans le navigateur. **Lancer le film** commence par le README racine. Le lecteur passe ensuite de dossier en dossier. Chaque explication a sa propre durée. Les flèches du clavier changent de passage. Ouvrir le schéma, le texte complet ou le sommaire met la lecture en pause.

**Chapitres** permet de retrouver un fichier ou un sujet. Décochez **Enchaîner** pour faire une pause entre deux dossiers. Le bouton **Reprendre** retrouve le dernier passage lu si le navigateur a conservé la progression locale. Les treize scènes animées disposent de leur propre narration. La lecture vocale des explications entre les scènes dépend des voix françaises installées sur l’appareil.

En **1 min 04**, suivez le ticket de Camille de la caisse au tableau de bord. [Voir le film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42.mp4) · [Écouter le récit](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42.mp3) · [Lire les huit scènes](ticket-42.md) · [Écouter la version instrumentale](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-instrumental.mp3)

</details>

### Trois parcours courts

| Votre question | Parcours conseillé |
|---|---|
| Que devient un ticket de caisse ? | [Génération](../Walmart%20Data%20Engineering/Walmart%20dataset/README.md) → [Copie](../airflow/dags/README.md) → [Vente nette](../airflow/walmart_dbt/models/gold/fact/README.md) → [Rapport](../powerbi/rapport/README.md) |
| Pourquoi les chiffres ont-ils du retard ? | [Tableaux Grafana](../airflow/monitoring/grafana/dashboards/README.md) → [Alertes](../airflow/monitoring/prometheus/rules/README.md) → [Journaux](../airflow/monitoring/loki/README.md) |
| Comment présenter le projet ? | [Mémoire](Rapport/Final/Rapport/README.md) → [Preuves](Rapport/Final/Audit/README.md) → [Soutenance](Rapport/Final/Presentation/README.md) |

### Le récit par chapitre

Dépliez un chapitre, puis choisissez un dossier. Le nom ouvre son README. La durée ouvre la scène correspondante dans le film continu.

<!-- chapitres-guides -->

<a name="chapitre-1"></a>

<details>
<summary><b>1 · Un panier de 42 $</b> · 7 dossiers · 11 min 40 s</summary>

**Comment reconnaître un ticket parmi ses lignes ?**

[Commencer la lecture](../Walmart%20Data%20Engineering/README.md) · [Lancer ce chapitre](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#source) · [Explorer les dossiers](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#source)

| N° | Dossier | Film |
|---:|---|---:|
| 1 | [La caisse du magasin](../Walmart%20Data%20Engineering/README.md) | [1 min 45 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#source) |
| 2 | [Les six fichiers de départ](../Walmart%20Data%20Engineering/Walmart%20dataset/data/README.md) | [1 min 53 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#csv) |
| 3 | [Le premier remplissage](../Walmart%20Data%20Engineering/Walmart%20dataset/docker-init/README.md) | [1 min 39 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#init) |
| 4 | [La façade d’Order Pulse](../Walmart%20Data%20Engineering/Walmart%20dataset/templates/README.md) | [1 min 20 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#page) |
| 5 | [Du bouton au serveur](../Walmart%20Data%20Engineering/Walmart%20dataset/static/README.md) | [1 min 37 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#web) |
| 6 | [Une commande dans Order Pulse](../Walmart%20Data%20Engineering/Walmart%20dataset/README.md) | [1 min 41 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#pulse) |
| 7 | [La trace d’un changement](../Walmart%20Data%20Engineering/Walmart%20dataset/ddl/README.md) | [1 min 45 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#schema) |

</details>

<a name="chapitre-2"></a>

<details>
<summary><b>2 · La livraison de 15 h</b> · 6 dossiers · 9 min 45 s</summary>

**Quand la caisse transmet-elle un changement ?**

[Commencer la lecture](../airflow/README.md) · [Lancer ce chapitre](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#airflow) · [Explorer les dossiers](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#airflow)

| N° | Dossier | Film |
|---:|---|---:|
| 8 | [Le quai de livraison](../airflow/README.md) | [1 min 34 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#airflow) |
| 9 | [La configuration locale](../airflow/config/README.md) | [1 min 20 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#config) |
| 10 | [Les extensions Airflow](../airflow/plugins/README.md) | [1 min 18 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#plugins) |
| 11 | [Un poste disponible pour Airflow](../airflow/tools/README.md) | [1 min 20 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#veille) |
| 12 | [La livraison des changements](../airflow/dags/README.md) | [2 min 24 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#dag) |
| 13 | [La reprise après réinitialisation](../airflow/walmart_dbt/tools/README.md) | [1 min 49 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#restore) |

</details>

<a name="chapitre-3"></a>

<details>
<summary><b>3 · Un ticket, plusieurs lignes</b> · 14 dossiers · 21 min 26 s</summary>

**Pourquoi trois lignes valent-elles 42 $ et non 126 $ ?**

[Commencer la lecture](../airflow/walmart_dbt/README.md) · [Lancer ce chapitre](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#dbt) · [Explorer les dossiers](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#dbt)

| N° | Dossier | Film |
|---:|---|---:|
| 14 | [L’entrepôt dbt](../airflow/walmart_dbt/README.md) | [1 min 18 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#dbt) |
| 15 | [La porte d’entrée de dbt](../airflow/walmart_dbt/models/sources/README.md) | [1 min 23 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#sources) |
| 16 | [Les règles SQL partagées](../airflow/walmart_dbt/macros/README.md) | [1 min 31 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#macros) |
| 17 | [Une version par clé](../airflow/walmart_dbt/models/silver_t/README.md) | [1 min 20 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#tech) |
| 18 | [Les référentiels dbt](../airflow/walmart_dbt/seeds/README.md) | [1 min 27 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#seeds) |
| 19 | [Le parcours des modèles](../airflow/walmart_dbt/models/README.md) | [1 min 25 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#modeles) |
| 20 | [Le panier et son contexte](../airflow/walmart_dbt/models/silver_b/README.md) | [1 min 42 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#metier) |
| 21 | [Les tests réutilisables](../airflow/walmart_dbt/tests/generic/README.md) | [1 min 26 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#generic) |
| 22 | [Le contrôle des tickets](../airflow/walmart_dbt/tests/README.md) | [1 min 59 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#tests) |
| 23 | [Avant la prise d’historique](../airflow/walmart_dbt/models/gold/ephemeral/README.md) | [1 min 17 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#eph) |
| 24 | [L’historique des versions](../airflow/walmart_dbt/snapshots/README.md) | [1 min 32 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#snap) |
| 25 | [Sept façons de lire une vente](../airflow/walmart_dbt/models/gold/dim/README.md) | [1 min 26 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#dim) |
| 26 | [L’étoile des ventes](../airflow/walmart_dbt/models/gold/README.md) | [1 min 26 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#gold) |
| 27 | [Du ticket au chiffre d’affaires](../airflow/walmart_dbt/models/gold/fact/README.md) | [2 min 14 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#fact) |

</details>

<a name="chapitre-4"></a>

<details>
<summary><b>4 · Les 42 $ disparus</b> · 16 dossiers · 23 min 20 s</summary>

**Comment savoir si la livraison a pris du retard ?**

[Commencer la lecture](../airflow/walmart_dbt/analyses/README.md) · [Lancer ce chapitre](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#analyses) · [Explorer les dossiers](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#analyses)

| N° | Dossier | Film |
|---:|---|---:|
| 28 | [Les questions ponctuelles](../airflow/walmart_dbt/analyses/README.md) | [1 min 25 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#analyses) |
| 29 | [Le poste de surveillance](../airflow/monitoring/README.md) | [1 min 44 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#monitor) |
| 30 | [Les sondes de disponibilité](../airflow/monitoring/blackbox/README.md) | [1 min 18 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#sonde) |
| 31 | [Retrouver Order Pulse](../airflow/monitoring/runtime/README.md) | [1 min 24 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#runtime) |
| 32 | [Des états aux métriques](../airflow/monitoring/exporters/README.md) | [1 min 17 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#exporteurs) |
| 33 | [Le thermomètre du pipeline](../airflow/monitoring/exporters/walmart-exporter/README.md) | [1 min 42 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#exporteur) |
| 34 | [Le relevé des métriques](../airflow/monitoring/prometheus/README.md) | [1 min 19 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#prom) |
| 35 | [Quand une alerte se déclenche](../airflow/monitoring/prometheus/rules/README.md) | [1 min 43 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#rules) |
| 36 | [Qui prévenir, et quand se taire](../airflow/monitoring/alertmanager/README.md) | [1 min 37 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#session) |
| 37 | [Les deux circuits d’Alloy](../airflow/monitoring/alloy/README.md) | [1 min 23 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#alloy) |
| 38 | [Retrouver la ligne d’erreur](../airflow/monitoring/loki/README.md) | [1 min 21 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#loki) |
| 39 | [Grafana au démarrage](../airflow/monitoring/grafana/provisioning/README.md) | [1 min 20 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#provision) |
| 40 | [Le chargement des tableaux](../airflow/monitoring/grafana/provisioning/dashboards/README.md) | [1 min 16 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#provider) |
| 41 | [Deux sources pour Grafana](../airflow/monitoring/grafana/provisioning/datasources/README.md) | [1 min 17 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#datasources) |
| 42 | [Les écrans de supervision](../airflow/monitoring/grafana/README.md) | [1 min 25 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#grafana) |
| 43 | [Quatre tableaux pour un diagnostic](../airflow/monitoring/grafana/dashboards/README.md) | [1 min 49 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#dash) |

</details>

<a name="chapitre-5"></a>

<details>
<summary><b>5 · Ce que le rapport raconte</b> · 10 dossiers · 13 min 24 s</summary>

**Pourquoi le chiffre du lundi a-t-il changé ?**

[Commencer la lecture](../powerbi/README.md) · [Lancer ce chapitre](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#power) · [Explorer les dossiers](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#power)

| N° | Dossier | Film |
|---:|---|---:|
| 44 | [La vitrine Power BI](../powerbi/README.md) | [1 min 24 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#power) |
| 45 | [Les aides locales du projet](../.claude/README.md) | [1 min 18 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#claude) |
| 46 | [Les quatre compétences Power BI](../.claude/skills/README.md) | [1 min 15 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#skills) |
| 47 | [La mission Power BI](../.claude/skills/walmart-powerbi/README.md) | [1 min 21 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#mission) |
| 48 | [Les définitions commerciales](../.claude/skills/walmart-kpi/README.md) | [1 min 24 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#kpi) |
| 49 | [Les formules du rapport](../.claude/skills/walmart-kpi/references/README.md) | [1 min 20 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#calculs) |
| 50 | [La direction graphique](../.claude/skills/walmart-design/README.md) | [1 min 21 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#design) |
| 51 | [La composition des sept pages](../.claude/skills/walmart-design/references/README.md) | [1 min 10 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#pages) |
| 52 | [Les originaux graphiques](../.claude/skills/walmart-design/assets/README.md) | [1 min 22 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#originaux) |
| 53 | [Le rapport Power BI de référence](../powerbi/rapport/README.md) | [1 min 29 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#rapport) |

</details>

<a name="chapitre-6"></a>

<details>
<summary><b>6 · Le chiffre à l’épreuve</b> · 9 dossiers · 13 min 59 s</summary>

**Comment vérifier le calcul sans se fier à la carte ?**

[Commencer la lecture](../.claude/skills/walmart-controle/README.md) · [Lancer ce chapitre](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#controle) · [Explorer les dossiers](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#controle)

| N° | Dossier | Film |
|---:|---|---:|
| 54 | [Les vérifications du rapport](../.claude/skills/walmart-controle/README.md) | [1 min 22 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#controle) |
| 55 | [La requête témoin](../.claude/skills/walmart-controle/references/README.md) | [1 min 14 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#temoin) |
| 56 | [Les mesures du rapport](../powerbi/rapport/mesures/README.md) | [1 min 26 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#mesures) |
| 57 | [Le projet de travail Power BI](../powerbi/rapport/projet/README.md) | [1 min 46 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#pbip) |
| 58 | [Les ressources visuelles du rapport](../powerbi/rapport/ressources/README.md) | [1 min 23 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#decors) |
| 59 | [La fabrication des illustrations](../powerbi/rapport/ressources/sources/README.md) | [1 min 33 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#atelier) |
| 60 | [Le rapport web hors ligne](../powerbi/rapport/site/README.md) | [1 min 48 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#site) |
| 61 | [Les alertes des magasins](../powerbi/rapport/alertes/README.md) | [2 min 07 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#alertes) |
| 62 | [Comparer les captures du rapport](../powerbi/rapport/captures/README.md) | [1 min 20 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#rendus) |

</details>

<a name="chapitre-7"></a>

<details>
<summary><b>7 · Les preuves derrière le ticket</b> · 16 dossiers · 23 min 39 s</summary>

**Où trouver la preuve derrière un chiffre ?**

[Commencer la lecture](README.md) · [Lancer ce chapitre](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#docs) · [Explorer les dossiers](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#docs)

| N° | Dossier | Film |
|---:|---|---:|
| 63 | [Le guide du magasin](README.md) | [1 min 45 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#docs) |
| 64 | [Scripts à lancer à la main](../scripts/README.md) | [1 min 50 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#scripts) |
| 65 | [Tests locaux](../tests/README.md) | [1 min 52 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#locaux) |
| 66 | [Les données de contrôle](../tests/support/README.md) | [1 min 36 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#fixtures) |
| 67 | [Les panneaux de la visite](images/accueil/README.md) | [1 min 25 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#accueil) |
| 68 | [Les illustrations du projet](images/README.md) | [1 min 29 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#images) |
| 69 | [Les schémas des dossiers](images/dossiers/README.md) | [1 min 23 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#dessins) |
| 70 | [Du projet à la soutenance](Rapport/README.md) | [1 min 19 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#pfe) |
| 71 | [Le mémoire du projet](Rapport/Final/Rapport/README.md) | [1 min 20 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#memoire) |
| 72 | [Les pages d’ouverture](Rapport/Final/Rapport/frontmatter/README.md) | [1 min 15 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#ouverture) |
| 73 | [Les chapitres du mémoire](Rapport/Final/Rapport/chapters/README.md) | [1 min 36 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#chapitres) |
| 74 | [Les figures du mémoire](Rapport/Final/Rapport/figures/README.md) | [1 min 22 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#figures) |
| 75 | [Les compléments techniques](Rapport/Final/Rapport/annexes/README.md) | [1 min 19 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#annexes) |
| 76 | [La mise en page du mémoire](Rapport/Final/Rapport/styles/README.md) | [1 min 18 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#styles) |
| 77 | [Les preuves du mémoire](Rapport/Final/Audit/README.md) | [1 min 21 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#audit) |
| 78 | [Le dossier de remise](Rapport/Final/README.md) | [1 min 29 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#remise) |

</details>

<a name="chapitre-8"></a>

<details>
<summary><b>8 · La dernière question du jury</b> · 4 dossiers · 5 min 54 s</summary>

**Comment expliquer les 42 $ au jury ?**

[Commencer la lecture](Rapport/Final/Presentation/theme/README.md) · [Lancer ce chapitre](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#beamer) · [Explorer les dossiers](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#beamer)

| N° | Dossier | Film |
|---:|---|---:|
| 79 | [La charte de projection](Rapport/Final/Presentation/theme/README.md) | [1 min 16 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#beamer) |
| 80 | [Les visuels projetés](Rapport/Final/Presentation/figures/README.md) | [1 min 20 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#projection) |
| 81 | [Le récit de la démonstration](Rapport/Final/Presentation/slides/README.md) | [1 min 27 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#slides) |
| 82 | [La soutenance](Rapport/Final/Presentation/README.md) | [1 min 51 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#oral) |

</details>

<!-- /chapitres-guides -->

### Les huit allées

Choisissez une allée pour retrouver ses guides et leurs chemins dans le dépôt.

<details>
<summary><b>Mettre la visite à jour après une modification</b></summary>

Les tableaux des huit allées déterminent les dossiers de la visite. Le [script de mise à jour](actualiser-visite.mjs) lit le titre, le premier paragraphe, les trois étapes et la question de chaque guide. Le [catalogue des illustrations](illustrer-guides.mjs) associe à chaque dossier un dessin, un repère et un renvoi vers un guide complémentaire.

Pour ajouter un dossier, reprendre la structure d’un guide existant et lui donner un identifiant unique dans le commentaire `<!-- visite:identifiant -->`. Choisir son dessin dans le catalogue, associer le bandeau à `images/dossiers/visite-identifiant.svg` dans Docs et ajouter la ligne du guide dans son allée.

Placer ensuite l’identifiant et sa scène dans [le récit](histoire.mjs) et ses explications dans [les séquences](sequences.mjs). Conserver les deux commentaires qui délimitent le récit en bas du guide. Le script actualise les SVG, les raccourcis, les transitions, le sommaire de la racine et les deux lecteurs. Il signale les dossiers manquants et ceux qui apparaissent deux fois dans l’histoire.

Le [montage du film](projection.mjs) rassemble les explications, les questions et les extraits. Le [lecteur](lecteurs/film.js) les anime avec la [feuille de style](lecteurs/film.css). Les fichiers audio et vidéo restent dans ce répertoire. Les données du film et de la visite sont intégrées aux pages HTML pour permettre l’ouverture hors ligne.

Depuis la racine du dépôt, avec Node.js installé, lancez la première commande pour régénérer la visite. La seconde vérifie la synchronisation sans modifier le fichier.

```sh
node Docs/actualiser-visite.mjs
node Docs/actualiser-visite.mjs --check
```

</details>

<p align="center">
<a href="#allee-1"><img src="images/accueil/allee_1_generer.svg" width="157" alt="Allée 1 · Générer"></a>
<a href="#allee-2"><img src="images/accueil/allee_2_copier.svg" width="157" alt="Allée 2 · Copier"></a>
<a href="#allee-3"><img src="images/accueil/allee_3_transformer.svg" width="157" alt="Allée 3 · Transformer"></a>
<a href="#allee-4"><img src="images/accueil/allee_4_controler.svg" width="157" alt="Allée 4 · Contrôler"></a>
<br>
<a href="#allee-5"><img src="images/accueil/allee_5_orchestrer.svg" width="157" alt="Allée 5 · Orchestrer"></a>
<a href="#allee-6"><img src="images/accueil/allee_6_superviser.svg" width="157" alt="Allée 6 · Superviser"></a>
<a href="#allee-7"><img src="images/accueil/allee_7_analyser.svg" width="157" alt="Allée 7 · Analyser"></a>
<a href="#allee-8"><img src="images/accueil/allee_8_demarrer.svg" width="157" alt="Allée 8 · Démarrer"></a>
</p>

<a name="allee-1"></a>

<details>
<summary><b>1 · Générer — 6 dossiers</b></summary>

| Guide | Chemin |
|---|---|
| [La caisse du magasin](../Walmart%20Data%20Engineering/README.md) | `Walmart Data Engineering` |
| [Une commande dans Order Pulse](../Walmart%20Data%20Engineering/Walmart%20dataset/README.md) | `Walmart Data Engineering/Walmart dataset` |
| [Les six fichiers de départ](../Walmart%20Data%20Engineering/Walmart%20dataset/data/README.md) | `Walmart Data Engineering/Walmart dataset/data` |
| [Le premier remplissage](../Walmart%20Data%20Engineering/Walmart%20dataset/docker-init/README.md) | `Walmart Data Engineering/Walmart dataset/docker-init` |
| [Du bouton au serveur](../Walmart%20Data%20Engineering/Walmart%20dataset/static/README.md) | `Walmart Data Engineering/Walmart dataset/static` |
| [La façade d’Order Pulse](../Walmart%20Data%20Engineering/Walmart%20dataset/templates/README.md) | `Walmart Data Engineering/Walmart dataset/templates` |

</details>

<a name="allee-2"></a>

<details>
<summary><b>2 · Copier — 3 dossiers</b></summary>

| Guide | Chemin |
|---|---|
| [La trace d’un changement](../Walmart%20Data%20Engineering/Walmart%20dataset/ddl/README.md) | `Walmart Data Engineering/Walmart dataset/ddl` |
| [La livraison des changements](../airflow/dags/README.md) | `airflow/dags` |
| [La reprise après réinitialisation](../airflow/walmart_dbt/tools/README.md) | `airflow/walmart_dbt/tools` |

</details>

<a name="allee-3"></a>

<details>
<summary><b>3 · Transformer — 13 dossiers</b></summary>

| Guide | Chemin |
|---|---|
| [L’entrepôt dbt](../airflow/walmart_dbt/README.md) | `airflow/walmart_dbt` |
| [Les questions ponctuelles](../airflow/walmart_dbt/analyses/README.md) | `airflow/walmart_dbt/analyses` |
| [Les référentiels dbt](../airflow/walmart_dbt/seeds/README.md) | `airflow/walmart_dbt/seeds` |
| [Les règles SQL partagées](../airflow/walmart_dbt/macros/README.md) | `airflow/walmart_dbt/macros` |
| [Le parcours des modèles](../airflow/walmart_dbt/models/README.md) | `airflow/walmart_dbt/models` |
| [La porte d’entrée de dbt](../airflow/walmart_dbt/models/sources/README.md) | `airflow/walmart_dbt/models/sources` |
| [Une version par clé](../airflow/walmart_dbt/models/silver_t/README.md) | `airflow/walmart_dbt/models/silver_t` |
| [Le panier et son contexte](../airflow/walmart_dbt/models/silver_b/README.md) | `airflow/walmart_dbt/models/silver_b` |
| [L’étoile des ventes](../airflow/walmart_dbt/models/gold/README.md) | `airflow/walmart_dbt/models/gold` |
| [Sept façons de lire une vente](../airflow/walmart_dbt/models/gold/dim/README.md) | `airflow/walmart_dbt/models/gold/dim` |
| [Avant la prise d’historique](../airflow/walmart_dbt/models/gold/ephemeral/README.md) | `airflow/walmart_dbt/models/gold/ephemeral` |
| [Du ticket au chiffre d’affaires](../airflow/walmart_dbt/models/gold/fact/README.md) | `airflow/walmart_dbt/models/gold/fact` |
| [L’historique des versions](../airflow/walmart_dbt/snapshots/README.md) | `airflow/walmart_dbt/snapshots` |

</details>

<a name="allee-4"></a>

<details>
<summary><b>4 · Contrôler — 7 dossiers</b></summary>

| Guide | Chemin |
|---|---|
| [Le contrôle des tickets](../airflow/walmart_dbt/tests/README.md) | `airflow/walmart_dbt/tests` |
| [Tests locaux](../tests/README.md) | `tests` |
| [Les données de contrôle](../tests/support/README.md) | `tests/support` |
| [Les tests réutilisables](../airflow/walmart_dbt/tests/generic/README.md) | `airflow/walmart_dbt/tests/generic` |
| [Les preuves du mémoire](Rapport/Final/Audit/README.md) | `Docs/Rapport/Final/Audit` |
| [Les vérifications du rapport](../.claude/skills/walmart-controle/README.md) | `.claude/skills/walmart-controle` |
| [La requête témoin](../.claude/skills/walmart-controle/references/README.md) | `.claude/skills/walmart-controle/references` |

</details>

<a name="allee-5"></a>

<details>
<summary><b>5 · Orchestrer — 4 dossiers</b></summary>

| Guide | Chemin |
|---|---|
| [Le quai de livraison](../airflow/README.md) | `airflow` |
| [La configuration locale](../airflow/config/README.md) | `airflow/config` |
| [Les extensions Airflow](../airflow/plugins/README.md) | `airflow/plugins` |
| [Un poste disponible pour Airflow](../airflow/tools/README.md) | `airflow/tools` |

</details>

<a name="allee-6"></a>

<details>
<summary><b>6 · Superviser — 15 dossiers</b></summary>

| Guide | Chemin |
|---|---|
| [Le poste de surveillance](../airflow/monitoring/README.md) | `airflow/monitoring` |
| [Qui prévenir, et quand se taire](../airflow/monitoring/alertmanager/README.md) | `airflow/monitoring/alertmanager` |
| [Les deux circuits d’Alloy](../airflow/monitoring/alloy/README.md) | `airflow/monitoring/alloy` |
| [Les sondes de disponibilité](../airflow/monitoring/blackbox/README.md) | `airflow/monitoring/blackbox` |
| [Des états aux métriques](../airflow/monitoring/exporters/README.md) | `airflow/monitoring/exporters` |
| [Le thermomètre du pipeline](../airflow/monitoring/exporters/walmart-exporter/README.md) | `airflow/monitoring/exporters/walmart-exporter` |
| [Les écrans de supervision](../airflow/monitoring/grafana/README.md) | `airflow/monitoring/grafana` |
| [Quatre tableaux pour un diagnostic](../airflow/monitoring/grafana/dashboards/README.md) | `airflow/monitoring/grafana/dashboards` |
| [Grafana au démarrage](../airflow/monitoring/grafana/provisioning/README.md) | `airflow/monitoring/grafana/provisioning` |
| [Le chargement des tableaux](../airflow/monitoring/grafana/provisioning/dashboards/README.md) | `airflow/monitoring/grafana/provisioning/dashboards` |
| [Deux sources pour Grafana](../airflow/monitoring/grafana/provisioning/datasources/README.md) | `airflow/monitoring/grafana/provisioning/datasources` |
| [Retrouver la ligne d’erreur](../airflow/monitoring/loki/README.md) | `airflow/monitoring/loki` |
| [Le relevé des métriques](../airflow/monitoring/prometheus/README.md) | `airflow/monitoring/prometheus` |
| [Quand une alerte se déclenche](../airflow/monitoring/prometheus/rules/README.md) | `airflow/monitoring/prometheus/rules` |
| [Retrouver Order Pulse](../airflow/monitoring/runtime/README.md) | `airflow/monitoring/runtime` |

</details>

<a name="allee-7"></a>

<details>
<summary><b>7 · Analyser — 17 dossiers</b></summary>

| Guide | Chemin |
|---|---|
| [La vitrine Power BI](../powerbi/README.md) | `powerbi` |
| [Le rapport Power BI de référence](../powerbi/rapport/README.md) | `powerbi/rapport` |
| [Les mesures du rapport](../powerbi/rapport/mesures/README.md) | `powerbi/rapport/mesures` |
| [Le projet de travail Power BI](../powerbi/rapport/projet/README.md) | `powerbi/rapport/projet` |
| [Comparer les captures du rapport](../powerbi/rapport/captures/README.md) | `powerbi/rapport/captures` |
| [Les ressources visuelles du rapport](../powerbi/rapport/ressources/README.md) | `powerbi/rapport/ressources` |
| [La fabrication des illustrations](../powerbi/rapport/ressources/sources/README.md) | `powerbi/rapport/ressources/sources` |
| [Le rapport web hors ligne](../powerbi/rapport/site/README.md) | `powerbi/rapport/site` |
| [Les alertes des magasins](../powerbi/rapport/alertes/README.md) | `powerbi/rapport/alertes` |
| [Les aides locales du projet](../.claude/README.md) | `.claude` |
| [Les quatre compétences Power BI](../.claude/skills/README.md) | `.claude/skills` |
| [La mission Power BI](../.claude/skills/walmart-powerbi/README.md) | `.claude/skills/walmart-powerbi` |
| [La direction graphique](../.claude/skills/walmart-design/README.md) | `.claude/skills/walmart-design` |
| [La composition des sept pages](../.claude/skills/walmart-design/references/README.md) | `.claude/skills/walmart-design/references` |
| [Les originaux graphiques](../.claude/skills/walmart-design/assets/README.md) | `.claude/skills/walmart-design/assets` |
| [Les définitions commerciales](../.claude/skills/walmart-kpi/README.md) | `.claude/skills/walmart-kpi` |
| [Les formules du rapport](../.claude/skills/walmart-kpi/references/README.md) | `.claude/skills/walmart-kpi/references` |

</details>

<a name="allee-8"></a>

<details>
<summary><b>8 · Démarrer — 17 dossiers</b></summary>

| Guide | Chemin |
|---|---|
| [Le guide du magasin](README.md) | `Docs` |
| [Scripts à lancer à la main](../scripts/README.md) | `scripts` |
| [Les illustrations du projet](images/README.md) | `Docs/images` |
| [Les panneaux de la visite](images/accueil/README.md) | `Docs/images/accueil` |
| [Les schémas des dossiers](images/dossiers/README.md) | `Docs/images/dossiers` |
| [Du projet à la soutenance](Rapport/README.md) | `Docs/Rapport` |
| [Le dossier de remise](Rapport/Final/README.md) | `Docs/Rapport/Final` |
| [Le mémoire du projet](Rapport/Final/Rapport/README.md) | `Docs/Rapport/Final/Rapport` |
| [Les pages d’ouverture](Rapport/Final/Rapport/frontmatter/README.md) | `Docs/Rapport/Final/Rapport/frontmatter` |
| [Les chapitres du mémoire](Rapport/Final/Rapport/chapters/README.md) | `Docs/Rapport/Final/Rapport/chapters` |
| [Les figures du mémoire](Rapport/Final/Rapport/figures/README.md) | `Docs/Rapport/Final/Rapport/figures` |
| [Les compléments techniques](Rapport/Final/Rapport/annexes/README.md) | `Docs/Rapport/Final/Rapport/annexes` |
| [La mise en page du mémoire](Rapport/Final/Rapport/styles/README.md) | `Docs/Rapport/Final/Rapport/styles` |
| [La soutenance](Rapport/Final/Presentation/README.md) | `Docs/Rapport/Final/Presentation` |
| [Le récit de la démonstration](Rapport/Final/Presentation/slides/README.md) | `Docs/Rapport/Final/Presentation/slides` |
| [Les visuels projetés](Rapport/Final/Presentation/figures/README.md) | `Docs/Rapport/Final/Presentation/figures` |
| [La charte de projection](Rapport/Final/Presentation/theme/README.md) | `Docs/Rapport/Final/Presentation/theme` |

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Architecture](images/architecture.png)

</details>

| Document | Contenu |
|---|---|
| [ARCHITECTURE.md](ARCHITECTURE.md) | Vue d'ensemble : source PostgreSQL locale, ingestion Airflow, lakehouse Databricks, configuration, choix techniques |
| [BUSINESS_RULES.md](BUSINESS_RULES.md) | Logique métier du supermarché : magasins, employés, catalogue, clients, paniers, statuts, comptage des commandes |
| [DATA_MODEL.md](DATA_MODEL.md) | Projet dbt : sources, Silver, `obt_b`, dimensions SCD2, `fact_orders`, tests de qualité |
| [RUNBOOK.md](RUNBOOK.md) | Démarrer, générer des commandes, exécuter le DAG, contrôler, arrêter, réinitialiser, dépanner |
| [MONITORING.md](MONITORING.md) | Prometheus, Grafana, Loki, Alloy, exporters et alertes |
| [POWER_BI.md](POWER_BI.md) | Navigation, mode Import, contrôles et rôles du rapport à sept pages |
| [ALERTES_MAGASINS.md](ALERTES_MAGASINS.md) | Neuf magasins signalés, règles de classement, calcul des baisses et vérification des rôles |

## Par où commencer

| Besoin | Lire |
|---|---|
| Installer et lancer le projet pour la première fois | [RUNBOOK.md §0 à §3](RUNBOOK.md#0-prérequis-première-installation) |
| Comprendre le flux de bout en bout | [ARCHITECTURE.md](ARCHITECTURE.md), puis [DATA_MODEL.md](DATA_MODEL.md) |
| Comprendre le rapport réalisé | [Guide du rapport](POWER_BI.md), [captures](../powerbi/rapport/captures/README.md) et [mesures](../powerbi/rapport/mesures/pages.dax) |
| Présenter un magasin à la direction | [Démonstration des alertes](ALERTES_MAGASINS.md) et [page Alertes](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow.html#alertes) |
| Vérifier le code quand Docker est arrêté | [Scripts à la demande](../scripts/README.md) et [tests locaux](../tests/README.md) |
| Une tâche Airflow a échoué | [RUNBOOK.md — Dépannage](RUNBOOK.md#dépannage) et [Protections automatiques](RUNBOOK.md#protections-automatiques-du-pipeline) |
| Ajouter une règle ou un test de données | [BUSINESS_RULES.md](BUSINESS_RULES.md) et [DATA_MODEL.md — Tests](DATA_MODEL.md#tests-de-qualité) |

## Contrôles et limites du pipeline

- Le `MERGE` évite de multiplier une ligne relue. Une commande de trois articles compte une seule fois avec `DISTINCTCOUNT(order_id)`. Les commandes payées forment un sous-ensemble. Le rapport importé reflète ces changements après actualisation.
- La **fenêtre de recouvrement** permet de retrouver des validations tardives dans la plage relue ([détail](ARCHITECTURE.md#2-ingestion-vers-databricks-ingest_cdc)).
- Les tâches disposent de **deux nouvelles tentatives** après un échec. Une interruption prolongée peut nécessiter une intervention.
- **Arrêt immédiat et sans écriture** si la base source a été recréée (`SourceResetError`).
- **Image reproductible** : dépendances Python figées dans `airflow/requirements.txt`.

## Schémas

| Image | Source éditable |
|---|---|
| [Pipeline animé](images/pipeline_anime.svg) | Animation, avec une [page interactive](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/pipeline_interactif.html) |
| [Vue d'ensemble (logos)](images/overview.png) | [overview.svg](images/overview.svg) |
| [Architecture](images/architecture.png) | [architecture.svg](images/architecture.svg) |
| [DAG Airflow](images/airflow_dag.png) | [airflow_dag.svg](images/airflow_dag.svg) |
| [Lignage dbt](images/dbt_lineage.png) | [dbt_lineage.svg](images/dbt_lineage.svg) |
| [Modèle en étoile Gold](images/star_schema.png) | [star_schema.svg](images/star_schema.svg) |
| [Interface Order Pulse](images/order_pulse.png) | Capture d'écran |
| [Visuels de la page d'accueil](images/README.md#visuels-de-la-page-daccueil) | [accueil/](images/accueil), SVG seulement |
| [Schémas des dossiers](images/README.md#schémas-des-dossiers) | [dossiers/](images/dossiers) |

Les PNG sont exportés à partir des SVG (rendu ×2). Modifiez le SVG, puis régénérez le PNG avec un navigateur headless, par exemple :

```powershell
& "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --headless=new --hide-scrollbars `
  --force-device-scale-factor=2 --window-size=1700,900 `
  --screenshot="$PWD\Docs\images\architecture.png" "$PWD\Docs\images\architecture.svg"
```

La taille `--window-size` doit correspondre aux attributs `width` et `height` du SVG.

Les logos de `overview`, de `rayon_outils` et du panneau GitHub viennent de [Simple Icons](https://simpleicons.org) (licence CC0) ; les marques appartiennent à leurs propriétaires. Le symbole Power BI est une forme redessinée.

---

[Plan des allées](README.md#visiter-les-dossiers) · Voir aussi [La caisse du magasin](../Walmart%20Data%20Engineering/README.md)

<!-- histoire -->

## La suite du ticket

Peut-on contrôler le code une fois la plateforme arrêtée ?

**[Suite · Scripts à lancer à la main →](../scripts/README.md)**

[← Comparer les captures du rapport](../powerbi/rapport/captures/README.md) · [Sommaire du chapitre](README.md#chapitre-7) · [Racine](../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](films/README.md)

</details>

<!-- /histoire -->
