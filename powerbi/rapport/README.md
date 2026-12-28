[Magasin](../../README.md) / [powerbi](../README.md) / **rapport**

# Le rapport Power BI de référence

Le rapport compte sept pages. Les ventes se lisent à l’échelle du réseau, puis par province, magasin, produit ou créneau horaire. La page Alertes indique les magasins à examiner en premier.

[![Allée 7 · Analyser — Thème → Pages natives → Vérification](parcours.svg)](../../README.md#7-analyser-dans-power-bi)

**[Télécharger le rapport interactif · 7 pages avec Alertes](partage/Walmart_Streaming_Flow.zip?raw=true)** · [Page web](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow.html) · [PDF aux onglets cliquables](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/partage/Walmart_Streaming_Flow.pdf)

<!-- visite:rapport -->

**[▶ Film · 1 min 29 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#rapport)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#rapport) · [Dossier suivant →](../../.claude/skills/walmart-controle/README.md)

> **[Chapitre 5 · Ce que le rapport raconte](../../Docs/README.md#chapitre-5)** · Étape 10 sur 10
>
> Le rapport de référence calcule les ventes et les retours séparément. Pour vérifier cette lecture, nous allons comparer les résultats à un calcul indépendant.

### Le ticket et le rapport

Les ventes brutes et les retours peuvent évoluer ensemble. Sur le ticket témoin, 42 dollars encaissés puis intégralement retournés donnent un montant net nul.

<details>
<summary><b>Le rôle du filtre</b></summary>

Pour vérifier le chiffre à l’écran, comparez les mêmes dates, la même province et le même canal dans le modèle et dans la page.

</details>

<details>
<summary>Explorer les 6 sous-dossiers</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [mesures](mesures/README.md) | Les mesures du rapport |
| [projet](projet/README.md) | Le projet de travail Power BI |
| [ressources](ressources/README.md) | Les ressources visuelles du rapport |
| [site](site/README.md) | Le rapport web hors ligne |
| [alertes](alertes/README.md) | Les alertes des magasins |
| [captures](captures/README.md) | Comparer les captures du rapport |

</details>

[Ouvrir `Walmart-Canada.json`](ressources/Walmart-Canada.json) · [Lire les indicateurs affichés](captures/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Comment distinguer une vraie interaction d’un simple fond ?</b></summary>

Dans le rapport, une sélection modifie les indicateurs concernés. Une image PNG seule reste identique. Vérifiez aussi les destinations des six cartes d’analyse de l’accueil.

[Consulter `Walmart-Canada.json`](ressources/Walmart-Canada.json)

</details>

## Choisir un point de départ

| Besoin | À ouvrir |
|---|---|
| Parcourir les sept pages sans Power BI Desktop | [Page web](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow.html) et [sa fabrication](site/README.md) |
| Regarder chaque page en image | [Captures du rapport](captures/README.md) |
| Comprendre les choix, page par page | [Choix de conception](conception.md) |
| Repérer les magasins à examiner | [Page Alertes](alertes/README.md) |
| Montrer ce que voit chaque responsable | [Démonstration des trois rôles](alertes/demonstration.md) et [règles RLS](../../Docs/ALERTES_MAGASINS.md#vérifier-le-périmètre-dans-power-bi) |

> **La page web et le PDF montrent les 25 magasins à toute personne qui les ouvre.** Un filtre de province y est un choix du lecteur, pas une protection. Seul le fichier Power BI limite chaque responsable à ses magasins.

## Du résultat au calcul

[![Page Ventes avec les indicateurs et les écarts par province](captures/02-ventes.png)](captures/README.md)

| À retrouver | Point d’entrée |
|---|---|
| Une formule, des ventes aux alertes | [Les 235 mesures](mesures/README.md) |
| Le même chiffre, des achats à la version web | [Contrôles du rapport](controles.md) |
| Les pages, les relations et les rôles | [Projet Power BI sans données](projet/README.md) |
| Les couleurs et les cadres | [Thème](ressources/Walmart-Canada.json) et [fonds de page](ressources/README.md) |

## Vérifié avec une vente réelle

Une inscription et une commande de 96,95 $ ont été créées dans Order Pulse le 28 décembre 2026. Après le lot Airflow et l’actualisation, le rapport compte une commande payée, 96,95 $ de CA net et un client inscrit de plus. [Comparer avant et après](controles.md#une-vente-réelle-avant-et-après)

Le fichier Power BI complet contient les tables importées et l’adresse de l’espace Databricks. Il reste donc hors du dépôt.

---

[Plan des allées](../../Docs/README.md#visiter-les-dossiers)

<!-- histoire -->

## Chapitre 6 · Le chiffre à l’épreuve

Comment vérifier le calcul sans se fier à la carte ?

**[Suite · Les vérifications du rapport →](../../.claude/skills/walmart-controle/README.md)**

[← Les originaux graphiques](../../.claude/skills/walmart-design/assets/README.md) · [Sommaire du chapitre](../../Docs/README.md#chapitre-5) · [Racine](../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../Docs/films/README.md)

</details>

<!-- /histoire -->
