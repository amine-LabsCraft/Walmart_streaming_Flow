# Registre des preuves du rapport professionnel

Les chemins partent de la racine du projet. « Preuves privées » désigne le dossier de sauvegarde local de l'équipe, absent du dépôt. Les ventes sont simulées.

| N° | Affirmation | Source et emplacement | Statut | Limite | Section |
|---|---|---|---|---|---|
| P1 | Réseau de 25 magasins, ticket de 42 dollars en trois lignes | README.md, « Le ticket de 42 dollars » ; trace ticket-42-couches.json, preuves privées, rapport/traces | Observé | Le ticket est un exemple, absent des montants du réseau | 1, 4, 5 |
| P2 | Cadence, statuts et règles de production des ventes | Walmart Data Engineering/Walmart dataset, business_rules.py et module du générateur | Observé | Règles écrites par l'équipe, sans données réelles | 4 |
| P3 | Une commande et ses lignes dans une seule transaction, verrou consultatif | Module du générateur, create_order | Observé | Aucun test direct des règles du générateur | 4 |
| P4 | Commande 10 099, Pending puis Completed en trois minutes | Lectures SQL sur une base PostgreSQL jetable, figure 13 | Observé | Base d'essai, distincte de celle du projet | 4 |
| P5 | Cinq passages de copie, 43 372 lignes puis 1 672 relues sans écriture | Trace ticket-42-ingestion.txt, programme ticket-42-programme.py, preuves privées | Observé | DuckDB remplace Databricks | 4 |
| P6 | Marge de 1 000 versions ou de dix minutes, lecture au même instant, envois de 1 000 lignes | airflow/dags/walmart_ingestion.py | Observé | Une suppression physique échappe au curseur | 4 |
| P7 | Vingt modèles dbt, une table de faits et sept dimensions | airflow/walmart_dbt/models ; Docs/DATA_MODEL.md | Observé | Lignage produit localement, sans connexion | 5, F |
| P8 | 153 contrôles, dont 147 bloquants et 6 avertissements, répartis en 106, 6 et 41 | Inventaire dbt local ; tests/test_dbt_selection.py ; journaux du lot du 28/12/2026, figure 26 | Observé | Série complète exécutée sur Databricks, sans avertissement ni erreur | 5, 6 |
| P9 | Lot témoin réel, 12 min 54 s, 107, 6 et 39 contrôles réussis | airflow/logs, DAG orchestrate, 14 h ; airflow/walmart_dbt/target/run_results.json | Observé | Lot du 24/12/2026, sélection de 152 contrôles | 5, 6 |
| P10 | Dix-neuf lots, médiane de 10,9 minutes sur quatorze sans reprise | Métadonnées et journaux d'Airflow ; série recopiée ci-dessous | Calculé | Volume proche de 30 000 lignes | 6 |
| P11 | Trois modes de mise à disposition de Gold | airflow/dags, module de publication ; tests/test_gold_publication.py | Observé | Mode contrôlé jamais activé sur le projet | 5 |
| P12 | 18 règles d'alerte, quatre tableaux et 28 panneaux Grafana | airflow/monitoring/prometheus/rules et grafana/dashboards | Observé | Panneaux lus un par un le 28/12/2026, voir P30 | 6, D, E |
| P13 | Arrêt voulu sans alerte, panne signalée, retour à la normale | Vrais Prometheus et Alertmanager sur le poste, figure 31 | Observé | Simulation locale, aucun envoi configuré | 6 |
| P14 | Un seul destinataire, messages d'incident et de résolution | airflow/monitoring/alertmanager/render_config.py ; tests/test_alert_emails.py | Observé | Aucune réception réelle | 6 |
| P15 | CA net, commandes, panier, effets et écarts hebdomadaires | Modèle Power BI actualisé le 28/12/2026 ; valeurs identiques avant et après la vente, preuves privées, mandat du 28/12 | Calculé | Période du 13/07 au 11/10/2026 | 7, 8, G |
| P16 | Neuf magasins signalés, quatre critiques et cinq à surveiller | powerbi/rapport/mesures/alertes.dax ; page native, figure 56 | Calculé | Seuils de départ 30, 20 et 5 % | 7, 8 |
| P17 | Trois rôles, 18 essais : 5 accès attendus, dont 2 avec le compte en majuscules, et 13 refus | identites-pbix-final.json et captures, preuves privées, power-bi | Observé | Identités fictives dans Desktop, aucun compte essayé en ligne | 8, C |
| P18 | Actualisation de 8,55 à 5,36 secondes, mémoire de 54,3 à 38,5 Mo | mesures-actualisation.json, preuves privées, actualisation | Calculé | Six essais par version, entrepôt déjà actif | 7, 9 |
| P19 | Premier clic de 18,3 à 32,0 s, un échec sur quatre premiers clics | Chronométrage à l'écran, preuves privées, actualisation/chronometrage | Observé | Cause de l'erreur non établie | 7 |
| P20 | Version web en un seul fichier, sans outil de modification | powerbi/rapport/Walmart_Streaming_Flow.html ; essais du parcours, preuves privées, jury | Observé | Contient les totaux du réseau, aucune sécurité des lignes | 7, B |
| P21 | 835 tests locaux réussis, 16 conteneurs et Order Pulse en marche, 119 secondes | scripts/verifier-projet.ps1, mode Session avec observabilité ; figure 47 | Observé | Tests sur données inventées ; Databricks et Power BI non contactés par ce script | 9 |
| P22 | 84 défauts réintroduits et détectés, huit modifications neutres acceptées | Essais de contrôle, preuves privées, bilan-missions.md | Observé | Échantillon choisi par l'équipe | 9 |
| P23 | Mesures avant et après l’optimisation | Mêmes essais joués sur les deux versions, preuves privées, bilan-missions.md | Calculé | Essais locaux, sans durée Databricks | 9 |
| P24 | Clients et employés hors du filtre des rôles | Relations du modèle, figure 17 | Observé | Colonnes personnelles retirées du chargement | 8, 10 |
| P25 | Diffusion limitée à la démonstration avant trois essais réels | P11, P14 et P17 | Recommandation | Publication, courriel et comptes de lecture | 10, 11 |
| P26 | Auteurs, établissement et filière | Consignes de l'équipe et logos fournis | Déclaré | Encadrement, jury et dates non fournis, donc absents | Couverture |
| P27 | Vente de 96,95 dollars et inscription créées dans Order Pulse, retrouvées de PostgreSQL à Power BI | Commande 10150 et client 2006, lot manuel du 28/12/2026 à 10:31 UTC ; relevés avant et après, preuves privées, mandat du 28/12 | Observé | Ventes simulées, un seul essai | 6, 9 |
| P28 | Hausse affichée égale aux valeurs calculées dans PostgreSQL, sans écart | Figure 48 et tableau 46 | Calculé | Une seconde commande, en attente depuis octobre, est passée à payée pendant le même cycle | 9 |
| P29 | Délais de la caisse au rapport, 13 min 12 s jusqu'à Power BI | Horodatages de PostgreSQL, Prometheus, Airflow, dbt et Power BI ; tableau 25 | Observé | Lot et actualisation lancés à la main | 6 |
| P30 | 28 panneaux Grafana sur 28 comparés à leur source, 12 cibles sur 12 joignables | Relevé panneau par panneau, preuves privées ; annexe E | Observé | Une session ; seuils d'âge rouges parce que la génération était arrêtée | 6, E |
| P31 | Relevé perdu quand l'entrepôt se réveille, puis corrigé | airflow/monitoring/exporter ; tests/test_exporter.py ; 164 relevés complets de 11:00 à 11:41 UTC | Observé | Relecture de Gold toutes les 15 minutes, inchangée | 6 |
| P32 | Deux lots en échec le 28/12/2026, à 9 h et à midi | Métadonnées d'Airflow et journal de veille de Windows | Observé | Portable refermé pendant le lot ; limite de 55 minutes dépassée | 6 |
| P33 | Données de départ issues d'un jeu de données local : six fichiers CSV, 10 000 commandes et 30 021 lignes | Walmart Data Engineering/Walmart dataset, dossiers data et docker-init ; lignes comptées le 29/12/2026 | Observé | Données fictives, dont les valeurs ont ensuite été réalignées sur les règles du magasin | 1, 3 |
| P34 | Structure exacte et contenu tiré au hasard : clés, liens, totaux, heures, prix, postes, commande n° 1 | Walmart Data Engineering/Walmart dataset/data, six fichiers relus ligne par ligne le 30/12/2026 | Calculé | Décrit les fichiers, et non la base corrigée | 3 |
| P35 | Correction du 16/10/2026 : 10 142 commandes, 30 452 lignes et 2 004 clients, sans suppression | realign_business_data.py ; Docs/BUSINESS_RULES.md, partie 9 | Observé | Exécution unique | 3 |
| P36 | Part des ventes en magasin à chaque heure, avant et après la correction | orders.csv ; table de faits relevée le 16/10/2026, mémoire de soutenance, chapitre 8 | Calculé | 22 h obtenue par différence avec le total de 9 105 | 3 |
| P37 | 235 mesures : 66, 105 et 64 ; CA net repris par 53 mesures, puis par 158 en cascade | powerbi/rapport/mesures ; lecteur de tests/support/dax.py | Calculé | Comptage du 30/12/2026, sans les commentaires ni les textes | 8 |
| P38 | Quinze formules reproduites à l'identique | Comparaison automatique avec powerbi/rapport/mesures, espaces exceptés | Observé | Les règles des trois rôles sont abrégées et ne montrent aucune adresse | 8, G |
| P39 | Totaux par contexte et effets par province | Modèle Power BI actualisé le 28/12/2026, preuves privées, mandat du 28/12 | Calculé | Période du 13/07 au 11/10/2026 | 8 |
| P40 | Contournements refusés : 8 855 lignes lues sur 30 481, aucune hors de la province | identites-pbix-final.json, preuves privées, power-bi | Observé | Modèle du 26/12/2026, avant les quatre lignes de la vente du 28 | 8 |

## Contradictions et traitement

- L'écran Ventes annonce 2 022 dollars pour les douze premières semaines. La somme exacte vaut 2 021,40. L'écran soustrait deux montants arrondis. Le rapport donne le calcul au centime et explique la différence.
- Les 14 exécutions sans reprise ont une durée médiane de 10,9 minutes.
- Le lot témoin du 24 décembre a exécuté 152 contrôles. Le projet en déclare 153 depuis. La série complète a été exécutée le 28 décembre : 106, 6 et 41 réussites.
- Le chiffre d'affaires des dernières semaines augmente de 168,87 dollars, et non de 96,95. Une commande de 71,92 dollars, en attente depuis octobre, est devenue payée pendant le même cycle. Le rapport donne les deux montants.
- L'interface web affiche 6 697 dollars pour Montréal Marché Central et Power BI 6 696. La valeur exacte est 6 696,50. Seul l'arrondi d'affichage diffère.
- 45 792 correspond aux unités de tous les statuts, et non aux articles vendus. Le tableau 45 porte ce libellé.
- Le montant des baisses signalées exclut les magasins en progrès. Il ne s'ajoute pas à l'écart du réseau.
- Les effets calculés province par province totalisent −1 230,77 et −1 011,66 dollars. Le calcul direct sur le réseau donne −1 362,34 et −880,09. L'écart total est le même. Le chapitre 8 explique cette différence.
- Le modèle comptait 30 481 lignes de vente le 26 décembre et 30 485 après la vente du 28. Le rapport précise la date quand il cite l'ancien nombre.

## Calculs refaits

| Groupe | Magasins | CA précédent | CA courant | Commandes précédentes | Commandes courantes | Effet volume | Effet panier | Critique | Surveillance | Sans alerte |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Réseau | 25 | 134361.25 | 132118.82 | 2367 | 2343 | -1362.34 | -880.09 | 4 | 5 | 16 |
| Québec | 7 | 39511.84 | 40586.15 | 682 | 683 | 57.94 | 1016.37 | 1 | 1 | 5 |
| Québec Lebourgneuf | 1 | 8075.34 | 3327.24 | 92 | 78 | -1228.86 | -3519.24 | 1 | 0 | 0 |

- Écarts hebdomadaires en dollars : 2730.61, -1751.27, -3000.54, 882.76, -35.08, -104.70, -1766.81, 838.18, 90.47, 100.55, 1618.28, 2418.95, -4263.83. Les douze premiers totalisent 2 021,40 et l'ensemble −2 242,43.
- Volume = variation du nombre de commandes × panier précédent. Panier = commandes actuelles × variation du panier. Calcul avant arrondi.
- Retours = 3 248,41 / 135 367,23 = 2,40 %. Montréal Marché Central = 396,35 / 7 092,85 = 5,59 %.
- Six baisses signalées totalisent 15 916,93. Québec Lebourgneuf et Ottawa Merivale font 9 221,71, soit 57,9 %.
- Lots sans reprise, en minutes : 10,1, 10,2, 10,0, 10,2, 11,3, 10,4, 11,9, 10,9, 10,0, 13,9, 14,5, 11,0, 13,0, 12,9. Avec reprise : 36,6, 28,3, 13,8, 30,5. Échec du 16 octobre à 23 h : 27,7. Médiane de 10,95 sur ces valeurs arrondies, de 10,9 sur les durées exactes des journaux.

## Tests locaux

Relevé du 28/12/2026, de 13:26 à 13:28 UTC. La première ligne compte un cas par fichier YAML, JSON, SVG et Markdown du projet.

| Domaine | Cas réussis |
|---|---:|
| Fichiers du projet | 472 |
| Sélections dbt | 2 |
| Rapprochement Silver et Gold | 27 |
| Copie depuis PostgreSQL | 30 |
| Publication de Gold | 44 |
| Graphe du DAG | 19 |
| Script de vérification | 18 |
| Mesures de la supervision | 27 |
| Règles d'alerte | 67 |
| Courriels | 44 |
| Mesures Power BI | 43 |
| Version web | 22 |
| Page Alertes | 20 |
| **Total** | **835** |
