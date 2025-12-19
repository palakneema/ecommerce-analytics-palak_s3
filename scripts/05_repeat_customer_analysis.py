import pandas as pd
import os

RAW_PATH = "data/raw"
PROCESSED_PATH = "data/processed"
os.makedirs(PROCESSED_PATH, exist_ok=True)

# Load data
orders = pd.read_csv(f"{RAW_PATH}/olist_orders_dataset.csv")
customers = pd.read_csv(f"{RAW_PATH}/olist_customers_dataset.csv")

# Merge orders with customers
df = orders.merge(customers, on="customer_id", how="left")

# Count orders per customer
customer_orders = (
    df.groupby("customer_unique_id")["order_id"]
    .nunique()
    .reset_index(name="order_count")
)

# Identify repeat customers
customer_orders["is_repeat_customer"] = customer_orders["order_count"] > 1

# Summary
repeat_summary = {
    "total_customers": customer_orders.shape[0],
    "repeat_customers": customer_orders["is_repeat_customer"].sum(),
    "repeat_rate_percent": round(
        (customer_orders["is_repeat_customer"].sum() / customer_orders.shape[0]) * 100, 2
    )
}

# Save outputs
customer_orders.to_csv(f"{PROCESSED_PATH}/customer_order_counts.csv", index=False)
pd.DataFrame([repeat_summary]).to_csv(
    f"{PROCESSED_PATH}/repeat_customer_summary.csv", index=False
)

print("Repeat customer analysis completed successfully.")
