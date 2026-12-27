[Magasin](../../README.md) / [airflow](../README.md) / **tools**

# Un poste disponible pour Airflow

Sur le poste Windows, le script maintient la machine éveillée pendant une exécution qui doit continuer sans Order Pulse.

[![Allée 5 · Orchestrer — Script actif → Poste éveillé → Fin du script](../../Docs/images/dossiers/visite-veille.svg)](../../README.md#5-orchestrer-avec-airflow)

<!-- visite:veille -->

**[▶ Film · 1 min 20 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#veille)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#veille) · [Dossier suivant →](../dags/README.md)

> **[Chapitre 2 · La livraison de 15 h](../../Docs/README.md#chapitre-2)** · Étape 4 sur 6
>
> L’horloge passe à 15 h sur le poste qui héberge Airflow. Si ce poste dormait, les changements resteraient à la source jusqu’au prochain passage.

### Quand le poste s’endort

La mise en veille interrompt le travail local. Pendant la génération, Order Pulse garde déjà le poste éveillé. Si seule la livraison doit continuer, le script keep_awake.ps1 remplit cette fonction.

<details>
<summary><b>Les limites du script</b></summary>

Son effet dure pendant son exécution. Il ne transforme aucun réglage permanent. Une fermeture du capot peut encore interrompre le poste. Vérifiez les heures réelles dans Airflow.

</details>

[Ouvrir `keep_awake.ps1`](keep_awake.ps1) · [Retrouver le dernier passage du DAG](../monitoring/grafana/dashboards/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Que se passe-t-il si le capot est fermé ?</b></summary>

Le maintien en éveil vise l’inactivité. La fermeture du capot peut encore déclencher la veille selon la configuration du poste. Vérifiez l’état du DAG à la reprise.

[Consulter `keep_awake.ps1`](keep_awake.ps1)

</details>

<details>
<summary><b>Voir le schéma détaillé</b></summary>

![Outils du poste](../../Docs/images/dossiers/airflow-tools.png)

</details>

[keep_awake.ps1](keep_awake.ps1) empêche Windows de se mettre en veille pendant que le pipeline tourne.

Order Pulse le fait déjà pendant la génération. Ce script sert donc quand Airflow doit continuer sans le générateur. Depuis la racine du projet :

```powershell
powershell -ExecutionPolicy Bypass -File airflow/tools/keep_awake.ps1
```

Arrêtez-le avec `Ctrl+C`. Il ne modifie aucun réglage de Windows. Fermer le capot ou appuyer sur le bouton d'alimentation met toujours le PC en veille.

---

[Plan des allées](../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Le quai de livraison](../README.md)

<!-- histoire -->

## La suite du ticket

Deux exécutions relisent la même commande. Faut-il compter deux ventes ?

**[Suite · La livraison des changements →](../dags/README.md)**

[← Les extensions Airflow](../plugins/README.md) · [Sommaire du chapitre](../../Docs/README.md#chapitre-2) · [Racine](../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../Docs/films/README.md)

</details>

<!-- /histoire -->
