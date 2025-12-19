import pandas as pd
import os

RAW_PATH = "data/raw"
PROCESSED_PATH = "data/processed"
os.makedirs(PROCESSED_PATH, exist_ok=True)

# Load datasets
orders = pd.read_csv(f"{RAW_PATH}/olist_orders_dataset.csv")
payments = pd.read_csv(f"{RAW_PATH}/olist_order_payments_dataset.csv")

# Use only delivered orders
orders = orders[orders["order_status"] == "delivered"]

# Merge orders with payments
df = orders.merge(payments, on="order_id", how="inner")

# Convert date
df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"])
df["order_date"] = df["order_purchase_timestamp"].dt.date
df["order_month"] = df["order_purchase_timestamp"].dt.to_period("M")

# DAILY REVENUE
daily_revenue = (
    df.groupby("order_date")["payment_value"]
    .sum()
    .reset_index()
)

# MONTHLY REVENUE
monthly_revenue = (
    df.groupby("order_month")["payment_value"]
    .sum()
    .reset_index()
)

# Save files
daily_revenue.to_csv(f"{PROCESSED_PATH}/daily_revenue.csv", index=False)
monthly_revenue.to_csv(f"{PROCESSED_PATH}/monthly_revenue.csv", index=False)

print("Daily and Monthly revenue files created successfully.")
