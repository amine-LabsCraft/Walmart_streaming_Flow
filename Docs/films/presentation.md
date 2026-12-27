# De la caisse aux alertes

[Accueil du dépôt](../../README.md) · [Voir la présentation](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/presentation.mp4) · [Sous-titres français](presentation.vtt) · [Autres films](README.md)

Un ticket de 42 $ disparaît des ventes nettes alors que la commande existe toujours. Pour comprendre pourquoi, suivez son numéro dans la base source, l’entrepôt et le rapport.

| Repère | Ce qu’on voit | Pour aller plus loin |
|---|---|---|
| [00:00](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/presentation.mp4#t=0) | Les trois lignes du panier de Camille | [Refaire le calcul](../../README.md#le-ticket-de-42-dollars) |
| [00:30](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/presentation.mp4#t=30) | Order Pulse, PostgreSQL, Airflow, dbt et Databricks | [Architecture](../ARCHITECTURE.md) |
| [01:15](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/presentation.mp4#t=75) | Les sept pages de la V2 et les seuils d’alerte | [Captures du rapport](../../powerbi/rapport/v2/captures/README.md) |
| [03:15](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/presentation.mp4#t=195) | Installation, deux terminaux et premier compteur | [Commandes à copier](#commandes-à-copier) |
| [04:15](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/?media=films/presentation.mp4#t=255) | Remboursement, actualisation et contribution | [Guide Power BI](../POWER_BI.md) |

Le MP4 contient les cinq chapitres et une piste française activable dans les lecteurs compatibles. Dans la [médiathèque](https://amine-labscraft.github.io/Walmart_streaming_Flow/Docs/index.html#videos), ouvrez **De la caisse aux alertes** et activez les sous-titres dans le lecteur.

## La démonstration en trois chiffres

- **61 %** de la baisse du chiffre d’affaires net provient de la diminution du nombre de commandes. Le panier moyen explique le reste.
- **48 commandes** ont été payées le samedi entre 19 h et 20 h, heure locale des magasins, sur l’ensemble des treize semaines.
- **5,6 %** de retours en valeur placent Montréal Marché Central sous surveillance, malgré une hausse des ventes de **12,5 %**. [Revoir les règles d’alerte](../ALERTES_MAGASINS.md).

Ces chiffres proviennent des captures de l’export web V2 sur données simulées, du 13 juillet au 11 octobre 2026. Les filtres et seuils de cet export agissent sur la copie embarquée. Une nouvelle exécution du générateur peut donner d’autres résultats.

## Commandes à copier

Le film montre le démarrage sans supervision. Pour la pile complète et les étapes de publication, consultez le [guide d’exploitation](../RUNBOOK.md).

### Préparation

Vérifiez que Git et uv sont disponibles, avec Python 3.11 et Docker Desktop démarré. Ouvrez PowerShell dans le dossier qui accueillera le dépôt.

```powershell
git clone https://github.com/amine-LabsCraft/Walmart_streaming_Flow.git
Set-Location Walmart_streaming_Flow
uv sync
```

Créez localement `airflow/.env` avec les valeurs de votre environnement. Gardez ce fichier hors de Git.

| Variable | Valeur attendue |
|---|---|
| `DATABRICKS_HOST` | Adresse de l’espace de travail Databricks |
| `DATABRICKS_TOKEN` | Jeton d’accès |
| `DATABRICKS_HTTP_PATH` | Chemin HTTP de l’entrepôt SQL |
| `FERNET_KEY` | Clé de chiffrement Airflow |

À la première installation, copiez le modèle de profil dbt. Le contrôle préserve un profil existant.

```powershell
if (-not (Test-Path -LiteralPath airflow/walmart_dbt/profiles.yml)) {
    Copy-Item airflow/walmart_dbt/profiles.example.yml airflow/walmart_dbt/profiles.yml
}
```

### Terminal 1 · Plateforme

```powershell
docker compose -f airflow/docker-compose.yaml up -d
docker compose -f airflow/docker-compose.yaml ps
```

Attendez que la base source `walmart-source-db` soit prête. Le [runbook](../RUNBOOK.md) indique quels services restent actifs et quels conteneurs d’initialisation s’arrêtent normalement.

### Terminal 2 · Générateur

Depuis la racine du dépôt cloné, lancez Order Pulse.

```powershell
uv run "Walmart Data Engineering/Walmart dataset/generator_web_app.py"
```

Ouvrez l’adresse affichée par le terminal. Le port proposé est généralement 5050. Choisissez un intervalle et cliquez sur **Démarrer**. Le premier résultat attendu est une hausse du compteur de commandes. Cliquez sur **Arrêter** quand vous avez généré assez de données.

La capture du film montre le compteur avant démarrage. Le parcours d’une nouvelle vente jusqu’au rapport nécessite aussi le traitement Airflow et une actualisation du modèle Import après publication de Gold. L’export HTML reste figé jusqu’à sa régénération.

## Transcription française

### Le ticket de Camille

**00:00** · Lundi, Camille passe une commande de 42 dollars. Mardi, les ventes de lundi ont baissé d’autant. Pourtant, le ticket est toujours là. Qu’est-ce qui a changé ?

**00:15** · C’est le point de départ de Walmart Streaming Flow. Le projet suit chaque vente, de la caisse au tableau de bord, dans 25 magasins simulés au Canada. On peut même remonter d’une alerte jusqu’au magasin concerné.

### Architecture et dépôt

**00:30** · Pour suivre le ticket, ouvrez le dossier des données. Le générateur, Order Pulse, écrit dans la base de données. Une commande, trois lignes, quatre articles. Compter les lignes donnerait déjà un résultat faux.

**00:45** · Regardez maintenant le dossier Airflow. Chaque heure, le premier traitement récupère les changements. Si Camille reçoit un remboursement, son achat garde le même numéro. C’est la version de la commande qui change.

**01:00** · Dans Databricks, la couche Bronze conserve les données brutes. Les modèles dbt les contrôlent et les organisent dans la couche Silver. Enfin, Power BI lit les tables Gold pour calculer les ventes nettes.

### Les sept pages du rapport

**01:15** · Partons de l’accueil. Chaque carte ouvre une analyse. Pour savoir si les ventes progressent, choisissez la première carte, à gauche. Vérifiez la période sélectionnée avant d’interpréter les chiffres.

**01:30** · Sur treize semaines, les ventes nettes dépassent 132 000 dollars. Elles reculent de 1,7 %. Regardez les deux canaux. En magasin, les ventes résistent. En ligne, elles chutent.

**01:45** · D’où vient cette baisse ? Ouvrez la page des écarts. Le réseau compte 24 commandes de moins. À lui seul, ce changement explique 61 % de la baisse. Le reste vient du panier moyen.

**02:00** · Dans Magasins, ouvrez la fiche de Québec Lebourgneuf. Les ventes y ont chuté de près de 59 %. Regardez le panier moyen. Il a perdu plus de la moitié de sa valeur.

**02:15** · Dans Produits, le classement dépend de la question posée. Par chiffre d’affaires, un téléviseur arrive en tête, avec douze unités vendues. Passez aux quantités. Cette fois, ce sont les bananes qui arrivent en premier.

**02:30** · À quelle heure faut-il renforcer les équipes ? Dans la grille des horaires, croisez la ligne du samedi avec la colonne de 19 heures. On y compte 48 commandes, cumulées sur treize semaines.

**02:45** · Ouvrez les alertes. Neuf magasins demandent votre attention, dont quatre en situation critique. La première ligne nous ramène à Québec Lebourgneuf. À droite, la courbe compare ses ventes à celles de la période précédente.

**03:00** · Mais pourquoi signaler le Marché Central de Montréal, alors que ses ventes progressent ? Regardez les retours. Leur taux dépasse le seuil de 5 %. Vous pouvez modifier les seuils pour tester une autre règle.

### Installation et démarrage

**03:15** · Pour lancer le projet, dans un terminal, copiez la commande pour cloner le dépôt, puis entrez dans le dossier. La dernière commande installe les dépendances de Python.

**03:30** · Ouvrez ensuite le fichier de configuration locale. Renseignez l’adresse de Databricks, le jeton et la clé de chiffrement. Gardez ces valeurs sur votre machine.

**03:45** · Copiez le modèle de configuration, puis lancez les services dans le premier terminal. Avec la deuxième commande, vérifiez leur état.

**04:00** · Dans un deuxième terminal, lancez le générateur. Ouvrez l’adresse indiquée et cliquez sur Démarrer. Surveillez le compteur de commandes.

### Le remboursement et la suite

**04:15** · Revenons au ticket de Camille. Mardi, sa commande a été remboursée. Voilà pourquoi les ventes nettes de lundi ont baissé de 42 dollars. La commande reste visible, avec ses trois lignes.

**04:30** · Une dernière précision. Les ventes sont simulées et le rapport utilise une copie des données. Après chaque traitement, il faut actualiser cette copie. La page web garde les chiffres du dernier export.

**04:45** · Pour reproduire le parcours, ouvrez le guide de démarrage. Vous avez une idée pour améliorer une alerte ? Proposez un test ou une modification.

[Proposer un test](../../tests/README.md) · [Retrouver le projet sur GitHub](https://github.com/amine-LabsCraft/Walmart_streaming_Flow)

*Projet réalisé par Amine AIT ALI, Ikram EL-MOUHTARIF et Hafsa CHAFII. Captures et schémas issus du dépôt. Voix française synthétique et musique instrumentale originale produites avec Sound pour cette présentation.*
