from sqlalchemy import Column, Integer, String, Text, DateTime, JSON, Boolean
from sqlalchemy.sql import func
from .db import Base

class Post(Base):
    __tablename__ = "posts"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(256), nullable=True)
    caption = Column(Text, nullable=True)
    original_filename = Column(String(512))
    s3_urls = Column(JSON, default={})  # mapping platform -> s3 url
    platforms = Column(JSON)  # list of platform names
    status = Column(String(64), default="pending")  # pending, processing, posted, failed
    result = Column(JSON, default={})
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    posted_at = Column(DateTime(timezone=True), nullable=True)
