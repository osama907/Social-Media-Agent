from pydantic import BaseModel
from typing import List, Optional, Dict

class PostCreate(BaseModel):
    title: Optional[str]
    caption: Optional[str]
    platforms: List[str]

class PostOut(BaseModel):
    id: int
    title: Optional[str]
    caption: Optional[str]
    original_filename: str
    platforms: List[str]
    status: str
    s3_urls: Dict[str,str]
    result: Optional[Dict]

    class Config:
        orm_mode = True
