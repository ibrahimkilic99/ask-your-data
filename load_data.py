import duckdb
from pathlib import Path

DATA_DIR = Path("data")
DB_PATH = "olist.duckdb"

# table names : CSV files dictionary
tables = {
    "customers": "olist_customers_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "payments": "olist_order_payments_dataset.csv",
    "reviews": "olist_order_reviews_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "category_translation": "product_category_name_translation.csv",
}

con = duckdb.connect(DB_PATH)

for table, file in tables.items():
    path = DATA_DIR / file
    con.execute(f"CREATE OR REPLACE TABLE {table} AS SELECT * FROM read_csv_auto('{path}')")
    n = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    print(f"{table:<22} {n:>9,} rows")

con.close()
print("Done: olist.duckdb has been created")
