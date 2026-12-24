[Projet](../../README.md) / [Walmart Data Engineering](..) / **Walmart dataset**

# Générateur de ventes

![Générateur de ventes](../../Docs/images/dossiers/walmart-dataset.png)

Le générateur crée des commandes cohérentes dans PostgreSQL, à intervalle régulier.

![Interface Order Pulse](../../Docs/images/order_pulse.png)

## Fichiers

| Fichier ou dossier | Rôle |
|---|---|
| [generator_web_app.py](generator_web_app.py) | Interface web Order Pulse, API et métriques Prometheus |
| [continuous_order_generator.py](continuous_order_generator.py) | Création des commandes et cycle de vie ; utilisable aussi en ligne de commande |
| [business_rules.py](business_rules.py) | Règles métier : magasins, horaires, paniers, prix, rôles |
| [realign_business_data.py](realign_business_data.py) | Remise en cohérence de l'historique, à usage ponctuel |
| `generator_requirements.txt`, `web_requirements.txt` | Dépendances, si vous n'utilisez pas uv |
| [data](data) | Fichiers CSV de départ |
| [ddl](ddl) | Tables et suivi des changements |
| [docker-init](docker-init) | Création de la base au premier démarrage |
| [templates](templates) et [static](static) | Page web, style et script |

## Commandes

Depuis la racine du projet :

```powershell
uv run "Walmart Data Engineering/Walmart dataset/generator_web_app.py"
```

Créer une seule commande, sans interface :

```powershell
uv run "Walmart Data Engineering/Walmart dataset/continuous_order_generator.py" --once
```

## À savoir

- L'intervalle est de 10 secondes par défaut dans l'interface, et de 60 secondes en ligne de commande.
- Si une erreur survient, Order Pulse s'arrête et affiche le message. La version en ligne de commande passe à l'intervalle suivant.
- `realign_business_data.py` ne fait qu'une simulation. Il modifie la base seulement avec `--apply`.

Règles détaillées : [BUSINESS_RULES.md](../../Docs/BUSINESS_RULES.md)
