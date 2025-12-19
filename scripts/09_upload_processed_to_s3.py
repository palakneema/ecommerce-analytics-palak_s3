import os
import boto3

# ========== CONFIG ==========
BUCKET_NAME = "ecommerce-chatbot-palak"
LOCAL_PROCESSED_PATH = "data/processed"
S3_PROCESSED_PREFIX = "processed"

s3 = boto3.client("s3")


def upload_folder_to_s3(local_folder, s3_prefix):
    for root, _, files in os.walk(local_folder):
        for file in files:
            local_file_path = os.path.join(root, file)

            # Create S3 key with folder structure preserved
            relative_path = os.path.relpath(local_file_path, local_folder)
            s3_key = f"{s3_prefix}/{relative_path}".replace("\\", "/")

            print(f"⬆️ Uploading: {relative_path}")
            s3.upload_file(local_file_path, BUCKET_NAME, s3_key)

    print("✅ All processed files uploaded to S3 successfully.")


if __name__ == "__main__":
    upload_folder_to_s3(LOCAL_PROCESSED_PATH, S3_PROCESSED_PREFIX)
