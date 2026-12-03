from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("ReadMySQLData").getOrCreate()

GCS_BUCKET = "dev-tcp-bq-datalake"
CONFIG_PATH = f"gs://{GCS_BUCKET}/configs/retailer_config.csv"

read_config_df = spark.read.csv(CONFIG_PATH, header=True)
read_config_df.show(truncate=False)

spark.stop()