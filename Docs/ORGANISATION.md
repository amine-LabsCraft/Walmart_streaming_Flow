[Accueil du projet](../README.md) / [Documentation](README.md) / **Organisation**

# Entretenir la documentation

Sur GitHub, les liens de lecture ouvrent la [médiathèque](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/index.html). Hors connexion, ouvrez `Docs/index.html` depuis une copie complète du projet. Les deux lecteurs utilisent les mêmes fichiers MP4, MP3 et VTT.

## Où modifier chaque contenu ?

| Contenu | Source à modifier | Comment le relire |
|---|---|---|
| Le parcours de Camille | [Prologue](../README.md), [ordre des chapitres](histoire.mjs), [séquences](sequences.mjs) et introduction de chaque README | [Film continu](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/film.html#prologue) ou [visite libre](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/visite.html#source) |
| Les règles de calcul | [Règles métier](BUSINESS_RULES.md) et [modèle de données](DATA_MODEL.md) | Refaire le calcul des trois lignes du ticket |
| L’exploitation | [Architecture](ARCHITECTURE.md), [deux terminaux](RUNBOOK.md) et [supervision](MONITORING.md) | Distinguer les heures de session et les périodes d’arrêt |
| Les décisions en magasin | [Power BI](POWER_BI.md) et [alertes](ALERTES_MAGASINS.md) | Comparer [les trois rôles dans Desktop](../powerbi/rapport/alertes/demonstration.md) |
| Les illustrations | [Schémas et captures](images/README.md), [générateur des bandeaux](illustrer-guides.mjs) | [Galerie SVG et PNG](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/index.html#images) |
| Le récit court | [Treize scènes](films/README.md), [vidéo](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp4), [audio](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=ticket-42-parcours.mp3) et [sous-titres](ticket-42-parcours.vtt) | Tester le début, les cinq inserts et la fin du film |
| Les documents à remettre | [Rapport professionnel et mémoire](Rapport/README.md) | Vérifier chaque PDF et les sources correspondantes |

Le [format court de huit scènes](ticket-42.md) reste disponible pour une présentation d’une minute. Les extraits individuels sont dans [films](films/README.md). Les pages HTML et les pistes communes restent accessibles depuis la racine de Docs. Le dossier `lecteurs/` regroupe les styles, les scripts et le catalogue généré.

## Actualiser après une modification

Les commandes se lancent à la racine du projet. La lecture du site est autonome. La reconstruction utilise Node.js et Python avec le module `markdown-it-py` (version 4.0.0 utilisée ici).

```powershell
node Docs/actualiser-visite.mjs
python -X utf8 Docs/actualiser-catalogue.py
```

La première commande synchronise les durées, les blocs de navigation des README et les lecteurs. Modifiez les sources du récit avant de l’exécuter. Les blocs délimités par les commentaires `visite`, `histoire` et `sommaire-histoire` sont régénérés. La deuxième commande construit `lecteurs/catalogue.js` pour la recherche locale et la lecture des guides. Le portail réutilise les médias sans les copier.

Pour contrôler la synchronisation sans modifier les fichiers, exécutez les deux vérifications.

```powershell
node Docs/actualiser-visite.mjs --check
python -X utf8 Docs/actualiser-catalogue.py --check
```

## Préparer une nouvelle remise

1. Partez des sources du [rapport professionnel](Rapport/Professionnel/sources/COMPILER.md) ou du [mémoire de soutenance](Rapport/Final/Rapport/README.md). Compilez dans une copie de travail.
2. Distinguez les chiffres calculés, les essais sur le poste et ce qui reste à vérifier. Rattachez les résultats aux captures et aux contrôles datés.
3. Examinez chaque page, recompilez les sources extraites dans un autre dossier et contrôlez les fichiers de livraison. Ne conservez dans le projet que les livrables actifs et leurs sources.
4. Mettez à jour les liens, les nombres de pages et le catalogue. Testez le résultat depuis la copie locale avant de présenter le rapport.

Les documents de contrôle servent à justifier le résultat. Le rapport professionnel à remettre est [le PDF seul](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/Rapport/Professionnel/a-remettre/rapport.pdf). La version web de la démonstration affiche tout le réseau simulé. Elle ne constitue pas un test de restriction d’accès.


## Publier les médias sur GitHub Pages

Les liens de lecture utilisent le paramètre `?media=ticket-42-parcours.mp4`. Le lecteur n’accepte que les médias du catalogue. Une adresse terminée par `#t=75` ouvre la vidéo à 1 min 15.

Un changement des ressources sur la branche principale déclenche le [déploiement statique](../.github/workflows/pages.yml). Le [script de préparation](preparer-pages.py) sélectionne les pages, les médias et leurs illustrations. Le site fonctionne même lorsque le pipeline est arrêté. Pour contrôler une publication, ouvrez les formats court et long dans un navigateur et vérifiez que le compteur avance, puis ouvrez un chapitre et sa piste audio.
