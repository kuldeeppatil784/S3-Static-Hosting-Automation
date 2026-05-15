import boto3
import json

bucket_name = "kuldeep-static-site-6181"

s3 = boto3.client("s3")

policy = {
    "Version":"2012-10-17",
    "Statement":[{
        "Effect":"Allow",
        "Principal":"*",
        "Action":"s3:GetObject",
        "Resource":[f"arn:aws:s3:::{bucket_name}/*"]
    }]
}

s3.put_bucket_policy(
    Bucket=bucket_name,
    Policy=json.dumps(policy)
)

print("Policy Applied Successfully")