from pathlib import Path
from datetime import datetime, timedelta
import numpy as np
import pandas as pd

np.random.seed(42)

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)


def generate_customers(n_customers: int = 400) -> pd.DataFrame:
    first_names = [
        "Ava", "Emma", "Olivia", "Sophia", "Mia", "Charlotte",
        "Liam", "Noah", "Lucas", "James", "Henry", "Ethan"
    ]
    last_names = [
        "Smith", "Johnson", "Brown", "Taylor", "Anderson", "Moore"
    ]
    states = ["CO", "CA", "TX", "NY", "WA", "AZ"]
    segments = ["new", "returning", "vip"]

    return pd.DataFrame({
        "customer_id": range(1, n_customers + 1),
        "first_name": np.random.choice(first_names, n_customers),
        "last_name": np.random.choice(last_names, n_customers),
        "signup_date": pd.to_datetime("2024-01-01") + pd.to_timedelta(
            np.random.randint(0, 365, n_customers), unit="D"
        ),
        "state": np.random.choice(states, n_customers),
        "customer_segment": np.random.choice(segments, n_customers, p=[0.55, 0.3, 0.15]),
    })


def generate_products() -> pd.DataFrame:
    return pd.DataFrame({
        "product_id": range(1, 16),
        "product_name": [
            "Crochet Banana Plush",
            "Mini Snail Plush",
            "Crochet Bear",
            "Ribbon Garland",
            "Flower Coaster Set",
            "Chunky Throw Blanket",
            "Decorative Pillow Cover",
            "Woven Wall Hanging",
            "Ceramic Mug",
            "Handmade Candle",
            "Tea Towel Set",
            "Knitted Beanie",
            "Cozy Scarf",
            "Gift Box Set",
            "Holiday Garland"
        ],
        "category": [
            "toys", "toys", "toys", "seasonal", "home_decor",
            "home_decor", "home_decor", "home_decor", "home_decor", "gifts",
            "home_decor", "accessories", "accessories", "gifts", "seasonal"
        ],
        "unit_price": [18, 16, 28, 22, 20, 68, 30, 42, 14, 20, 18, 24, 26, 38, 25],
        "unit_cost": [5, 5, 10, 8, 7, 32, 13, 18, 5, 7, 7, 9, 10, 17, 9],
        "is_handmade": [1] * 15,
        "production_time_days": np.random.randint(1, 8, 15),
        "launch_date": pd.to_datetime("2024-01-01") + pd.to_timedelta(
            np.random.randint(0, 240, 15), unit="D"
        )
    })


def generate_orders(customers: pd.DataFrame, products: pd.DataFrame, n_orders: int = 1800):
    order_statuses = ["completed", "completed", "completed", "cancelled", "returned"]
    payment_methods = ["card", "paypal", "shop_pay", "apple_pay"]

    start_date = datetime(2025, 1, 1)
    order_dates = [start_date + timedelta(days=int(x)) for x in np.random.randint(0, 180, n_orders)]

    orders = pd.DataFrame({
        "order_id": range(1, n_orders + 1),
        "customer_id": np.random.choice(customers["customer_id"], n_orders),
        "order_date": pd.to_datetime(order_dates),
        "order_status": np.random.choice(order_statuses, n_orders, p=[0.72, 0.14, 0.07, 0.04, 0.03]),
        "payment_method": np.random.choice(payment_methods, n_orders)
    })

    order_items_list = []
    order_item_id = 1

    for order_id in orders["order_id"]:
        item_count = np.random.randint(1, 4)
        chosen_products = np.random.choice(products["product_id"], item_count, replace=False)

        for product_id in chosen_products:
            product_row = products.loc[products["product_id"] == product_id].iloc[0]
            quantity = np.random.randint(1, 4)

            order_items_list.append({
                "order_item_id": order_item_id,
                "order_id": order_id,
                "product_id": int(product_id),
                "quantity": quantity,
                "unit_price": float(product_row["unit_price"])
            })
            order_item_id += 1

    return orders, pd.DataFrame(order_items_list)


def generate_inventory_snapshots(products: pd.DataFrame, days: int = 180) -> pd.DataFrame:
    rows = []
    start_date = datetime(2025, 1, 1)

    for day in range(days):
        snapshot_date = start_date + timedelta(days=day)
        for _, product in products.iterrows():
            stock_on_hand = max(0, int(np.random.normal(loc=65, scale=18)))
            restock_flag = 1 if stock_on_hand < 15 else 0

            rows.append({
                "snapshot_date": snapshot_date.date(),
                "product_id": int(product["product_id"]),
                "stock_on_hand": stock_on_hand,
                "restock_flag": restock_flag
            })

    return pd.DataFrame(rows)


def main():
    customers = generate_customers()
    products = generate_products()
    orders, order_items = generate_orders(customers, products)
    inventory_snapshots = generate_inventory_snapshots(products)

    customers.to_csv(RAW_DIR / "customers.csv", index=False)
    products.to_csv(RAW_DIR / "products.csv", index=False)
    orders.to_csv(RAW_DIR / "orders.csv", index=False)
    order_items.to_csv(RAW_DIR / "order_items.csv", index=False)
    inventory_snapshots.to_csv(RAW_DIR / "inventory_snapshots.csv", index=False)

    print("Generated raw CSVs in data/raw/")


if __name__ == "__main__":
    main()