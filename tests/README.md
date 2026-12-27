[Magasin](../README.md) / **tests**

# Tests locaux

Le ticket de Camille affiche toujours 42 $. Pourtant, deux montants ont changé de ligne. Rejouez l’expérience pour voir comment le contrôle retrouve les deux erreurs.

[![Allée 4 · Contrôler — Cas connu → Défaut → Résultat](../Docs/images/dossiers/visite-locaux.svg)](../README.md#4-contrôler-la-qualité)

<!-- visite:locaux -->

**[▶ Film · 1 min 52 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#locaux)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#locaux) · [Dossier suivant →](support/README.md)

**Deux erreurs, un total juste** · 16 s · [Voir la scène](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/locaux.mp4) · [Écouter](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/locaux.mp3) · [Lire la transcription](../Docs/films/README.md#locaux)

> **[Chapitre 7 · Les preuves derrière le ticket](../Docs/README.md#chapitre-7)** · Étape 3 sur 16
>
> Imaginons que deux erreurs de montant se compensent sur le ticket de Camille. Le total paraît juste. Il faut maintenant vérifier si chaque ligne a conservé le bon article et le bon montant.

### Quand le total cache deux erreurs

Dans le film, un dollar passe d’une ligne à l’autre. Le test automatique échange les montants des deux premières lignes. Dans les deux cas, le total reste à 42 $. Quelle vérification permet de faire la différence ?

<details>
<summary><b>Comparer chaque ligne à son original</b></summary>

La première ligne vaut 12,94 $ et la deuxième 19,90 $. Le contrôle compare les montants de chaque ligne entre Silver et Gold. Le test réussit seulement si la règle signale les deux lignes attendues.

</details>

<details>
<summary>Explorer le sous-dossier</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [support](support/README.md) | Les données de contrôle |

</details>

[Ouvrir `test_gold_reconciliation.py`](test_gold_reconciliation.py) · [Voir les tests dbt](../airflow/walmart_dbt/tests/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Que prouve un test qui retrouve une ligne manquante ?</b></summary>

Le test vérifie que la règle retrouve précisément la ligne retirée du ticket témoin. Pour juger la dernière livraison, il faut encore lire les résultats de cette exécution dans Airflow et dbt.

[Consulter `test_gold_reconciliation.py`](test_gold_reconciliation.py)

</details>

## Rejouer le ticket de Camille

**[Expérience guidée](#le-piège-des-42-dollars)** · **[Choisir un test](#choisir-un-test)** · **[Préparer les outils](#outils-facultatifs)** · **[Comprendre le bilan](../scripts/README.md#lire-le-bilan)**

Depuis la **racine du projet**, ouvrez PowerShell. Les deux terminaux du pipeline peuvent rester fermés. Si l’environnement de vérification est déjà prêt, lancez directement ce scénario.

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_gold_reconciliation.py -k "net and compense"
```

**Résultat attendu** — un test réussi. Le mot `passed` signifie que la règle a repéré les deux mauvaises lignes. Les autres cas du fichier sont écartés par le filtre `-k` et portent la mention `deselected`.

<details>
<summary><b>Première utilisation ou interpréteur introuvable</b></summary>

Le groupe [verification](../pyproject.toml) fournit les dépendances de test. Depuis la racine, avec `uv` installé et Python 3.11 ou 3.12 pour le PostgreSQL temporaire, exécutez une fois la commande suivante.

```powershell
uv sync --group verification --inexact
```

La préparation peut télécharger des dépendances. Les essais utilisent ensuite des données locales. [conftest.py](conftest.py) limite les connexions Python des tests à la machine locale et isole la configuration Airflow dans un dossier temporaire.

</details>

## Le piège des 42 dollars

Le [ticket témoin](support/ticket.py) porte le numéro **4201**. Camille achète quatre unités sur trois lignes. La première contient deux articles à 6,47 $ chacun. Comparez les montants nets de référence dans Silver à ceux de la copie Gold après l’[échange volontaire](support/defects.py).

| Ligne | Silver | Gold |
|---|---:|---:|
| 1 | 12,94 $ | 19,90 $ |
| 2 | 19,90 $ | 12,94 $ |
| 3 | 9,16 $ | 9,16 $ |
| **Total** | **42,00 $** | **42,00 $** |

<details>
<summary><b>Quel contrôle retrouve les deux erreurs ? Révéler la réponse</b></summary>

La première ligne gagne **6,96 $**. La deuxième perd **6,96 $**. Le troisième montant reste juste.

1. [Le total brut par commande](../airflow/walmart_dbt/tests/assert_fact_order_totals.sql) reste correct. Le défaut touche les montants nets.
2. [Les lignes et leurs attributs](../airflow/walmart_dbt/tests/assert_fact_lines_match_silver.sql) sont toujours là. Les trois identifiants correspondent.
3. [Les montants par ligne](../airflow/walmart_dbt/tests/assert_fact_amounts_match_silver.sql) révèlent l’échange. Le scénario `net compense entre deux lignes` attend exactement les identifiants **1 et 2**.

Si la règle accepte la copie incorrecte, oublie une ligne ou accuse aussi la troisième, [le test Python](test_gold_reconciliation.py) échoue.

</details>

Dans [la scène de 16 secondes](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/locaux.mp4), un dollar passe d’une ligne à l’autre. Le test automatisé échange les deux montants. Les deux exemples montrent pourquoi un total juste peut cacher des lignes fausses.

### Explorer les autres cas du ticket

Pour exécuter les **27 cas** du fichier, retirez le filtre.

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_gold_reconciliation.py
```

| Série | Cas | Ce que l’on attend |
|---|---:|---|
| Statut et activité | 6 | Après un retour complet, le brut reste à 42 $, le net passe à 0 $ et le montant retourné atteint 42 $. La date d’achat reste celle du lundi. |
| Défauts injectés | 16 | Chaque anomalie déclenche les règles prévues et signale les clés attendues. |
| Tolérance sur le total brut | 5 | Pour 42 $ de lignes, les totaux de 41,99 $ à 42,01 $ sont acceptés. À 41,98 $ et 42,02 $, le contrôle signale un écart. |

## Choisir un test

Pour contrôler tout le projet, utilisez le [vérificateur PowerShell](../scripts/README.md#choisir-le-mode-de-vérification). Pour isoler une panne, choisissez le fichier correspondant dans le tableau et remplacez le nom du fichier dans la deuxième commande.

```powershell
# Suite locale et bilan par famille
.\scripts\verifier-projet.ps1

# Exemple ciblé — détailler le premier échec d’ingestion
.\.venv\Scripts\python.exe -m pytest -x -v tests\test_ingestion.py
```

| Question | Fichier à examiner | Environnement du contrôle |
|---|---|---|
| La copie reprend-elle après une interruption ? | [test_ingestion.py](test_ingestion.py) | PostgreSQL temporaire et DuckDB |
| Les lignes de Silver arrivent-elles intactes dans Gold ? | [test_gold_reconciliation.py](test_gold_reconciliation.py) | SQL du projet sur DuckDB |
| Une publication interrompue peut-elle être réparée ? | [test_gold_publication.py](test_gold_publication.py) | DuckDB et versions simulées |
| Les tâches suivent-elles le bon ordre, y compris en cas de reprise ? | [test_pipeline.py](test_pipeline.py) | DAG Airflow chargé localement |
| Chaque test dbt est-il sélectionné une seule fois par exécution ? | [test_dbt_selection.py](test_dbt_selection.py) | dbt hors connexion |
| La supervision distingue-t-elle une nouvelle tentative d’un échec final ? | [test_exporter.py](test_exporter.py) | Tables Airflow sur PostgreSQL temporaire |
| Un arrêt volontaire déclenche-t-il une alerte ? | [test_alert_rules.py](test_alert_rules.py) | `promtool` et métriques simulées |
| Qui recevrait l’alerte et sa résolution ? | [test_alert_emails.py](test_alert_emails.py) | Prometheus, Alertmanager et boîte SMTP locale |
| Les mesures DAX concordent-elles avec les achats et Gold ? | [test_power_bi_measures.py](test_power_bi_measures.py) | Moteur DAX local |
| Les seuils et les rôles filtrent-ils les bons magasins ? | [test_alert_page.py](test_alert_page.py) | DAX, Python et Node.js, comptes fictifs |
| Les sept pages et l’archive de démonstration sont-elles cohérentes ? | [test_web_report.py](test_web_report.py) | Export web et Node.js |
| Les fichiers, liens et schémas sont-ils lisibles ? | [test_project_files.py](test_project_files.py) | Lecture des fichiers du dépôt |
| Les modes Local, Plateforme et Session donnent-ils le bilan prévu ? | [test_verification_script.py](test_verification_script.py) | PowerShell et services simulés |

[measure_ingestion.py](measure_ingestion.py) mesure séparément la consommation de mémoire de la copie sur deux volumes. Cette mesure ne fait pas partie du bilan pytest.

### Interpréter le résultat

| Affichage pytest | Lecture |
|---|---|
| `passed` | Le comportement observé correspond au résultat attendu, y compris lorsqu’une donnée volontairement fausse doit être rejetée. |
| `failed` ou `error` | Lisez le nom du cas et la première erreur. Relancez le fichier seul avec `-x -v` pour examiner le premier problème. |
| `skipped` | Une condition manque. Ajoutez `-rs` pour afficher le motif, puis consultez les outils ci-dessous. |
| `deselected` | Le filtre a laissé ce cas de côté. Retirez `-k` pour le rejouer. |

## Ce que remplacent les doubles

Un double est un composant de test qui reproduit une partie du système. Voici comment lire les résultats sans leur attribuer une portée trop large.

| Composant local | Ce qu’il reproduit | Ce qui reste à vérifier sur la plateforme |
|---|---|---|
| [source_db.py](support/source_db.py) | PostgreSQL 16 temporaire avec des données de contrôle | L’état de la base source du projet |
| [mini_dbt.py](support/mini_dbt.py) | Exécution des modèles et contrôles SQL dans un moteur local | Le résultat de dbt sur Databricks |
| [warehouse.py](support/warehouse.py) | Versions Delta, historique et `DEEP CLONE` simulés | Les opérations sur le véritable entrepôt |
| [dag_runner.py](support/dag_runner.py) | Enchaînement des tâches sans ordonnanceur ni workers | Les délais et les reprises de la livraison réelle |
| [dax.py](support/dax.py) | Calcul des formules du rapport sur des tables locales | Les visuels Power BI et les droits des comptes réels |

Pour valider un lot livré, rapprochez le [contrôle des résultats du RUNBOOK](../Docs/RUNBOOK.md#4-contrôler-les-résultats) des [tests dbt](../airflow/walmart_dbt/tests/README.md) et des [contrôles Power BI](../powerbi/rapport/controles.md).

## Outils facultatifs

Le scénario du ticket fonctionne avec les dépendances de vérification. Les outils ci-dessous servent aux autres familles de tests ou à une seconde exécution sur Spark.

### Programmes de Prometheus

<details>
<summary><b>Activer les tests de règles et de notifications</b></summary>

Utilisez les versions du projet, [Prometheus 3.13.0](https://github.com/prometheus/prometheus/releases/tag/v3.13.0) et [Alertmanager 0.35.1](https://github.com/prometheus/alertmanager/releases/tag/v0.35.1). Pour Windows, les archives `windows-amd64` fournissent `promtool`, `prometheus`, `alertmanager` et `amtool`.

[Le module de détection](support/tools.py) cherche ces exécutables dans le `PATH`. Si vous les avez réunis dans un autre dossier, indiquez son chemin dans la session PowerShell avant de relancer les tests.

```powershell
$env:WALMART_TEST_TOOLS = "C:\chemin\des\programmes"
.\.venv\Scripts\python.exe -m pytest -q -rs tests\test_alert_rules.py tests\test_alert_emails.py
```

Les essais d’envoi utilisent des adresses fictives en `example.invalid` et un serveur SMTP sur `127.0.0.1`. Les contrôles qui exigent un outil absent sont signalés comme non exécutés.

</details>

### Moteur DAX

<details>
<summary><b>Recalculer les mesures et tester les rôles localement</b></summary>

Les contrôles DAX utilisent `msmdsrv.exe` de SQL Server Analysis Services et `Microsoft.AnalysisServices.AdomdClient.dll`. En cas d’installation personnalisée, indiquez leurs chemins dans `WALMART_TEST_DAX_ENGINE` et `WALMART_TEST_ADOMD`. Sans ces composants, les cas concernés sont ignorés avec leur motif.

Chaque moteur lancé par les tests utilise un répertoire temporaire et une adresse locale. Les comptes sont fictifs. L’essai des rôles vérifie les règles du modèle. Une connexion réelle dans Power BI Service demande un contrôle distinct.

</details>

### Rejouer les rapprochements sur Spark

<details>
<summary><b>Comparer avec le moteur Spark local</b></summary>

La commande suivante crée un environnement isolé. Prévoyez Java 17 ou 21 et le téléchargement des dépendances au premier lancement.

```powershell
uv run --isolated --no-project --python 3.11 --with pyspark==4.3.0 --with pytest --with duckdb --with sqlglot --with pyyaml --with jinja2 python -m pytest tests\test_gold_reconciliation.py --sql-engine spark
```

</details>

## Vérifier qu'un test sait échouer

L’option `--dbt-project` permet de viser une copie indépendante du projet dbt. Réintroduisez un défaut uniquement dans cette copie et rejouez le scénario visé. Le test doit échouer pour la raison prévue. Si le défaut passe inaperçu, la règle mérite d’être revue.

<!-- histoire -->

## La suite du ticket

Pourquoi conserver un ticket de référence à côté des cas en erreur ?

**[Suite · Les données de contrôle →](support/README.md)**

[← Scripts à lancer à la main](../scripts/README.md) · [Sommaire du chapitre](../Docs/README.md#chapitre-7) · [Racine](../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../Docs/films/README.md)

</details>

<!-- /histoire -->
