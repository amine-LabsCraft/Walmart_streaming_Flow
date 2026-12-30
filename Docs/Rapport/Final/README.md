[Magasin](../../../README.md) / [Docs](../../README.md) / [Rapport](../README.md) / **Final**

# Le dossier de remise

Les deux documents partagent une identité visuelle. Le rapport expose les choix, la présentation en retient les preuves et le dossier Audit facilite la relecture.

[![Allée 8 · Démarrer — Rédaction → Vérification → PDF](parcours.svg)](../../../README.md#démarrer)

<!-- visite:remise -->

**[▶ Film · 1 min 29 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#remise)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#remise) · [Dossier suivant →](Presentation/theme/README.md)

> **[Chapitre 7 · Les preuves derrière le ticket](../../README.md#chapitre-7)** · Étape 16 sur 16
>
> Le mémoire et la présentation sont réunis. Le jury, lui, n’aura peut-être le temps de retenir qu’une question. Laquelle choisir ?

### Les trois dossiers de la remise

Rapport contient le mémoire et ses sources. Presentation réunit le support oral, les visuels et les notes. Audit conserve les éléments de vérification. On peut donc présenter une conclusion puis retrouver sa justification.

<details>
<summary><b>Dernière relecture</b></summary>

Vérifiez que les métadonnées, les périodes, les légendes et les valeurs concordent dans les documents finaux. Les instructions de compilation du guide indiquent comment reproduire les PDF depuis leurs sources.

</details>

<details>
<summary>Explorer les 3 sous-dossiers</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [Rapport](Rapport/README.md) | Le mémoire du projet |
| [Audit](Audit/README.md) | Les preuves du mémoire |
| [Presentation](Presentation/README.md) | La soutenance |

</details>

[Ouvrir `README.md`](Audit/README.md) · [Préparer les notes orales](Presentation/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Quel changement doit être reporté dans les deux documents ?</b></summary>

Les métadonnées académiques et la charte commune sont conservées en deux exemplaires. Vérifiez leur cohérence avant la dernière compilation.

[Consulter `README.md`](Audit/README.md)

</details>

**Dans ce dossier** · [Les preuves du mémoire](Audit/README.md) · [La soutenance](Presentation/README.md) · [Le mémoire du projet](Rapport/README.md)

| Livrable | Fichier |
|---|---|
| Rapport de PFE | [Rapport/Walmart_Streaming_Flow_Rapport_PFE.pdf](https://github.com/amine-LabsCraft/Walmart_streaming_Flow/raw/main/Docs/Rapport/Final/Rapport/Walmart_Streaming_Flow_Rapport_PFE.pdf) |
| Présentation | [Presentation/Walmart_Streaming_Flow_Soutenance.pdf](https://github.com/amine-LabsCraft/Walmart_streaming_Flow/raw/main/Docs/Rapport/Final/Presentation/Walmart_Streaming_Flow_Soutenance.pdf) |
| Notes orales | [Presentation/Notes_Orales.md](Presentation/Notes_Orales.md) |
| Contrôle qualité | [Vérification des résultats](Audit/README.md) |

## Compléments de démonstration

Pour vérifier le contenu après compilation, consulter [le guide Power BI](../../POWER_BI.md), [le cas de Québec Lebourgneuf](../../ALERTES_MAGASINS.md) et [les tests hors ligne](../../../tests/README.md). Vérifier les chiffres sur le même périmètre avant de modifier le mémoire ou les diapositives. Les documents datés restent des traces de leur propre version.

## Informations de la couverture

L'établissement, la filière et les trois auteurs sont écrits dans **deux fichiers de même contenu** :

- [Rapport/metadata.tex](Rapport/metadata.tex)
- [Presentation/metadata.tex](Presentation/metadata.tex)

Les couvertures ne contiennent aucun champ à remplir. Pour changer une information, modifiez les deux fichiers, puis recompilez. Les remerciements se modifient dans [Rapport/frontmatter/remerciements.tex](Rapport/frontmatter/remerciements.tex).

## Recompiler

Les documents utilisent XeTeX. Deux outils conviennent.

### Tectonic (utilisé pour produire les PDF)

Tectonic télécharge lui-même les paquets et les polices au premier lancement. Version utilisée : 0.16.9. Les commandes se lancent depuis le dossier `Final`.

```powershell
tectonic -X compile Rapport/main.tex
```

```powershell
tectonic -X compile Presentation/main.tex
```

Chaque commande produit `main.pdf` à côté du fichier source. Le renommer ensuite avec le nom du livrable.

### TeX Live ou MiKTeX

Non testé pour cette version. Depuis le dossier du document : `latexmk -xelatex main.tex`. Les polices TeX Gyre Pagella, Source Sans Pro, Source Code Pro et Font Awesome 5 doivent être installées avec la distribution. La bibliographie utilise `bibtex`, et non `biber`.

## Organisation

```
Rapport/        main.tex, metadata.tex, frontmatter/, chapters/, annexes/, figures/, styles/, references.bib
Presentation/   main.tex, metadata.tex, slides/, figures/, theme/, Notes_Orales.md
Audit/          liens vers les contrôles et les preuves
```

`Rapport/styles/wsf-common.sty` et `Presentation/theme/wsf-common.sty` contiennent la même charte (couleurs, icônes, styles de schémas). Toute modification doit être reportée dans les deux.

Pour vérifier les chiffres, consultez les [preuves](Audit/README.md) et la [recette de livraison](../../RECETTE_CORRECTIONS.md).

---

[Plan des allées](../../README.md#visiter-les-dossiers)

<!-- histoire -->

## Chapitre 8 · La dernière question du jury

Comment expliquer les 42 $ au jury ?

**[Suite · La charte de projection →](Presentation/theme/README.md)**

[← Les preuves du mémoire](Audit/README.md) · [Sommaire du chapitre](../../README.md#chapitre-7) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../films/README.md)

</details>

<!-- /histoire -->
