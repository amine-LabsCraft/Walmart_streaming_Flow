[Magasin](../../README.md) / [Docs](../README.md) / **Rapport**

# Du projet à la soutenance

Le rapport professionnel présente le projet complet. Le mémoire de soutenance explique comment reproduire les résultats. Le dossier Final réunit ce mémoire, les diapositives et les notes orales.

[![Allée 8 · Démarrer — Projet → Mémoire → Soutenance](parcours.svg)](../../README.md#démarrer)

<!-- visite:pfe -->

**[▶ Film · 1 min 19 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#pfe)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#pfe) · [Dossier suivant →](Final/Rapport/README.md)

> **[Chapitre 7 · Les preuves derrière le ticket](../README.md#chapitre-7)** · Étape 8 sur 16
>
> Comment raconter un projet entier à partir d’un seul achat ? Le mémoire peut détailler chaque choix. La soutenance devra retenir les moments décisifs.

### Trois lecteurs pour une histoire

Un visiteur souhaite comprendre le trajet d’un achat. Un évaluateur demande comment les montants ont été contrôlés. Une personne chargée de reproduire le travail doit retrouver les sources.

<details>
<summary><b>À chacun sa porte d’entrée</b></summary>

La présentation raconte les décisions. Le mémoire décrit les mécanismes. Le dossier d’audit rassemble les vérifications et les limites. La version de remise les réunit.

</details>

<details>
<summary>Explorer le sous-dossier</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [Final](Final/README.md) | Le dossier de remise |

</details>

[Ouvrir `README.md`](Final/README.md) · [Voir les preuves techniques](Final/Audit/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Où vérifier un chiffre avant de le citer ?</b></summary>

Le dossier Audit relie les affirmations aux sources techniques. Comparez la date de la mesure à celle de la version présentée.

[Consulter `README.md`](Final/README.md)

</details>

<details>
<summary><b>Associer les parties du mémoire aux dossiers techniques</b></summary>

![Plan du dépôt avec les différentes zones de travail](../../Docs/images/accueil/plan_depot.svg)

Pour expliquer une vente, partez de la caisse et suivez le trajet jusqu’à la vitrine. Pour justifier un résultat, ouvrez la section de vérification et retrouvez le fichier qui étaye le chiffre.

</details>

## Quel document choisir ?

Le rapport suit la commande de la caisse aux sept pages du tableau de bord. Pour l’oral, utilisez le mémoire et les diapositives du dossier Final.

| Usage | Document | Complément |
|---|---|---|
| Présenter le projet | [Rapport professionnel · 96 pages](https://github.com/amine-LabsCraft/Walmart_streaming_Flow/raw/main/Docs/Rapport/Professionnel/a-remettre/rapport.pdf) | [Sources LaTeX](Sources_professionnelles.zip?raw=true) · [Recompiler](Professionnel/sources/COMPILER.md) |
| Justifier les choix techniques | [Mémoire de soutenance · 75 pages](https://github.com/amine-LabsCraft/Walmart_streaming_Flow/raw/main/Docs/Rapport/Final/Rapport/Walmart_Streaming_Flow_Rapport_PFE.pdf) | [Sources](Final/Rapport/README.md) |
| Préparer l’oral | [Diapositives · 22 principales et 5 de secours](https://github.com/amine-LabsCraft/Walmart_streaming_Flow/raw/main/Docs/Rapport/Final/Presentation/Walmart_Streaming_Flow_Soutenance.pdf) | [Notes orales](Final/Presentation/Notes_Orales.md) |
| Vérifier les résultats | [Recette finale](../RECETTE_CORRECTIONS.md) | [Captures](Professionnel/controle-interne/captures.md) · [Preuves](Professionnel/controle-interne/preuves.md) · [Vérification](Professionnel/controle-interne/verification.md) |

Les trois supports utilisent les mêmes chiffres de référence.

| Sujet | Rapport professionnel | Mémoire de soutenance |
|---|---|---|
| Jeu de données local : contenu des six fichiers CSV, chargement, défauts et correction | Chapitre 3, pages 15 à 19 | Sections 4.2 et 4.8, pages 15 à 17, puis 21 à 23 |
| Formules DAX : mesures, contexte de filtre, périodes et alertes | Sections 8.1 à 8.8, pages 52 à 57 | Section 7.2, pages 39 à 43 |
| Rôles : règles, identités d'essai et accès réels | Sections 8.9 à 8.12, pages 58 à 61 | Section 7.3, pages 44 à 46 |

## Le cas à présenter au jury

Ouvrez les [alertes des magasins](../ALERTES_MAGASINS.md) et demandez pourquoi trois des neuf magasins signalés affichent des ventes en hausse. Leur taux de retour dépasse 5 %. Poursuivez avec le rôle Québec, puis le rôle magasin. Les [modes de consultation](../POWER_BI.md) indiquent ce qui est démontrable sur le web et ce qui exige Desktop.

Les fichiers de remise conservent leur état à la date de compilation. Pour les changements ultérieurs, appuyez-vous sur les guides de contrôle et les preuves datées.

## Passer de la démonstration à la preuve

| Si vous avez… | Ouvrez… | À regarder |
|---|---|---|
| Une minute | [Soutenance en PDF](https://github.com/amine-LabsCraft/Walmart_streaming_Flow/raw/main/Docs/Rapport/Final/Presentation/Walmart_Streaming_Flow_Soutenance.pdf) | Le parcours d’une vente |
| Une question sur les résultats | [Vérification technique](Final/Audit/README.md) | La source et la date de chaque observation |
| Le temps de lire le projet | [Mémoire de soutenance](https://github.com/amine-LabsCraft/Walmart_streaming_Flow/raw/main/Docs/Rapport/Final/Rapport/Walmart_Streaming_Flow_Rapport_PFE.pdf) | Les choix techniques, les résultats et leurs limites |

Pour recompiler le [rapport professionnel](Professionnel/sources/COMPILER.md), utilisez LuaLaTeX. Les [instructions pour le mémoire et les diapositives](Final/README.md#recompiler) utilisent Tectonic. [Revenir à la médiathèque](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/index.html#rapports)

---

[Plan des allées](../README.md#visiter-les-dossiers) · Voir aussi [Le dossier de remise](Final/README.md)

<!-- histoire -->

## La suite du ticket

Où retrouver la place d’une figure ou d’une annexe ?

**[Suite · Le mémoire du projet →](Final/Rapport/README.md)**

[← Les schémas des dossiers](../images/dossiers/README.md) · [Sommaire du chapitre](../README.md#chapitre-7) · [Racine](../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../films/README.md)

</details>

<!-- /histoire -->
