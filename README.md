# SMART E-COMMERCE BIG DATA PIPELINE ARCHITECTURE

## 1. Présentation du projet

Ce projet met en place une architecture complète de Data Engineering / Big Data pour analyser les ventes d'une plateforme e-commerce en quasi temps réel.

L'objectif est de collecter des événements de commandes, les ingérer avec Kafka, les stocker dans un Data Lake organisé selon l'architecture Médaillon, les transformer, les charger dans un Data Warehouse PostgreSQL, puis les visualiser avec un dashboard Streamlit.

## 2. Problématique

Comment construire un pipeline Big Data capable de collecter, nettoyer, transformer et analyser les données de ventes e-commerce afin de suivre les performances commerciales, détecter les produits les plus rentables et mieux comprendre le comportement client ?

## 3. Objectifs

- Mettre en place une ingestion de données en temps réel.
- Utiliser Kafka pour le streaming d'événements.
- Construire un Data Lake avec les couches Bronze, Silver et Gold.
- Nettoyer et transformer les données avec Python / Pandas.
- Charger les données analytiques dans un Data Warehouse PostgreSQL.
- Créer un dashboard interactif Streamlit.
- Ajouter des contrôles de qualité et des éléments de gouvernance.

## 4. Architecture globale

```text
+-------------------------+
|  Simulated Orders API   |
|  Python Generator       |
+-----------+-------------+
            |
            v
+-------------------------+
| Kafka Producer          |
| Real-time ingestion     |
+-----------+-------------+
            |
            v
+-------------------------+
| Kafka Topic             |
| ecommerce_orders        |
+-----------+-------------+
            |
            v
+-------------------------+
| Kafka Consumer          |
| JSON event collector    |
+-----------+-------------+
            |
            v
+-------------------------+
| Data Lake               |
| Bronze / Silver / Gold  |
+-----------+-------------+
            |
            v
+-------------------------+
| ETL Transformations     |
| Python / Pandas         |
+-----------+-------------+
            |
            v
+-------------------------+
| Data Warehouse          |
| PostgreSQL              |
+-----------+-------------+
            |
            v
+-------------------------+
| Streamlit Dashboard     |
| KPIs & visual analytics |
+-------------------------+
```

## 5. Technologies utilisées

| Domaine | Technologie |
|---|---|
| Langage | Python 3.10+ |
| Streaming | Apache Kafka |
| Broker | Zookeeper |
| Ingestion | kafka-python |
| Traitement | Pandas |
| Data Lake | Local Storage |
| Data Warehouse | PostgreSQL |
| Dashboard | Streamlit |
| Conteneurisation | Docker Compose |
| Qualité | Python validation scripts |
| Gouvernance | Data dictionary, logs, lineage |

## 6. Architecture Médaillon

### Bronze Layer

Contient les événements bruts reçus depuis Kafka au format JSONL.

Exemple :

```json
{"order_id":"ORD-1001","customer_id":"C025","product":"Laptop","category":"Electronics","quantity":1,"unit_price":899.99,"country":"Morocco","payment_method":"Card","order_status":"paid","event_time":"2026-05-18T10:12:00"}
```

### Silver Layer

Contient les données nettoyées et standardisées :

- suppression des doublons,
- validation des types,
- conversion des dates,
- gestion des valeurs nulles,
- calcul du montant total.

### Gold Layer

Contient les données prêtes pour l'analyse :

- chiffre d'affaires par jour,
- chiffre d'affaires par catégorie,
- top produits,
- ventes par pays,
- répartition des méthodes de paiement,
- taux de commandes payées/annulées.

## 7. Structure du projet

```text
SMART_ECOMMERCE_BIGDATA/
│
├── dashboard/
│   └── app.py
│
├── data/
│   ├── bronze/
│   ├── silver/
│   └── gold/
│
├── docker/
│   └── docker-compose.yml
│
├── docs/
│   ├── ARCHITECTURE.md
│   └── RAPPORT_PROJET.md
│
├── governance/
│   ├── data_dictionary.md
│   └── data_quality_rules.md
│
├── ingestion/
│   ├── kafka_producer.py
│   └── kafka_consumer.py
│
├── transformations/
│   ├── bronze_to_silver.py
│   ├── silver_to_gold.py
│   └── run_pipeline.py
│
├── warehouse/
│   ├── init_db.sql
│   └── load_to_postgres.py
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 8. Installation

### 8.1 Cloner le projet

```bash
git clone https://github.com/USERNAME/SMART_ECOMMERCE_BIGDATA.git
cd SMART_ECOMMERCE_BIGDATA
```

### 8.2 Créer un environnement virtuel

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
pip install -r requirements.txt
```

### 8.3 Lancer Kafka et PostgreSQL

```bash
cd docker
docker compose up -d
cd ..
```

### 8.4 Lancer le producer Kafka

```bash
python ingestion/kafka_producer.py
```

### 8.5 Lancer le consumer Kafka

Dans un autre terminal :

```bash
python ingestion/kafka_consumer.py
```

### 8.6 Exécuter les transformations

```bash
python transformations/run_pipeline.py
```

### 8.7 Charger le Data Warehouse

```bash
python warehouse/load_to_postgres.py
```

### 8.8 Lancer le dashboard

```bash
streamlit run dashboard/app.py
```

## 9. KPIs du dashboard

- Chiffre d'affaires total.
- Nombre de commandes.
- Panier moyen.
- Top produits.
- Ventes par catégorie.
- Ventes par pays.
- Évolution journalière du chiffre d'affaires.
- Répartition des méthodes de paiement.

## 10. Qualité des données

Les contrôles appliqués sont :

- vérification des champs obligatoires,
- suppression des doublons sur `order_id`,
- validation des prix positifs,
- validation des quantités positives,
- contrôle des statuts de commande,
- conversion des timestamps,
- journalisation des erreurs.

## 11. Gouvernance des données

Le projet inclut :

- dictionnaire de données,
- règles qualité,
- organisation du Data Lake,
- traçabilité Bronze → Silver → Gold,
- séparation des données brutes et analytiques,
- logs d'exécution.

## 12. Limites

- Données simulées.
- Stockage local au lieu d'un cloud Data Lake.
- Traitement batch après ingestion Kafka.
- Pas encore d'orchestration Airflow.

## 13. Améliorations futures

- Migration vers AWS S3 ou Azure Data Lake.
- Utilisation de Spark Streaming.
- Orchestration avec Airflow.
- Ajout de Great Expectations pour la qualité.
- Ajout d'un modèle de prédiction des ventes.
- Monitoring avec Prometheus/Grafana.

## 14. Conclusion

Ce projet démontre une architecture Big Data complète pour l'analyse e-commerce. Il couvre l'ingestion, le streaming, le Data Lake, l'architecture Médaillon, les transformations, le Data Warehouse, la visualisation et la gouvernance des données.
# bigdata_project
# bigdata_project
