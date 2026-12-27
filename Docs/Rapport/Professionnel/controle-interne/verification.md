# Contrôle du rapport professionnel

Le rapport couvre le parcours du ticket, les traitements horaires, la supervision et les sept pages de la V2. Les chiffres des tests reproduits dans le PDF proviennent de la session de référence à 846 tests. La recette de livraison est consignée séparément.

## Inspection visuelle du PDF final

Les 73 pages ont été vérifiées sur les rendus de la compilation finale. La couverture présente les trois membres et l’image de la filière. Le sommaire et les listes précèdent les chapitres techniques. Les pages 27 à 35 décrivent la publication et la supervision. Les pages 36 à 45 détaillent les analyses et les périmètres. Les pages 46 à 54 présentent les résultats, les réserves et les références. Les annexes occupent les pages 55 à 73. Les écrans en paysage se lisent en pleine largeur. La figure 55 de la page 70 reprend le schéma vectoriel du projet sur fond blanc. Les dépendances et les noms de modèles restent lisibles au zoom. Le glossaire termine le document.

Empreinte SHA-256 du PDF inspecté page par page : cfc36b39cdb9ae451d096f860525d6172d7356be0ba645c03e08e52f1d32d241

L’archive des sources a été extraite dans un dossier vierge et recompilée avec latexmk, LuaLaTeX et Biber. La comparaison des pages rendues a confirmé la conformité du PDF remis.

La première vérification a dépassé le délai de 600 secondes et le contrôle de format n’acceptait que l’orientation portrait. Le rejeu a utilisé une copie locale du vérificateur avec un délai maximal de 1 800 secondes et les deux orientations A4, en conservant la même tolérance de dimensions. Les planches en paysage conservent les dimensions du papier. Les avertissements de langue portent notamment sur les libellés répétés des tableaux et graphiques ainsi que le vocabulaire technique.

Le [registre des captures](captures.md) distingue les vues réelles, les démonstrations locales et les interfaces indisponibles. Le [registre des preuves](preuves.md) indique la provenance et les limites des résultats.

## Contrôles automatisés

<!-- AUTO:DEBUT -->
Exécutés avec `verifier.py`.

| Contrôle | Statut | Détail |
|---|---|---|
| Structure de la livraison | RÉUSSI | complète |
| Fichiers superflus dans les sources | RÉUSSI | aucun |
| Signes % non échappés après un nombre | RÉUSSI | aucun |
| Figures et tableaux : légende, étiquette, renvoi | RÉUSSI | 97 élément(s) contrôlé(s) |
| Figures et tableaux : mention de la source | RÉUSSI | 97 élément(s) contrôlé(s) |
| Nombres de la synthèse présents dans le corps | RÉUSSI | 15 nombre(s) retrouvé(s) |
| Guillemets droits dans le texte | RÉUSSI | aucun |
| Recompilation des sources dans un dossier propre | RÉUSSI | latexmk + LuaLaTeX |
| Journal : renvois, citations, glyphes, débordements | RÉUSSI | aucun défaut bloquant |
| Journal : autres avertissements | RÉUSSI | aucun |
| PDF lisible et contenant du texte | RÉUSSI | 73 pages, 20101 mots |
| Marqueurs de brouillon et renvois « ?? » | RÉUSSI | aucun |
| Pages blanches | RÉUSSI | aucune |
| Pages peu remplies | RÉUSSI | aucune |
| Format A4 et polices incorporées | RÉUSSI | conforme |
| Métadonnées et liens du PDF | RÉUSSI | Walmart Streaming Flow |
| PDF remis conforme aux dernières sources | RÉUSSI | comparaison des pages en image |
| Mots répétés | AVERTISSEMENT | Lignes Lignes ; Succès Succès |
| Mots inconnus du dictionnaire | AVERTISSEMENT | allègement, brand, category, city, clic, country, customers, découplage, démarrés, email, employees, ephemeral, examples, export, exporteur, exports, gold, guarantees, horodatages, https, incremental, incrémental, joignables, jusqu, kimball, lakehouse, level, lignage, lorsqu, macro, medallion, merge, models, métadonnées, orchestrate, orders, overview, price, products, prédictif, quantity, recalculés, refresh, resources, rules, saisonnalité, salary, schema, security, selection, snapshot, snapshots, streaming, supercentres, target, this, walmart, warehouse, with, workspaces, your |
| Absence de données de l'exemple fictif | RÉUSSI | aucune |
| Secrets et chemins locaux | RÉUSSI | aucun motif connu détecté |
| Données personnelles possibles | RÉUSSI | aucun motif connu détecté |
| Registre des preuves et fiche renseignés | RÉUSSI | renseignés |
| Inspection visuelle du PDF remis | RÉUSSI | attestée dans la fiche pour ce PDF précis |
<!-- AUTO:FIN -->
