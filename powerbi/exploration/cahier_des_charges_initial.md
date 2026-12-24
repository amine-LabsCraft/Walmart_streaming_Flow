# Mission Claude Code — Concevoir le rapport Power BI de Walmart Streaming Flow

Tu interviens à la racine de ce dépôt comme analyste décisionnel senior en grande distribution, data engineer spécialisé en dbt et Databricks, et concepteur de rapports Power BI maîtrisant DAX et la visualisation de données.

Je suis à la dernière phase du projet. Je veux pouvoir **ouvrir et comparer plusieurs rapports simulés**, comprendre quelles décisions chaque page permet de prendre, puis choisir une architecture finale de **cinq ou six pages visibles**. Le public principal est la direction commerciale du réseau canadien et les responsables de magasin. Rédige en français, utilise les dollars canadiens et conserve les noms techniques exacts du dépôt.

Travaille de manière autonome jusqu'à la création et à la vérification des fichiers. Un plan seul est insuffisant. À ce stade, je veux des maquettes, une analyse argumentée et les spécifications nécessaires pour construire ensuite le rapport dans Power BI Desktop. Aucun PBIX n'est attendu.

## 1. Audite le projet avant de dessiner

Commence par inventorier le dépôt et lire les consignes locales applicables. Examine en priorité les fichiers suivants, puis suis leurs références utiles.

- `README.md`, `Docs/POWER_BI.md`, `Docs/DATA_MODEL.md`, `Docs/BUSINESS_RULES.md`, `Docs/ARCHITECTURE.md` et `Docs/MONITORING.md`.
- Les modèles SQL et YAML de `airflow/walmart_dbt/models/`, notamment Gold, `silver_b/obt_b.sql`, les tests dbt et les DAG qui alimentent Gold.
- Dans `Walmart Data Engineering/Walmart dataset/`, les DDL, `business_rules.py`, le générateur de commandes et les six CSV du dossier `data/`.
- Les éventuels éléments déjà présents dans `powerbi/`.

Le guide Power BI propose neuf pages. Considère-le comme une proposition à évaluer. Compare les mesures documentées au SQL exécuté et aux règles métier. Pour chaque divergence importante, cite le chemin, le modèle ou la mesure concernés, explique l'impact et propose une résolution. Produis une table de correspondance des neuf pages vers le rapport recommandé, y compris les éléments déplacés en infobulles, en exploration détaillée, en documentation technique ou écartés.

Garde le projet existant en lecture seule. Crée tous tes livrables dans `powerbi/exploration/`. Préserve les travaux existants en cas de nouvelle exécution. Ignore les secrets, environnements virtuels et journaux volumineux. Ne déclenche ni pipeline, ni écriture en base, ni publication externe. Travaille localement avec les fichiers disponibles.

## 2. Établis ce que les données permettent de mesurer

Profile les CSV avec un script reproductible. Contrôle la période, les volumes, les clés, les doublons, les valeurs manquantes, les statuts, les canaux et les montants par commande. Reconstitue localement les règles Gold nécessaires aux simulations et documente les écarts. Les CSV sont un jeu de départ synthétique et peuvent différer de Gold après les exécutions du pipeline.

Utilise une source de calcul commune à toutes les maquettes. Distingue clairement les résultats calculés sur les CSV, les hypothèses et les scénarios fictifs. Affiche sur chaque page la provenance, la période et la mention « Simulation ». Si une donnée manque, explique la limite. Ne fabrique pas de résultat présenté comme observé.

Vérifie au minimum les points suivants dans le code.

- `fact_orders` contient une ligne par `order_item_id`. Compte les commandes par `DISTINCTCOUNT(order_id)`, tous statuts confondus pour les commandes passées. Une commande multiligne compte une seule fois. Le nombre de commandes par catégorie ne s'additionne pas forcément.
- Calcule le CA net par `SUM(fact_orders[net_sales_amount])`. Vérifie le statut et les indicateurs d'activité utilisés par le SQL. Distingue montants des lignes, ventes brutes, retours et CA net. Évite de soustraire deux fois les retours et de sommer les prix unitaires.
- Aligne les populations du numérateur et du dénominateur pour le panier moyen, les articles vendus, les clients acheteurs et les taux. Teste en particulier les filtres de statut, de canal et de catégorie. Distingue la dépense dans une catégorie du panier complet des commandes contenant cette catégorie.
- Vérifie le lien entre paiement et canal, le périmètre en ligne des annulations et la date utilisée pour imputer les retours. Si seule la date de commande est disponible, précise la limite pour analyser les retours dans le temps.
- Respecte l'heure locale des magasins, les périodes incomplètes et la profondeur de l'historique. Propose une comparaison à période équivalente si N−1 est indisponible. Distingue dernière commande, dernier traitement et dernière actualisation du rapport.
- Vérifie les sept dimensions Gold, leurs relations et leurs versions courantes. Signale les affectations historiques d'employés reconstruites. Évite tout classement individuel de productivité fondé sur ces affectations.
- Distingue les comportements imposés par le générateur des enseignements tirés des observations. Ne déduis pas une causalité d'une corrélation. Ne propose marge, rupture de stock, conversion ou atteinte d'objectif comme KPI disponibles que si les données requises existent.

## 3. Construis un catalogue de KPI et une logique de décision

Explore environ 30 à 45 métriques candidates si les données le permettent. Classe-les par question métier et par priorité. Pour chacune, indique la décision visée, la définition, la formule, les champs sources, le grain, les filtres, l'unité, la comparaison pertinente, le visuel et les limites. Distingue les KPI calculables dans Gold, ceux qui demandent une transformation et ceux qui exigent une nouvelle source. Sélectionne les KPI visibles et justifie les exclusions.

Construis chaque page autour d'une question concrète. Par exemple, si le CA net baisse, décompose l'écart entre nombre de commandes payées et panier moyen à périmètre constant. Localise ensuite les contributions par magasin, catégorie ou canal. Montre comment un responsable passe du constat à une vérification puis à une action. Chiffre au moins trois parcours de ce type à partir des données locales ou de scénarios explicitement fictifs.

Explore notamment les tendances, les heures de pointe, la saisonnalité, les magasins et provinces, la concentration des ventes par produit, les clients récurrents, le panier, les canaux, les retours et les annulations. Évalue séparément la pertinence des sujets employés et qualité des données pour ce public. Vérifie ce que Grafana couvre déjà.

## 4. Crée trois rapports simulés complets et comparables

Génère **17 maquettes pleine page en SVG** et une galerie HTML interactive hors ligne. Chaque variante doit raconter une histoire différente, avec ses propres priorités, indicateurs et parcours de navigation. Un simple changement de couleurs ne constitue pas une variante.

| Variante | Pages visibles | Angle à explorer |
|---|---:|---|
| A | 5 | Direction commerciale. Identifier rapidement ce qui change et où agir. |
| B | 6 | Diagnostic des ventes. Expliquer les variations par volume, panier, assortiment, clientèle et canal. |
| C | 6 | Pilotage des magasins. Comparer les points de vente, repérer les exceptions et cibler les contrôles opérationnels. |

Choisis les titres et le contenu après l'audit. Garde une période et un périmètre de référence communs pour faciliter la comparaison. Affiche de vrais graphiques renseignés, des axes lisibles, des unités, des valeurs et des libellés. Pas de rectangles vides ni de texte de remplissage.

- Utilise un canevas Power BI 16:9 de 1440 × 810, une grille cohérente, une hiérarchie claire et des couleurs accessibles. Limite chaque page à une question principale, généralement trois à cinq cartes et deux à quatre visuels d'analyse. Utilise moins de cartes quand c'est préférable.
- Montre les filtres actifs, la période de comparaison, les écarts et la navigation. Privilégie les visuels Power BI natifs. Documente toute alternative qui exigerait un visuel personnalisé.
- Dans la galerie, permets de parcourir les pages, comparer deux variantes côte à côte, agrandir une maquette et ouvrir son SVG. Ajoute un volet « Pourquoi ce visuel ? » avec la mesure, la question et l'action envisagée.
- Fais fonctionner au minimum la navigation et un filtre métier commun qui recalcule réellement les valeurs dans les aperçus interactifs. Identifie les autres contrôles illustratifs. Les SVG autonomes reflètent l'état initial. La galerie doit fonctionner par double-clic sur `index.html`, sans serveur, CDN ni accès réseau.

## 5. Recommande la version à construire

Compare les variantes selon la valeur décisionnelle, la couverture métier, la fiabilité des KPI, la lisibilité, les redondances et l'effort Power BI. Explique ce que la sixième page apporte et tranche entre cinq et six pages. Assemble une version finale consultable dans la galerie en réutilisant ou en améliorant les meilleures pages. Harmonise les filtres, les définitions, les styles et l'ordre de lecture. Les infobulles et pages techniques masquées sont hors du décompte.

Pour chaque page retenue, documente le public, la question, la décision, les indicateurs, les visuels, les axes, les valeurs, les tris, les filtres synchronisés, les interactions, les infobulles, les explorations détaillées et les erreurs d'interprétation à éviter. Fournis les mesures DAX complètes et leurs dépendances pour tous les visuels retenus. Signale clairement celles qui restent à tester dans Power BI Desktop.

## 6. Livre les fichiers et vérifie-les

Organise au minimum ces livrables dans `powerbi/exploration/`.

- `index.html` — galerie locale avec accès direct à la recommandation et aux trois variantes.
- `maquettes/A/`, `maquettes/B/`, `maquettes/C/` et `maquettes/final/` — SVG autonomes de chaque page.
- `01_audit.md` — sources, profil des données, modèle, écarts et limites.
- `02_catalogue_kpi.md` et `02_catalogue_kpi.csv` — inventaire priorisé des métriques.
- `03_logique_analyse.md` — parcours de décision chiffrés et hypothèses à vérifier.
- `04_comparatif.md` — arbitrages, correspondance avec les neuf pages et choix final.
- `05_rapport_final.md` — spécifications de construction page par page et ordre de mise en œuvre.
- `06_mesures.dax` — mesures organisées par thème et ordre de dépendance.
- `07_validation.md` — contrôles réalisés, résultats attendus, écarts et tests restant dans Power BI.
- `scripts/` et `README.md` — scripts de calcul et de génération, instructions de reproduction et liens vers les livrables.

Contrôle les totaux et les ratios entre pages, les commandes multilignes, les cas sans ventes, les retours, les annulations et les périodes partielles. Vérifie les liens, la validité des SVG, les débordements, les chevauchements et les interactions HTML. Si tu disposes d'un navigateur local, ouvre la galerie et inspecte les rendus. Indique précisément quels contrôles ont été exécutés et lesquels restent à faire. Corrige les anomalies détectées avant de conclure.

Dans ta réponse finale, donne d'abord le chemin cliquable de la galerie, puis le nombre de pages recommandé, leurs titres et décisions associées, les KPI prioritaires, les limites majeures et les premiers éléments à construire dans Power BI. Je dois pouvoir ouvrir la galerie et décider quelle version retenir sans devoir lire toute la documentation.
