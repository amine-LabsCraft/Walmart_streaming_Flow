[Magasin](../../README.md) / [Tests locaux](../README.md) / **support**

# Les données de contrôle

Les outils de ce dossier fournissent les petites bases, les tickets et les scénarios défectueux dont les tests locaux ont besoin.

[![Allée 4 · Contrôler — Ticket → Anomalie → Preuve](../../Docs/images/dossiers/visite-fixtures.svg)](../../README.md#4-contrôler-la-qualité)

<!-- visite:fixtures -->

**[▶ Film · 1 min 36 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#fixtures)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#fixtures) · [Dossier suivant →](../../Docs/images/accueil/README.md)

**Le ticket témoin** · 17 s · [Voir la scène](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/fixtures.mp4) · [Écouter](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/fixtures.mp3) · [Lire la transcription](../../Docs/films/README.md#fixtures)

> **[Chapitre 7 · Les preuves derrière le ticket](../../Docs/README.md#chapitre-7)** · Étape 4 sur 16
>
> Cette fois, partons d’un ticket dont nous connaissons chaque ligne. Retirer un article doit suffire à faire échouer le contrôle. Une expérience simple devient une preuve que le jury peut reproduire.

### Construire une référence

La petite boutique de test produit les données nécessaires aux scénarios. Les exemples restent séparés des commandes du projet.

<details>
<summary><b>Isoler la différence</b></summary>

Pour expliquer une anomalie, comparez la version correcte et celle qui comporte le défaut préparé. Garder toutes les autres valeurs constantes permet d’identifier la règle réellement sollicitée.

</details>

[Ouvrir `ticket.py`](ticket.py) · [Revenir aux scénarios](../README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Pourquoi conserver un ticket de référence à côté des cas en erreur ?</b></summary>

Le cas de référence doit passer. Une variante volontairement incorrecte doit être refusée. Tester les deux empêche de confondre une détection précise avec une règle qui rejette tout.

[Consulter `ticket.py`](ticket.py)

</details>

## Retrouver le scénario

| Question | Point de départ |
|---|---|
| Comment les tickets et les anomalies sont-ils construits ? | [ticket.py](ticket.py) et [defects.py](defects.py) |
| Comment la source et l’entrepôt sont-ils représentés ? | [source_db.py](source_db.py) et [warehouse.py](warehouse.py) |
| Où suivre l’orchestration et la transformation ? | [dag_runner.py](dag_runner.py) et [mini_dbt.py](mini_dbt.py) |
| Où vérifier les calculs et les alertes ? | [dax.py](dax.py) et [alerting.py](alerting.py) |

[Retour aux tests](../README.md) · [Contrôles réels du modèle dbt](../../airflow/walmart_dbt/tests/README.md)

<!-- histoire -->

## La suite du ticket

Où se trouve le lien qui rend un panneau cliquable ?

**[Suite · Les panneaux de la visite →](../../Docs/images/accueil/README.md)**

[← Tests locaux](../README.md) · [Sommaire du chapitre](../../Docs/README.md#chapitre-7) · [Racine](../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../Docs/films/README.md)

</details>

<!-- /histoire -->
