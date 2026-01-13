from celery import Celery
from .config import settings
from .db import SessionLocal
from .models import Post
from .video_processing import prepare_all_formats
from .social.adapter import get_adapter
import requests
import tempfile, os

celery = Celery(__name__, broker=settings.REDIS_URL, backend=settings.REDIS_URL)

@celery.task(bind=True, name="process_and_post")
def process_and_post(self, post_id: int, file_path: str):
    """
    1) Prepare platform-specific videos (resize)
    2) Upload to storage
    3) For each platform call its adapter
    4) Update DB with results
    """
    db = SessionLocal()
    try:
        post = db.query(Post).filter(Post.id==post_id).first()
        post.status = "processing"
        db.commit()

        # Prepare formats & upload
        mapping = prepare_all_formats(file_path, post.original_filename or "video.mp4")
        post.s3_urls = mapping
        db.commit()

        results = {}
        all_success = True
        for platform in post.platforms:
            adapter = get_adapter(platform)
            video_url = mapping.get(platform)
            if not video_url:
                results[platform] = {"success": False, "error":"no video for platform"}
                all_success = False
                continue
            # You can pass extra metadata if needed
            res = adapter.post_video(video_url, post.caption or "", extra={})
            results[platform] = res
            if not res.get("success"):
                all_success = False

        post.result = results
        post.status = "posted" if all_success else "failed"
        db.commit()
    except Exception as e:
        post.status = "failed"
        post.result = {"error": str(e)}
        db.commit()
        raise
    finally:
        db.close()
        # optional: cleanup temp file
        try:
            if file_path.startswith("/tmp") and os.path.exists(file_path):
                os.unlink(file_path)
        except:
            pass
