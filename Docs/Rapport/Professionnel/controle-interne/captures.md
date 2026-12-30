# Registre des captures

Les numéros de figure et de page sont lus dans le PDF remis. La colonne Contexte sépare les sessions réelles, les essais locaux avec des données jetables, les simulations dans Power BI Desktop et les vues des fichiers remis.

| Partie | Ce que la vue montre | Contexte | Source | Fichier dans sources/figures | Figure | Page |
|---|---|---|---|---|---:|---:|
| Démarrage | Terminal 2, démarrage d’Order Pulse | essai local | banc local, base PostgreSQL jetable | terminal2-demarrage-order-pulse.png | 3 | 14 |
| Démarrage | Services Docker et Order Pulse en marche | session réelle | scripts/verifier-projet.ps1, mode Session avec observabilité | verification-session-complete.png | 47 | 63 |
| Démarrage | Services volontairement arrêtés | essai local | scripts/verifier-projet.ps1, mode Plateforme | verification-plateforme-arretee.png | 49 | 66 |
| Order Pulse | Génération et journal d’activité | essai local | banc local, base PostgreSQL jetable | order-pulse-commandes.png | 7 | 20 |
| Order Pulse | Inscription d’un client | essai local | banc local, base PostgreSQL jetable, coordonnées masquées | order-pulse-inscription.png | 8 | 21 |
| Order Pulse | Inscription et vente confirmées | session réelle | vente réelle du 28/12/2026, noms et coordonnées retirés | vente-order-pulse.png | 24 | 37 |
| PostgreSQL et copie | Commande avant et après changement d’état | essai local | banc local, base PostgreSQL jetable | postgresql-commande-avant-apres.png | 13 | 24 |
| PostgreSQL et copie | Lignes lues, ajoutées et modifiées | essai local | programme de copie du projet, DuckDB à la place de Databricks | ingestion-cinq-passages.png | 15 | 26 |
| Airflow | Graphe du DAG | essai local | interface Airflow 3.2.2, environnement temporaire, aucun lot lancé | airflow-graphe-dag.png | 20 | 34 |
| Airflow | Détail du lot témoin | exécution réelle | journaux du projet, lot du 24/12/2026 | airflow-journal-lot-temoin.png | 22 | 35 |
| Airflow | Dix tâches réussies du lot de la vente | session réelle | vente réelle du 28/12/2026, interface du projet | vente-airflow.png | 25 | 38 |
| Databricks | La commande dans Bronze, Silver et Gold | session réelle | vente réelle du 28/12/2026, requête en lecture, adresse masquée | vente-quatre-couches.png | 16 | 28 |
| dbt et qualité | Lignage des modèles | schéma vectoriel | Docs/images/dbt_lineage.svg, vérifié avec les modèles dbt | dbt-lignage.pdf | 68 | 92 |
| dbt et qualité | Contrôles de Gold du lot de la vente | session réelle | vente réelle du 28/12/2026, journaux Loki dans Grafana | vente-journal-dbt.png | 26 | 38 |
| Supervision | Grafana, disponibilité des services | session réelle | vente réelle du 28/12/2026 | grafana-1-plateforme.png | 64 | 87 |
| Supervision | Grafana, pipeline Airflow | session réelle | vente réelle du 28/12/2026 | grafana-2-pipeline.png | 65 | 88 |
| Supervision | Grafana, générateur et source | session réelle | vente réelle du 28/12/2026 | grafana-3-generateur.png | 66 | 89 |
| Supervision | Grafana, fraîcheur et qualité | session réelle | vente réelle du 28/12/2026 | grafana-4-fraicheur.png | 67 | 90 |
| Supervision | Retard affiché avant la relecture de Gold | session réelle | vente réelle du 28/12/2026 | grafana-cache-avant.png | 29 | 40 |
| Supervision | Retard affiché après la relecture de Gold | session réelle | vente réelle du 28/12/2026 | grafana-cache-apres.png | 29 | 40 |
| Supervision | Règles Prometheus et cibles | essai local | Prometheus et Alertmanager locaux | supervision-regles-et-cibles.png | 28 | 40 |
| Supervision | Arrêt voulu puis panne simulée | essai local | Prometheus et Alertmanager locaux | supervision-arret-voulu-ou-panne.png | 31 | 41 |
| Supervision | Incident simulé | essai local | boîte de messagerie locale | courriel-incident-exemple.png | 32 | 42 |
| Supervision | Fin de l’incident simulé | essai local | boîte de messagerie locale | courriel-resolution-exemple.png | 32 | 42 |
| Power BI | Mêmes cartes avant et après la vente | session réelle | vente réelle du 28/12/2026, filtres identiques | vente-avant-apres.png | 48 | 65 |
| Power BI | Page Accueil | rapport remis | Power BI Desktop, modèle du 28/12/2026 | power-bi-accueil.png | 50 | 73 |
| Power BI | Page Ventes | rapport remis | Power BI Desktop, modèle du 28/12/2026 | power-bi-ventes.png | 51 | 74 |
| Power BI | Page Écarts | rapport remis | Power BI Desktop, modèle du 28/12/2026 | power-bi-ecarts.png | 52 | 75 |
| Power BI | Page Magasins | rapport remis | Power BI Desktop, modèle du 28/12/2026 | power-bi-magasins.png | 53 | 76 |
| Power BI | Page Produits | rapport remis | Power BI Desktop, modèle du 28/12/2026 | power-bi-produits.png | 54 | 77 |
| Power BI | Page Clients et horaires | rapport remis | Power BI Desktop, modèle du 28/12/2026 | power-bi-clients-et-horaires.png | 55 | 78 |
| Power BI | Page Alertes | rapport remis | Power BI Desktop, modèle du 28/12/2026 | power-bi-alertes.png | 56 | 79 |
| Power BI | Fiche magasin | rapport remis | Power BI Desktop | power-bi-fiche-magasin.png | 57 | 80 |
| Power BI | Relations du modèle | rapport remis | Power BI Desktop, vue Modèle | power-bi-modele.png | 61 | 83 |
| Power BI | Dates de l’export et étapes d’actualisation | rapport remis | Power BI Desktop, page Accueil | pbi-extrait-actualisation.png | 40 | 49 |
| Power BI | Périmètres des trois rôles et refus | simulation | « Afficher en tant que », identités fictives | pbi-roles-comparaison.png | 46 | 60 |
| Power BI | Page complète sous le rôle du Québec | simulation | « Afficher en tant que », identité fictive | power-bi-role-quebec.png | 63 | 84 |
| Power BI | Règle d’un rôle | rapport remis | Power BI Desktop, gestion des rôles | power-bi-regle-role.jpg | 62 | 83 |
| Version web | Accueil du fichier web | fichier remis | navigateur local | web-accueil.png | 42 | 51 |
| Version web | Arrivée sur Produits | fichier remis | navigateur local | web-produits.png | 58 | 81 |
| Version web | Arrivée sur Alertes | fichier remis | navigateur local | web-alertes.png | 59 | 82 |

## Agrandissements

Ces images sont découpées dans les vues du rapport Power BI, sans retouche.

| Fichier | Figure | Page |
|---|---:|---:|
| pbi-extrait-ventes-semaines.png | 33 | 44 |
| pbi-extrait-ecarts-origine.png | 35 | 45 |
| pbi-extrait-alertes-liste.png | 36 | 46 |
| pbi-extrait-alertes-detail.png | 37 | 47 |
| pbi-extrait-fiche-categories.png | 37 | 47 |
| pbi-extrait-magasins-panier.png | 38 | 48 |
| pbi-extrait-produits-dix-premiers.png | 39 | 48 |
| pbi-extrait-seuils.png | 60 | 82 |

## Vues absentes du rapport

1. **Compte réel dans Power BI Service.** Le rapport n’est pas publié. Les rôles sont vérifiés dans Desktop, avec des identités fictives.
2. **Réception réelle d’un courriel d’alerte.** L’envoi est désactivé. Les messages reproduits viennent d’un incident simulé et d’une boîte locale.
3. **Page du SQL Warehouse Databricks.** Elle affiche l’adresse du service. La requête de contrôle et les journaux dbt la remplacent.
