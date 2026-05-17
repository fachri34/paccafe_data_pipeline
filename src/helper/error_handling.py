from minio import Minio
from io import BytesIO
import os
from datetime import datetime
from dotenv import load_dotenv
import pandas as pd

load_dotenv('.env')

MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY")
MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY")

def handle_error(data, bucket_name: str, table_name: str):

    try:

        # cek apakah data None
        if data is None:
            print(f"[ERROR] Data for table '{table_name}' is None")
            return

        # cek apakah dataframe kosong
        if isinstance(data, pd.DataFrame) and data.empty:
            print(f"[ERROR] DataFrame for table '{table_name}' is empty")
            return

        current_date = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Initialize MinIO client
        client = Minio(
            'localhost:9000',
            access_key=MINIO_ACCESS_KEY,
            secret_key=MINIO_SECRET_KEY,
            secure=False
        )

        # Create bucket if not exists
        if not client.bucket_exists(bucket_name):
            client.make_bucket(bucket_name)

        # Convert DataFrame to CSV
        csv_bytes = data.to_csv(index=False).encode('utf-8')
        csv_buffer = BytesIO(csv_bytes)

        # Upload file
        client.put_object(
            bucket_name=bucket_name,
            object_name=f"{table_name}_{current_date}.csv",
            data=csv_buffer,
            length=len(csv_bytes),
            content_type='application/csv'
        )

        print(f"[SUCCESS] Uploaded error file for {table_name}")

    except Exception as e:
        print(f"[FAILED] handle_error failed: {e}")