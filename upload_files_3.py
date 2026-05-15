import boto3

region = "ap-south-1"
bucket_name = "kuldeep-static-site-6181"

s3 = boto3.client("s3", region_name=region)

# Upload files
s3.upload_file("index.html", bucket_name, "index.html",
               ExtraArgs={"ContentType":"text/html"})

s3.upload_file("style.css", bucket_name, "style.css",
               ExtraArgs={"ContentType":"text/css"})

print("Files Uploaded")

print("Website URL:")
print(f"http://{bucket_name}.s3-website-{region}.amazonaws.com")