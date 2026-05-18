CREATE TABLE IF NOT EXISTS orders_clean (
    order_id VARCHAR(50) PRIMARY KEY,
    customer_id VARCHAR(50),
    product VARCHAR(100),
    category VARCHAR(100),
    quantity INTEGER,
    unit_price NUMERIC(12,2),
    discount_percent NUMERIC(5,2),
    country VARCHAR(100),
    payment_method VARCHAR(50),
    order_status VARCHAR(50),
    event_time TIMESTAMP,
    total_amount NUMERIC(12,2),
    order_date DATE,
    ingestion_layer VARCHAR(20)
);

CREATE TABLE IF NOT EXISTS daily_sales (
    order_date DATE PRIMARY KEY,
    revenue NUMERIC(14,2),
    orders INTEGER,
    quantity_sold INTEGER,
    average_order_value NUMERIC(12,2)
);

CREATE TABLE IF NOT EXISTS category_sales (
    category VARCHAR(100) PRIMARY KEY,
    revenue NUMERIC(14,2),
    orders INTEGER,
    quantity_sold INTEGER
);

CREATE TABLE IF NOT EXISTS top_products (
    product VARCHAR(100),
    category VARCHAR(100),
    revenue NUMERIC(14,2),
    orders INTEGER,
    quantity_sold INTEGER
);

CREATE TABLE IF NOT EXISTS country_sales (
    country VARCHAR(100) PRIMARY KEY,
    revenue NUMERIC(14,2),
    orders INTEGER
);

CREATE TABLE IF NOT EXISTS payment_stats (
    payment_method VARCHAR(50) PRIMARY KEY,
    orders INTEGER,
    revenue NUMERIC(14,2)
);

CREATE TABLE IF NOT EXISTS status_stats (
    order_status VARCHAR(50) PRIMARY KEY,
    orders INTEGER,
    total_amount NUMERIC(14,2)
);
