import os
from pathlib import Path
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

HOST = os.getenv("POSTGRES_HOST", "localhost")
PORT = os.getenv("POSTGRES_PORT", "5432")
DB = os.getenv("POSTGRES_DB", "ecommerce_dw")
USER = os.getenv("POSTGRES_USER", "postgres")
PASSWORD = os.getenv("POSTGRES_PASSWORD", "postgres")

ENGINE_URL = f"postgresql+psycopg2://{USER}:{PASSWORD}@{HOST}:{PORT}/{DB}"
SILVER_FILE = Path("data/silver/orders_clean.csv")
GOLD_DIR = Path("data/gold")
INIT_SQL = Path("warehouse/init_db.sql")


def load_csv(engine, file_path: Path, table_name: str) -> None:
    if not file_path.exists():
        print(f"Skipped missing file: {file_path}")
        return
    df = pd.read_csv(file_path)
    df.to_sql(table_name, engine, if_exists="replace", index=False)
    print(f"Loaded {table_name}: {len(df)} rows")


def main() -> None:
    engine = create_engine(ENGINE_URL)

    if INIT_SQL.exists():
        with engine.begin() as conn:
            for statement in INIT_SQL.read_text(encoding="utf-8").split(";"):
                if statement.strip():
                    conn.execute(text(statement))

    load_csv(engine, SILVER_FILE, "orders_clean")
    for csv_file in GOLD_DIR.glob("*.csv"):
        load_csv(engine, csv_file, csv_file.stem)

    print("Data Warehouse loaded successfully")


if __name__ == "__main__":
    main()
