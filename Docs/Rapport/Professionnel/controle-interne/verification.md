# Contrôle du rapport professionnel

Le rapport suit le ticket de Camille, le jeu de données local, les traitements horaires, la supervision, puis les sept pages Power BI et leurs formules. Les 835 tests, la vente réelle, les délais et les vues de Grafana viennent de la même journée, le 28 décembre 2026. Les autres essais portent leur propre date.

## Inspection visuelle du PDF final

Les 96 pages ont été regardées le 30 décembre 2026. Deux chapitres ont été ajoutés ce jour-là : le jeu de données local, puis les formules DAX et les rôles. Le tableau des étapes du projet a été retiré. La couverture porte les trois auteurs et l'image de la filière. Le sommaire et les listes précèdent les chapitres.

| Pages | Contenu |
|---|---|
| 9 à 14 | Contexte, objectifs et architecture |
| 15 à 19 | Jeu de données local : contenu, chargement, défauts et correction |
| 20 à 32 | Production, copie, transformation et contrôles |
| 33 à 42 | Pilotage, vente suivie de la caisse au rapport, supervision |
| 43 à 51 | Analyse, actualisation et version web |
| 52 à 61 | Formules DAX, rôles et périmètres de lecture |
| 62 à 67 | Résultats des tests, comparaison avant et après la vente, points non vérifiés |
| 68 à 71 | Limites, conclusion et références |
| 72 à 80 | Sept pages du rapport Power BI et fiche magasin, en grand format |
| 81 et 82 | Parcours dans la version web |
| 83 et 84 | Modèle et rôles |
| 85 | Règles d'alerte |
| 86 à 90 | Quatre tableaux Grafana et leur lecture |
| 91 et 92 | Dictionnaire des tables et lignage dbt |
| 93 à 96 | Calculs, déroulé d'une démonstration, glossaire |

L'archive des sources a été extraite dans un dossier vierge, puis recompilée. Ses 96 pages sont identiques, en image, à celles du PDF remis.

Quatorze pages sont en paysage. Leurs écrans se lisent en pleine largeur. Le lignage de la page 92 reste net au zoom, car il est vectoriel. Les captures de la vente ne montrent ni nom, ni adresse, ni coordonnées.

Les quinze formules DAX reproduites ont été comparées aux fichiers de mesures du projet. Elles sont identiques, aux espaces près. Les chiffres du jeu de données ont été recalculés depuis les six fichiers CSV.

Empreinte SHA-256 du PDF inspecté page par page : c78892080eb771551a1f5be556a8a6440e38f97764876c1ee2702316affe3f6a

Le contrôle utilise une copie locale du vérificateur. Elle accepte les deux orientations du format A4, avec la même tolérance. Les avertissements de langue portent sur des titres répétés dans les tableaux et sur le vocabulaire technique.

Le [registre des captures](captures.md) sépare les sessions réelles, les essais locaux et les simulations. Le [registre des preuves](preuves.md) donne la provenance et la limite de chaque résultat.

## Contrôles automatisés

<!-- AUTO:DEBUT -->
Exécutés avec `verifier.py`.

| Contrôle | Statut | Détail |
|---|---|---|
| Structure de la livraison | RÉUSSI | complète |
| Fichiers superflus dans les sources | RÉUSSI | aucun |
| Signes % non échappés après un nombre | RÉUSSI | aucun |
| Figures et tableaux : légende, étiquette, renvoi | RÉUSSI | 136 élément(s) contrôlé(s) |
| Figures et tableaux : mention de la source | RÉUSSI | 136 élément(s) contrôlé(s) |
| Nombres de la synthèse présents dans le corps | RÉUSSI | 18 nombre(s) retrouvé(s) |
| Guillemets droits dans le texte | RÉUSSI | aucun |
| Recompilation des sources dans un dossier propre | RÉUSSI | latexmk + LuaLaTeX |
| Journal : renvois, citations, glyphes, débordements | RÉUSSI | aucun défaut bloquant |
| Journal : autres avertissements | RÉUSSI | aucun |
| PDF lisible et contenant du texte | RÉUSSI | 96 pages, 28454 mots |
| Marqueurs de brouillon et renvois « ?? » | RÉUSSI | aucun |
| Pages blanches | RÉUSSI | aucune |
| Pages peu remplies | RÉUSSI | aucune |
| Format A4 et polices incorporées | RÉUSSI | conforme |
| Métadonnées et liens du PDF | RÉUSSI | Walmart Streaming Flow |
| PDF remis conforme aux dernières sources | RÉUSSI | comparaison des pages en image |
| Mots répétés | AVERTISSEMENT | Aucune Aucune ; Lignes Lignes ; Succès Succès |
| Mots inconnus du dictionnaire | AVERTISSEMENT | allègement, brand, category, city, clic, country, customers, databricks, dimensional, docs, découplage, démarrés, email, employees, ephemeral, examples, export, exporteur, exports, function, gold, guarantees, guidance, horodatages, https, incremental, incrémental, joignables, jusqu, kimball, lakehouse, language, level, lignage, lorsqu, macro, medallion, merge, models, métadonnées, observabilité, orchestrate, orders, overview, price, products, prédictif, quantity, recalcule, recalculés, refresh, renuméroter, resources, rules, saisonnalité, salary, schema, security, selection, snapshot, snapshots, streaming, supercentres, target, this, true, walmart, warehouse, with, workspaces, your |
| Absence de données de l'exemple fictif | RÉUSSI | aucune |
| Secrets et chemins locaux | RÉUSSI | aucun motif connu détecté |
| Données personnelles possibles | RÉUSSI | aucun motif connu détecté |
| Registre des preuves et fiche renseignés | RÉUSSI | renseignés |
| Inspection visuelle du PDF remis | RÉUSSI | attestée dans la fiche pour ce PDF précis |
<!-- AUTO:FIN -->
