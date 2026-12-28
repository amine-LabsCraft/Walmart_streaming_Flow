[Magasin](../../README.md) / [Walmart Data Engineering](../README.md) / **Walmart dataset**

# Une commande dans Order Pulse

À chaque intervalle, le générateur choisit un magasin, un client et des articles. Il fait aussi évoluer les commandes existantes.

[![Allée 1 · Générer — Choisir → Enregistrer → Changer le statut](../../Docs/images/dossiers/visite-pulse.svg)](../../README.md#1-générer-les-ventes)

<!-- visite:pulse -->

**[▶ Film · 1 min 41 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#pulse)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#pulse) · [Dossier suivant →](ddl/README.md)

> **[Chapitre 1 · Un panier de 42 $](../../Docs/README.md#chapitre-1)** · Étape 6 sur 7
>
> À 14 h 05, les 42 $ sont encore en attente. À 14 h 09, le paiement est accepté. La commande garde son identité. Comment signaler à l’entrepôt que son état a changé ?

### Le serveur d’Order Pulse

Le programme web fournit la page, reçoit les demandes du navigateur et expose des compteurs de fonctionnement. On peut donc observer la simulation sans ouvrir directement les tables.

<details>
<summary><b>Les règles du magasin</b></summary>

Le fichier business_rules.py décrit les horaires, les prix, les paniers et les rôles. Pour une vente physique, l’heure locale et le magasin de l’employé comptent dans la cohérence du ticket.

</details>

<details>
<summary><b>Créer puis faire évoluer</b></summary>

Le générateur continu choisit les articles et inscrit la commande. Une commande en ligne peut d’abord être en attente, puis changer de statut. Le programme de réalignement sert aux corrections ponctuelles de l’historique.

</details>

<details>
<summary>Explorer les 5 sous-dossiers</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
| [data](data/README.md) | Les six fichiers de départ |
| [docker-init](docker-init/README.md) | Le premier remplissage |
| [templates](templates/README.md) | La façade d’Order Pulse |
| [static](static/README.md) | Du bouton au serveur |
| [ddl](ddl/README.md) | La trace d’un changement |

</details>

[Ouvrir `business_rules.py`](business_rules.py) · [Explorer l’écran de caisse](templates/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>À minuit, un magasin fermé peut-il recevoir une commande ?</b></summary>

Oui, par le canal en ligne. La fermeture exclut les achats en caisse. Une commande web entre en préparation avant le paiement ou l’annulation.

[Consulter `business_rules.py`](business_rules.py)

</details>

<details>
<summary><b>Suivre les ouvertures sur la carte du Canada</b></summary>

![Les 25 magasins au fil de la journée dans chaque fuseau horaire](../../Docs/images/accueil/journee.svg)

Deux magasins peuvent être ouverts à des heures différentes au même instant. La règle se lit à l’heure du magasin. La vente en ligne reste possible après la fermeture des caisses.

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Générateur de ventes](../../Docs/images/dossiers/walmart-dataset.png)

</details>

Le générateur crée des commandes cohérentes dans PostgreSQL, à intervalle régulier.

[![Order Pulse après une inscription et une commande de 96,95 $, noms masqués](../../Docs/images/order_pulse.png)](../../Docs/images/order_pulse.png)

La caisse, le 28 décembre 2026. Un client s’inscrit à 10 h 30 min 15 s UTC. Une commande de quatre lignes est payée en magasin à 10 h 30 min 39 s. Les noms et les coordonnées, tous inventés, sont masqués.

## Fichiers

| Fichier ou dossier | Rôle |
|---|---|
| [generator_web_app.py](generator_web_app.py) | Interface web Order Pulse, API et métriques Prometheus |
| [continuous_order_generator.py](continuous_order_generator.py) | Création des commandes et cycle de vie ; utilisable aussi en ligne de commande |
| [business_rules.py](business_rules.py) | Règles métier : magasins, horaires, paniers, prix, rôles |
| [realign_business_data.py](realign_business_data.py) | Remise en cohérence de l'historique, à usage ponctuel |
| `generator_requirements.txt`, `web_requirements.txt` | Dépendances, si vous n'utilisez pas uv |
| [data](data) | Fichiers CSV de départ |
| [ddl](ddl) | Tables et suivi des changements |
| [docker-init](docker-init) | Création de la base au premier démarrage |
| [templates](templates) et [static](static) | Page web, style et script |

## Commandes

Depuis la racine du projet :

```powershell
uv run "Walmart Data Engineering/Walmart dataset/generator_web_app.py"
```

Créer une seule commande, sans interface :

```powershell
uv run "Walmart Data Engineering/Walmart dataset/continuous_order_generator.py" --once
```

## À savoir

- L'intervalle est de 10 secondes par défaut dans l'interface, et de 60 secondes en ligne de commande.
- Si une erreur survient, Order Pulse s'arrête et affiche le message. La version en ligne de commande passe à l'intervalle suivant.
- `realign_business_data.py` ne fait qu'une simulation. Il modifie la base seulement avec `--apply`.

Règles détaillées : [BUSINESS_RULES.md](../../Docs/BUSINESS_RULES.md)

---

[Plan des allées](../../Docs/README.md#visiter-les-dossiers)

<!-- histoire -->

## La suite du ticket

Un trou dans les numéros prouve-t-il qu’une vente manque ?

**[Suite · La trace d’un changement →](ddl/README.md)**

[← Du bouton au serveur](static/README.md) · [Sommaire du chapitre](../../Docs/README.md#chapitre-1) · [Racine](../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../Docs/films/README.md)

</details>

<!-- /histoire -->
