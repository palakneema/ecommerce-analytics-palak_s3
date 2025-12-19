import os
import boto3

BUCKET_NAME = "ecommerce-chatbot-palak"
LOCAL_RAW_PATH = "data/raw"
S3_RAW_PREFIX = "raw"

s3 = boto3.client("s3")

for file_name in os.listdir(LOCAL_RAW_PATH):
    if file_name.endswith(".csv"):
        local_path = os.path.join(LOCAL_RAW_PATH, file_name)
        s3_path = f"{S3_RAW_PREFIX}/{file_name}"

        s3.upload_file(local_path, BUCKET_NAME, s3_path)
        print(f"Uploaded: {file_name}")

print("All raw CSV files uploaded to S3.")
