[Projet](../../../README.md) / [Walmart Data Engineering](../..) / [Walmart dataset](..) / **data**

# Données de départ

![Données de départ](../../../Docs/images/dossiers/data.png)

Ces six fichiers CSV remplissent la base source à sa création. Toutes les données sont synthétiques.

| Fichier | Lignes | Clé | Contenu |
|---|---:|---|---|
| `stores.csv` | 25 | `store_id` | Magasins |
| `employees.csv` | 250 | `employee_id` | Employés, poste, salaire et magasin |
| `products.csv` | 500 | `product_id` | Produits, catégorie, marque et prix |
| `customers.csv` | 2 000 | `customer_id` | Clients et leur ville |
| `orders.csv` | 10 000 | `order_id` | En-têtes de commandes |
| `order_items.csv` | 30 021 | `order_item_id` | Produits de chaque commande |

Modifier un CSV ne change pas une base déjà créée : ces fichiers ne sont lus qu'au premier démarrage. Recréer la base demande une procédure précise, décrite dans le [RUNBOOK](../../../Docs/RUNBOOK.md#réinitialiser-la-base-source).

Chargement : [docker-init](../docker-init)
