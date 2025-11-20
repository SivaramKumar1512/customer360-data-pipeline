# scripts/create_minio_bucket.py
import boto3
s3 = boto3.client('s3',
    endpoint_url='http://localhost:9000',
    aws_access_key_id='minioadmin',
    aws_secret_access_key='minioadmin',
    region_name='us-east-1'
)
buckets = ['customer360-raw','customer360-processed']
for bucket in buckets:
    try:
        s3.create_bucket(Bucket=bucket)
        print('Created', bucket)
    except Exception as e:
        print('Bucket exists or error for', bucket, e)
