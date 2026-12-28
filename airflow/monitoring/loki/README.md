[Magasin](../../../README.md) / [airflow](../../README.md) / [monitoring](../README.md) / **loki**

# Retrouver la ligne d’erreur

Après avoir repéré un incident dans le temps, utilisez le nom du service et quelques mots du message pour retrouver le journal transmis par Alloy.

[![Allée 6 · Superviser — Message Docker → Index par service → Recherche Grafana](../../../Docs/images/dossiers/visite-loki.svg)](../../../README.md#6-superviser-la-plateforme)

<!-- visite:loki -->

**[▶ Film · 1 min 21 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#loki)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#loki) · [Dossier suivant →](../grafana/provisioning/README.md)

> **[Chapitre 4 · Les 42 $ disparus](../../../Docs/README.md#chapitre-4)** · Étape 11 sur 16
>
> Dans les journaux, on peut isoler le service et la fenêtre du lot de 11 h. Un message isolé ne donne pas encore le résultat final de l’exécution.

### Reconstituer une tentative

Dans Grafana, sélectionnez Loki, le service concerné et l’intervalle du lot. Lisez les messages avant et après l’erreur. Une nouvelle tentative peut avoir réussi quelques minutes plus tard.

<details>
<summary><b>Une mémoire limitée</b></summary>

La configuration conserve les journaux sept jours sur un volume local. Au-delà, une absence de message ne permet plus de déduire le résultat. Il faut consulter une autre trace disponible.

</details>

[Ouvrir `loki.yml`](loki.yml) · [Repérer les étiquettes du conteneur](../alloy/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Une recherche sur un incident ancien ne donne rien. Est-ce suffisant pour écarter l’erreur ?</b></summary>

Les journaux locaux sont conservés sept jours. Vérifiez la fenêtre temporelle et les étiquettes du conteneur avant de conclure.

[Consulter `loki.yml`](loki.yml)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Journaux avec Loki](../../../Docs/images/dossiers/loki.png)

</details>

[loki.yml](loki.yml) configure le stockage des journaux.

| Réglage | Valeur |
|---|---|
| Stockage | Disque local, dans un volume Docker |
| Conservation | 7 jours, puis suppression automatique |
| Accès | Interne à Docker, par Grafana |

## Exemple de recherche

Dans Grafana, ouvrez **Explore**, choisissez **Loki**, puis saisissez :

```text
{service="airflow-task", task_id="gold_facts_tests"} | level="error"
```

| Pour retrouver | Requête |
|---|---|
| La sortie d'une tâche ou de dbt | `{service="airflow-task", task_id="silver_technical"}` |
| Tout un run | `{service="airflow-task"} \| run_id="<identifiant du run>"` |
| Un conteneur, par exemple l'exporteur | `{service="walmart-exporter"}` |

[![Journaux d’un seul lot : 106, 6 et 41 contrôles réussis, aucune erreur](../../../Docs/images/essai-journal-dbt.png)](../../../Docs/images/essai-journal-dbt.png)

Ici, l’identifiant du run isole le lot du 28 décembre 2026. Les lignes `TOTAL=106`, `TOTAL=6` à 10 h 38 et `TOTAL=41` sont les 153 contrôles de dbt. Les autres lignes viennent des modèles et des snapshots.

Les journaux arrivent par [alloy](../alloy).

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Quatre tableaux pour un diagnostic](../grafana/dashboards/README.md)

<!-- histoire -->

## La suite du ticket

Les tableaux sont absents du menu. Faut-il changer l’adresse de Loki ?

**[Suite · Grafana au démarrage →](../grafana/provisioning/README.md)**

[← Les deux circuits d’Alloy](../alloy/README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-4) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
