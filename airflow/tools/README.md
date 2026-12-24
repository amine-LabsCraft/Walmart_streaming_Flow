[Projet](../../README.md) / [airflow](..) / **tools**

# Outils du poste

![Outils du poste](../../Docs/images/dossiers/airflow-tools.png)

[keep_awake.ps1](keep_awake.ps1) empêche Windows de se mettre en veille pendant que le pipeline tourne.

Order Pulse le fait déjà pendant la génération. Ce script sert donc quand Airflow doit continuer sans le générateur. Depuis la racine du projet :

```powershell
powershell -ExecutionPolicy Bypass -File airflow/tools/keep_awake.ps1
```

Arrêtez-le avec `Ctrl+C`. Il ne modifie aucun réglage de Windows. Fermer le capot ou appuyer sur le bouton d'alimentation met toujours le PC en veille.
