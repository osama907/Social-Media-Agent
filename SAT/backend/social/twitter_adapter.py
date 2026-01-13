from .adapter import SocialAdapter
import time

class TwitterAdapter(SocialAdapter):
    def post_video(self, video_url: str, caption: str, extra: dict):
        # Use Twitter API v2 or v1.1 chunked media upload + create tweet containing media_id
        time.sleep(1)
        return {"success": True, "post_id": "tw_fake_"+str(int(time.time())), "raw": {"note":"stub"}}
