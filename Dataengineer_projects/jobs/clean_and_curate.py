# jobs/clean_and_curate.py (PySpark version)
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum as _sum, avg as _avg, count as _count

endpoint = "http://localhost:9000"
access_key = "minioadmin"
secret_key = "minioadmin"
bucket = "customer360-raw"
out_bucket = "customer360-processed"

spark = SparkSession.builder.appName("clean_curate").getOrCreate()
hadoop_conf = spark._jsc.hadoopConfiguration()
hadoop_conf.set("fs.s3a.endpoint", endpoint)
hadoop_conf.set("fs.s3a.access.key", access_key)
hadoop_conf.set("fs.s3a.secret.key", secret_key)
hadoop_conf.set("fs.s3a.path.style.access", "true")
hadoop_conf.set("fs.s3a.impl","org.apache.hadoop.fs.s3a.S3AFileSystem")

base_s3 = f"s3a://{bucket}/raw"
customers = spark.read.option("header",True).csv(f"{base_s3}/customers.csv")
transactions = spark.read.option("header",True).csv(f"{base_s3}/transactions.csv")
products = spark.read.option("header",True).csv(f"{base_s3}/products.csv")

# Basic cleansing
customers = customers.dropna(subset=['customer_id','email'])
transactions = transactions.dropna(subset=['transaction_id','customer_id','amount'])

# Join and aggregate
tx = transactions.join(products, transactions.product_id == products.product_id, 'left')                          .select('transaction_id','customer_id','amount','transaction_date')

cust_agg = tx.groupBy('customer_id')             .agg(
        _sum(col('amount').cast('double')).alias('lifetime_value'),
        _avg(col('amount').cast('double')).alias('avg_order_value'),
        _count('transaction_id').alias('purchase_count')
    )

customer360 = customers.join(cust_agg, customers.customer_id == cust_agg.customer_id, 'left')             .select(customers.customer_id, customers.first_name, customers.last_name, customers.email,
            cust_agg.lifetime_value, cust_agg.avg_order_value, cust_agg.purchase_count)

out_s3 = f"s3a://{out_bucket}/curated"
customer360.write.mode('overwrite').parquet(out_s3)
print('Wrote customer_360 to', out_s3)
spark.stop()
