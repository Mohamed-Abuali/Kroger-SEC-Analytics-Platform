from dotenv import load_dotenv
import boto3
import os
from pathlib import Path

load_dotenv()


s3 = boto3.client(
    's3',
    aws_access_key_id=os.getenv('aws_access_key_id'),
    aws_secret_access_key=os.getenv('aws_secret_access_key'),
    region_name=os.getenv('aws_region_name')
)

bucket_name='amzn-kroger-raw'
file_path=Path('./raw/online_retail_II.xlsx')
s3_file_name='online_retail_II.xlsx'
try:
    s3.upload_file(
        file_path,
        bucket_name,
        s3_file_name
    )
    print("upload done")
except (FileNotFoundError) as e:
    print(f" upload failed : {e}")





