# Règles de qualité des données

## Règles obligatoires

1. `order_id` ne doit pas être nul.
2. `order_id` doit être unique dans la couche Silver.
3. `quantity` doit être strictement positive.
4. `unit_price` doit être strictement positif.
5. `order_status` doit appartenir à la liste : `paid`, `cancelled`, `refunded`.
6. `event_time` doit être convertible en timestamp.
7. Les colonnes obligatoires doivent être présentes dans la couche Bronze.

## Actions en cas d'erreur

- Les lignes invalides sont supprimées lors du passage Bronze → Silver.
- Les erreurs sont inscrites dans `logs/data_quality.log`.
- Les données brutes restent disponibles dans la couche Bronze pour audit.

## Lineage

```text
orders_raw.jsonl → orders_clean.csv → daily_sales/category_sales/top_products/country_sales/payment_stats/status_stats → PostgreSQL → Streamlit
```
