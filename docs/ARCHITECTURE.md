# Architecture technique

## Vue globale

Le projet applique une architecture moderne de données inspirée des plateformes Big Data utilisées en entreprise.

```text
Source de données simulée
        ↓
Kafka Producer
        ↓
Kafka Topic ecommerce_orders
        ↓
Kafka Consumer
        ↓
Data Lake Bronze
        ↓
Data Cleaning Silver
        ↓
Business Aggregates Gold
        ↓
PostgreSQL Data Warehouse
        ↓
Streamlit Dashboard
```

## Source de données

La source est un générateur Python qui simule des commandes e-commerce. Chaque commande contient :

- identifiant de commande,
- identifiant client,
- produit,
- catégorie,
- quantité,
- prix unitaire,
- pays,
- méthode de paiement,
- statut,
- timestamp.

## Ingestion

L'ingestion est réalisée avec Apache Kafka. Le producer publie des événements JSON dans le topic `ecommerce_orders`.

## Data Lake

Le Data Lake est organisé en trois couches :

- `data/bronze` : données brutes JSONL.
- `data/silver` : données nettoyées CSV.
- `data/gold` : tables analytiques CSV.

## Transformations

Les transformations sont réalisées avec Python et Pandas.

Bronze vers Silver :

- suppression des doublons,
- validation des colonnes,
- conversion des types,
- calcul du montant total,
- standardisation des dates.

Silver vers Gold :

- agrégations par jour,
- agrégations par catégorie,
- top produits,
- ventes par pays,
- statistiques par moyen de paiement,
- statistiques par statut.

## Data Warehouse

Le Data Warehouse PostgreSQL contient les tables :

- `orders_clean`,
- `daily_sales`,
- `category_sales`,
- `top_products`,
- `country_sales`,
- `payment_stats`,
- `status_stats`.

## Visualisation

Le dashboard Streamlit affiche les KPIs et graphiques nécessaires au suivi commercial.
