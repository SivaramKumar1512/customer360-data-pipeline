# jobs/curate_pandas.py (lightweight pandas alternative)

import pandas as pd
import boto3
from io import BytesIO
import os

s3 = boto3.client('s3', endpoint_url='http://localhost:9000',
                  aws_access_key_id='minioadmin', aws_secret_access_key='minioadmin')

def read_csv_from_s3(bucket,key):
    obj = s3.get_object(Bucket=bucket, Key=key)
    return pd.read_csv(obj['Body'])

def main():
    cust = read_csv_from_s3('customer360-raw','raw/customers.csv')
    tx = read_csv_from_s3('customer360-raw','raw/transactions.csv')
    prod = read_csv_from_s3('customer360-raw','raw/products.csv')

    tx['amount'] = pd.to_numeric(tx['amount'], errors='coerce').fillna(0)
    agg = tx.groupby('customer_id').agg(
        lifetime_value=('amount','sum'),
        avg_order_value=('amount','mean'),
        purchase_count=('transaction_id','count')
    ).reset_index()

    customer360 = cust.merge(agg, on='customer_id', how='left')
    os.makedirs('data', exist_ok=True)
    customer360.to_parquet('data/customer360.parquet', index=False)
    print('Wrote data/customer360.parquet')

if __name__ == '__main__':
    main()
