import os
import uuid
from .config import settings

USE_S3 = bool(settings.S3_BUCKET and settings.S3_ACCESS_KEY and settings.S3_SECRET_KEY)

if USE_S3:
    import boto3
    s3 = boto3.client(
        "s3",
        aws_access_key_id=settings.S3_ACCESS_KEY,
        aws_secret_access_key=settings.S3_SECRET_KEY,
        region_name=settings.S3_REGION,
    )

def save_local(file_bytes: bytes, filename: str):
    out_dir = os.path.abspath("./uploads")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, filename)
    with open(path, "wb") as f:
        f.write(file_bytes)
    return path

def upload_file_bytes(file_bytes: bytes, filename: str, content_type: str="video/mp4"):
    key = f"{uuid.uuid4().hex}_{filename}"
    if USE_S3:
        s3.put_object(Bucket=settings.S3_BUCKET, Key=key, Body=file_bytes, ContentType=content_type)
        url = f"https://{settings.S3_BUCKET}.s3.amazonaws.com/{key}"
        return url
    else:
        path = save_local(file_bytes, key)
        return f"local://{path}"
