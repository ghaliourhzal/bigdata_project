# Rapport de projet — SMART E-COMMERCE BIG DATA PIPELINE ARCHITECTURE

Date : 18 mai 2026

Auteurs : Nom Étudiant 1 — Nom Étudiant 2

---

## Résumé

Ce projet présente une architecture Big Data complète destinée à l'analyse des ventes d'une plateforme e-commerce. Le système collecte des commandes simulées en temps réel, les ingère via Kafka, les stocke dans un Data Lake organisé selon l'architecture Médaillon, effectue des transformations ETL, charge les données dans un Data Warehouse PostgreSQL et propose une visualisation interactive avec Streamlit.

---

## 1. Introduction

Les plateformes e-commerce génèrent chaque jour de grandes quantités de données : commandes, clients, produits, paiements et statuts de livraison. Ces données doivent être collectées, nettoyées, transformées et analysées pour aider les équipes métier à prendre de meilleures décisions.

---

## 2. Problématique

Comment construire une architecture Data Engineering capable de traiter les données de ventes e-commerce en quasi temps réel afin de suivre le chiffre d'affaires, les produits les plus performants et le comportement d'achat des clients ?

---

## 3. Objectifs pédagogiques

- Mettre en place une architecture Data Engineering complète.
- Utiliser Kafka pour l'ingestion en streaming.
- Construire un Data Lake en couches Bronze, Silver et Gold.
- Appliquer des transformations ETL.
- Créer un Data Warehouse analytique.
- Développer un dashboard interactif.
- Définir des règles de qualité et de gouvernance des données.

---

## 4. Architecture du système

```text
Simulated Orders API → Kafka Producer → Kafka Topic → Kafka Consumer → Data Lake → ETL → PostgreSQL → Streamlit
```

---

## 5. Architecture Médaillon

### Bronze

La couche Bronze contient les événements JSON bruts provenant de Kafka. Elle conserve l'historique complet sans transformation majeure.

### Silver

La couche Silver contient les données nettoyées : types corrigés, doublons supprimés, timestamps standardisés et montant total calculé.

### Gold

La couche Gold contient les indicateurs métier prêts à l'analyse : chiffre d'affaires, ventes par catégorie, top produits, ventes par pays et statistiques de paiement.

---

## 6. Data Warehouse

Le Data Warehouse PostgreSQL permet de stocker les tables propres et analytiques. Il facilite la consultation par les dashboards et les utilisateurs métier.

---

## 7. Dashboard

Le dashboard Streamlit fournit :

- chiffre d'affaires total,
- nombre de commandes,
- panier moyen,
- ventes par catégorie,
- top produits,
- ventes par pays,
- méthodes de paiement,
- statuts des commandes.

---

## 8. Qualité des données

Les règles appliquées sont :

- champs obligatoires non nuls,
- prix unitaire positif,
- quantité positive,
- statut valide,
- suppression des doublons,
- validation et conversion des timestamps.

---

## 9. Gouvernance

La gouvernance repose sur :

- dictionnaire de données,
- traçabilité Bronze → Silver → Gold,
- logs de qualité,
- séparation claire entre données brutes et données analytiques,
- documentation technique.

---

## 10. Tests réalisés

- Test du producer Kafka.
- Test du consumer Kafka.
- Test de création du Data Lake.
- Test des transformations Bronze/Silver/Gold.
- Test du chargement PostgreSQL.
- Test du dashboard Streamlit.

---

## 11. Limites

Le projet utilise des données simulées et un stockage local. Une version industrielle pourrait utiliser un cloud Data Lake, Spark Streaming, Airflow et un outil avancé de monitoring.

---

## 12. Conclusion

Ce projet démontre une chaîne complète de traitement de données e-commerce, depuis l'ingestion jusqu'à la visualisation. Il répond aux exigences d'un projet Big Data : source de données, ingestion, Data Lake, architecture Médaillon, transformations, Data Warehouse, visualisation, qualité et gouvernance.
