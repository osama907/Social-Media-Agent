from abc import ABC, abstractmethod
from typing import Dict, Any

class SocialAdapter(ABC):
    @abstractmethod
    def post_video(self, video_url: str, caption: str, extra: Dict[str,Any]) -> Dict[str,Any]:
        """Post a video and return result dict {success:bool, post_id:..., raw:...}"""

# factory to pick adapter
from .linkedin_adapter import LinkedInAdapter
from .instagram_adapter import InstagramAdapter
from .facebook_adapter import FacebookAdapter
from .twitter_adapter import TwitterAdapter
from .tiktok_adapter import TikTokAdapter

ADAPTERS = {
    "linkedin": LinkedInAdapter,
    "instagram": InstagramAdapter,
    "facebook": FacebookAdapter,
    "twitter": TwitterAdapter,
    "tiktok": TikTokAdapter,
}

def get_adapter(platform_name: str) -> SocialAdapter:
    cls = ADAPTERS.get(platform_name)
    if not cls:
        raise ValueError("No adapter for platform: "+platform_name)
    return cls()
