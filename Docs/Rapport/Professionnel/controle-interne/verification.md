# Contrôle du rapport professionnel

Le rapport suit le ticket de Camille, les traitements horaires, la supervision et les sept pages Power BI. Les 835 tests, la vente réelle, les délais et les vues de Grafana viennent de la même journée, le 28 décembre 2026. Les autres essais portent leur propre date.

## Inspection visuelle du PDF final

Les 81 pages ont été regardées le 28 décembre 2026. Le 29 décembre, le nom de Hafsa CHAFFII a été corrigé et l'origine locale des données de départ a été précisée. Les pages 1, 9 et 20 ont été relues. Les 78 autres sont identiques en image. La couverture porte les trois auteurs et l'image de la filière. Le sommaire et les listes précèdent les chapitres.

| Pages | Contenu |
|---|---|
| 8 à 27 | Contexte, architecture, production, copie et transformation |
| 28 à 37 | Pilotage, vente suivie de la caisse au rapport, supervision |
| 38 à 47 | Analyse, périmètres de lecture, actualisation et version web |
| 48 à 53 | Résultats des tests, comparaison avant et après la vente, points non vérifiés |
| 54 à 57 | Limites, conclusion et références |
| 58 à 66 | Sept pages du rapport Power BI et fiche magasin, en grand format |
| 67 et 68 | Parcours dans la version web |
| 69 et 70 | Modèle et rôles |
| 71 | Règles d'alerte |
| 72 à 76 | Quatre tableaux Grafana et leur lecture |
| 77 et 78 | Dictionnaire des tables et lignage dbt |
| 79 à 81 | Calculs, déroulé d'une démonstration, glossaire |

L'archive des sources a été extraite dans un dossier vierge, puis recompilée. Ses 81 pages sont identiques, en image, à celles du PDF remis.

Quatorze pages sont en paysage. Leurs écrans se lisent en pleine largeur. Le lignage de la page 78 reste net au zoom, car il est vectoriel. Les captures de la vente ne montrent ni nom, ni adresse, ni coordonnées.

Empreinte SHA-256 du PDF inspecté page par page : 431755e14c8854e4c97de7d304fa051ec3c170b924002412598ed5ac4e262b6f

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
| Figures et tableaux : légende, étiquette, renvoi | RÉUSSI | 109 élément(s) contrôlé(s) |
| Figures et tableaux : mention de la source | RÉUSSI | 109 élément(s) contrôlé(s) |
| Nombres de la synthèse présents dans le corps | RÉUSSI | 18 nombre(s) retrouvé(s) |
| Guillemets droits dans le texte | RÉUSSI | aucun |
| Recompilation des sources dans un dossier propre | RÉUSSI | latexmk + LuaLaTeX |
| Journal : renvois, citations, glyphes, débordements | RÉUSSI | aucun défaut bloquant |
| Journal : autres avertissements | RÉUSSI | aucun |
| PDF lisible et contenant du texte | RÉUSSI | 81 pages, 22163 mots |
| Marqueurs de brouillon et renvois « ?? » | RÉUSSI | aucun |
| Pages blanches | RÉUSSI | aucune |
| Pages peu remplies | RÉUSSI | aucune |
| Format A4 et polices incorporées | RÉUSSI | conforme |
| Métadonnées et liens du PDF | RÉUSSI | Walmart Streaming Flow |
| PDF remis conforme aux dernières sources | RÉUSSI | comparaison des pages en image |
| Mots répétés | AVERTISSEMENT | Lignes Lignes ; Succès Succès |
| Mots inconnus du dictionnaire | AVERTISSEMENT | allègement, brand, category, city, clic, country, customers, découplage, démarrés, email, employees, ephemeral, examples, export, exporteur, exports, gold, guarantees, horodatages, https, incremental, incrémental, joignables, jusqu, kimball, lakehouse, level, lignage, lorsqu, macro, medallion, merge, models, métadonnées, observabilité, orchestrate, orders, overview, price, products, prédictif, quantity, recalculés, refresh, resources, rules, saisonnalité, salary, schema, security, selection, snapshot, snapshots, streaming, supercentres, target, this, walmart, warehouse, with, workspaces, your |
| Absence de données de l'exemple fictif | RÉUSSI | aucune |
| Secrets et chemins locaux | RÉUSSI | aucun motif connu détecté |
| Données personnelles possibles | RÉUSSI | aucun motif connu détecté |
| Registre des preuves et fiche renseignés | RÉUSSI | renseignés |
| Inspection visuelle du PDF remis | RÉUSSI | attestée dans la fiche pour ce PDF précis |
<!-- AUTO:FIN -->
