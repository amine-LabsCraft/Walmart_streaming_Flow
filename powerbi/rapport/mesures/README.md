[Magasin](../../../README.md) / [powerbi](../../README.md) / [rapport](../README.md) / **mesures**

# Les mesures du rapport

Un montant affiché sur une page vient toujours d’une formule. Les 235 mesures DAX sont réparties en trois fichiers, que l’on peut lire sans ouvrir Power BI.

[![Allée 7 · Analyser — Ventes → Phrases → Seuils](../../../Docs/images/dossiers/visite-mesures.svg)](../../../README.md#7-analyser-dans-power-bi)

<!-- visite:mesures -->

**[▶ Film · 1 min 26 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#mesures)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#mesures) · [Dossier suivant →](../projet/README.md)

> **[Chapitre 6 · Le chiffre à l’épreuve](../../../Docs/README.md#chapitre-6)** · Étape 3 sur 9
>
> Les trois lignes du ticket passent toutes par la même formule. Une définition écrite une seule fois donne le même net sur chaque page, avant comme après le retour.

### Trois fichiers, trois rôles

Le premier fichier calcule les ventes, les commandes, le panier et les retours. Le deuxième écrit les comparaisons et les phrases des pages. Le troisième porte les seuils et les statuts des alertes.

<details>
<summary><b>Une formule par chiffre</b></summary>

Le montant net de Ventes, d’Écarts et de Magasins vient de la même mesure. Corriger la formule une fois suffit à corriger chaque page qui l’utilise.

</details>

[Ouvrir `base.dax`](base.dax) · [Découvrir le modèle Power BI](../projet/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Faut-il soustraire les retours du CA net ?</b></summary>

Non. Le CA net exclut déjà les commandes retournées. Après le retour du mardi, soustraire encore les 42 $ ferait perdre 84 $ au lundi, au lieu de 42 $.

[Consulter `base.dax`](base.dax)

</details>

## Trois fichiers de formules

| Fichier | Ce qu’il calcule | Mesures |
|---|---|---:|
| [base.dax](base.dax) | Ventes, commandes, panier, retours et clients | 66 |
| [pages.dax](pages.dax) | Comparaisons, titres, phrases et dates des six premières pages | 105 |
| [alertes.dax](alertes.dax) | Seuils, statuts et priorités de la page Alertes | 64 |

Chaque formule est écrite une seule fois. Le [projet Power BI](../projet/README.md) contient les mêmes, et un test compare les deux.

## Suivre un chiffre de l’écran à sa formule

| À l’écran | Mesure | Ce qu’elle compte |
|---|---|---|
| Carte **CA net**, page Ventes | `CA net` | La somme des ventes payées. L’infobulle donne le montant au centime |
| Carte **Commandes payées**, page Ventes | `Commandes payées` | Les numéros de commande différents, avec un montant positif |
| Carte **Clients inscrits**, page Clients et horaires | `Clients inscrits` | Les clients inscrits à la fin de la période. Réservé à la vue du réseau entier, car une inscription n’appartient à aucun magasin |
| Carte **Clients acheteurs**, page Clients et horaires | `Clients acheteurs` | Les clients différents avec une commande payée |
| Graphiques par mois | `Fin du dernier mois complet` | Le dernier mois terminé dont chaque dizaine de jours contient une vente |

Un client inscrit n’a pas forcément acheté. Les deux cartes ne doivent donc pas donner le même nombre.

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers) · [Contrôles des chiffres](../controles.md)

<!-- histoire -->

## La suite du ticket

Où chercher si le montant est juste mais son emplacement doit changer ?

**[Suite · Le projet de travail Power BI →](../projet/README.md)**

[← La requête témoin](../../../.claude/skills/walmart-controle/references/README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-6) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
