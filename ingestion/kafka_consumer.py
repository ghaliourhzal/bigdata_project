import json
import os
from pathlib import Path
from kafka import KafkaConsumer
from dotenv import load_dotenv

load_dotenv()

BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
TOPIC = os.getenv("KAFKA_TOPIC", "ecommerce_orders")
BRONZE_PATH = Path("data/bronze/orders_raw.jsonl")
BRONZE_PATH.parent.mkdir(parents=True, exist_ok=True)


def main() -> None:
    consumer = KafkaConsumer(
        TOPIC,
        bootstrap_servers=BOOTSTRAP_SERVERS,
        auto_offset_reset="earliest",
        enable_auto_commit=True,
        group_id="ecommerce-consumer-group",
        value_deserializer=lambda x: json.loads(x.decode("utf-8")),
    )

    print(f"Consumer started. Reading topic: {TOPIC}")
    for message in consumer:
        event = message.value
        with BRONZE_PATH.open("a", encoding="utf-8") as file:
            file.write(json.dumps(event) + "\n")
        print(f"Saved to Bronze: {event}")


if __name__ == "__main__":
    main()
