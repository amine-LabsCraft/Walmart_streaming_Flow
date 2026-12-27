# Recette finale du projet

[Accueil](../README.md) · [Rapport illustré](Rapport/Professionnel/a-remettre/rapport.pdf) · [Sources](Rapport/Sources_professionnelles.zip) · [Soutenance](Rapport/Final/Presentation/Walmart_Streaming_Flow_Soutenance.pdf)

**Périmètre.** La démonstration se fait sur les données simulées du 13 juillet au 11 octobre 2026. Les essais locaux utilisent des données fictives. Les observations de Desktop et de la plateforme sont distinguées des essais locaux. Aucun accès au service Power BI ni envoi de courriel réel ne fait partie de cette recette.

## Démonstration depuis un poste arrêté

1. Téléchargez [le dossier de remise V2](../powerbi/rapport/partage/Walmart_Streaming_Flow_V2.zip), extrayez ses trois fichiers et ouvrez le HTML. Docker et Databricks peuvent rester arrêtés.
2. Depuis Accueil, choisissez Produits. Comparez le classement par chiffre d’affaires avec celui par quantité. Ouvrez Alertes et examinez la fiche de Québec Lebourgneuf.
3. Vérifiez les seuils de 30 %, 20 % et 5 %. Expliquez pourquoi Montréal Marché Central reste à surveiller malgré la progression de ses ventes. Réinitialisez les filtres.
4. Gardez le [PDF navigable](../powerbi/rapport/partage/Walmart_Streaming_Flow_V2.pdf) pour le cas où le navigateur serait indisponible.

Le HTML et le PDF exposent les 25 magasins simulés. Seul le modèle Power BI applique les rôles. Pour une session avec génération de commandes, suivez les deux terminaux du [guide d’exploitation](RUNBOOK.md). Après un lot réussi, actualisez le modèle Import dans Power BI. Pour modifier l’instantané web, régénérez l’export.

## Contrôles de livraison

Les statuts **validé**, **partiel**, **bloqué** et **non testé** indiquent la portée de chaque vérification. La colonne des preuves distingue les résultats rejoués et les mesures antérieures.

| Contrôle | Résultat attendu | Résultat observé | Preuve | Statut |
|---|---|---|---|---|
| Order Pulse | Commandes et inscription accessibles sur ordinateur et mobile | Les deux onglets ont été exercés avec réponses simulées. Les captures du banc PostgreSQL montrent le journal et une inscription. | Essais locaux, [figures 5 et 6](Rapport/Professionnel/controle-interne/captures.md) | Validé sur banc |
| Ticket et reprise | Trois lignes, quatre articles, un seul ticket de 42 $. Une relecture ne double pas la vente. | Les essais de rapprochement et d’ingestion couvrent la relecture, la reprise après interruption, la commande absente et les montants incorrects. | [Tests de copie](../tests/test_ingestion.py) et [rapprochement](../tests/test_gold_reconciliation.py) | Validé en local |
| Retour intégral | La date d’achat reste le lundi. Le brut et les retours valent chacun 42 $, le net vaut zéro. | Le retour conserve les trois lignes. La commande retournée sort du nombre de commandes payées. | Rapport, tableau 13 et [mesures DAX](../tests/test_power_bi_measures.py) | Validé en local |
| Publication Gold | Une version rejetée ne remplace pas la version lisible en mode contrôlé | Des pannes et reprises sont simulées sur les tables de test. La publication réelle dans Databricks reste à éprouver. | [Tests de publication](../tests/test_gold_publication.py) et [procédure](RUNBOOK.md) | Partiel |
| Sélections dbt | Chaque contrôle est affecté à une seule étape | 106 tests techniques, 6 métier et 41 sur Gold. Le dernier lot réel a utilisé une autre sélection. | [Sélecteurs](../tests/test_dbt_selection.py) et tableau 17 du rapport | Validé en local |
| Rôles Power BI | La direction voit 25 magasins, Québec 7, Lebourgneuf 1 et un inconnu 0 | Les traces Desktop des identités de test donnent 9, 2, 1 et aucune alerte visible. À l’échelle du réseau, 4 magasins sont critiques et 5 à surveiller. | [Démonstration](../powerbi/rapport/sept-pages/DEMONSTRATION.md), tableau 26 et figure 35 du rapport | Validé sur copie Desktop |
| Droits et administration | Vérifier les comptes réels avec des droits de lecture dans le service | Les rôles du modèle filtrent les lignes. Le rôle Direction n’accorde aucun droit d’administration. Les dimensions client et employé nécessitent une vérification distincte. | [Limites des rôles](ALERTES_MAGASINS.md) et section 8.3 du rapport | Non testé dans le service |
| Actualisation | Distinguer publication de Gold, modèle Import et export web | Six mesures avant et six après sur entrepôt réveillé. La médiane passe de 8,55 s à 5,36 s. Le panneau d’accueil guide l’utilisateur. Airflow ne recharge pas le modèle. | Rapport, figures 36 et 37, [guide Power BI](POWER_BI.md) | Validé sur la copie mesurée |
| Remise hors ligne | Sept rubriques en lecture seule et accès direct à Produits et Alertes | Livraison extraite dans un répertoire vide. Trois fichiers identiques aux originaux. Chrome à 100 % et 125 % a réussi 42 puis 41 vérifications, sans requête externe. | [HTML](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow_V2.html) et [mode d’emploi](../powerbi/rapport/partage/LISEZ-MOI.txt) | Validé |
| PDF des tableaux de bord | Les liens fonctionnent dans les sept rubriques et les fiches | 35 pages, 171 signets et 526 liens internes résolus vers 35 pages distinctes | [PDF V2](../powerbi/rapport/partage/Walmart_Streaming_Flow_V2.pdf), contrôle PyMuPDF | Validé |
| Alertes techniques et courriels | Signaler les pannes pendant une session, respecter les arrêts volontaires et limiter les notifications au destinataire configuré | 67 tests d’alertes et 44 tests de messagerie ont réussi. Le rendu local contient un seul destinataire. Les messages d’essai restent sur un serveur SMTP fictif. | [Supervision](MONITORING.md) et [tests](../tests/README.md) | Validé en simulation |
| Film de présentation | Cinq chapitres et sous-titres français | 300 secondes, 9 000 images, 75 répliques identiques dans le MP4 et le VTT. Les cinq accès ont été lus dans la médiathèque locale. | [Chapitres et commandes](films/presentation.md) | Validé |
| Rapport et oral | Les trois noms, l’image IID et les sept pages figurent dans la remise | 73 pages illustrées, 66 pages de mémoire et 27 diapositives dont 5 de secours. Les données académiques non communiquées restent à compléter sur les supports de soutenance. | [Vérification](Rapport/Professionnel/controle-interne/verification.md) et [notes orales](Rapport/Final/Presentation/Notes_Orales.md) | Partiel pour le dépôt académique |

Le [registre des captures](Rapport/Professionnel/controle-interne/captures.md) associe les sections aux fichiers, figures et pages. Il distingue 15 vues nouvelles, un schéma vectoriel, 13 reprises, une réutilisée, quatre indisponibles et un contrôle sans interface. Les sept pages natives occupent les figures 41 à 47, pages 56 à 62. Les vues web Accueil, Produits et Alertes sont aux pages 45, 64 et 65.

## Rejouer les contrôles

Depuis la racine dans PowerShell, utilisez les [prérequis de test](../tests/README.md). La suite complète utilise également les outils de Prometheus et d’Alertmanager et un moteur DAX local.

```powershell
.\scripts\verifier-projet.ps1 -Mode Local
node Docs/actualiser-visite.mjs --check
python -X utf8 Docs/actualiser-catalogue.py --check
git diff --check
```

**Résultat local.** Les 14 groupes de contrôles ont réussi en 92 secondes. Ils couvrent 819 tests et la synchronisation de 82 guides. Les quatre contrôles hors périmètre concernent la plateforme Docker, la supervision active, Order Pulse en session et les services distants Databricks et Power BI. Ce passage ne démarre aucun de ces services.

Le nombre de tests statiques varie avec les documents présents. Le contrôle de confidentialité parcourt chaque fichier texte de Power BI et vérifie explicitement les sept pages, leurs visuels et les trois rôles. Le premier passage a dépassé le délai XMLA de 120 s sur la requête qui exerce toutes les mesures d’Alertes. Le rejeu isolé de `test_every_formula_runs` a réussi en 16,16 s, dont 4,99 s pour la requête de test. Après synchronisation des guides, la suite complète a réussi sans modifier le délai.

## Décision et retour arrière

**Soutenance hors ligne.** Le parcours web permet une présentation autonome. Les [supports de soutenance](Rapport/Final/README.md) indiquent où renseigner les informations académiques officielles.

**Production.** L’ouverture à de vrais utilisateurs reste conditionnée à une répétition de la publication de Gold et de sa restauration, à une vérification des accès réels dans Power BI Service et à la confirmation d’une notification réelle autorisée. La supervision locale s’arrête avec le poste.

**Retour arrière.** Pour le dépôt, annulez les commits de livraison du plus récent au plus ancien avec `git revert` et vérifiez la suite avant publication. Pour les données, suspendez les actualisations, suivez la procédure de restauration de Gold dans le [runbook](RUNBOOK.md), vérifiez le dernier lot valide puis actualisez le modèle et régénérez l’export web. Un retour de code ne restaure pas les données.
