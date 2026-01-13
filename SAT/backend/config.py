import os
from dotenv import load_dotenv
load_dotenv()

class Settings:
    DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:password@db:5432/social")
    REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")
    S3_BUCKET = os.getenv("S3_BUCKET", "")
    S3_ACCESS_KEY = os.getenv("S3_ACCESS_KEY", "")
    S3_SECRET_KEY = os.getenv("S3_SECRET_KEY", "")
    S3_REGION = os.getenv("S3_REGION", "us-east-1")
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret")
    ALLOWED_PLATFORMS = ["linkedin","instagram","facebook","twitter","tiktok","pinterest"]

settings = Settings()
