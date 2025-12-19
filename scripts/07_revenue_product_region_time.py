import pandas as pd
import os

RAW_PATH = "data/raw"
PROCESSED_PATH = "data/processed"
os.makedirs(PROCESSED_PATH, exist_ok=True)

# Load datasets
orders = pd.read_csv(f"{RAW_PATH}/olist_orders_dataset.csv")
order_items = pd.read_csv(f"{RAW_PATH}/olist_order_items_dataset.csv")
customers = pd.read_csv(f"{RAW_PATH}/olist_customers_dataset.csv")
products = pd.read_csv(f"{RAW_PATH}/olist_products_dataset.csv")
payments = pd.read_csv(f"{RAW_PATH}/olist_order_payments_dataset.csv")
categories = pd.read_csv(f"{RAW_PATH}/product_category_name_translation.csv")

# Filter delivered orders
orders = orders[orders["order_status"] == "delivered"]

# Merge datasets
df = orders.merge(order_items, on="order_id", how="inner")
df = df.merge(payments, on="order_id", how="inner")
df = df.merge(customers, on="customer_id", how="left")
df = df.merge(products, on="product_id", how="left")
df = df.merge(categories, on="product_category_name", how="left")

# Date handling
df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"])
df["order_month"] = df["order_purchase_timestamp"].dt.to_period("M")

# Revenue aggregation
revenue_cube = (
    df.groupby([
        "order_month",
        "customer_state",
        "product_category_name_english"
    ])["payment_value"]
    .sum()
    .reset_index()
)

# Save output
revenue_cube.to_csv(
    f"{PROCESSED_PATH}/revenue_by_product_region_time.csv",
    index=False
)

print("Revenue by product, region, and time analysis completed successfully.")
