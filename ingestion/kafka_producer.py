import json
import os
import random
import time
from datetime import datetime, timezone
from kafka import KafkaProducer
from dotenv import load_dotenv

load_dotenv()

BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
TOPIC = os.getenv("KAFKA_TOPIC", "ecommerce_orders")

PRODUCTS = [
    ("Laptop", "Electronics", 899.99),
    ("Smartphone", "Electronics", 599.99),
    ("Headphones", "Electronics", 79.99),
    ("Sneakers", "Fashion", 69.99),
    ("Backpack", "Fashion", 39.99),
    ("Coffee Machine", "Home", 129.99),
    ("Office Chair", "Home", 149.99),
    ("Book", "Culture", 14.99),
]
COUNTRIES = ["Morocco", "France", "Spain", "Germany", "Italy", "USA"]
PAYMENTS = ["Card", "PayPal", "Cash", "Bank Transfer"]
STATUSES = ["paid", "paid", "paid", "cancelled", "refunded"]


def create_order(order_number: int) -> dict:
    product, category, base_price = random.choice(PRODUCTS)
    quantity = random.randint(1, 5)
    discount = random.choice([0, 0, 0, 5, 10, 15])
    unit_price = round(base_price * (1 - discount / 100), 2)

    return {
        "order_id": f"ORD-{order_number:06d}",
        "customer_id": f"CUST-{random.randint(1, 250):04d}",
        "product": product,
        "category": category,
        "quantity": quantity,
        "unit_price": unit_price,
        "discount_percent": discount,
        "country": random.choice(COUNTRIES),
        "payment_method": random.choice(PAYMENTS),
        "order_status": random.choice(STATUSES),
        "event_time": datetime.now(timezone.utc).isoformat(),
    }


def main() -> None:
    producer = KafkaProducer(
        bootstrap_servers=BOOTSTRAP_SERVERS,
        value_serializer=lambda v: json.dumps(v).encode("utf-8"),
    )

    order_number = 1
    print(f"Producer started. Sending data to topic: {TOPIC}")

    while True:
        order = create_order(order_number)
        producer.send(TOPIC, value=order)
        producer.flush()
        print(f"Sent: {order}")
        order_number += 1
        time.sleep(2)


if __name__ == "__main__":
    main()
