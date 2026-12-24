[Projet](../../../README.md) / [Walmart Data Engineering](../..) / [Walmart dataset](..) / **static**

# Style et script d'Order Pulse

![Style et script d'Order Pulse](../../../Docs/images/dossiers/static.png)

| Fichier | Rôle |
|---|---|
| [generator_app.js](generator_app.js) | Boutons, compte à rebours, journal d'activité et appels à l'API |
| [generator_styles.css](generator_styles.css) | Couleurs, mise en page et contrastes |

## Échanges avec le serveur

| Appel | Effet |
|---|---|
| `GET /api/status` | Lit l'état du générateur, chaque seconde |
| `POST /api/start` | Démarre avec un intervalle de 2 à 3 600 secondes |
| `POST /api/stop` | Demande l'arrêt |
| `POST /api/customers/signup` | Inscrit un nouveau client |

Le navigateur ne se connecte jamais à PostgreSQL : seul le serveur connaît les identifiants.

Page : [templates](../templates)
