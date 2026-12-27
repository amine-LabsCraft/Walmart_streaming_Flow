[Magasin](../README.md) / **scripts**

# Scripts à lancer à la main

La caisse est fermée. Peut-on encore vérifier les 42 $ de Camille ? Oui, et sans rallumer la plateforme. Un script contrôle le projet, l’autre indique à la supervision quand la caisse doit répondre.

[![Allée 8 · Démarrer — Commande → Vérification → Bilan](../Docs/images/dossiers/visite-scripts.svg)](../README.md#démarrer)

<!-- visite:scripts -->

**[▶ Film · 1 min 50 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#scripts)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#scripts) · [Dossier suivant →](../tests/README.md)

**Deux scripts, deux missions** · 16 s · [Voir la scène](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/scripts.mp4) · [Écouter](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/scripts.mp3) · [Lire la transcription](../Docs/films/README.md#scripts)

> **[Chapitre 7 · Les preuves derrière le ticket](../Docs/README.md#chapitre-7)** · Étape 2 sur 16
>
> Le magasin est fermé. Pour vérifier qu’une modification du code conserve le bon montant, on peut rejouer un achat en local sans demander à Camille de repasser en caisse.

### Quel terminal est ouvert ?

Quand tout est fermé, le mode local suffit pour rejouer le ticket. Le mode Plateforme contrôle aussi les services du premier terminal. Avec les deux terminaux ouverts, le mode Session vérifie en plus qu’Order Pulse répond.

<details>
<summary><b>Fermer la caisse sans fausse alerte</b></summary>

Si vous aviez demandé de surveiller la caisse, libérez cette attente avant de la fermer. Suspendre les e-mails laisse la caisse sous surveillance. Ce réglage est indépendant des alertes commerciales du rapport.

</details>

[Ouvrir `verifier-projet.ps1`](verifier-projet.ps1) · [Comprendre les tests locaux](../tests/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Peut-on contrôler le code une fois la plateforme arrêtée ?</b></summary>

Oui. Le mode local rejoue le ticket avec des données de test. Pour savoir si la livraison de ce matin a réussi, il faut aussi consulter son exécution dans Airflow.

[Consulter `verifier-projet.ps1`](verifier-projet.ps1)

</details>

## Que voulez-vous faire ?

**[Contrôler le projet](#choisir-le-mode-de-vérification)** · **[Gérer les alertes](#prévenir-la-supervision)** · **[Rejouer le ticket de 42 $](../tests/README.md#rejouer-le-ticket-de-camille)**

Depuis la **racine du projet**, ouvrez PowerShell. Si les deux terminaux sont fermés, commencez ici.

```powershell
.\scripts\verifier-projet.ps1
$LASTEXITCODE
```

Le contrôle local utilise des données de test et peut lancer des moteurs temporaires sur le poste. Les services du projet restent dans leur état initial. Les deux scripts s’exécutent à la demande puis se terminent.

<details>
<summary><b>Première exécution sur ce poste</b></summary>

Vérifiez que Node.js et <code>uv</code> sont disponibles. Préparez les dépendances du groupe <code>verification</code> une seule fois depuis la racine.

```powershell
uv sync --group verification --inexact
```

Le vérificateur utilise `.venv\Scripts\python.exe`. Le paramètre `-Python` accepte le chemin d’un autre interpréteur équipé des mêmes dépendances. Certains tests demandent aussi les [outils de supervision](../tests/README.md#programmes-de-prometheus) ou un [moteur DAX](../tests/README.md#moteur-dax).

</details>

## Choisir le mode de vérification

Choisissez **une seule commande** selon les services que vous avez volontairement démarrés. Chaque mode reprend les contrôles du précédent.

| Situation | Commande PowerShell | Ce que le mode ajoute |
|---|---|---|
| Tout peut être fermé | `.\scripts\verifier-projet.ps1` | Fichiers, liens, visite guidée et tests locaux |
| Terminal 1 actif | `.\scripts\verifier-projet.ps1 -Mode Plateforme` | État des conteneurs PostgreSQL, Redis et Airflow, puis santé interne d’Airflow |
| Terminaux 1 et 2 actifs | `.\scripts\verifier-projet.ps1 -Mode Session` | Réponse de l’application Order Pulse sur `/api/status` |

**Order Pulse ouvert, génération en pause ?** Le mode `Session` accepte l’état `idle`. Si l’application est fermée mais qu’Airflow tourne, choisissez `Plateforme`.

<details>
<summary><b>La supervision est active ou le port a changé</b></summary>

Ajoutez `-AvecObservabilite` à `Plateforme` ou `Session` si le profil de supervision est démarré. Le script vérifie les conteneurs associés et interroge Prometheus, Grafana et Alertmanager.

```powershell
.\scripts\verifier-projet.ps1 -Mode Plateforme -AvecObservabilite
```

En mode `Session`, le port est lu dans `airflow/monitoring/runtime/generator-targets.json`. Si cette information manque ou date d’une autre séance, reprenez le port affiché dans le terminal 2, entre 5050 et 5099. Exemple pour le port 5051.

```powershell
.\scripts\verifier-projet.ps1 -Mode Session -PortGenerateur 5051
```

</details>

### Lire le bilan

| État | Comment réagir |
|---|---|
| **Réussi** | Regardez le nombre de tests indiqué sur la ligne. Le bilan final compte les contrôles, dont certains regroupent plusieurs tests. |
| **Non exécuté** | Lisez le motif. Un service hors du mode choisi est attendu ici. Un outil manquant peut aussi laisser une partie de la suite sans résultat. |
| **Échoué** | Relevez le contrôle et le motif. Pour un échec pytest, ouvrez le dossier de journaux indiqué à la fin et relancez le [test concerné](../tests/README.md#choisir-un-test). |

Le code de sortie vaut `0` si aucun contrôle n’a échoué, même si certains n’ont pas été exécutés. Il vaut `1` en cas d’échec. [Le vérificateur](verifier-projet.ps1) ne contacte jamais Databricks ni Power BI. Pour suivre un lot réel, consultez le [RUNBOOK](../Docs/RUNBOOK.md#4-contrôler-les-résultats).

## Prévenir la supervision

Le script [session-alertes.ps1](session-alertes.ps1) répond à deux questions indépendantes. **Order Pulse doit-il répondre ?** Et **les e-mails sont-ils en pause ?** Pour lire les deux réponses sans rien modifier, lancez cette commande.

```powershell
.\scripts\session-alertes.ps1 Etat
```

| Votre intention | Action à choisir | Effet |
|---|---|---|
| Surveiller la caisse pendant la démonstration | `.\scripts\session-alertes.ps1 Attendre -Minutes 120` | Order Pulse est attendu pendant deux heures. |
| Fermer la caisse plus tôt | `.\scripts\session-alertes.ps1 Liberer` | L’attente prend fin immédiatement. Les autres contrôles restent actifs. |
| Suspendre les e-mails de maintenance | `.\scripts\session-alertes.ps1 Pause -Minutes 30` | Les notifications sont en pause pendant une demi-heure. |
| Terminer la maintenance plus tôt | `.\scripts\session-alertes.ps1 Reprendre` | La pause prend fin. L’envoi dépend toujours de la configuration. |

Sans durée explicite, `Attendre` vaut **240 minutes** et `Pause` **60 minutes**. Ces deux actions acceptent de 1 à 720 minutes. Elles expirent automatiquement. Les changements sont enregistrés dans `airflow/monitoring/runtime/session.json`.

> **Le piège de la fermeture.** Si vous avez déclaré la caisse attendue puis coupez volontairement le terminal 2, choisissez `Liberer`. Une simple `Pause` des e-mails laisserait la caisse attendue à la reprise.

[Procédure complète des alertes](../Docs/RUNBOOK.md#alertes-et-e-mails-facultatif) · [Vérifications du script en environnement simulé](../tests/test_verification_script.py)

<!-- histoire -->

## La suite du ticket

Que prouve un test qui retrouve une ligne manquante ?

**[Suite · Tests locaux →](../tests/README.md)**

[← Le guide du magasin](../Docs/README.md) · [Sommaire du chapitre](../Docs/README.md#chapitre-7) · [Racine](../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../Docs/films/README.md)

</details>

<!-- /histoire -->
