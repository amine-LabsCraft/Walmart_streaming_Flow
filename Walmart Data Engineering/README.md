[Projet](../README.md) / **Walmart Data Engineering**

# Côté source

![Côté source](../Docs/images/dossiers/walmart-data-engineering.png)

Ce dossier contient tout ce qui crée les ventes : les données de départ, la base PostgreSQL et l'application Order Pulse.

## Contenu

| Dossier | Rôle |
|---|---|
| [Walmart dataset](Walmart%20dataset) | Générateur, règles métier, schéma SQL et fichiers CSV |

Le fichier `.env` est facultatif. Il sert seulement à utiliser une autre base que celle de Docker, avec la variable `POSTGRES_CONNECTION`. Il ne doit jamais être commité.

## Lancer Order Pulse

La base `walmart-source-db` doit déjà tourner. Depuis la racine du projet :

```powershell
uv run "Walmart Data Engineering/Walmart dataset/generator_web_app.py"
```

Suite du flux : [airflow](../airflow) · Règles détaillées : [BUSINESS_RULES.md](../Docs/BUSINESS_RULES.md)
