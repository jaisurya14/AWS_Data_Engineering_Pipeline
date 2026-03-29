import boto3
import pandas as pd
from io import StringIO

def extract():
    s3 = boto3.client('s3')

    bucket = "my-data-sales"
    key = "sales.csv"

    response = s3.get_object(Bucket=bucket, Key=key)
    data = response['Body'].read().decode('utf-8')

    df = pd.read_csv(StringIO(data))

    print("Data extracted from S3")
    return df
