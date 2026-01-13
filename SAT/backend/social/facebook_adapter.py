from .adapter import SocialAdapter
import time

class FacebookAdapter(SocialAdapter):
    def post_video(self, video_url: str, caption: str, extra: dict):
        # Use Facebook Graph API for page videos.
        time.sleep(1)
        return {"success": True, "post_id": "fb_fake_"+str(int(time.time())), "raw": {"note":"stub"}}
