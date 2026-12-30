# Recette finale du projet

[Accueil](../README.md) · [Rapport illustré](https://github.com/amine-LabsCraft/Walmart_streaming_Flow/raw/main/Docs/Rapport/Professionnel/a-remettre/rapport.pdf) · [Sources](Rapport/Sources_professionnelles.zip?raw=true) · [Soutenance](https://github.com/amine-LabsCraft/Walmart_streaming_Flow/raw/main/Docs/Rapport/Final/Presentation/Walmart_Streaming_Flow_Soutenance.pdf)

**Périmètre.** Une vente réelle a traversé la plateforme le 28 décembre 2026, d'Order Pulse à Power BI. La démonstration utilise les données simulées du 13 juillet au 11 octobre 2026. Les essais locaux emploient des données inventées. Aucun accès à Power BI Service et aucun envoi de courriel ne font partie de cette recette.

## Démonstration depuis un poste arrêté

1. Téléchargez [le dossier de remise](../powerbi/rapport/partage/Walmart_Streaming_Flow.zip?raw=true), extrayez ses trois fichiers et ouvrez le HTML. Docker et Databricks peuvent rester arrêtés.
2. Depuis Accueil, choisissez Produits. Comparez le classement par chiffre d’affaires avec celui par quantité. Ouvrez Alertes et examinez la fiche de Québec Lebourgneuf.
3. Vérifiez les seuils de 30 %, 20 % et 5 %. Expliquez pourquoi Montréal Marché Central reste à surveiller malgré la progression de ses ventes. Réinitialisez les filtres.
4. Gardez le [PDF navigable](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/partage/Walmart_Streaming_Flow.pdf) pour le cas où le navigateur serait indisponible.

Le HTML et le PDF exposent les 25 magasins simulés. Seul le modèle Power BI applique les rôles. Pour une session avec génération de commandes, suivez les deux terminaux du [guide d’exploitation](RUNBOOK.md). Après un lot réussi, actualisez le modèle Import dans Power BI. Pour modifier l’instantané web, régénérez l’export.

## Contrôles de livraison

Quatre statuts indiquent la portée d'une vérification : **validé**, **partiel**, **bloqué** et **non testé**. La colonne des preuves dit où relire le résultat.

### Une vente réelle, de la caisse au rapport

La session du 28 décembre 2026 a créé une inscription et une commande dans Order Pulse, puis lancé le DAG et actualisé le rapport. Les heures sont en UTC.

| Contrôle | Résultat attendu | Résultat observé | Preuve | Statut |
|---|---|---|---|---|
| Création | Un client et une commande enregistrés depuis l'interface | Inscription à 10:30:15, commande de 96,95 $ à 10:30:39 | [Rapport](https://github.com/amine-LabsCraft/Walmart_streaming_Flow/raw/main/Docs/Rapport/Professionnel/a-remettre/rapport.pdf), figure 24 | Validé |
| Passage du lot | Dix tâches réussies, sans reprise | 9 min 42 s, 153 contrôles dbt réussis : 106, 6 et 41 | Rapport, figures 25 et 26 | Validé |
| Conservation | Quatre lignes et le même montant dans chaque couche | 96,95 $ dans Bronze, Silver technique, Silver métier et Gold | Rapport, figure 16 | Validé |
| Effet dans Power BI | Les cartes varient des montants calculés dans PostgreSQL | +1 commande payée, +96,95 $ et +1 inscrit sur la période isolée, sans écart | Rapport, figure 48 et tableau 46 | Validé |
| Délai | Une durée mesurée à chaque étape | 13 min 12 s de l'enregistrement au rapport | Rapport, tableau 25 | Validé |
| Supervision | Chaque panneau comparé à sa source | 28 panneaux sur 28, 12 cibles sur 12, aucune alerte active | [Guide de la supervision](MONITORING.md) et rapport, annexe E | Validé |

Une deuxième commande, en attente depuis octobre, est devenue payée pendant le même cycle. Elle ajoute 71,92 $ sur une période plus longue. Le rapport sépare les deux effets.

### Chaque partie du projet

| Contrôle | Résultat attendu | Résultat observé | Preuve | Statut |
|---|---|---|---|---|
| Ticket et reprise | Trois lignes, quatre articles, un seul ticket de 42 $. Une relecture ne double pas la vente. | Les essais couvrent la relecture, la reprise après interruption, la commande absente et les montants incorrects. | [Tests de copie](../tests/test_ingestion.py) et [rapprochement](../tests/test_gold_reconciliation.py) | Validé en local |
| Retour intégral | La date d'achat reste le lundi. Le net revient à zéro. | Le retour conserve les trois lignes. La commande retournée sort du nombre de commandes payées. | Rapport, tableau 18 et [mesures DAX](../tests/test_power_bi_measures.py) | Validé en local |
| Publication de Gold | Une version refusée ne remplace pas la version lisible | Des pannes et des reprises sont simulées sur des tables de test. Le mode contrôlé n'a pas été activé dans Databricks. | [Tests de publication](../tests/test_gold_publication.py) et [procédure](RUNBOOK.md) | Partiel |
| Sélections dbt | Chaque contrôle est lancé à une seule étape | 106 tests techniques, 6 métier et 41 sur Gold, sans doublon | [Sélecteurs](../tests/test_dbt_selection.py) et rapport, tableau 22 | Validé |
| Rôles Power BI | La direction voit 25 magasins, le Québec 7, Lebourgneuf 1 et un inconnu 0 | Les identités d'essai voient 9, 2 et 1 alertes, puis aucune | [Démonstration](../powerbi/rapport/alertes/demonstration.md) et rapport, tableaux 40 et 41, figure 46 | Validé dans Desktop |
| Comptes réels | Vérifier chaque compte en lecture dans le service | Le rapport n'est pas publié. Les dimensions client et employé demandent une vérification distincte. | [Limites des rôles](ALERTES_MAGASINS.md) et rapport, section 10.3 | Non testé |
| Actualisation | Séparer Gold, le modèle importé et l'export web | Médiane de 8,55 s puis 5,36 s, sur six essais par version. Le panneau d'accueil guide l'utilisateur. | Rapport, figures 40 et 41, et [guide Power BI](POWER_BI.md) | Validé |
| Remise hors ligne | Sept pages en lecture seule, avec un accès direct à Produits et Alertes | Archive extraite dans un dossier vide, trois fichiers identiques. Edge à 100 % et 125 % réussit 42 puis 41 vérifications, sans requête externe. | [Version web](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/Walmart_Streaming_Flow.html) et [mode d'emploi](../powerbi/rapport/partage/LISEZ-MOI.txt) | Validé |
| PDF des tableaux de bord | Chaque lien mène à la bonne page | 35 pages, 171 signets et 526 liens internes | [PDF](https://amine-labscraft.github.io/Walmart_streaming_Flow/powerbi/rapport/partage/Walmart_Streaming_Flow.pdf) | Validé |
| Alertes et courriels | Signaler une panne, ignorer un arrêt voulu, écrire à un seul destinataire | 67 essais d'alerte et 44 essais de messagerie. Les messages restent dans une boîte de ce poste. | [Supervision](MONITORING.md) et [tests](../tests/README.md) | Validé en simulation |
| Films | Image, voix et sous-titres accordés | Le film principal dure 300 secondes et porte 75 sous-titres. Les 16 médias se lancent, avancent et s'arrêtent sur ordinateur, et 9 sur un écran de téléphone simulé. Si le navigateur bloque le son, le film commence en silence, avec un bouton pour l'activer. | [Chapitres et commandes](films/presentation.md) | Validé en local |
| Rapport et oral | Les trois auteurs et les sept pages figurent dans la remise | Rapport de 96 pages, mémoire de 75 pages et 27 diapositives, dont 5 de secours. Les couvertures portent l'établissement, la filière et les trois auteurs, sans champ à remplir. | [Vérification](Rapport/Professionnel/controle-interne/verification.md) et [notes orales](Rapport/Final/Presentation/Notes_Orales.md) | Validé |

Le [registre des captures](Rapport/Professionnel/controle-interne/captures.md) associe chaque vue à son fichier, sa figure et sa page. Il sépare les sessions réelles, les essais locaux et les simulations. Dans le rapport, les sept pages Power BI occupent les pages 73 à 79. Les tableaux Grafana se trouvent aux pages 87 à 90. Le jeu de données local est décrit aux pages 15 à 19, les formules DAX et les rôles aux pages 52 à 61.

## Rejouer les contrôles

Depuis la racine, dans PowerShell, préparez les [outils de test](../tests/README.md). La suite complète utilise aussi Prometheus, Alertmanager et le moteur de calcul de Power BI.

```powershell
.\scripts\verifier-projet.ps1 -Mode Local
node Docs/actualiser-visite.mjs --check
python -X utf8 Docs/actualiser-catalogue.py --check
git diff --check
```

Si la plateforme est déjà démarrée, le mode Session contrôle aussi les services. Il ne démarre et n'arrête rien.

```powershell
.\scripts\verifier-projet.ps1 -Mode Session -AvecObservabilite
```

**Résultat du 28 décembre 2026, à 13:26 UTC.** Les 35 contrôles ont réussi en 119 secondes, dont 835 tests. Seize conteneurs et Order Pulse étaient en marche. Databricks et Power BI ne sont pas contactés par ce script. La vente réelle les a vérifiés séparément.

Le nombre de tests varie avec les documents présents, car chaque fichier YAML, JSON, SVG et Markdown compte pour un cas.

## Décision et retour arrière

**Soutenance hors ligne.** La version web permet une présentation autonome. Les [supports de soutenance](Rapport/Final/README.md) indiquent comment modifier la couverture et recompiler.

**Production.** L’ouverture à de vrais utilisateurs reste conditionnée à une répétition de la publication de Gold et de sa restauration, à une vérification des accès réels dans Power BI Service et à la confirmation d’une notification réelle autorisée. La supervision locale s’arrête avec le poste.

**Retour arrière.** Pour le dépôt, annulez les commits de livraison du plus récent au plus ancien avec `git revert` et vérifiez la suite avant publication. Pour les données, suspendez les actualisations, suivez la procédure de restauration de Gold dans le [runbook](RUNBOOK.md), vérifiez le dernier lot valide puis actualisez le modèle et régénérez l’export web. Un retour de code ne restaure pas les données.
