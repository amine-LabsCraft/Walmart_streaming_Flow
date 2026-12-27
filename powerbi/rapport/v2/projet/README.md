[Magasin](../../../../README.md) / [powerbi](../../../README.md) / [rapport](../../README.md) / [v2](../README.md) / **projet**

# Le projet de travail Power BI

Le fichier PBIP ouvre le projet. Les définitions de pages et les tables du modèle sont rangées dans deux dossiers voisins. Les conserver ensemble permet de retrouver les visuels et leurs calculs.

[![Allée 7 · Analyser — Fichier PBIP → Modèle → Pages du rapport](../../../../Docs/images/dossiers/visite-pbip.svg)](../../../../README.md#7-analyser-dans-power-bi)

Le projet est fourni sans données, sans adresse Databricks et sans compte réel.

<!-- visite:pbip -->

**[▶ Film · 1 min 47 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#pbip)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#pbip) · [Dossier suivant →](../ressources/README.md)

> **[Chapitre 6 · Le chiffre à l’épreuve](../../../../Docs/README.md#chapitre-6)** · Étape 4 sur 9
>
> Une définition de vente se vérifie dans le modèle. Une légende se corrige sur la page. Le projet sépare ces deux endroits pour que l’on sache où chercher.

### Le point d’entrée

Le fichier PBIP ouvre le projet de travail dans Power BI Desktop. La partie Report décrit les pages, leurs éléments et les signets. La partie SemanticModel porte les tables, les relations et les mesures.

<details>
<summary><b>Qui voit ce magasin ?</b></summary>

Dans la copie de démonstration, le modèle filtre la liste des magasins selon le rôle et le compte. Sur un périmètre local, retirer un filtre visible ne doit pas faire apparaître les autres magasins.

</details>

<details>
<summary><b>Où chercher une erreur ?</b></summary>

Si le titre indique des ventes brutes alors que la mesure calcule le net, vérifiez le visuel. Si le calcul lui-même déduit deux fois les retours, remontez à la mesure du modèle.

</details>

[Ouvrir `Walmart_Streaming_Flow_V2.pbip`](Walmart_Streaming_Flow_V2.pbip) · [Comparer avec le rapport initial](../../README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Où chercher si le montant est juste mais son emplacement doit changer ?</b></summary>

Commencez par la page du rapport. Le calcul appartient au modèle sémantique et la position du visuel à la définition de la page.

[Consulter `Walmart_Streaming_Flow_V2.pbip`](Walmart_Streaming_Flow_V2.pbip)

</details>

## Se repérer dans le projet

Les sept pages, les 229 mesures, les 12 tables, les 7 relations et les 3 rôles du rapport sont ici. À l’ouverture, les visuels sont vides, car les données ne sont pas fournies.

| Élément | Utilité |
|---|---|
| [Walmart_Streaming_Flow_V2.pbip](Walmart_Streaming_Flow_V2.pbip) | Point d’entrée dans Power BI Desktop |
| [Rapport](Walmart_Streaming_Flow_V2.Report/definition/) | Pages, signets et visuels |
| [Modèle sémantique](Walmart_Streaming_Flow_V2.SemanticModel/definition/) | Tables, relations, mesures et rôles |

Pour examiner l’aspect d’une page, privilégiez [les captures](../captures/README.md).

<details>
<summary><b>Brancher le projet sur vos tables Gold</b></summary>

1. Copiez ce dossier hors du dépôt. Vos valeurs privées ne doivent pas revenir ici.
2. Dans les huit fichiers `Walmart_Streaming_Flow_V2.SemanticModel/definition/tables/dim_*.tmdl` et `fact_*.tmdl`, remplacez `hote-databricks.exemple.test` et `/sql/1.0/warehouses/a-renseigner`.
3. Dans `definition/roles`, remplacez les trois comptes en `@exemple.test`.
4. Ouvrez le fichier PBIP, puis cliquez sur **Refresh**. Si le premier essai s’arrête sur « A cyclic reference was encountered during evaluation », relancez-le une fois.

</details>

---

## Les trois rôles

| Rôle | Compte fictif de ce projet | Magasins visibles |
|---|---|---:|
| `Direction_Reseau` | `direction@exemple.test` | 25 |
| `Responsable_Quebec` | `quebec@exemple.test` | 7 |
| `Responsable_Lebourgneuf` | `lebourgneuf@exemple.test` | 1 |

Chaque règle compare le compte du lecteur à celui du titulaire. Un autre compte ne voit aucun magasin, même sous le bon rôle. Les vrais comptes sont dans la copie privée, hors du dépôt.

Pour le jury, partir des 25 magasins en vue auteur, passer au Québec, puis à Québec Lebourgneuf. Retirer les filtres visibles et vérifier que le magasin ne peut pas consulter Laval. [Résultats attendus et limites](../../../../Docs/ALERTES_MAGASINS.md#vérifier-le-périmètre-dans-power-bi)

[Plan des allées](../../../../Docs/README.md#visiter-les-dossiers)

<!-- histoire -->

## La suite du ticket

Que devient un chiffre placé directement dans une image de fond ?

**[Suite · Les ressources visuelles de la V2 →](../ressources/README.md)**

[← La deuxième version du rapport](../README.md) · [Sommaire du chapitre](../../../../Docs/README.md#chapitre-6) · [Racine](../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../Docs/films/README.md)

</details>

<!-- /histoire -->
