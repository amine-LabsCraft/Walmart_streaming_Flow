# Notes orales de soutenance

Durée visée : **20 minutes**, démonstration comprise. Les durées indiquées totalisent 19 min 15 s, pour garder une marge. Si le temps imparti est de 15 minutes, voir la fin du document.

La présentation compte 22 diapositives, puis cinq de secours.

Conseil général : ne pas lire la diapositive. Dire l'idée du titre, montrer un seul élément, puis passer à la suite.

## Avant la soutenance

1. Compléter `metadata.tex` (encadrement, jury, date) et recompiler.
2. Démarrer Docker Desktop et la plateforme au moins une heure avant.
3. Lancer Order Pulse, noter le numéro d'une commande **en ligne** en attente.
4. Déclencher le DAG `orchestrate` environ 20 minutes avant de parler : il dure environ 11 minutes.
5. Préparer deux requêtes : la commande dans PostgreSQL, la même dans `fact_orders`.
6. Désactiver la mise en veille du poste.
7. Plan de repli : si le réseau ou Databricks ne répond pas, commenter la commande 10150 (diapositive 19), dont le parcours est documenté.
8. Ouvrir le rapport Power BI à sept pages. Ne pas l'actualiser pendant une exécution du DAG.

---

## 1. Titre (30 s)

> Bonjour. Nous vous présentons Walmart Streaming Flow, une plateforme qui simule les ventes d'un réseau de supercentres et les transforme en modèle décisionnel.

Préciser tout de suite : projet pédagogique, sans lien avec Walmart, données synthétiques.

**Transition :** commençons par ce qui rend ce domaine intéressant.

## 2. Contexte métier (30 s)

- Les quatre cartes sont quatre difficultés techniques déguisées en métier : charge irrégulière, atomicité, mises à jour, historisation.
- Donner un seul exemple : une commande en ligne est d'abord en attente, puis payée, parfois retournée une semaine plus tard.

**Transition :** ces propriétés posent une question simple à formuler.

## 3. Problématique (40 s)

- Lire la question lentement. Insister sur *en continu* et sur *rejouable*.
- Chaque risque de gauche correspond à une garantie de droite.

**Transition :** j'en ai tiré quatre objectifs.

## 4. Objectifs (30 s)

- Chaque objectif a une preuve : c'est le fil de la présentation.
- Assumer le hors-périmètre : pas de temps réel analytique.

**Transition :** la première décision concerne le temps.

## 5. Deux horloges (50 s)

- En haut, une commande toutes les dix secondes par défaut. En bas, un traitement par heure.
- Les deux n'ont aucun lien : un clic dans l'interface ne déclenche pas Airflow.
- Délai maximal : presque une heure d'attente plus environ 11 minutes, soit environ 70 minutes.

**À défendre :** « Pourquoi streaming, alors ? » La génération est un flux d'événements ; l'analyse est en micro-lots. Je préfère le dire que de laisser croire à du temps réel.

**Transition :** voyons où tournent ces deux horloges.

## 6. Architecture globale (1 min)

- Suivre les flèches : Order Pulse, PostgreSQL, Airflow, puis Bronze, Silver, Gold.
- Insister sur le sens : la base n'écoute que sur `127.0.0.1`, Databricks ne peut pas venir la lire, donc Airflow pousse.
- La flèche vers Power BI est en pointillés : l'import se fait à la main, après une exécution réussie.

**Transition :** pourquoi ces outils ?

## 7. Choix technologiques (40 s)

- Commenter deux lignes seulement, par exemple Databricks et Airflow.
- Reconnaître le coût : Airflow est lourd pour un seul DAG.

**À défendre :** Kafka ajouterait une infrastructure permanente pour un consommateur qui lit une fois par heure.

**Transition :** entrons dans la chaîne par la source.

## 8. Génération (1 min)

- Tout se passe dans une transaction. Si la dernière ligne échoue, la commande entière est annulée.
- Le verrou consultatif évite que deux générateurs calculent le même numéro.
- Le cycle de vie produit des `UPDATE` : sans lui, le pipeline ne serait testé que sur des ajouts.

**Précision :** les pourcentages 95 et 5 sont ceux des commandes en ligne arrivées à trois minutes d'attente.

**Transition :** ces changements doivent maintenant sortir de PostgreSQL.

## 9. Ingestion incrémentale (1 min 30) — diapositive technique clé

- Le numéro de version est attribué **avant** la validation de la transaction.
- Exemple : A reçoit 100 à 104, B reçoit 105 à 108. B valide en premier, le pipeline lit et place son repère à 108. Quand A valide, ses lignes sont sous le repère : elles seraient perdues.
- Solution : relire les 1 000 dernières versions. `MERGE` rend cette relecture sans effet.
- Le repère est relu dans Bronze : aucun état externe à synchroniser.

**Transition :** qui déclenche tout cela ?

## 10. Orchestration (45 s)

- Vert : contrôles. Jaune : publication.
- `catchup` est désactivé, car une seule exécution reprend tout le retard.
- Les limites de temps viennent d'un incident réel : le poste s'était mis en veille.

**Transition :** que devient la donnée à chaque étape ?

## 11. Médaillon (30 s)

- Un verbe par couche : copier, contrôler, rapprocher, expliquer.
- Les versions passées vivent dans un schéma séparé.

**Transition :** ces couches sont construites par dbt.

## 12. dbt (45 s)

- Deux branches : en haut les référentiels historisés, en bas les ventes.
- Silver technique est incrémental ; le reste est reconstruit parce que le volume est faible et que le résultat est plus sûr.
- Jointures externes : on préfère une ligne visible avec une clé nulle, rejetée par un test.

**Transition :** le résultat est une étoile.

## 13. Modèle en étoile (1 min)

- Donner le grain en une phrase : une ligne est un produit dans une commande.
- `dim_order_profile` est une *junk dimension* : cinq paiements fois quatre statuts. Le canal s'en déduit.
- Le revenu est calculé une seule fois, dans dbt.

**À défendre :** pourquoi pas de jointure SCD2 ? Voir la diapositive 26.

**Transition :** encore faut-il pouvoir faire confiance à ces lignes.

## 14. Qualité (1 min)

- Deux barrières bloquent, la troisième signale. Le dire avant que le jury ne le demande.
- 153 tests déclarés : 106, puis 6, puis 41. Chacun est lancé une seule fois.
- Le 28 décembre, les 153 tests ont réussi sur Databricks, sans avertissement.
- Pourquoi ces deux tests : en retirant une commande entière d'une copie de Gold, tous les anciens contrôles restaient au vert.

**Transition :** et si la chaîne elle-même s'arrête ?

## 15. Monitoring (50 s)

- Partir des trois questions, pas des outils.
- Une plateforme éteinte ou une génération suspendue ne déclenche rien : ce sont des situations normales.
- Un message à l'ouverture de l'incident, un autre au retour à la normale, pour un seul destinataire.
- Les 28 panneaux et les 18 règles ont été contrôlés le 28 décembre, pendant une vente réelle.
- Limite : l'envoi a été essayé avec une boîte aux lettres locale, jamais avec un vrai serveur. Si le poste est éteint, personne n'est prévenu.

**Transition :** et pour celui qui lit les chiffres ?

## 16. Power BI (1 min)

- Suivre l'ordre des pages : Accueil, Ventes, Écarts, Magasins, Produits, Clients et horaires. La septième, Alertes, occupe la diapositive suivante.
- Le chiffre d'affaires net recule de 2 242 $ : 1 362 $ viennent du nombre de commandes, 880 $ du panier moyen. La somme est exacte.
- Expliquer le panier moyen : diviser par les commandes payées, pas par les lignes.
- Montrer la date de l’import sur la page d’accueil. Le pipeline passe toutes les heures quand il est allumé, le rapport ne change qu'après une actualisation manuelle.

Si le temps le permet, ouvrir le rapport plutôt que de commenter les vignettes. Le scénario détaillé se trouve dans [la fiche de démonstration](../../../../powerbi/rapport/alertes/demonstration.md).

**À ne pas confondre :** ces montants sont mesurés dans le rapport. Le ticket de 42 $ de la documentation est un exemple inventé, absent de ces pages.

**Transition :** reste à savoir quel magasin regarder en premier.

## 17. Alertes et accès (50 s)

- Neuf magasins sur vingt-cinq dépassent un seuil, dont quatre critiques. Québec Lebourgneuf arrive en tête : 4 748 $ de moins, soit 58,8 %.
- La page sépare ce que les ventes montrent de ce qu'il reste à vérifier. Elle n'invente aucune cause.
- Le même fichier montre 25, 7 ou 1 magasin selon le rôle.

**À dire clairement :** les accès ont été simulés dans Power BI Desktop. Rien n'est publié, et une copie du fichier donne accès à tout le modèle.

**Transition :** passons à la pratique.

## 18. Démonstration (3 min)

1. Order Pulse : démarrer, montrer une commande et ses lignes.
2. PostgreSQL : retrouver la commande préparée avant la soutenance.
3. Airflow : montrer l'exécution terminée, les dix tâches.
4. Databricks : retrouver la commande dans `fact_orders`, avec le même nombre de lignes et le même total.
5. Power BI : actualiser le rapport, puis ouvrir les ventes récentes. La commande et son montant s'ajoutent aux cartes.

Ne jamais attendre la fin d'un DAG devant le jury.

## 19. Résultats (1 min)

- 10,9 minutes : médiane de quatorze exécutions sans reprise, de 10,0 à 14,5.
- « 153 sur 153 » : contrôles dbt du lot du 28 décembre, sur l'entrepôt réel.
- « 0,00 $ » : les cartes attendues avaient été calculées dans PostgreSQL avant l'actualisation.
- 999 lignes : lecture de recouvrement du lot témoin, générateur arrêté. Il n'y avait aucune nouveauté.
- Commande 10150 : la suivre de gauche à droite, 13 min 12 s de la caisse au rapport.
- Au même moment, un client s'est inscrit sans rien acheter. Il compte parmi les inscrits, pas parmi les acheteurs.

**Si l'on demande un changement de statut :** le même lot a aussi copié la commande 10148, en attente depuis octobre. Son paiement ajoute 71,92 $ quand la période commence au 12 octobre.

## 20. Limites et perspectives (45 s)

- Choisir deux lignes : publication en deux temps et envoi des e-mails.
- Publier en deux temps signifie construire Gold dans un schéma de travail, le tester, puis copier les huit tables. Une version refusée n'atteint jamais le schéma lu par Power BI.
- Préciser que les tables sont remplacées l'une après l'autre : ne pas parler d'échange instantané.

## 21. Conclusion (40 s)

> La fiabilité ne vient pas d'un outil, mais de garanties qui se complètent : la source écrit tout ou rien, l'ingestion relit sans doublon, dbt contrôle avant de construire, l'étoile donne un sens stable aux chiffres.

Terminer sur la précision des mots, puis s'arrêter.

## 22. Questions

Remercier. Laisser cette diapositive affichée, puis utiliser les diapositives de secours 23 à 27.

---

## Questions probables du jury

| Question | Réponse courte |
|---|---|
| Pourquoi ne pas traiter en temps réel ? | Aucun besoin simulé ne réagit en moins d'une heure. Le micro-lot est plus simple à rejouer et coûte moins. |
| Que se passe-t-il si le DAG est lancé deux fois ? | `max_active_runs=1` met le second en attente. Même relancé, `MERGE` sur la clé ne crée pas de doublon. |
| Et si une ligne est supprimée dans PostgreSQL ? | Elle reste dans l'entrepôt : limite de la capture par requête. Il faudrait lire le journal de transactions. |
| Et si plus de 1 000 versions sont attribuées pendant une transaction lente ? | La ligne pourrait être perdue. Les transactions durent quelques millisecondes ; à débit élevé, il faudrait revoir la fenêtre. |
| Pourquoi 1 000 ? | Marge confortable : à une commande par dix secondes et moins de cinq versions par commande, cela représente plus de trente minutes d'activité. |
| Pourquoi les clés étrangères ne sont-elles pas déclarées ? | Choix hérité du jeu initial. Une seule existe, `NOT VALID`. Les relations sont contrôlées par les tests `relationships`. À améliorer. |
| Pourquoi reconstruire Gold chaque heure ? | Environ 30 000 lignes : quelques dizaines de secondes. L'incrémental serait plus rapide mais plus risqué à ce volume. |
| Pourquoi les tests sont-ils si longs ? | dbt utilise un seul fil ; chaque test est une requête distante. Voir la diapositive 23. |
| Les tests Gold arrivent trop tard ? | Oui, dans la version active. La publication en deux temps corrige ce point ; elle réussit ses essais locaux, mais n'a pas encore été répétée sur Databricks. |
| Pourquoi un snapshot si Gold ne s'en sert pas ? | Gold lit sa version courante. L'historique sert aux analyses dédiées, comme la durée en attente ou l'évolution d'un prix. |
| Comment avez-vous validé ? | Journaux Airflow, requêtes indépendantes de dbt, puis une vente réelle suivie de la caisse à Power BI. Des tests locaux rejouent les pannes sur des données inventées, voir la diapositive 27. Pas de test de charge sur Databricks. |
| Comment savez-vous que vos tests servent à quelque chose ? | 84 défauts ont été introduits un par un dans des copies du projet. Deux avaient d'abord échappé aux tests, qui ont été renforcés. Tous sont maintenant détectés. |
| Un responsable peut-il voir les autres magasins ? | Pas avec son rôle, simulé dans Power BI Desktop. En revanche, l'auteur du fichier voit tout, et les listes de clients et d'employés ne sont pas filtrées. |
| Le rapport est-il à jour ? | Il montre la dernière copie importée, celle du 28 décembre 2026 à 10 h 43 UTC. Entre le 18 octobre et la vente de ce jour-là, aucune commande n'avait été générée. |
| Les données sont-elles réalistes ? | Elles suivent des règles plausibles que nous avons choisies. Elles valident la chaîne, pas un marché. |
| Où sont les secrets ? | Dans des fichiers locaux exclus du dépôt. Seuls des exemples sans valeur réelle sont versionnés. |
| Combien cela coûte-t-il ? | Le coût Databricks n'a pas été mesuré. Il dépend du nombre d'heures actives du SQL Warehouse. |

## Diapositives de secours

- **23 Durée des tâches** : les quatre tâches de contrôle totalisent 361 s sur 637 s, soit 57 %.
- **24 Stabilité** : dix-neuf exécutions, un échec avant l'ajout des reprises, quatre interruptions absorbées. Le 28 décembre, entre 7 h et 14 h UTC, deux exécutions sur neuf ont été coupées par la veille du portable.
- **25 Réalisme** : pointes de midi et de 18 h, aucune vente en magasin hors horaires.
- **26 Historisation** : 15 978 lignes sans version client valide à la date de vente.
- **27 Essais locaux** : six situations reproduites avant et après correction, sur des données inventées.

## Version de 15 minutes

Passer rapidement sur les diapositives 2, 7, 11 et 15 (20 s chacune) et limiter la démonstration à deux minutes.
