from .adapter import SocialAdapter
import time

class TikTokAdapter(SocialAdapter):
    def post_video(self, video_url: str, caption: str, extra: dict):
        # TikTok for Business API may allow server-side video upload (developer account)
        time.sleep(1)
        return {"success": True, "post_id": "tt_fake_"+str(int(time.time())), "raw": {"note":"stub"}}
