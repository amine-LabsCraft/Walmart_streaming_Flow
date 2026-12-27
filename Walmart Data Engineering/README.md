[Magasin](../README.md) / **Walmart Data Engineering**

# La caisse du magasin

Une vente commence ici. Order Pulse compose un panier et PostgreSQL conserve la commande et ses lignes ensemble.

[![Allée 1 · Générer — Panier → Order Pulse → PostgreSQL](../Docs/images/dossiers/visite-source.svg)](../README.md#1-générer-les-ventes)

<!-- visite:source -->

**[▶ Film · 1 min 45 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#source)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#source) · [Dossier suivant →](Walmart%20dataset/data/README.md)

> **[Chapitre 1 · Un panier de 42 $](../Docs/README.md#chapitre-1)** · Étape 1 sur 7
>
> Lundi, 14 h 05. Camille valide un panier de 42 $ en ligne. Mardi, le ticket est toujours là, mais les 42 $ ont disparu des ventes du lundi. Pour résoudre cette énigme fictive, remontons à la première ouverture du magasin.

### Qui fait quoi à la caisse ?

Order Pulse joue le rôle du magasin. Le serveur reçoit les demandes de la page web. PostgreSQL garde une trace durable des commandes, même après la fermeture du navigateur.

<details>
<summary><b>Une seule opération</b></summary>

La base écrit l’en-tête du ticket et ses lignes dans la même transaction. Si une étape échoue, elle annule l’ensemble. Cela évite de conserver un ticket sans ses articles.

</details>

<details>
<summary><b>Ce qu’on peut vérifier</b></summary>

Le dossier Walmart dataset réunit les fichiers de départ, les règles de vente et le programme de simulation. Commençons par les données qui existaient avant le premier clic.

</details>

<details>
<summary>Explorer le sous-dossier</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [Walmart dataset](Walmart%20dataset/README.md) | Une commande dans Order Pulse |

</details>

[Ouvrir `generator_web_app.py`](Walmart%20dataset/generator_web_app.py) · [Découvrir les données initiales](Walmart%20dataset/data/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Une vente apparaît à la caisse. Est-elle déjà dans le rapport ?</b></summary>

La vente existe dans la source dès que la transaction est validée. La prochaine exécution horaire la copie dans Bronze. Le rapport dépend ensuite de Gold et de son mode de lecture.

[Consulter `generator_web_app.py`](Walmart%20dataset/generator_web_app.py)

</details>

<details>
<summary><b>Distinguer le rythme de la caisse et celui de la livraison</b></summary>

![Le convoyeur des commandes et les livraisons vers Databricks](../Docs/images/pipeline_anime.svg)

Regardez le moment où la commande quitte la caisse, puis celui où le lot arrive dans Gold. Ces deux événements peuvent être séparés par une heure de planification et la durée des tâches.

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Côté source](../Docs/images/dossiers/walmart-data-engineering.png)

</details>

Ce dossier contient tout ce qui crée les ventes : les données de départ, la base PostgreSQL et l'application Order Pulse.

## Contenu

| Dossier | Rôle |
|---|---|
| [Walmart dataset](Walmart%20dataset) | Générateur, règles métier, schéma SQL et fichiers CSV |

Le fichier `.env` est facultatif. Il sert seulement à utiliser une autre base que celle de Docker, avec la variable `POSTGRES_CONNECTION`. Il ne doit jamais être commité.

## Lancer Order Pulse

La base `walmart-source-db` doit déjà tourner. Depuis la racine du projet :

```powershell
uv run "Walmart Data Engineering/Walmart dataset/generator_web_app.py"
```

Suite du flux : [airflow](../airflow) · Règles détaillées : [BUSINESS_RULES.md](../Docs/BUSINESS_RULES.md)

---

[Plan des allées](../Docs/README.md#visiter-les-dossiers) · Voir aussi [Une commande dans Order Pulse](Walmart%20dataset/README.md)

<!-- histoire -->

## La suite du ticket

Pourquoi trouve-t-on trois fois plus de lignes que de commandes ?

**[Suite · Les six fichiers de départ →](Walmart%20dataset/data/README.md)**

[← Prologue](../README.md#le-ticket-de-42-dollars) · [Sommaire du chapitre](../Docs/README.md#chapitre-1) · [Racine](../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../Docs/films/README.md)

</details>

<!-- /histoire -->
