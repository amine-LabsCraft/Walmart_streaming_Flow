[Magasin](../../../README.md) / [airflow](../../README.md) / [walmart_dbt](../README.md) / **analyses**

# Les questions ponctuelles

Le projet réserve cet emplacement aux requêtes dbt d’exploration. Aucun fichier SQL d’analyse n’y est livré actuellement.

[![Allée 3 · Transformer — Question → SQL compilé → Résultat à lire](../../../Docs/images/dossiers/visite-analyses.svg)](../../../README.md#3-transformer-avec-dbt)

<!-- visite:analyses -->

**[▶ Film · 1 min 25 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#analyses)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#analyses) · [Dossier suivant →](../../monitoring/README.md)

> **[Chapitre 4 · Les 42 $ disparus](../../../Docs/README.md#chapitre-4)** · Étape 1 sur 16
>
> Mardi, après le lot de 11 h, une requête sur les ventes du lundi donnerait 42 $ de moins. Pourtant, le numéro de commande est toujours là. Vérifions d’abord si la livraison est complète.

### Poser une question au modèle

Une analyse permet de préparer une requête sans ajouter une table au rapport. Ici, on peut regrouper les lignes de Gold par numéro de commande et compter combien de lignes composent chaque panier.

<details>
<summary><b>Trouver un vrai doublon</b></summary>

Un ticket peut apparaître trois fois parce qu’il contient trois lignes distinctes. Si le même identifiant de ligne revient deux fois, remontez aux jointures. Si les clés sont uniques, examinez plutôt le statut.

</details>

[Ouvrir `dbt_project.yml`](../dbt_project.yml) · [Trouver le bon montant à analyser](../models/gold/fact/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Une requête déposée ici ajoute-t-elle une table à Gold ?</b></summary>

Non. dbt peut compiler une analyse pour une lecture ponctuelle. Les tables du rapport proviennent des modèles matérialisés dans le dossier `models`.

[Consulter `dbt_project.yml`](../dbt_project.yml)

</details>

Exemple de question à explorer en lecture seule sur le [fait des commandes](../models/gold/fact/README.md)

```sql
SELECT order_id, COUNT(*) AS lignes
FROM walmart.gold.fact_orders
GROUP BY order_id
HAVING COUNT(*) > 1
ORDER BY lignes DESC, order_id
LIMIT 5
```

Plusieurs lignes pour un ticket sont attendues. Pour vérifier un doublon, contrôlez plutôt la clé `order_item_id`.

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Le parcours des modèles](../models/README.md)

<!-- histoire -->

## La suite du ticket

Un panneau Gold est vide. Les ventes ont-elles disparu ?

**[Suite · Le poste de surveillance →](../../monitoring/README.md)**

[← Du ticket au chiffre d’affaires](../models/gold/fact/README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-4) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
