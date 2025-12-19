import pandas as pd
import os
import matplotlib.pyplot as plt

# --------------------
# PATHS
# --------------------
DATA_PATH = "data/raw/olist_orders_dataset.csv"
OUTPUT_DIR = "data/processed"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# --------------------
# LOAD DATA
# --------------------
df = pd.read_csv(DATA_PATH)

# Convert to datetime
df["order_purchase_timestamp"] = pd.to_datetime(
    df["order_purchase_timestamp"]
)

# --------------------
# DAILY ORDERS
# --------------------
daily_orders = (
    df
    .groupby(df["order_purchase_timestamp"].dt.date)
    .size()
    .reset_index(name="order_count")
)

daily_orders.to_csv(
    f"{OUTPUT_DIR}/daily_orders.csv",
    index=False
)

# --------------------
# MONTHLY ORDERS
# --------------------
monthly_orders = (
    df
    .groupby(df["order_purchase_timestamp"].dt.to_period("M"))
    .size()
    .reset_index(name="order_count")
)

monthly_orders["order_purchase_timestamp"] = (
    monthly_orders["order_purchase_timestamp"].astype(str)
)

monthly_orders.to_csv(
    f"{OUTPUT_DIR}/monthly_orders.csv",
    index=False
)

# --------------------
# PLOT MONTHLY TREND
# --------------------
plt.figure(figsize=(10, 5))
plt.plot(
    monthly_orders["order_purchase_timestamp"],
    monthly_orders["order_count"],
    marker="o"
)
plt.xticks(rotation=45)
plt.title("Monthly Order Trend")
plt.xlabel("Month")
plt.ylabel("Number of Orders")
plt.tight_layout()

plt.savefig(f"{OUTPUT_DIR}/monthly_order_trend.png")
plt.close()

print("Temporal analysis completed successfully.")
