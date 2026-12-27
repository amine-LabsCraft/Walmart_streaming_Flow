[Magasin](../../../README.md) / [airflow](../../README.md) / [monitoring](../README.md) / **alertmanager**

# Qui prévenir, et quand se taire

Un incident peut déclencher plusieurs signaux à la fois. Alertmanager les regroupe et distingue la panne de ses conséquences. Les e-mails sont désactivés par défaut.

[![Allée 6 · Superviser — Incident → Groupe → Notification](../../../Docs/images/dossiers/visite-session.svg)](../../../README.md#6-superviser-la-plateforme)

<!-- visite:session -->

**[▶ Film · 1 min 37 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#session)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#session) · [Dossier suivant →](../alloy/README.md)

**La caisse ferme pour la nuit** · 16 s · [Voir la scène](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/session.mp4) · [Écouter](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/session.mp3) · [Lire la transcription](../../../Docs/films/README.md#session)

> **[Chapitre 4 · Les 42 $ disparus](../../../Docs/README.md#chapitre-4)** · Étape 9 sur 16
>
> Camille a rendu ses articles. La caisse peut maintenant fermer. Déclarer la fin de la session évite de prendre cet arrêt prévu pour une panne du générateur.

### Séparer le signal de son envoi

Prometheus évalue une règle. Alertmanager reçoit l’alerte et décide comment la regrouper et la transmettre. Une règle peut être visible sans qu’un message parte.

<details>
<summary><b>Fermer la caisse</b></summary>

Si Order Pulse doit rester arrêté, déclarez cette situation avec le script de session. Cela évite de signaler une indisponibilité attendue. Les contrôles du reste de la plateforme gardent leur propre logique.

</details>

[Ouvrir `alertmanager.yml`](alertmanager.yml) · [Examiner les règles techniques](../prometheus/rules/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>Un arrêt volontaire doit-il déclencher un e-mail ?</b></summary>

Déclarez la session terminée avant l’arrêt prévu. Le générateur cesse alors d’être attendu. Une pause d’envoi et un arrêt du générateur correspondent à deux réglages différents.

[Consulter `alertmanager.yml`](alertmanager.yml)

</details>

| Un incident commence | Il se termine |
|---|---|
| ![E-mail d'incident : gravité, début, valeur mesurée, seuil, effet sur les données, action et diagnostic](exemples/incident.png) | ![E-mail de retour à la normale, avec la durée de l'incident](exemples/resolution.png) |

Ces deux messages d'exemple ont été produits par les tests, avec un incident et un destinataire inventés.

| Fichier | Rôle |
|---|---|
| [alertmanager.yml](alertmanager.yml) | Regroupement, rappels et alertes retenues. Aucune adresse |
| [render_config.py](render_config.py) | Complète ce fichier à chaque démarrage avec les réglages privés |
| [templates/email.tmpl](templates/email.tmpl) | Objet, version HTML et version texte des e-mails |
| [.env.alertes.example](../.env.alertes.example) | Modèle des réglages, à copier dans `.env.alertes.local` |
| `secrets/smtp-password` | Mot de passe SMTP, à créer vous-même. Git l'ignore |

## Du réglage privé à la configuration

Alertmanager ne lit ni fichier `.env`, ni variable d'environnement. Au démarrage, le conteneur `alertmanager-config` lit donc les réglages, écrit la configuration finale dans un volume Docker, puis s'arrête. Il n'a pas accès au réseau.

Le projet écrit à une seule adresse, sans copie visible ou cachée. Une adresse en trop, un réglage absent ou illisible donnent une configuration valable qui n'envoie rien. Le motif est affiché sans aucune adresse, et la plateforme démarre normalement.

## Une panne, une alerte

| Si cette alerte est active | Celles-ci sont retenues |
|---|---|
| Pause demandée | Toutes |
| Base source | Commandes sans ligne, Order Pulse, échec et retard du DAG, retard de Gold |
| Base interne d'Airflow | Interface et scheduler, échec et retard du DAG, retard de Gold |
| Interface ou scheduler d'Airflow | Retards du DAG et de Gold |
| Échec du DAG, rejet ou publication de Gold | Retards du DAG et de Gold |
| Exporteur arrêté | Les alertes qu'il mesurait : elles ne sont pas annoncées comme résolues |

Activer, vérifier, désactiver, limites : [MONITORING.md](../../../Docs/MONITORING.md#alertes-et-e-mails)

---

[Plan des allées](../../../Docs/README.md#visiter-les-dossiers) · Voir aussi [Quand une alerte se déclenche](../prometheus/rules/README.md)

<!-- histoire -->

## La suite du ticket

Les courbes sont à jour mais le journal est vide. Quel circuit suivre ?

**[Suite · Les deux circuits d’Alloy →](../alloy/README.md)**

[← Quand une alerte se déclenche](../prometheus/rules/README.md) · [Sommaire du chapitre](../../../Docs/README.md#chapitre-4) · [Racine](../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../Docs/films/README.md)

</details>

<!-- /histoire -->
