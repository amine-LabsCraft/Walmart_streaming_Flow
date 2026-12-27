# Registre des captures

Les numéros de figure et de page sont lus dans le PDF remis. La colonne Source indique le contexte de chaque vue.

| Partie | Ce que la vue montre | Statut | Source | Fichier dans sources/figures | Figure | Page |
|---|---|---|---|---|---:|---:|
| Démarrage | Terminal 2, démarrage d’Order Pulse | nouvelle | banc local, base PostgreSQL jetable | terminal2-demarrage-order-pulse.png | 3 | 13 |
| Démarrage | Terminal 1 et état des services Docker | inaccessible | Docker Desktop gardé fermé : son ouverture relancerait un lot | — | — | — |
| Démarrage | Services volontairement arrêtés | nouvelle | scripts/verifier-projet.ps1, mode Plateforme | verification-plateforme-arretee.png | 40 | 49 |
| Order Pulse | Génération et journal d’activité | nouvelle | banc local, base PostgreSQL jetable | order-pulse-commandes.png | 5 | 15 |
| Order Pulse | Inscription d’un client | nouvelle | banc local, base PostgreSQL jetable, coordonnées masquées | order-pulse-inscription.png | 6 | 16 |
| PostgreSQL et copie | Commande avant et après changement d’état | nouvelle | banc local, base PostgreSQL jetable | postgresql-commande-avant-apres.png | 11 | 19 |
| PostgreSQL et copie | Lignes lues, ajoutées et modifiées | nouvelle | programme de copie du projet, DuckDB à la place de Databricks | ingestion-cinq-passages.png | 13 | 21 |
| Airflow | Graphe du DAG | nouvelle | interface Airflow 3.2.2, environnement temporaire, aucun lot lancé | airflow-graphe-dag.png | 18 | 29 |
| Airflow | Détail d’une exécution réelle | nouvelle | journaux locaux du projet | airflow-journal-lot-temoin.png | 20 | 30 |
| Airflow | Exécution du projet dans son interface | inaccessible | base d’Airflow dans Docker, gardé fermé | — | — | — |
| Databricks | Job et tables Bronze, Silver, Gold | inaccessible | aucune connexion pendant cette mission | — | — | — |
| dbt et qualité | Lignage des modèles | schéma vectoriel | Docs/images/dbt_lineage.svg, vérifié avec les modèles dbt | dbt-lignage.pdf | 55 | 70 |
| dbt et qualité | Résultats de contrôles sur Gold | nouvelle | fichier de résultats dbt du projet | dbt-resultats-gold-temoin.png | 16 | 26 |
| Supervision | Règles Prometheus et cibles | nouvelle | Prometheus et Alertmanager locaux | supervision-regles-et-cibles.png | 23 | 33 |
| Supervision | Arrêt voulu puis panne simulée | nouvelle | Prometheus et Alertmanager locaux | supervision-arret-voulu-ou-panne.png | 25 | 34 |
| Supervision | Incident et résolution anonymisés | réutilisée | boîte de messagerie locale, incident simulé | courriel-incident-exemple.png | 26 | 35 |
| Supervision | Tableaux Grafana et journaux Loki | inaccessible | services dans Docker, gardé fermé | — | — | — |
| Power BI | Page Accueil, version finale | reprise | Power BI Desktop | power-bi-accueil.png | 41 | 56 |
| Power BI | Page Ventes, version finale | reprise | Power BI Desktop | power-bi-ventes.png | 42 | 57 |
| Power BI | Page Écarts, version finale | reprise | Power BI Desktop | power-bi-ecarts.png | 43 | 58 |
| Power BI | Page Magasins, version finale | reprise | Power BI Desktop | power-bi-magasins.png | 44 | 59 |
| Power BI | Page Produits, version finale | reprise | Power BI Desktop | power-bi-produits.png | 45 | 60 |
| Power BI | Page Clients et horaires, version finale | reprise | Power BI Desktop | power-bi-clients-et-horaires.png | 46 | 61 |
| Power BI | Page Alertes, version finale | reprise | Power BI Desktop | power-bi-alertes.png | 47 | 62 |
| Power BI | Fiche magasin | reprise | Power BI Desktop | power-bi-fiche-magasin.png | 48 | 63 |
| Power BI | Relations du modèle | nouvelle | Power BI Desktop, vue Modèle | power-bi-modele.png | 52 | 66 |
| Power BI | Mécanisme d’actualisation | nouvelle | Power BI Desktop, page Accueil | pbi-extrait-actualisation.png | 36 | 44 |
| Power BI | Périmètres des trois rôles et refus | reprise | « Afficher en tant que », identités fictives | pbi-roles-comparaison.png | 35 | 43 |
| Power BI | Page complète sous le rôle du Québec | reprise | « Afficher en tant que », identité fictive | power-bi-role-quebec.png | 54 | 67 |
| Power BI | Règle d’un rôle | nouvelle | Power BI Desktop, gestion des rôles | power-bi-regle-role.jpg | 53 | 66 |
| Power BI | Accès administrateur d’un espace de travail | sans interface | rapport non publié dans Power BI Service | — | — | — |
| Recette | Tests et rapprochement | nouvelle | scripts/verifier-projet.ps1, mode Local | verification-locale-846-tests.png | 39 | 47 |
| Remise au jury | Accueil du fichier web | reprise | navigateur local | web-accueil.png | 38 | 45 |
| Remise au jury | Arrivée sur Produits | reprise | navigateur local | web-produits.png | 49 | 64 |
| Remise au jury | Arrivée sur Alertes | reprise | navigateur local | web-alertes.png | 50 | 65 |

## Agrandissements

Ces images sont découpées dans les vues natives ci-dessus, sans retouche.

| Fichier | Figure | Page |
|---|---:|---:|
| pbi-extrait-ventes-semaines.png | 27 | 37 |
| pbi-extrait-ecarts-origine.png | 29 | 38 |
| pbi-extrait-alertes-liste.png | 30 | 39 |
| pbi-extrait-alertes-detail.png | 31 | 40 |
| pbi-extrait-fiche-categories.png | 31 | 40 |
| pbi-extrait-magasins-panier.png | 32 | 41 |
| pbi-extrait-produits-dix-premiers.png | 33 | 41 |
| pbi-extrait-seuils.png | 51 | 65 |

## Vues à capturer pendant une prochaine session réelle

Ces vues demandent les services du projet. Aucun lot n’a été lancé pour obtenir une image.

1. Terminal 1 : `docker compose -f airflow/docker-compose.yaml ps`, tous les services « healthy ».
2. Airflow : grille du DAG `orchestrate`, puis détail d’un lot réussi.
3. Databricks : exécution du SQL Warehouse et tables des schémas Bronze, Silver et Gold, sans l’adresse du serveur.
4. Grafana : « Pipeline Airflow » et « Fraîcheur et qualité ».
5. Loki : journal filtré sur `gold_facts_tests`.
