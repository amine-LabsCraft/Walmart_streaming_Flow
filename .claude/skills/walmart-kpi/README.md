[Magasin](../../../README.md) / [.claude](../../README.md) / [skills](../README.md) / **walmart-kpi**

# Les définitions commerciales

Cette compétence indique comment comparer les périodes et comment garder les mêmes populations au numérateur et au dénominateur.

[![Allée 7 · Analyser — Périmètre → Calcul → Indicateur](parcours.svg)](../../../README.md#7-analyser-dans-power-bi)

<!-- visite:kpi -->

**[▶ Film · 1 min 24 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#kpi)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#kpi) · [Dossier suivant →](references/README.md)

> **[Chapitre 5 · Ce que le rapport raconte](../../../Docs/README.md#chapitre-5)** · Étape 5 sur 10
>
> Le ticket de Camille compte pour une commande distincte et zéro commande payée après retour. Il ne doit plus entrer dans le dénominateur du panier moyen des commandes payées.

### Le dénominateur change le résultat

Imaginons deux commandes de 42 $ et de 18 $. Si elles sont payées, le panier moyen vaut 30 $. Après le retour de la première, la seule commande encore payée vaut 18 $.

<details>
<summary><b>Le mauvais calcul</b></summary>

Diviser les 18 $ restants par les deux commandes passées donnerait 9 $. Ce chiffre répond à une autre question. Le panier moyen des commandes payées utilise uniquement les commandes qui satisfont cette définition.

</details>

<details>
<summary>Explorer le sous-dossier</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [references](references/README.md) | Les formules du rapport |

</details>

[Ouvrir `SKILL.md`](SKILL.md) · [Vérifier la définition du net](../../../airflow/walmart_dbt/models/gold/fact/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Que mesure le panier sous un filtre de catégorie ?</b></summary>

La dépense dans les lignes de la catégorie sélectionnée par commande concernée. Un panier complet demanderait un autre contexte de calcul.

[Consulter `SKILL.md`](SKILL.md)

</details>

**Dans ce dossier** · [Les formules du rapport](references/README.md)

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers)

<!-- histoire -->

## La suite du ticket

Pourquoi deux mesures de commande ?

**[Suite · Les formules du rapport →](references/README.md)**

[← La mission Power BI](../walmart-powerbi/README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-5) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
