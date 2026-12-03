from google.cloud import storage, bigquery
from pyspark.sql import SparkSession

# Initialize spark session
spark = SparkSession.builder.appName("GCS files to Archive").getOrCreate()

# GCS configuration variables
GCS_BUCKET = "dev-tcp-bq-datalake"

# Initialize GCS & BigQuery Clients
storage_client = storage.Client()
bucket = storage_client.bucket(GCS_BUCKET)

blobs = storage_client.list_blobs(GCS_BUCKET, prefix='landing/retailer_db/', delimiter='/')
existing_files = [blob.name for blob in blobs if blob.name.endswith(".json")]

if not existing_files:
  print("No files to archive")
else:
  for file in existing_files:
    source_blob = bucket.blob(file)
    file_name = file.split('/')[-1]
    date_part = file_name.split('_')[-1].split('.')[0]

    archive_path = f"landing/retailer_db/archive/{date_part}/{file_name}"
 
    moved_blob = bucket.rename_blob(source_blob, archive_path)

    print(f"source : {source_blob.name}")
    print(f"moved to : {moved_blob.name}")