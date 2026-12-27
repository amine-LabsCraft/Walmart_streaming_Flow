[Magasin](../../../README.md) / [Walmart Data Engineering](../../README.md) / [Walmart dataset](../README.md) / **static**

# Du bouton au serveur

Le navigateur envoie les actions à Flask. Les réponses de l’API alimentent le compte à rebours et le journal affiché à la caisse.

[![Allée 1 · Générer — Un clic → Une requête → Écran à jour](../../../Docs/images/dossiers/visite-web.svg)](../../../README.md#1-générer-les-ventes)

<!-- visite:web -->

**[▶ Film · 1 min 37 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#web)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#web) · [Dossier suivant →](../README.md)

> **[Chapitre 1 · Un panier de 42 $](../../../Docs/README.md#chapitre-1)** · Étape 5 sur 7
>
> Le navigateur demande des nouvelles chaque seconde. Cette fois, le journal affiche un nouvel identifiant. Le panier vient d’être enregistré avec toutes ses lignes.

### Les deux fichiers du navigateur

Le fichier CSS définit les couleurs et la place des éléments. Le fichier JavaScript écoute les clics, interroge le serveur et redessine les indicateurs sans recharger la page.

<details>
<summary><b>Lire ou agir</b></summary>

La page demande l’état du générateur chaque seconde. Les commandes de démarrage, d’arrêt et d’inscription empruntent d’autres routes. Lire l’état dix fois ne crée aucune vente supplémentaire.

</details>

<details>
<summary><b>La preuve du clic</b></summary>

Un clic peut arriver au serveur alors que l’écran montre encore l’ancienne valeur. Le prochain relevé réconcilie l’écran avec le journal. Le générateur Python fait le travail entre les deux.

</details>

[Ouvrir `generator_app.js`](generator_app.js) · [Comprendre le rythme des ventes](../README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Le compteur bouge chaque seconde. Une vente est-elle créée à chaque fois ?</b></summary>

Le rafraîchissement de l’écran suit son propre rythme. Le générateur crée les ventes selon l’intervalle choisi. Vérifiez le dernier identifiant de commande pour distinguer les deux.

[Consulter `generator_app.js`](generator_app.js)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Style et script d'Order Pulse](../../../Docs/images/dossiers/static.png)

</details>

| Fichier | Rôle |
|---|---|
| [generator_app.js](generator_app.js) | Boutons, compte à rebours, journal d'activité et appels à l'API |
| [generator_styles.css](generator_styles.css) | Couleurs, mise en page et contrastes |

## Échanges avec le serveur

| Appel | Effet |
|---|---|
| `GET /api/status` | Lit l'état du générateur, chaque seconde |
| `POST /api/start` | Démarre avec un intervalle de 2 à 3 600 secondes |
| `POST /api/stop` | Demande l'arrêt |
| `POST /api/customers/signup` | Inscrit un nouveau client |

Le navigateur ne se connecte jamais à PostgreSQL : seul le serveur connaît les identifiants.

Page : [templates](../templates)

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers)

<!-- histoire -->

## La suite du ticket

À minuit, un magasin fermé peut-il recevoir une commande ?

**[Suite · Une commande dans Order Pulse →](../README.md)**

[← La façade d’Order Pulse](../templates/README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-1) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
