[Magasin](../../README.md) / [Documentation](../README.md) / **Films**

**[Présentation technique · 5 min](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/presentation.mp4)** · [Parcourir les cinq chapitres et retrouver les commandes](presentation.md) · [Sous-titres français](presentation.vtt)

# Le ticket de 42 $ au fil des treize scènes

**[▶ Voir le film de 2 min 26](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Écouter le récit](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Sous-titres français](../ticket-42-parcours.vtt)**

[![Le ticket de Camille sort de la caisse](../images/ticket-42.png)](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4)

Le lundi, Camille achète quatre unités de trois articles différents. Le mardi, elle rapporte tout. Comment expliquer que les ventes du lundi aient changé ? Suivez le ticket jusqu’à la dernière question du jury.

Pour la version détaillée, ouvrez le [film depuis le prologue](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#prologue) dans votre navigateur. Laissez **Enchaîner** coché. Dans la [visite libre](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#session), le bouton **Transcription** permet de relire une phrase et de relancer le son à cet instant.

La médiathèque permet aussi de [sélectionner un film](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/index.html#videos), [écouter une piste](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/index.html#audios) ou [ouvrir la galerie](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/index.html#images) sans démarrer le pipeline.

## Les cinq scènes à revoir séparément

| Dans le film | Étape | Durée | Vidéo | Audio |
|---|---|---:|---|---|
| 00:24 | [La caisse ferme pour la nuit](#session) | 16 s | [MP4](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/session.mp4) | [MP3](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/session.mp3) |
| 00:56 | [Les retours de Montréal](#alertes) | 17 s | [MP4](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/alertes.mp4) | [MP3](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/alertes.mp3) |
| 01:21 | [Deux scripts, deux missions](#scripts) | 16 s | [MP4](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/scripts.mp4) | [MP3](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/scripts.mp3) |
| 01:37 | [Deux erreurs, un total juste](#locaux) | 16 s | [MP4](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/locaux.mp4) | [MP3](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/locaux.mp3) |
| 01:53 | [Le ticket témoin](#fixtures) | 17 s | [MP4](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/fixtures.mp4) | [MP3](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/fixtures.mp3) |

## Transcription et description des images

<a name="chapitre-1"></a>

### 00:00 · [Un panier de 42 $](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#source)

Lundi, Camille commande pour 42 dollars en ligne. Le lendemain, son ticket est toujours là. Mais où est passé l’argent ?

> *Un bip retentit. L’imprimante de la caisse sort un ticket de 42,00 $ daté du lundi à 14 h 05. Son statut indique « En attente ».*

<a name="chapitre-2"></a>

### 00:08 · [La livraison de 15 h](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#airflow)

À 14 h 09, le paiement est accepté. À 15 heures, Airflow livre les changements à l’entrepôt.

> *Un camion aux couleurs d’Airflow passe à 15 h. Il représente le traitement qui regroupe les changements une fois par heure.*

<a name="chapitre-3"></a>

### 00:16 · [Un ticket, plusieurs lignes](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#dbt)

Le panier se répartit sur trois lignes. En additionnant leurs montants, on retrouve exactement 42 dollars.

> *Trois bips accompagnent l’apparition de trois montants. Les articles à 12,94 $, 19,90 $ et 9,16 $ appartiennent à une seule commande.*

<a name="session"></a>

### 00:24 · [La caisse ferme pour la nuit](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#session)

La caisse ferme pour la nuit. Faut-il prévenir quelqu’un ? Avant de couper le générateur, on déclare la fin de la session. La surveillance sait alors que cet arrêt est prévu. Mais si le traitement des commandes échoue, l’alerte reste visible.

> *Le rideau descend après la déclaration de fin de session. Une panne simulée du traitement reste visible. La fermeture de la caisse et le traitement des commandes sont surveillés séparément.*

<a name="chapitre-4"></a>

### 00:40 · [Les 42 $ disparus](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#analyses)

Mardi, à 10 h 20, Camille rapporte tout le panier. À 11 heures, le traitement retrouve le ticket et met son statut à jour.

> *On entend le papier se froisser. Le ticket de lundi revient à l’écran. Il porte maintenant la mention « Retourné ».*

<a name="chapitre-5"></a>

### 00:48 · [Ce que le rapport raconte](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#power)

Dans Power BI, les ventes du lundi baissent de 42 dollars. Pourquoi le lundi, alors que le retour a eu lieu mardi ?

> *Dans le rapport, la barre du lundi se raccourcit. Pour ce panier, les ventes nettes passent de 42 $ à 0 $.*

<a name="alertes"></a>

### 00:56 · [Les retours de Montréal](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#alertes)

Le retour de Camille nous donne une piste. Regardons les magasins. À Montréal, au Marché Central, les ventes progressent. Pourtant, le taux de retour atteint 5,6 %. Voilà pourquoi le magasin apparaît dans la liste.

> *À Montréal Marché Central, le chiffre d’affaires progresse de 12,5 %. La barre des retours franchit le repère à 5 % et s’arrête à 5,6 %. Le magasin passe sous surveillance.*

<a name="chapitre-6"></a>

### 01:13 · [Le chiffre à l’épreuve](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#controle)

La commande garde sa date d’achat. Son statut a changé. Sa contribution aux ventes nettes passe à zéro.

> *Le calendrier reste au lundi, à 14 h 05. À côté, le montant retourné s’élève à 42 $.*

<a name="scripts"></a>

### 01:21 · [Deux scripts, deux missions](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#scripts)

Comment refaire l’enquête, une fois le magasin fermé ? Sur notre ordinateur, deux scripts ont chacun leur rôle. Le premier indique quand la caisse doit fonctionner. Le second lance les vérifications locales, puis s’arrête.

> *Le terminal distingue les deux scripts PowerShell. Après la déclaration de session, la barre de vérification locale se remplit puis la commande se termine.*

<a name="locaux"></a>

### 01:37 · [Deux erreurs, un total juste](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#locaux)

Reprenons les trois articles de Camille sur un ticket de test. Ajoutons un dollar à la première ligne. Retirons un dollar à la deuxième. Le total reste à 42 dollars. Pour repérer les deux erreurs, il faut comparer les lignes.

> *Le premier montant passe de 12,94 $ à 13,94 $ et le deuxième de 19,90 $ à 18,90 $. Les deux lignes se colorent. Le total des trois lignes revient à 42 $.*

<a name="fixtures"></a>

### 01:53 · [Le ticket témoin](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#fixtures)

Dans notre boutique de test, gardons le ticket original. Faisons-en une copie, puis retirons le dernier article. Le contrôle accepte l’original et signale la ligne manquante sur la copie. Le jury peut maintenant refaire l’expérience avec le même ticket.

> *Les deux tickets s’affichent côte à côte. Sur la copie, un emplacement vide remplace la ligne de 9,16 $. Le contrôle accepte la référence et signale la copie incomplète.*

<a name="chapitre-7"></a>

### 02:10 · [Les preuves derrière le ticket](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#docs)

Pour vérifier, suivons le même numéro de commande. On retrouve bien trois lignes, un seul ticket et 42 dollars retournés.

> *Les trois contrôles se cochent l’un après l’autre. Les lignes de vente, le nombre de commandes et le montant retourné concordent.*

<a name="chapitre-8"></a>

### 02:18 · [La dernière question du jury](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#beamer)

Alors, où sont passés les 42 dollars ? Dans les retours. À la caisse, le ticket suivant vient de sortir.

> *Une clochette ponctue la réponse. Le ticket est toujours visible. Un bip, puis l’imprimante de la caisse se remet en marche.*

---

[Revenir au début de l’histoire](../../README.md#le-ticket-de-42-dollars) · [Revoir le résumé original de 1 min 04](../ticket-42.md)

Camille est un personnage fictif. Les montants du ticket illustrent le calcul. Les valeurs du magasin proviennent de la [maquette des alertes](../ALERTES_MAGASINS.md). Les erreurs sur les lignes sont introduites pour la démonstration.

Narration française de synthèse et musique originale créées avec Sound. Le montage reprend les huit scènes d’origine et ajoute cinq séquences animées. Les sous-titres sont intégrés à l’image et disponibles en WebVTT.
