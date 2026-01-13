from fastapi import FastAPI, UploadFile, File, Depends, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from .db import get_db, engine
from .models import Base, Post
from .schemas import PostCreate, PostOut
from .storage import save_local, upload_file_bytes
from .tasks import process_and_post
from .config import settings
import shutil, tempfile, os
from typing import List

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Social Poster")

@app.post("/upload", response_model=PostOut)
async def upload(file: UploadFile = File(...), body: PostCreate = Depends(), db: Session = Depends(get_db)):
    # Save incoming file to temp then dispatch processing task
    if file.content_type.split("/")[0] != "video":
        raise HTTPException(400, "Only video files supported in this demo.")
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1])
    contents = await file.read()
    tmp.write(contents)
    tmp.flush()
    tmp.close()

    post = Post(
        title=body.title,
        caption=body.caption,
        original_filename=file.filename,
        platforms=body.platforms,
        status="pending",
    )
    db.add(post)
    db.commit()
    db.refresh(post)

    # dispatch celery task
    process_and_post.delay(post.id, tmp.name)

    return post

@app.get("/posts", response_model=List[PostOut])
def list_posts(db: Session = Depends(get_db)):
    posts = db.query(Post).order_by(Post.created_at.desc()).limit(50).all()
    return posts

@app.get("/health")
def health():
    return {"ok": True}
