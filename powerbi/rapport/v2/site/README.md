[Magasin](../../../../README.md) / [powerbi](../../../README.md) / [rapport](../../README.md) / [v2](../README.md) / **site**

# Le rapport web hors ligne

La version web permet de parcourir les résultats exportés du rapport V2 sans ouvrir Power BI Desktop. Les graphiques changent en fonction des filtres disponibles dans le fichier.

[![Allée 7 · Analyser — Totaux exportés → Assemblage → Page HTML](../../../../Docs/images/dossiers/visite-site.svg)](../../../../README.md#7-analyser-dans-power-bi)

Le fichier contient les sept pages du rapport. Il s’ouvre sans Power BI Desktop et sans connexion.

<!-- visite:site -->

**[▶ Film · 1 min 48 s](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#site)** · [Guide interactif](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#site) · [Dossier suivant →](../maquette-alertes/README.md)

> **[Chapitre 6 · Le chiffre à l’épreuve](../../../../Docs/README.md#chapitre-6)** · Étape 7 sur 9
>
> Le responsable peut emporter une copie du rapport et filtrer les ventes sans connexion. Pour expliquer le retour du mardi, il faut encore vérifier que la copie inclut bien le dernier traitement.

### Emporter les résultats

Le programme d’export lit des totaux dans Power BI. Lors du traitement des exports, l’assemblage attend 210 combinaisons pour le réseau et 75 pour les fiches magasin. Le navigateur peut donc afficher 285 sélections sans se connecter à l’entrepôt.

<details>
<summary><b>Rendre le fichier autonome</b></summary>

Le gabarit de la page reçoit les styles, les dessins, le programme des interactions et les résultats exportés. Le rapport web tient alors dans un seul fichier HTML.

</details>

<details>
<summary><b>Une limite importante</b></summary>

Une commande retournée après l’export ne peut pas modifier cette copie toute seule. Avant de comparer le site avec le rapport ouvert sur le poste, vérifiez la date des données et les filtres choisis.

</details>

[Ouvrir `construire.mjs`](construire.mjs) · [Retrouver le projet Power BI](../projet/README.md)

### Testez votre lecture

<!-- /visite -->

<details>
<summary><b>La page web peut-elle retrouver le ticket individuel de Camille ?</b></summary>

Le fichier embarque des résultats agrégés. Les filtres retrouvent les totaux préparés pour des groupes de ventes. Un ticket individuel et ses lignes demandent une vérification dans le modèle source.

[Consulter `construire.mjs`](construire.mjs)

</details>

## Essayer la version web

Depuis votre copie locale, ouvrez [le rapport à sept pages](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow_V2.html). Notez les ventes du réseau, choisissez une province puis revenez à la vue initiale. Le navigateur peut effectuer ces changements même sans connexion.

| Étape | Fichiers | Rôle |
|---|---|---|
| Export | [exporter-donnees.ps1](exporter-donnees.ps1) et [mesures.json](mesures.json) | Lire dans le modèle les résultats attendus par combinaison de filtres |
| Données | [donnees.json](donnees.json) | Garder les agrégats qui alimentent les écrans |
| Écrans | [gabarit.html](gabarit.html), [style.css](style.css), [app.js](app.js) et [alertes.js](alertes.js) | Organiser les pages, les styles et les interactions |
| Assemblage | [construire.mjs](construire.mjs) | Insérer les données, les dessins et le code dans un fichier autonome |
| PDF | [pdf.mjs](pdf.mjs) | Imprimer les pages et les 25 fiches magasin, avec leurs liens |
| Avis, en option | [avis.css](avis.css) et [avis.js](avis.js) | Ajouter un questionnaire à une copie pour l’équipe |

## Reconstruire les fichiers

Depuis ce dossier, la première commande écrit la page web à partir des données déjà exportées. La deuxième écrit le PDF. La troisième prépare l’archive à transmettre.

```powershell
node construire.mjs
```

```powershell
$env:NODE_PATH = "<dossier node_modules>"; node pdf.mjs
```

```powershell
Compress-Archive -Path ../../Walmart_Streaming_Flow_V2.html, ../../partage/Walmart_Streaming_Flow_V2.pdf, ../../partage/LISEZ-MOI.txt -DestinationPath ../../partage/Walmart_Streaming_Flow_V2.zip -Force
```

Le PDF demande Microsoft Edge et le paquet `playwright-core`. `node construire.mjs --avis` ajoute une copie avec un questionnaire. Elle est réservée à l’équipe et ne doit pas être remise au jury.

<details>
<summary><b>Montrer un lot plus récent</b></summary>

1. Actualisez le rapport dans Power BI Desktop et laissez-le ouvert.
2. Lancez `.\exporter-donnees.ps1 -Sortie <dossier vide>`. Le programme lit 285 sélections, sans rien modifier.
3. Lancez `node construire.mjs <dossier>`, puis refaites le PDF et l’archive. L’assemblage s’arrête si une sélection manque.

</details>

Les fichiers HTML et PDF embarquent les agrégats des 25 magasins. Utilisez le modèle Desktop pour [vérifier les rôles](../../../../Docs/ALERTES_MAGASINS.md#vérifier-le-périmètre-dans-power-bi).

[Plan des allées](../../../../Docs/README.md#visiter-les-dossiers) · [Origine des dessins](../ressources/sources/README.md)

<!-- histoire -->

## La suite du ticket

Pourquoi Montréal Marché Central apparaît-il dans la liste malgré des ventes en hausse ?

**[Suite · Les alertes des magasins →](../maquette-alertes/README.md)**

[← La fabrication des illustrations](../ressources/sources/README.md) · [Sommaire du chapitre](../../../../Docs/README.md#chapitre-6) · [Racine](../../../../README.md#le-ticket-de-42-dollars)

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4) · [Audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) · [Transcription](../../../../Docs/films/README.md)

</details>

<!-- /histoire -->
