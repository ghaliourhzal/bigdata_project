from pathlib import Path
import pandas as pd

BRONZE_FILE = Path("data/bronze/orders_raw.jsonl")
SILVER_FILE = Path("data/silver/orders_clean.csv")
LOG_FILE = Path("logs/data_quality.log")

REQUIRED_COLUMNS = [
    "order_id", "customer_id", "product", "category", "quantity", "unit_price",
    "discount_percent", "country", "payment_method", "order_status", "event_time"
]
VALID_STATUSES = {"paid", "cancelled", "refunded"}


def log(message: str) -> None:
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(message + "\n")


def transform_bronze_to_silver() -> pd.DataFrame:
    if not BRONZE_FILE.exists():
        raise FileNotFoundError(f"Bronze file not found: {BRONZE_FILE}")

    df = pd.read_json(BRONZE_FILE, lines=True)
    initial_rows = len(df)

    missing_cols = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")

    df = df[REQUIRED_COLUMNS].copy()
    df = df.drop_duplicates(subset=["order_id"])

    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
    df["discount_percent"] = pd.to_numeric(df["discount_percent"], errors="coerce").fillna(0)
    df["event_time"] = pd.to_datetime(df["event_time"], errors="coerce", utc=True)

    df = df.dropna(subset=["order_id", "customer_id", "product", "category", "quantity", "unit_price", "event_time"])
    df = df[df["quantity"] > 0]
    df = df[df["unit_price"] > 0]
    df = df[df["order_status"].isin(VALID_STATUSES)]

    df["total_amount"] = (df["quantity"] * df["unit_price"]).round(2)
    df["order_date"] = df["event_time"].dt.date.astype(str)
    df["ingestion_layer"] = "silver"

    SILVER_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(SILVER_FILE, index=False)

    log(f"Bronze to Silver | initial_rows={initial_rows}, final_rows={len(df)}, removed={initial_rows - len(df)}")
    return df


if __name__ == "__main__":
    result = transform_bronze_to_silver()
    print(f"Silver layer created: {SILVER_FILE} ({len(result)} rows)")
