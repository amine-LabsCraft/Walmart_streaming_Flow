[Magasin](../../../README.md) / [Walmart Data Engineering](../../README.md) / [Walmart dataset](../README.md) / **templates**

# La façade d’Order Pulse

Le gabarit HTML fixe la place du dernier panier, des commandes et du journal. Le script du navigateur remplit ces zones.

[![Allée 1 · Générer — Gabarit HTML → Contrôles → Journal](../../../Docs/images/dossiers/visite-page.svg)](../../../README.md#1-générer-les-ventes)

<!-- visite:page -->

**[▶ Film · 1 min 20 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#page)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#page) · [Dossier suivant →](../static/README.md)

> **[Chapitre 1 · Un panier de 42 $](../../../Docs/README.md#chapitre-1)** · Étape 4 sur 7
>
> Sur l’écran d’Order Pulse, le compte à rebours touche à sa fin. On voit les chiffres bouger. Comment savoir si une commande a réellement été créée ?

### Les commandes à l’écran

Le fichier generator_index.html définit les zones de la page. Le bouton de démarrage et l’intervalle règlent le rythme. Le formulaire client sert à enregistrer une inscription.

<details>
<summary><b>Le signe d’une vente</b></summary>

Comparez le compte à rebours, le compteur de commandes et le journal PostgreSQL. Le premier annonce une tentative. Le journal permet de retrouver le numéro et les événements qui ont suivi.

</details>

[Ouvrir `generator_index.html`](generator_index.html) · [Suivre le clic jusqu’à Flask](../static/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Où regarder si le bouton existe mais ne réagit plus ?</b></summary>

Cherchez son identifiant dans le gabarit, puis sa sélection et son gestionnaire de clic dans le JavaScript. Vérifiez ensuite la réponse de l’API.

[Consulter `generator_index.html`](generator_index.html)

</details>

<details>
<summary><b>Voir l’interface</b></summary>

![Page web d'Order Pulse](../../../Docs/images/order_pulse.png)

</details>

[generator_index.html](generator_index.html) est l'unique page de l'interface. Flask l'affiche à l'adresse <http://127.0.0.1:5050>.

| Zone | Rôle |
|---|---|
| Bandeau du haut | Trajet des données, d'Order Pulse à Power BI |
| Indicateurs | Commandes, inscriptions, dernier client et dernier panier |
| Générer des commandes | Intervalle, compte à rebours, démarrage et arrêt |
| Inscrire un client | Ajout d'un client à la base source |
| Activité PostgreSQL | Derniers événements, filtrables par type |

Style et comportement : [static](../static)

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers)

<!-- histoire -->

## La suite du ticket

Le compteur bouge chaque seconde. Une vente est-elle créée à chaque fois ?

**[Suite · Du bouton au serveur →](../static/README.md)**

[← Le premier remplissage](../docker-init/README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-1) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
