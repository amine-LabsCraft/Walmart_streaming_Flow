[Projet](../../../README.md) / [airflow](../..) / [monitoring](..) / **runtime**

# Port d'Order Pulse

![Port d'Order Pulse](../../../Docs/images/dossiers/runtime.png)

Order Pulse utilise le port 5050, ou le suivant s'il est occupé. Au démarrage, il écrit le port choisi dans `generator-targets.json`, et Prometheus relit ce fichier toutes les 5 secondes.

Ce fichier est créé automatiquement. Il est propre à chaque poste et n'est pas commité : ne le modifiez pas à la main.

Si Order Pulse n'apparaît pas dans <http://127.0.0.1:9090/targets>, relancez-le : le fichier sera réécrit.

Lecture du fichier : [prometheus](../prometheus)
