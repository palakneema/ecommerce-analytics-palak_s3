import os
import pandas as pd
from scipy import stats

# -----------------------------
# Paths
# -----------------------------
PROCESSED_PATH = "data/processed"
ANOMALY_PATH = f"{PROCESSED_PATH}/anomalies"

# Create anomalies folder if it doesn't exist
os.makedirs(ANOMALY_PATH, exist_ok=True)

# -----------------------------
# Load data
# -----------------------------
df = pd.read_csv(f"{PROCESSED_PATH}/daily_revenue.csv")

# Ensure date column is datetime (optional safety)
if "order_date" in df.columns:
    df["order_date"] = pd.to_datetime(df["order_date"])

# -----------------------------
# Anomaly detection using Z-score
# -----------------------------
df["z_score"] = stats.zscore(df["payment_value"])
df["is_anomaly"] = df["z_score"].abs() > 3

# -----------------------------
# Save anomalies
# -----------------------------
anomalies = df[df["is_anomaly"]]

anomalies.to_csv(
    f"{ANOMALY_PATH}/revenue_anomalies.csv",
    index=False
)

print("Revenue anomaly detection completed successfully.")
