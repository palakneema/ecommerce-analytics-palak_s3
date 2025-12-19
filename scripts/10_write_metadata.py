import json
import boto3
from datetime import datetime
import os

BUCKET_NAME = "ecommerce-chatbot-palak"
S3_METADATA_KEY = "metadata/pipeline_run.json"

LOCAL_METADATA_PATH = "data/metadata/pipeline_run.json"

os.makedirs("data/metadata", exist_ok=True)

metadata = {
    "pipeline_name": "ecommerce-analytics",
    "last_run": datetime.utcnow().isoformat(),
    "status": "SUCCESS",
    "outputs": [
        "processed/",
        "processed/anomalies/",
        "reports/"
    ]
}

# Write locally
with open(LOCAL_METADATA_PATH, "w") as f:
    json.dump(metadata, f, indent=2)

# Upload to S3
s3 = boto3.client("s3")
s3.upload_file(
    LOCAL_METADATA_PATH,
    BUCKET_NAME,
    S3_METADATA_KEY
)

print("Pipeline metadata written and uploaded successfully.")
