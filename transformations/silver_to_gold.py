from pathlib import Path
import pandas as pd

SILVER_FILE = Path("data/silver/orders_clean.csv")
GOLD_DIR = Path("data/gold")


def transform_silver_to_gold() -> dict[str, pd.DataFrame]:
    if not SILVER_FILE.exists():
        raise FileNotFoundError(f"Silver file not found: {SILVER_FILE}")

    df = pd.read_csv(SILVER_FILE)
    paid_df = df[df["order_status"] == "paid"].copy()

    daily_sales = paid_df.groupby("order_date", as_index=False).agg(
        revenue=("total_amount", "sum"),
        orders=("order_id", "count"),
        quantity_sold=("quantity", "sum")
    )
    daily_sales["average_order_value"] = (daily_sales["revenue"] / daily_sales["orders"]).round(2)

    category_sales = paid_df.groupby("category", as_index=False).agg(
        revenue=("total_amount", "sum"),
        orders=("order_id", "count"),
        quantity_sold=("quantity", "sum")
    ).sort_values("revenue", ascending=False)

    top_products = paid_df.groupby(["product", "category"], as_index=False).agg(
        revenue=("total_amount", "sum"),
        orders=("order_id", "count"),
        quantity_sold=("quantity", "sum")
    ).sort_values("revenue", ascending=False)

    country_sales = paid_df.groupby("country", as_index=False).agg(
        revenue=("total_amount", "sum"),
        orders=("order_id", "count")
    ).sort_values("revenue", ascending=False)

    payment_stats = df.groupby("payment_method", as_index=False).agg(
        orders=("order_id", "count"),
        revenue=("total_amount", "sum")
    ).sort_values("orders", ascending=False)

    status_stats = df.groupby("order_status", as_index=False).agg(
        orders=("order_id", "count"),
        total_amount=("total_amount", "sum")
    )

    outputs = {
        "daily_sales": daily_sales,
        "category_sales": category_sales,
        "top_products": top_products,
        "country_sales": country_sales,
        "payment_stats": payment_stats,
        "status_stats": status_stats,
    }

    GOLD_DIR.mkdir(parents=True, exist_ok=True)
    for name, frame in outputs.items():
        frame.to_csv(GOLD_DIR / f"{name}.csv", index=False)

    return outputs


if __name__ == "__main__":
    tables = transform_silver_to_gold()
    for table_name, df in tables.items():
        print(f"Gold table created: {table_name} ({len(df)} rows)")
