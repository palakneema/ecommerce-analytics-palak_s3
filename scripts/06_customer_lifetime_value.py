import pandas as pd
import os

RAW_PATH = "data/raw"
PROCESSED_PATH = "data/processed"
os.makedirs(PROCESSED_PATH, exist_ok=True)

# Load datasets
orders = pd.read_csv(f"{RAW_PATH}/olist_orders_dataset.csv")
payments = pd.read_csv(f"{RAW_PATH}/olist_order_payments_dataset.csv")
customers = pd.read_csv(f"{RAW_PATH}/olist_customers_dataset.csv")

# Use delivered orders only
orders = orders[orders["order_status"] == "delivered"]

# Merge datasets
df = orders.merge(payments, on="order_id", how="inner")
df = df.merge(customers, on="customer_id", how="left")

# Calculate lifetime value per customer
clv = (
    df.groupby("customer_unique_id")["payment_value"]
    .sum()
    .reset_index(name="lifetime_value")
)

# CLV Segmentation
clv["clv_segment"] = pd.qcut(
    clv["lifetime_value"],
    q=3,
    labels=["Low Value", "Medium Value", "High Value"]
)

# Save outputs
clv.to_csv(f"{PROCESSED_PATH}/customer_lifetime_value.csv", index=False)

print("Customer Lifetime Value analysis completed successfully.")
