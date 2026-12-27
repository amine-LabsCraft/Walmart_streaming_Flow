[Magasin](../../README.md) / [powerbi](../README.md) / **rapport**

# Le rapport Power BI de référence

Le rapport comporte un accueil et cinq analyses. Les ventes se lisent à l’échelle du réseau, puis par province, magasin, produit ou créneau horaire. La fiche d’un magasin se consulte sur la page de comparaison.

[![Allée 7 · Analyser — Thème → Pages natives → Vérification](parcours.svg)](../../README.md#7-analyser-dans-power-bi)

La page **Alertes** s’y ajoute. Elle indique les magasins à examiner en premier. Le rapport compte sept pages.

**[Télécharger le rapport interactif · 7 pages avec Alertes](partage/Walmart_Streaming_Flow_V2.zip?raw=true)** · [Page web](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow_V2.html) · [PDF aux onglets cliquables](partage/Walmart_Streaming_Flow_V2.pdf)

<!-- visite:rapport -->

**[▶ Film · 1 min 30 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#rapport)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#rapport) · [Dossier suivant →](../../.claude/skills/walmart-controle/README.md)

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
<summary>Explorer le sous-dossier</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [v2](v2/README.md) | La deuxième version du rapport |

</details>

[Ouvrir `Walmart-Canada.json`](Walmart-Canada.json) · [Lire les indicateurs affichés](v2/captures/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Comment distinguer une vraie interaction d’un simple fond ?</b></summary>

Dans le rapport, une sélection modifie les indicateurs concernés. Une image PNG seule reste identique. Vérifiez aussi les destinations des six boutons d’analyse de l’accueil.

[Consulter `Walmart-Canada.json`](Walmart-Canada.json)

</details>

## Quelle preuve consulter ?

| Pour vérifier… | Support |
|---|---|
| L’aspect des sept pages | [Captures du rapport](v2/captures/README.md) et [choix page par page](v2/AMELIORATIONS.md) |
| Le même chiffre, des achats à la version web | [Contrôles du rapport](controles.md) |
| Les seuils de la page Alertes | [Neuf alertes, deux questions](v2/maquette-alertes/README.md) |
| Le périmètre d’un lecteur | [Démonstration des trois rôles](sept-pages/DEMONSTRATION.md) et [règles RLS](../../Docs/ALERTES_MAGASINS.md#vérifier-le-périmètre-dans-power-bi) |

## Du résultat au calcul

[![Page Ventes avec les indicateurs et les écarts par province](v2/captures/02-ventes.png)](v2/captures/README.md)

| À retrouver | Point d’entrée |
|---|---|
| Le calcul des ventes, retours et paniers | [66 mesures de base](mesures-ajoutees.dax) |
| Les comparaisons, les phrases et les dates | [100 mesures des pages](v2/mesures-v2.dax) |
| Les seuils, les statuts et les priorités | [63 mesures de la page Alertes](sept-pages/mesures-alertes.dax) |
| Les pages, les relations et les rôles | [Projet Power BI sans données](v2/projet/README.md) |
| Les couleurs et les cadres | [Thème](Walmart-Canada.json) et [fonds de page](v2/ressources/README.md) |

Le fichier Power BI complet contient les tables importées, l’adresse de l’espace Databricks et les comptes des responsables. Il reste donc hors du dépôt. La page web et la galerie permettent de parcourir le rapport sans Power BI Desktop.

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
