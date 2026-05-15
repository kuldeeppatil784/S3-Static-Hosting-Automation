import boto3
import random
import json

region = "ap-south-1"

s3 = boto3.client("s3", region_name=region)

bucket_name = "kuldeep-static-site-" + str(random.randint(1000,9999))

# Create bucket
s3.create_bucket(
    Bucket=bucket_name,
    CreateBucketConfiguration={
        'LocationConstraint': region
    }
)

# Enable website hosting
s3.put_bucket_website(
    Bucket=bucket_name,
    WebsiteConfiguration={
        'IndexDocument': {'Suffix': 'index.html'}
    }
)

# Public policy
policy = {
    "Version":"2012-10-17",
    "Statement":[{
        "Sid":"PublicRead",
        "Effect":"Allow",
        "Principal":"*",
        "Action":["s3:GetObject"],
        "Resource":[f"arn:aws:s3:::{bucket_name}/*"]
    }]
}

s3.put_bucket_policy(
    Bucket=bucket_name,
    Policy=json.dumps(policy)
)

print("Bucket Created:", bucket_name)
print("Save this bucket name")