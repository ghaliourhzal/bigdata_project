import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

OUTPUT = Path("data/bronze/orders_raw.jsonl")
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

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


def main() -> None:
    start = datetime.now(timezone.utc) - timedelta(days=10)
    with OUTPUT.open("w", encoding="utf-8") as file:
        for i in range(1, 501):
            product, category, base_price = random.choice(PRODUCTS)
            discount = random.choice([0, 0, 5, 10, 15])
            event = {
                "order_id": f"ORD-{i:06d}",
                "customer_id": f"CUST-{random.randint(1, 120):04d}",
                "product": product,
                "category": category,
                "quantity": random.randint(1, 5),
                "unit_price": round(base_price * (1 - discount / 100), 2),
                "discount_percent": discount,
                "country": random.choice(COUNTRIES),
                "payment_method": random.choice(PAYMENTS),
                "order_status": random.choice(STATUSES),
                "event_time": (start + timedelta(minutes=i * 30)).isoformat(),
            }
            file.write(json.dumps(event) + "\n")
    print(f"Sample Bronze data generated: {OUTPUT}")


if __name__ == "__main__":
    main()
