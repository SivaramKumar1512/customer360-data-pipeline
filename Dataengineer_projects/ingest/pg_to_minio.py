# ingest/pg_to_minio.py
import pandas as pd
import sqlalchemy as sa
import boto3
from io import BytesIO
import os

DB = "postgresql://pguser:pgpass@localhost:5432/customerdb"
engine = sa.create_engine(DB)

s3 = boto3.client('s3',
    endpoint_url='http://localhost:9000',
    aws_access_key_id='minioadmin',
    aws_secret_access_key='minioadmin',
    region_name='us-east-1'
)

def upload_df_to_minio(df, bucket, key):
    bio = BytesIO()
    df.to_csv(bio, index=False)
    bio.seek(0)
    s3.put_object(Bucket=bucket, Key=key, Body=bio.getvalue())
    print('Uploaded', key)

def main():
    tables = ['customers','products','transactions']
    bucket = 'customer360-raw'
    with engine.connect() as conn:
        for t in tables:
            try:
                df = pd.read_sql_table(t, conn)
                upload_df_to_minio(df, bucket, f'raw/{t}.csv')
            except Exception as e:
                print('Error reading table', t, e)

if __name__ == '__main__':
    main()
