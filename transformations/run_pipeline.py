from bronze_to_silver import transform_bronze_to_silver
from silver_to_gold import transform_silver_to_gold


def main() -> None:
    silver_df = transform_bronze_to_silver()
    gold_tables = transform_silver_to_gold()

    print("Pipeline executed successfully")
    print(f"Silver rows: {len(silver_df)}")
    for name, table in gold_tables.items():
        print(f"Gold table {name}: {len(table)} rows")


if __name__ == "__main__":
    main()
