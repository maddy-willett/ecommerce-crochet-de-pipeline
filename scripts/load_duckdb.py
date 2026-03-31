from pathlib import Path
import duckdb

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
DB_PATH = BASE_DIR / "ecommerce.duckdb"

print("BASE_DIR:", BASE_DIR)
print("RAW_DIR:", RAW_DIR)
print("DB_PATH:", DB_PATH)


def main():
    conn = duckdb.connect(str(DB_PATH))
    conn.execute("CREATE SCHEMA IF NOT EXISTS raw;")

    conn.execute(f"""
        CREATE OR REPLACE TABLE raw.customers AS
        SELECT * FROM read_csv_auto('{RAW_DIR / "customers.csv"}', HEADER=TRUE);
    """)

    conn.execute(f"""
        CREATE OR REPLACE TABLE raw.products AS
        SELECT * FROM read_csv_auto('{RAW_DIR / "products.csv"}', HEADER=TRUE);
    """)

    conn.execute(f"""
        CREATE OR REPLACE TABLE raw.orders AS
        SELECT * FROM read_csv_auto('{RAW_DIR / "orders.csv"}', HEADER=TRUE);
    """)

    conn.execute(f"""
        CREATE OR REPLACE TABLE raw.order_items AS
        SELECT * FROM read_csv_auto('{RAW_DIR / "order_items.csv"}', HEADER=TRUE);
    """)

    conn.execute(f"""
        CREATE OR REPLACE TABLE raw.inventory_snapshots AS
        SELECT * FROM read_csv_auto('{RAW_DIR / "inventory_snapshots.csv"}', HEADER=TRUE);
    """)

    conn.close()
    print("Loaded raw tables into ecommerce.duckdb")


if __name__ == "__main__":
    main()