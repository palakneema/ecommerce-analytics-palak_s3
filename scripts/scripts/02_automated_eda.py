import os
import pandas as pd
import boto3
from ydata_profiling import ProfileReport

# -------- CONFIG --------
BUCKET_NAME = "ecommerce-chatbot-palak"
LOCAL_DATA_PATH = "data/raw/olist_orders_dataset.csv"
LOCAL_REPORT_DIR = "reports"
REPORT_NAME = "olist_orders_eda_report.html"

S3_REPORT_PATH = f"reports/{REPORT_NAME}"

# -------- CREATE REPORT DIR --------
os.makedirs(LOCAL_REPORT_DIR, exist_ok=True)

# -------- LOAD DATA --------
df = pd.read_csv(LOCAL_DATA_PATH)

# -------- GENERATE EDA --------
profile = ProfileReport(
    df,
    title="Olist Orders Dataset - Automated EDA",
    explorative=True
)

local_report_path = os.path.join(LOCAL_REPORT_DIR, REPORT_NAME)
profile.to_file(local_report_path)

# -------- UPLOAD TO S3 --------
s3 = boto3.client("s3")
s3.upload_file(local_report_path, BUCKET_NAME, S3_REPORT_PATH)

print("EDA report generated and uploaded to S3 successfully.")
