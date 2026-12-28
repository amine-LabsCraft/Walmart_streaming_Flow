// Pour chaque dossier, les titres et les explications sont lus dans cet ordre.
export const sequences = {
  prologue: [
    ["Une commande, trois lignes", "Lundi à 14 h 05, Camille achète deux exemplaires du premier produit à 6,47 $ chacun. Avec les deux autres articles à 19,90 $ et 9,16 $, le ticket atteint 42 $."],
    ["Pourquoi regarder lundi ?", "Mardi, après la mise à jour du rapport, le total des ventes du lundi a baissé de 42 $. Pourtant, le numéro de commande de Camille est toujours présent. Une erreur de copie pourrait-elle expliquer cet écart ?"],
    ["Deux horloges à suivre", "La caisse enregistre chaque changement dès qu’il survient. L’entrepôt de données les regroupe chaque heure. Une vente peut donc déjà exister dans le magasin et attendre son arrivée dans le rapport."],
    ["La règle de l’enquête", "Gardez trois questions en tête. Quel est le numéro du ticket ? Quelle date porte-t-il ? Quel montant ce ticket apporte-t-il aux ventes nettes ? Chaque dossier apportera une pièce de la réponse."],
  ],
  source: [
    ["Qui fait quoi à la caisse ?", "Order Pulse joue le rôle du magasin. Le serveur reçoit les demandes de la page web. PostgreSQL garde une trace durable des commandes, même après la fermeture du navigateur."],
    ["Une seule opération", "La base écrit l’en-tête du ticket et ses lignes dans la même transaction. Si une étape échoue, elle annule l’ensemble. Cela évite de conserver un ticket sans ses articles."],
    ["Ce qu’on peut vérifier", "Le dossier Walmart dataset réunit les fichiers de départ, les règles de vente et le programme de simulation. Commençons par les données qui existaient avant le premier clic."],
  ],
  csv: [
    ["Quatre listes pour décrire le magasin", "Les fichiers stores et employees décrivent 25 magasins et 250 employés. Les fichiers products et customers ajoutent 500 produits et 2 000 clients. Leurs identifiants relient ces listes aux ventes."],
    ["Deux fichiers pour un achat", "Cherchez la commande 1 dans orders.csv. Son numéro se retrouve cinq fois dans order_items.csv. Ces cinq lignes désignent les articles associés à la même commande."],
    ["Lisez les quantités", "Les quantités du premier ticket sont 3, 4, 3, 1 et 2. En les additionnant, on obtient 13 unités pour 4 202,65 $. Une commande, cinq lignes et treize unités répondent à trois questions différentes."],
    ["Le point de départ", "L’ensemble contient 10 000 commandes et 30 021 lignes. Camille est un exemple inventé pour suivre le fonctionnement du système après cette première importation."],
  ],
  init: [
    ["Le premier démarrage", "Quand le volume de la base est vide, le script d’initialisation crée les tables dans le schéma raw. Il copie les six fichiers, active le suivi des changements et prépare les index pour retrouver les lignes."],
    ["Le deuxième démarrage", "Le volume contient déjà les données. Un redémarrage simple les conserve. Corriger un prix dans un fichier de départ ne change donc pas les achats que la base a déjà enregistrés."],
    ["Un risque à reconnaître", "Si la base est recréée, ses numéros de changement peuvent redevenir inférieurs à ceux de l’entrepôt. La copie dispose d’une protection pour détecter ce décalage."],
  ],
  page: [
    ["Les commandes à l’écran", "Le fichier generator_index.html définit les zones de la page. Le bouton de démarrage et l’intervalle règlent le rythme. Le formulaire client sert à enregistrer une inscription."],
    ["Le signe d’une vente", "Comparez le compte à rebours, le compteur de commandes et le journal PostgreSQL. Le premier annonce une tentative. Le journal permet de retrouver le numéro et les événements qui ont suivi."],
  ],
  web: [
    ["Les deux fichiers du navigateur", "Le fichier CSS définit les couleurs et la place des éléments. Le fichier JavaScript écoute les clics, interroge le serveur et redessine les indicateurs sans recharger la page."],
    ["Lire ou agir", "La page demande l’état du générateur chaque seconde. Les commandes de démarrage, d’arrêt et d’inscription empruntent d’autres routes. Lire l’état dix fois ne crée aucune vente supplémentaire."],
    ["La preuve du clic", "Un clic peut arriver au serveur alors que l’écran montre encore l’ancienne valeur. Le prochain relevé réconcilie l’écran avec le journal. Le générateur Python fait le travail entre les deux."],
  ],
  pulse: [
    ["Le serveur d’Order Pulse", "Le programme web fournit la page, reçoit les demandes du navigateur et expose des compteurs de fonctionnement. On peut donc observer la simulation sans ouvrir directement les tables."],
    ["Les règles du magasin", "Le fichier business_rules.py décrit les horaires, les prix, les paniers et les rôles. Pour une vente physique, l’heure locale et le magasin de l’employé comptent dans la cohérence du ticket."],
    ["Créer puis faire évoluer", "Le générateur continu choisit les articles et inscrit la commande. Une commande en ligne peut d’abord être en attente, puis changer de statut. Le programme de réalignement sert aux corrections ponctuelles de l’historique."],
  ],
  schema: [
    ["Les identifiants stables", "Le schéma définit six tables. Le numéro de commande identifie le panier entier. Un second identifiant distingue chaque ligne. Deux articles du même ticket partagent le premier numéro."],
    ["Le numéro qui bouge", "Le script de mise à niveau ajoute la séquence et les déclencheurs. Une modification des commandes ou de leurs lignes reçoit une nouvelle version. Les autres tables utilisent leur date de mise à jour."],
    ["Un essai sur papier", "Imaginez que la commande 81 soit en attente en version 500, puis payée en version 517. Le traitement cherchera les changements récents et retrouvera toujours la commande 81."],
  ],
  airflow: [
    ["Préparer les services", "Docker Compose relie les services Airflow, Redis et les bases PostgreSQL. Le fichier de construction et la liste des dépendances définissent les outils que les tâches pourront utiliser."],
    ["Planifier une livraison", "Le dossier des DAG fixe l’ordre des opérations. Un DAG est le plan des tâches et de leurs dépendances. Le dossier dbt contient les transformations. La supervision observe leur exécution."],
    ["Deux bases, deux missions", "La base métier contient les paniers. La base interne d’Airflow conserve les informations sur les exécutions. Pour expliquer un retard, on regarde la seconde avant de suspecter les chiffres de la première."],
  ],
  config: [
    ["Un fichier, deux chemins", "Docker rend le répertoire local accessible aux services. À l’intérieur du conteneur, Airflow voit son fichier sous /opt/airflow/config/airflow.cfg. Le montage relie ce chemin au dossier du poste."],
    ["Retrouver le bon réglage", "En cas de comportement inattendu, vérifiez le montage et les variables déclarées par le service dans Docker Compose. Un fichier présent sur le disque peut être différent de la configuration réellement utilisée."],
  ],
  plugins: [
    ["Le rôle de cet emplacement", "Une extension peut ajouter une fonctionnalité à Airflow. Le projet garde le point de montage disponible, sans y installer de code particulier. Un dossier vide est donc prévu ici."],
    ["Où chercher la livraison ?", "Pour retrouver le plan du traitement horaire, ouvrez le dossier des DAG. Le fichier orchestration.py énumère les tâches que le planificateur doit connaître."],
  ],
  veille: [
    ["Quand le poste s’endort", "La mise en veille interrompt le travail local. Pendant la génération, Order Pulse garde déjà le poste éveillé. Si seule la livraison doit continuer, le script keep_awake.ps1 remplit cette fonction."],
    ["Les limites du script", "Son effet dure pendant son exécution. Il ne transforme aucun réglage permanent. Une fermeture du capot peut encore interrompre le poste. Vérifiez les heures réelles dans Airflow."],
  ],
  dag: [
    ["Tâches 1 à 3 · Livrer", "Le programme d’ingestion compare les repères de la source et de Bronze. Il relit une marge, puis fusionne selon la clé. Les tâches suivantes nettoient les fichiers temporaires de dbt et examinent la fraîcheur des commandes."],
    ["Pourquoi relire 1 000 versions ?", "Deux modifications peuvent devenir visibles dans un ordre différent de celui de leurs numéros. La marge donne une seconde chance à une ligne arrivée tard. La fusion retrouve sa clé si elle est déjà présente."],
    ["Tâches 4 à 7 · Contrôler", "Les six tables Silver sont mises à jour puis testées. Ensuite une grande table réunit les articles et leur contexte. De nouveaux contrôles vérifient que les rapprochements ont fonctionné."],
    ["Tâches 8 à 10 · Construire et contrôler", "Après les versions historiques et les dimensions, le traitement reconstruit les faits. Les 41 tests Gold rapprochent notamment les lignes et les montants avec Silver."],
    ["Quand les lecteurs voient-ils Gold ?", "En mode direct, les tables sont visibles avant la fin des contrôles. Avec un schéma candidat, une onzième tâche intervient après validation. Elle vise une zone de répétition ou les tables des lecteurs, selon le mode choisi."],
  ],
  restore: [
    ["Reconnaître une rupture", "Supposons que Bronze ait déjà vu la version 50 000 et que le maximum de la source tombe à 200. L’erreur SourceResetError interrompt la copie pour éviter de prendre une base réinitialisée pour une livraison normale."],
    ["Comprendre la reprise", "Le script de restauration commence par inventorier les six tables Bronze. Son mode de lecture permet d’examiner les volumes. Une restauration effective remplace les tables locales et recale la séquence. Elle exige une décision séparée."],
    ["Revenir à Camille", "Notre scénario ne nécessite aucune restauration. Les numéros se suivent normalement. Passons à la préparation des calculs."],
  ],
  dbt: [
    ["Le rôle de dbt", "Airflow déclenche le traitement. Le projet dbt décrit les requêtes et leurs dépendances. Databricks exécute le calcul au plus près des tables déjà chargées dans Bronze."],
    ["Le plan du dossier", "Les modèles décrivent les résultats. Les macros partagent du code, les tests cherchent des anomalies et les snapshots conservent les versions observées. Le fichier de projet rassemble les réglages."],
  ],
  sources: [
    ["Où commence le calcul ?", "Le fichier sources.yml nomme les six tables déjà livrées. Une déclaration dit à dbt où les lire. Par défaut, le projet les cherche dans le schéma bronze_local."],
    ["Le dernier signe de vie", "La fraîcheur compare une date récente à l’heure du contrôle. Une commande trop ancienne mérite une vérification. Ce signal seul ne distingue pas un magasin calme d’une livraison en retard."],
  ],
  macros: [
    ["Deux façons de relire", "La macro de sélection incrémentale garde une marge de 1 000 versions pour les commandes et les lignes. Pour les quatre autres tables, elle reprend dix minutes autour du repère temporel."],
    ["Nommer les résultats", "Une autre macro fixe les noms des schémas pour que le résultat attendu arrive dans Gold. Les macros de suppression sont des outils manuels de maintenance. Elles n’interviennent pas dans le trajet normal du ticket."],
  ],
  tech: [
    ["Une ligne par clé", "Les modèles de commandes et d’articles utilisent leurs identifiants respectifs. Les modèles clients, magasins, produits et employés utilisent chacun leur propre clé et l’heure de modification."],
    ["Premier lot et lots suivants", "Le premier passage charge l’ensemble. Les suivants sélectionnent une partie récente. Une clé connue met à jour la ligne existante et une clé nouvelle ajoute une ligne. Les tests vérifient notamment leur unicité."],
  ],
  seeds: [
    ["Quand utiliser un référentiel ?", "Imaginez une petite liste stable qui associe un code à un libellé. dbt pourrait charger un fichier de référence depuis ce dossier. Aucun chargement de ce type n’est nécessaire dans ce projet."],
    ["Le bon chemin pour les magasins", "Les magasins font partie des six fichiers d’initialisation de PostgreSQL. Leurs modifications passent ensuite par Bronze puis Silver. Ajouter une deuxième liste ici créerait deux sources à comparer."],
  ],
  modeles: [
    ["Lire le plan de gauche à droite", "Les six sources alimentent six modèles techniques. Un modèle métier rassemble leurs informations dans Silver. Gold présente les données sous la forme d’une table de ventes et de sept tables de contexte."],
    ["Compter les modèles", "Le projet compte aussi cinq requêtes éphémères. Leur SQL est inséré dans d’autres requêtes. Voilà pourquoi le nombre de modèles du projet dépasse celui des tables visibles dans l’entrepôt."],
  ],
  metier: [
    ["La taille d’une ligne", "Dans obt_b, une ligne représente un article du ticket avec sa quantité. Le modèle lui ajoute les renseignements du client, du magasin, du produit, de l’employé et de la commande."],
    ["Conserver les cas incomplets", "Une jointure à gauche conserve la ligne d’achat même si une fiche liée manque. On peut alors repérer le renseignement vide au contrôle. Une disparition silencieuse de la ligne ferait baisser les ventes."],
    ["Le piège du total", "Additionnez 12,94 $, 19,90 $ et 9,16 $. Vous obtenez 42 $. Répéter le total du ticket à côté de chaque ligne puis l’additionner donnerait trois fois ce montant."],
  ],
  generic: [
    ["Trois contrôles réutilisables", "Le premier compare une valeur à un seuil. Le deuxième rapproche le montant de la quantité multipliée par le prix. Le troisième vérifie que la modification suit la création."],
    ["Un centime de tolérance", "Pour deux unités à 6,47 $, le montant attendu est 12,94 $. Une valeur de 12,97 $ s’écarte de trois centimes et échoue. Une valeur absente relève du test de présence."],
  ],
  tests: [
    ["Que renvoie un test ?", "La requête recherche les cas qui contredisent la règle. Une réponse vide est bon signe. Si elle retrouve un ticket, son numéro donne un point de départ pour comprendre le défaut."],
    ["Suivre les trois sélections", "Le projet déclare 106 tests sur Silver technique, 6 sur Silver métier et 41 sur Gold. Un rapprochement entre Gold et Silver est sélectionné au stade Gold. Pour connaître les résultats du dernier lot, ouvrez son journal."],
    ["Deux niveaux de gravité", "Un total incohérent ou un employé rattaché au mauvais magasin provoque une erreur. Une heure de vente en magasin inhabituelle ou un rôle inattendu peut produire un avertissement."],
    ["Où sont les autres tests ?", "Ce dossier garde les règles particulières et les tests réutilisables. De nombreux contrôles plus simples sont déclarés à côté des modèles, dans leurs fichiers YAML."],
  ],
  eph: [
    ["Cinq préparations discrètes", "Les requêtes préparent les commandes, les produits, les clients, les magasins et les employés. dbt intègre chacune à la requête qui enregistre son historique."],
    ["Pourquoi repartir de Silver ?", "Un produit qui n’a jamais été vendu peut déjà avoir changé de prix. En lisant la table des produits directement, on peut en conserver la trace même si aucune ligne de vente ne le mentionne."],
  ],
  snap: [
    ["Une fiche avec une période de validité", "Le fichier history_snapshots.yml organise cinq historiques. Lorsqu’un changement est observé, le système ferme la période de l’ancienne version et en ouvre une nouvelle. On appelle ce principe SCD de type 2."],
    ["Ce que le système peut savoir", "Un achat peut avoir été en attente puis payé entre deux passages. Le système connaît les états lus à ses passages. Il ne peut pas déduire les états intermédiaires qui lui ont échappé."],
  ],
  dim: [
    ["Les repères calculés", "Une table décrit les jours, une autre les 24 heures de la journée. La dimension de profil regroupe les combinaisons utilisées pour décrire la commande. Les clés du fait relient ces repères à chaque ligne."],
    ["Les quatre fiches courantes", "Les dimensions client, produit, magasin et employé retiennent les versions courantes. Consulter un ancien libellé demande de remonter à son historique. Pour le prix facturé, lisez la ligne du ticket."],
  ],
  gold: [
    ["Pourquoi une étoile ?", "Au centre, les faits portent les montants et les quantités. Tout autour, les dimensions donnent un sens à ces chiffres. Une sélection de mois, de province ou de produit limite les lignes qui participent au calcul."],
    ["Choisir le bon calcul", "Pour obtenir les ventes du mois, filtrez les dates puis additionnez les montants nets. Pour obtenir le nombre de paniers, comptez les numéros de commande distincts dans ce même ensemble."],
  ],
  fact: [
    ["Trois montants pour une ligne", "Le montant initial garde la valeur facturée. Le montant net mesure la contribution actuelle aux ventes. Le montant retourné isole ce qui a été rendu. Ces colonnes répondent à des questions différentes."],
    ["Lundi, après paiement", "La commande et ses lignes sont actives. Les trois montants nets des articles s’additionnent pour donner 42 $. Le montant retourné vaut encore zéro. La quantité de chaque ligne est déjà intégrée à son montant."],
    ["Mardi, après le retour", "Les trois lignes sont encore présentes. Leur montant initial cumulé reste de 42 $. Elles contribuent désormais pour zéro au net et pour 42 $ aux retours. Le jour de commande reste le lundi."],
    ["Et si la commande était annulée ?", "Un panier en attente ou annulé ne participe pas aux ventes nettes. Un montant net nul ne prouve donc pas un retour. Il faut aussi examiner le statut et la colonne des retours."],
  ],
  analyses: [
    ["Poser une question au modèle", "Une analyse permet de préparer une requête sans ajouter une table au rapport. Ici, on peut regrouper les lignes de Gold par numéro de commande et compter combien de lignes composent chaque panier."],
    ["Trouver un vrai doublon", "Un ticket peut apparaître trois fois parce qu’il contient trois lignes distinctes. Si le même identifiant de ligne revient deux fois, remontez aux jointures. Si les clés sont uniques, examinez plutôt le statut."],
  ],
  monitor: [
    ["Un diagnostic en trois questions", "La caisse écrit-elle encore des ventes ? Le lot horaire est-il terminé ? À quand remonte la dernière donnée publiée ? Ces trois questions séparent la disponibilité du magasin, le travail du pipeline et la fraîcheur du résultat."],
    ["Les compteurs et les messages", "Prometheus enregistre les valeurs au fil du temps. Loki rassemble les journaux. Grafana les montre sur une période commune. On peut ainsi passer d’une courbe anormale à l’événement qui l’explique."],
    ["L’ordre de l’enquête", "Commencez par une sonde, puis examinez les métriques et les alertes. Enfin, lisez le journal de la tâche concernée. La supervision s’observe ici en lecture seule."],
  ],
  sonde: [
    ["Cinq secondes pour répondre", "La configuration Blackbox envoie une requête aux adresses de santé des services. Une réponse HTTP de succès reçue à temps rend la sonde positive pour cette adresse."],
    ["Un test volontairement limité", "Imaginez que le serveur Airflow réponde alors que la tâche de copie a échoué. La sonde reste verte. Pour statuer sur le ticket, cherchez le résultat du dernier lot."],
  ],
  runtime: [
    ["Une adresse qui peut changer", "Order Pulse essaie le port 5050. Si ce port est occupé, il peut en utiliser un autre. Au démarrage, il inscrit sa cible dans un fichier JSON propre au poste."],
    ["La découverte automatique", "Prometheus relit ce fichier toutes les cinq secondes. Une absence de données peut donc venir d’une cible périmée. Vérifiez le port publié avant de conclure que la caisse est arrêtée."],
  ],
  exporteurs: [
    ["Un intermédiaire de lecture", "Un exporteur transforme des observations dispersées en séries de nombres faciles à collecter. Le dossier regroupe ce type de service. Son sous-dossier Walmart en contient l’implémentation."],
    ["Chaque mesure a une origine", "Le nombre de commandes vient de la source. La date de fin d’un traitement vient d’Airflow. Comparer ces mesures permet de situer un ralentissement entre deux étapes."],
  ],
  exporteur: [
    ["Le programme et son exécution", "Le fichier app.py réalise les lectures et publie les mesures. Le fichier de dépendances précise les bibliothèques requises. Le Dockerfile prépare le conteneur qui exécutera ce service."],
    ["Lire les familles de valeurs", "Les mesures de la source couvrent les commandes et les anomalies. Celles d’Airflow décrivent les exécutions. Le suivi facultatif de Gold donne des indications sur la dernière publication."],
    ["La durée du cache", "Une collecte peut récupérer une valeur déjà calculée. Si le cache de Gold dure quinze minutes, deux relevés séparés de trente secondes peuvent être identiques alors que le calcul avance."],
  ],
  prom: [
    ["Une courbe est une suite de relevés", "La configuration définit les cibles interrogées toutes les quinze secondes. Le générateur, l’exporteur et les services techniques fournissent des observations différentes. Les étiquettes permettent de distinguer leur origine."],
    ["Choisir le bon intervalle", "Un graphique sur cinq minutes peut masquer le dernier lot horaire. Élargissez la fenêtre pour voir le passage prévu à 11 h, son démarrage et le dernier succès connu."],
  ],
  session: [
    ["Séparer le signal de son envoi", "Prometheus évalue une règle. Alertmanager reçoit l’alerte et décide comment la regrouper et la transmettre. Une règle peut être visible sans qu’un message parte."],
    ["Fermer la caisse", "Si Order Pulse doit rester arrêté, déclarez cette situation avec le script de session. Cela évite de signaler une indisponibilité attendue. Les contrôles du reste de la plateforme gardent leur propre logique."],
  ],
  rules: [
    ["Trois familles d’alertes", "Quatre règles suivent le générateur, huit le pipeline et six la plateforme. Le nombre de règles ne dit pas combien de notifications sont envoyées. Deux règles restent visibles uniquement à l’écran."],
    ["Quand prévenir ?", "Supposons que la limite de retard soit franchie à 11 h 30. Si la règle exige dix minutes continues, une reprise à 11 h 35 peut éviter le déclenchement. Une persistance jusqu’à 11 h 40 mérite une alerte."],
    ["Interpréter le signal", "Une alerte attire l’attention sur une condition mesurée. Elle ne fournit pas à elle seule la cause du problème. Pour expliquer ce qui s’est passé, il faut lire les événements autour de cette heure."],
  ],
  alloy: [
    ["Le trajet des nombres", "Alloy reçoit des mesures émises par Airflow et les achemine vers Prometheus. Une durée d’exécution peut ainsi être comparée aux durées des autres lots."],
    ["Le trajet du texte", "Alloy lit aussi les messages des conteneurs et la sortie des tâches Airflow, puis leur associe des étiquettes. Le service Loki reçoit ces journaux. Le nom de la tâche aide à retrouver la bonne exécution parmi de nombreuses lignes."],
  ],
  loki: [
    ["Reconstituer une tentative", "Dans Grafana, sélectionnez Loki, le service concerné et l’intervalle du lot. Lisez les messages avant et après l’erreur. Une nouvelle tentative peut avoir réussi quelques minutes plus tard."],
    ["Une mémoire limitée", "La configuration conserve les journaux sept jours sur un volume local. Au-delà, une absence de message ne permet plus de déduire le résultat. Il faut consulter une autre trace disponible."],
  ],
  provision: [
    ["Ce qui apparaît au démarrage", "Grafana lit les configurations fournies avec le projet. Une partie indique les connexions aux données. Une autre indique où charger les tableaux de bord."],
    ["Un écran vide ou absent ?", "Un tableau absent oriente vers le chargement des fichiers. Un tableau présent avec des courbes vides invite à vérifier les sources, la période et les requêtes. Chaque cas mène à un dossier différent."],
  ],
  provider: [
    ["Du dépôt au conteneur", "Le fournisseur lit les fichiers de tableaux de bord à l’emplacement monté dans Grafana. Docker relie ce chemin interne au dossier dashboards du projet."],
    ["Distinguer les deux rythmes", "Le fournisseur relit les définitions toutes les trente secondes. Cette fréquence concerne la disposition des écrans. Les mesures ont leur propre cadence de collecte."],
  ],
  datasources: [
    ["Choisir une connexion", "Le fichier datasources.yml donne à chaque source un identifiant stable. Le panneau qui trace une durée appelle Prometheus. Celui qui présente les messages interroge Loki."],
    ["Qui ouvre la connexion ?", "C’est le service Grafana qui utilise les noms internes du réseau Docker. Un nom valide depuis le conteneur peut être inconnu du navigateur installé sur le poste."],
  ],
  grafana: [
    ["Retrouver la même matinée", "Placez tous les tableaux sur le mardi, autour du passage de 11 h. Conservez cette fenêtre pendant le diagnostic. Vous pourrez rapprocher la santé du service, le démarrage du lot et son résultat."],
    ["Les deux dossiers à reconnaître", "Les fichiers JSON décrivent les panneaux. Les fichiers de configuration les chargent et les relient aux données. Ce découpage permet de distinguer un problème de présentation d’un problème de collecte."],
  ],
  dash: [
    ["La plateforme et la caisse", "La vue d’ensemble vérifie la disponibilité des services. L’écran du générateur suit les écritures dans PostgreSQL. Ensemble, ils disent si le magasin fonctionne et si des commandes arrivent."],
    ["Le pipeline et la qualité", "Le tableau Airflow situe le dernier succès et sa durée. Le tableau de fraîcheur et de qualité complète cette vérification avec les signaux disponibles sur les données."],
    ["Notre scénario", "Le traitement du mardi a abouti. Pour trouver les 42 $, quittons l’écran technique et regardons le calcul des ventes. Le jour choisi pour ce calcul est décisif."],
  ],
  power: [
    ["Du réseau au magasin", "Ouvrez Ventes et relevez le chiffre d’affaires net. Passez à Écarts pour séparer l’effet du nombre de commandes de celui du panier moyen."],
    ["Une décision à prendre", "Dans Alertes, choisissez un magasin. Vérifiez si la baisse des ventes ou les retours expliquent son classement."],
  ],
  claude: [
    ["Des consignes pour conserver la cohérence", "Le dossier de travail de Claude rassemble les compétences propres au rapport. Elles décrivent les choix à respecter quand on construit ou relit une page."],
    ["Le lien avec la donnée", "Une consigne peut préciser qu’un montant doit être net. La mesure du modèle réalise ce calcul. Pour expliquer la baisse du lundi, il faut pouvoir retrouver les deux."],
  ],
  skills: [
    ["La construction et la mesure", "La mission Power BI fixe le parcours général. La compétence consacrée aux indicateurs précise les montants, les populations et les formules à utiliser."],
    ["Le dessin et la vérification", "La compétence de conception fournit le thème et la place des visuels. Celle de contrôle propose une comparaison indépendante. Une carte lisible et une mesure vérifiée sont deux critères complémentaires."],
  ],
  mission: [
    ["Partir de la décision", "Le fichier de mission guide la construction depuis le modèle disponible jusqu’aux écrans à livrer. Une question simple aide à juger la page Ventes. Que doit vérifier un responsable après une baisse ?"],
    ["Choisir la suite", "La première carte donne le niveau du chiffre d’affaires. Le lecteur doit ensuite pouvoir retrouver la période, le canal et la page qui explique l’écart. Le plan de lecture précède le choix des couleurs."],
  ],
  kpi: [
    ["Le dénominateur change le résultat", "Imaginons deux commandes de 42 $ et de 18 $. Si elles sont payées, le panier moyen vaut 30 $. Après le retour de la première, la seule commande encore payée vaut 18 $."],
    ["Le mauvais calcul", "Diviser les 18 $ restants par les deux commandes passées donnerait 9 $. Ce chiffre répond à une autre question. Le panier moyen des commandes payées utilise uniquement les commandes qui satisfont cette définition."],
  ],
  calculs: [
    ["Relier une formule au modèle", "Les mesures DAX utilisent les colonnes du modèle dans le contexte choisi par le lecteur. Une somme de ventes nettes suit les filtres de date et de magasin. Le nombre de tickets demande un décompte distinct."],
    ["Contrôle mental", "Le retour complet ramène le net de Camille à zéro. En retranchant encore 42 $ du net, on afficherait moins 42 $. Les montants retournés sont présentés séparément pour expliquer la variation."],
  ],
  design: [
    ["Du regard au calcul", "Le plan des pages place les indicateurs prioritaires là où commence la lecture. Les fonds et le thème reprennent les mêmes repères pour que le lecteur puisse comparer les écrans."],
    ["Une couleur ne suffit pas", "Un badge jaune aide à localiser la sélection. Une étiquette de période et une unité restent nécessaires pour comprendre la valeur. Les nombres doivent demeurer lisibles même sur une capture."],
  ],
  pages: [
    ["Six questions depuis l’accueil", "Ventes donne la tendance. Écarts la décompose. Magasins localise les changements. Produits et Clients et horaires détaillent la composition des ventes."],
    ["Décider où regarder", "Alertes classe les magasins selon la baisse des ventes et le taux de retour. Vérifiez le motif avant de tirer une conclusion."],
  ],
  originaux: [
    ["La source du dessin", "Les originaux SVG permettent de modifier les formes, les légendes fixes et les espacements. Les versions PNG sont des rendus prêts à être posés sur le canevas. Le thème JSON définit les styles partagés."],
    ["Ce qui doit rester vivant", "Une somme de ventes ne doit jamais être inscrite définitivement sur le décor. Une valeur dynamique appartient à une carte reliée au modèle. Elle peut alors changer avec la période."],
  ],
  rapport: [
    ["Le ticket et le rapport", "Les ventes brutes et les retours peuvent évoluer ensemble. Sur le ticket témoin, 42 dollars encaissés puis intégralement retournés donnent un montant net nul."],
    ["Le rôle du filtre", "Pour vérifier le chiffre à l’écran, comparez les mêmes dates, la même province et le même canal dans le modèle et dans la page."],
  ],
  controle: [
    ["Préparer un contrôle reproductible", "Définissez une période, un canal et une province. Notez aussi la version du rapport et la date d’actualisation. Deux calculs sur des données différentes peuvent chacun être justes et se contredire à l’écran."],
    ["Chercher le premier écart", "Comparez le total exact, puis les commandes distinctes et les montants retournés. Si le nombre de lignes varie, examinez d’abord les filtres et les relations qui les sélectionnent."],
  ],
  temoin: [
    ["Un calcul indépendant", "La requête témoin calcule les valeurs attendues à partir des données filtrées. Pour Camille, additionnez les trois lignes nettes et dénombrez les numéros de commande différents."],
    ["Comparer avant d’arrondir", "Un affichage en milliers peut cacher plusieurs dollars de différence. Conservez les valeurs complètes pendant le contrôle. L’arrondi vient après la comparaison."],
  ],
  mesures: [
    ["Trois fichiers, trois rôles", "Le premier fichier calcule les ventes, les commandes, le panier et les retours. Le deuxième écrit les comparaisons et les phrases des pages. Le troisième porte les seuils et les statuts des alertes."],
    ["Une formule par chiffre", "Le montant net de Ventes, d’Écarts et de Magasins vient de la même mesure. Corriger la formule une fois suffit à corriger chaque page qui l’utilise."],
  ],
  pbip: [
    ["Le point d’entrée", "Le fichier PBIP ouvre le projet de travail dans Power BI Desktop. La partie Report décrit les pages, leurs éléments et les signets. La partie SemanticModel porte les tables, les relations et les mesures."],
    ["Qui voit ce magasin ?", "Dans Power BI Desktop, le modèle filtre la liste des magasins selon le rôle et le compte. Sur un périmètre local, retirer un filtre visible ne doit pas faire apparaître les autres magasins."],
    ["Où chercher une erreur ?", "Si le titre indique des ventes brutes alors que la mesure calcule le net, vérifiez le visuel. Si le calcul lui-même déduit deux fois les retours, remontez à la mesure du modèle."],
  ],
  decors: [
    ["Du dessin au fond de page", "Les illustrations modifiables et les rendus du décor définissent les espaces pour les chiffres et la comparaison. Les visuels natifs remplissent ensuite ces espaces avec les données de la sélection."],
    ["Le contrôle de lisibilité", "Essayez mentalement un petit montant puis un montant à sept chiffres. L’unité, le signe et le libellé de période doivent rester visibles dans les deux cas. Le cadre doit accepter cette variation."],
  ],
  atelier: [
    ["Un magasin fait de formes", "Le dessin de la ville et la façade du supercentre sont composés de formes vectorielles. Un autre fichier fournit les icônes et les flèches. Une même illustration peut ainsi servir à plusieurs écrans."],
    ["Deux formats pour un décor", "Le générateur assemble les formes, crée le dessin SVG puis enregistre une image PNG en haute résolution. Une fois posé dans Power BI, ce fond laisse les cartes et les graphiques afficher les résultats."],
  ],
  alertes: [
    ["Choisir un magasin", "Les seuils initiaux signalent quatre magasins dont le chiffre d’affaires recule de plus de 30 %. Cinq autres sont à surveiller. Pour chacun, vérifiez aussi le taux de retour."],
    ["Séparer volume et panier", "À Québec Lebourgneuf, le recul atteint 4 748 dollars. La baisse du panier moyen en explique près de 3 519. L’effet du nombre de commandes représente le reste."],
    ["Comparer les périmètres", "Le rapport web permet de choisir une province. Dans la copie privée du rapport, la sécurité au niveau des lignes limite les magasins accessibles. Pour vérifier la différence, effacez les filtres sous le rôle du magasin. Laval doit rester invisible."],
  ],
  site: [
    ["Emporter les résultats", "Le programme d’export lit des totaux dans Power BI. Lors du traitement des exports, l’assemblage attend 210 combinaisons pour le réseau et 75 pour les fiches magasin. Le navigateur peut donc afficher 285 sélections sans se connecter à l’entrepôt."],
    ["Rendre le fichier autonome", "Le gabarit de la page reçoit les styles, les dessins, le programme des interactions et les résultats exportés. Le rapport web tient alors dans un seul fichier HTML."],
    ["Une limite importante", "Une commande retournée après l’export ne peut pas modifier cette copie toute seule. Avant de comparer le site avec le rapport ouvert sur le poste, vérifiez la date des données et les filtres choisis."],
  ],
  rendus: [
    ["Une vue du réseau, puis un magasin", "Repérez la ligne de Trois-Rivières. Sa fiche reprend le chiffre du tableau et permet de contrôler la cohérence du détail."],
    ["Lire une alerte", "Dans la galerie, passez de la liste des magasins à la règle de classement. Le motif explique quelle mesure vérifier."],
  ],
  fixtures: [
    ["Construire une référence", "La petite boutique de test produit les données nécessaires aux scénarios. Les exemples restent séparés des commandes du projet."],
    ["Isoler la différence", "Pour expliquer une anomalie, comparez la version correcte et celle qui comporte le défaut préparé. Garder toutes les autres valeurs constantes permet d’identifier la règle réellement sollicitée."],
  ],
  locaux: [
    ["Quand le total cache deux erreurs", "Dans le film, un dollar passe d’une ligne à l’autre. Le test automatique échange les montants des deux premières lignes. Dans les deux cas, le total reste à 42 $. Quelle vérification permet de faire la différence ?"],
    ["Comparer chaque ligne à son original", "La première ligne vaut 12,94 $ et la deuxième 19,90 $. Le contrôle compare les montants de chaque ligne entre Silver et Gold. Le test réussit seulement si la règle signale les deux lignes attendues."],
  ],
  scripts: [
    ["Quel terminal est ouvert ?", "Quand tout est fermé, le mode local suffit pour rejouer le ticket. Le mode Plateforme contrôle aussi les services du premier terminal. Avec les deux terminaux ouverts, le mode Session vérifie en plus qu’Order Pulse répond."],
    ["Fermer la caisse sans fausse alerte", "Si vous aviez demandé de surveiller la caisse, libérez cette attente avant de la fermer. Suspendre les e-mails laisse la caisse sous surveillance. Ce réglage est indépendant des alertes commerciales du rapport."],
  ],
  docs: [
    ["Trouver la bonne explication", "Pour une question de statut, ouvrez les règles métier. Pour comprendre une jointure, consultez le modèle de données. Pour retrouver les services impliqués, partez du guide d’architecture."],
    ["Choisir la bonne preuve", "Le guide de supervision indique les signaux à regarder. Le guide d’exploitation décrit les démarches en cas d’incident. Le guide Power BI relie les mesures aux analyses visibles dans le rapport."],
    ["Comment le récit est fabriqué", "Le plan relie les dossiers, le récit les place dans l’ordre et les séquences expliquent les mécanismes. Le programme de mise à jour rassemble ces éléments dans les README et les deux lecteurs hors ligne."],
  ],
  accueil: [
    ["Les huit panneaux du magasin", "Les panneaux de la racine ouvrent des sujets techniques. Ils permettent d’aller directement à la copie, au contrôle ou au rapport. Les chapitres du film suivent plutôt la chronologie de Camille."],
    ["Choisir la bonne illustration", "La coupe du magasin situe les outils. La carte des tâches décrit une livraison. La vie de la commande suit les montants et le statut. Chaque dessin répond à une question différente."],
  ],
  images: [
    ["Une carte pour chaque échelle", "L’architecture montre les services. Le schéma Airflow montre les tâches. Le dessin des dépendances de dbt relie les tables. L’étoile montre comment les faits rencontrent leurs dimensions."],
    ["Une capture ou un dessin ?", "Une capture représente un état de l’interface à un instant donné. Un schéma explique le mécanisme. Les fichiers SVG gardent les formes et les animations. Les images PNG facilitent la consultation d’un état fixe."],
  ],
  dessins: [
    ["Du bandeau au fichier", "Chaque guide commence par un dessin de trois étapes. Dans le dossier des illustrations, les schémas détaillés permettent de retrouver les composants techniques derrière ces étapes."],
    ["Lire le schéma des ventes", "Cherchez d’abord l’identifiant de ligne, puis le numéro de commande. Repérez ensuite les trois montants. Les colonnes expliquent comment le chiffre net change sans que la ligne disparaisse."],
  ],
  pfe: [
    ["Trois lecteurs pour une histoire", "Un visiteur souhaite comprendre le trajet d’un achat. Un évaluateur demande comment les montants ont été contrôlés. Une personne chargée de reproduire le travail doit retrouver les sources."],
    ["À chacun sa porte d’entrée", "La présentation raconte les décisions. Le mémoire décrit les mécanismes. Le dossier d’audit rassemble les vérifications et les limites. La version de remise les réunit."],
  ],
  memoire: [
    ["Le document principal", "Le fichier main.tex assemble les pages d’ouverture, les chapitres et les annexes. Les métadonnées identifient le document et la bibliographie rassemble les références. Le PDF est le résultat à lire."],
    ["Vérifier une explication", "Partez de l’affirmation dans le texte. Consultez la figure associée pour suivre le trajet de la donnée. Revenez au dictionnaire en annexe pour vérifier la colonne réellement utilisée."],
  ],
  ouverture: [
    ["Présenter le problème simplement", "La couverture identifie le projet. Le résumé explique pourquoi le montant du lundi peut changer. Les remerciements situent les contributions. Le glossaire permet au lecteur de retrouver une abréviation."],
    ["Une première définition", "Un indicateur de performance est une valeur choisie pour suivre un objectif. Ici, les ventes nettes mesurent la contribution des commandes retenues. On peut maintenant utiliser ce terme dans le mémoire."],
  ],
  chapitres: [
    ["Du besoin à la conception", "Les sections 00 à 03 posent le problème, décrivent le contexte, passent en revue les outils puis exposent la conception. Elles justifient notamment la séparation entre la caisse et l’entrepôt."],
    ["De la vente au tableau de bord", "Les sections 04 à 07 suivent la génération, la copie, les transformations puis la restitution et la supervision. C’est le chemin qui relie la saisie de Camille au montant du lundi."],
    ["Le moment de vérifier", "Les sections 08 et 09 traitent de la validation, des résultats et de la conclusion. Une règle de calcul peut être expliquée par un exemple. Un résultat mesuré exige une trace vérifiable."],
  ],
  figures: [
    ["Les dessins du parcours", "Les figures de l’architecture et du déploiement situent les composants. Celles des horloges et des repères de reprise montrent ce qui change entre deux livraisons. L’étoile décrit les liens utiles au rapport."],
    ["Lire un graphique de résultat", "Identifiez la population, la période et l’unité de l’axe avant de comparer des barres. Une durée par tâche et une durée par exécution ne mesurent pas le même phénomène."],
  ],
  annexes: [
    ["Du vocabulaire au contrôle", "La première annexe décrit les champs. La deuxième rassemble les tests et les alertes. La troisième traite de l’exploitation. Ensemble, elles relient une mesure à une règle puis à une action de diagnostic."],
    ["Un exemple de vérification", "Pour un chiffre net inattendu, cherchez sa définition, vérifiez la cohérence des totaux et retrouvez le dernier traitement. Les trois annexes permettent de suivre ce raisonnement sans deviner le nom des colonnes."],
  ],
  styles: [
    ["Deux niveaux de mise en page", "Le style commun définit des repères que l’on retrouve dans plusieurs documents. Le style du rapport précise les conventions du mémoire, notamment la présentation de ses pages."],
    ["Préserver la signification", "Le lecteur doit reconnaître la même étape entre une figure du mémoire et sa projection. Réservez les changements propres à la lecture sur papier au style du rapport."],
  ],
  audit: [
    ["Une question du jury", "Où trouver les 42 dollars après un retour intégral ? Vérifiez la commande, les trois lignes et les montants brut et net dans la recette."],
    ["Ce que prouve une capture", "Une capture démontre un état de l’écran. Une comparaison entre plusieurs identités montre comment le périmètre change avec le rôle."],
  ],
  remise: [
    ["Les trois dossiers de la remise", "Rapport contient le mémoire et ses sources. Presentation réunit le support oral, les visuels et les notes. Audit conserve les éléments de vérification. On peut donc présenter une conclusion puis retrouver sa justification."],
    ["Dernière relecture", "Vérifiez que les métadonnées, les périodes, les légendes et les valeurs concordent dans les documents finaux. Les instructions de compilation du guide indiquent comment reproduire les PDF depuis leurs sources."],
  ],
  beamer: [
    ["Une charte pour la salle", "Le thème Beamer organise les titres et la composition des diapositives. Le style commun conserve les repères partagés avec le mémoire. Un spectateur doit retrouver visuellement le trajet du ticket."],
    ["Le test du dernier rang", "Sur la diapositive qui porte l’énigme, vérifiez que les jours et les montants restent lisibles à distance. Le détail de la formule pourra attendre la question du jury."],
  ],
  projection: [
    ["Deux durées à distinguer", "Un graphique compare les exécutions entières. Un autre décompose le temps par tâche. Pour expliquer une livraison longue, repérez le passage concerné puis cherchez l’étape qui a consommé du temps."],
    ["L’heure du magasin", "Le graphique des heures décrit les achats. La capture d’Order Pulse rappelle où ils apparaissent. Cette heure métier est différente de la durée du traitement informatique."],
  ],
  slides: [
    ["Les trois premiers temps", "L’ouverture pose l’énigme. La solution situe la caisse et l’entrepôt. La partie sur le pipeline explique quand le changement est copié. Le public connaît maintenant les deux horloges."],
    ["Du modèle au bilan", "Les sections suivantes exposent les montants, les contrôles et le bilan. Une dernière série de diapositives reste disponible pour les questions. Elle permet de présenter une preuve sans interrompre le récit principal."],
  ],
  oral: [
    ["Quand le jury demande la preuve", "Les notes orales donnent le fil de la réponse. La présentation montre les étapes. Le mémoire et les fichiers techniques permettent de vérifier le détail. Revenons au ticket une dernière fois."],
    ["Les trois réponses", "Combien de tickets restent dans l’historique ? Un. Combien rapporte encore celui de Camille ? Zéro dollar net. Combien a été retourné ? Les 42 $ du panier entier."],
    ["Pourquoi le lundi a changé", "Le système a appris le retour le mardi. La commande reste datée du lundi et son statut change. Le rapport recalcule sa contribution le jour de l’achat. Voici la réponse à la question du début."],
  ],
};
