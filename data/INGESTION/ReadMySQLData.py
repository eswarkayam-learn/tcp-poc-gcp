from datetime import datetime
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("ReadMySQLData").getOrCreate()

GCS_BUCKET = "dev-tcp-bq-datalake"
CONFIG_PATH = f"gs://{GCS_BUCKET}/configs/retailer_config.csv"
LANDING_PATH = f"gs://{GCS_BUCKET}/landing/retailer_db/"

MYSQL_CONFIG = {
    "url": "jdbc:mysql://34.67.200.14:3306/tcp_poc_mysql?useSSL=TRUE&allowPublicKeyRetrieval=true&connectTimeout=10000",
    "driver": "com.mysql.cj.jdbc.Driver",
    "user": "ekayam",
    "pwd": "Awsvillasbi#2026"
}

# Generate current date string
current_date = datetime.now().strftime("%Y%m%d")

# Reading config file
read_config_df = spark.read.csv(CONFIG_PATH, header=True)

# creating json for each table with current date
for tbl in read_config_df.collect():
    
    try:
        read_sql_df = (
        spark.read.format("jdbc")
                  .option("url", MYSQL_CONFIG["url"])
                  .option("driver", MYSQL_CONFIG["driver"])
                  .option("user", MYSQL_CONFIG["user"])
                  .option("password", MYSQL_CONFIG["pwd"])
                  .option("dbtable", tbl.tablename)
                  .load())
        
        file_name = f"{tbl.tablename}_{current_date}.json"
        
        read_sql_df.toPandas().to_json(f"{LANDING_PATH}{file_name}", orient="records", lines=True)
        
        print(f"Successfully exported the table: {tbl.tablename} into GCS")
        
    except Exception as e:
        print(f"failed to export the {tbl.tablename}: {str(e)}")