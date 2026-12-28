# Le ticket de 42 $ · Transcription

Ce résumé dure 1 min 04. Pour suivre aussi la fermeture, les alertes et les essais sur le ticket, ouvrez [le montage de 2 min 26](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) ou [sa transcription en treize scènes](films/README.md).

[Voir le film](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42.mp4) · [Écouter le récit](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42.mp3) · [Version instrumentale](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-instrumental.mp3) · [Sous-titres français](ticket-42.vtt)

**1 min 04 · Huit scènes.** Camille et son panier sont fictifs. Les trois prix illustrent le calcul des ventes nettes dans ce projet. Chaque titre mène au premier dossier du chapitre correspondant.

## 00:00 · [Un panier de 42 $](../Walmart%20Data%20Engineering/README.md)

Lundi, Camille commande pour 42 dollars en ligne. Le lendemain, son ticket est toujours là. Mais où est passé l’argent ?

> *L’imprimante de la caisse sort un ticket de 42,00 $ daté du lundi à 14 h 05. Son statut indique « En attente ». Le lendemain, un cadre jaune l’entoure : il n’a pas bougé.*

## 00:08 · [La livraison de 15 h](../airflow/README.md)

À 14 h 09, le paiement est accepté. À 15 heures, Airflow livre les changements à l’entrepôt.

> *Le statut du ticket passe à « Payée ». À 15 h, un camion aux couleurs d’Airflow porte la commande 4201 de la caisse à l’entrepôt. Il représente le traitement qui regroupe les changements une fois par heure.*

## 00:16 · [Un ticket, plusieurs lignes](../airflow/walmart_dbt/README.md)

Le panier se répartit sur trois lignes. En additionnant leurs montants, on retrouve exactement 42 dollars.

> *Le ticket se répartit en trois lignes. Les articles à 12,94 $, 19,90 $ et 9,16 $ appartiennent à une seule commande. Le total de 42,00 $ s’affiche au moment où il est prononcé.*

## 00:24 · [Les 42 $ disparus](../airflow/walmart_dbt/analyses/README.md)

Mardi, à 10 h 20, Camille rapporte tout le panier. À 11 heures, le traitement retrouve le ticket et met son statut à jour.

> *Le ticket de lundi revient sur le comptoir. À 11 h, le traitement retrouve le même numéro. Le statut « Payée » devient « Retournée ».*

## 00:32 · [Ce que le rapport raconte](../powerbi/README.md)

Dans Power BI, les ventes du lundi baissent de 42 dollars. Pourquoi le lundi, alors que le retour a eu lieu mardi ?

> *Dans le rapport, la barre du lundi perd 42,00 $. La fiche de la commande donne les deux dates : achat le lundi, retour le mardi.*

## 00:40 · [Le chiffre à l’épreuve](../.claude/skills/walmart-controle/README.md)

La commande garde sa date d’achat. Son statut a changé. Sa contribution aux ventes nettes passe à zéro.

> *La date d’achat reste au lundi, à 14 h 05. Le statut passe à « Retournée », puis les ventes nettes du ticket tombent de 42,00 $ à 0,00 $.*

## 00:48 · [Les preuves derrière le ticket](README.md)

Pour vérifier, suivons le même numéro de commande. On retrouve bien trois lignes, un seul ticket et 42 dollars retournés.

> *Les trois contrôles de la commande 4201 se cochent l’un après l’autre : trois lignes de vente, une commande, 42,00 $ retournés.*

## 00:56 · [La dernière question du jury](Rapport/Final/Presentation/theme/README.md)

Alors, où sont passés les 42 dollars ? Dans les retours. À la caisse, le ticket suivant vient de sortir.

> *Le total du ticket reste surligné pendant la question. Au mot « retours », le tampon « Retournée » se pose. Le ticket suivant, le 4202, sort de la caisse.*

---

[Revenir au prologue](../README.md#le-ticket-de-42-dollars) · [Ouvrir la visite interactive](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#source)

*Voix de synthèse française, Sarah d’ElevenLabs. Musique originale créée avec Sound. La version instrumentale contient aussi les bruitages de la caisse. Les sous-titres sont intégrés au film. Le fichier WebVTT reprend les paroles séparément.*
