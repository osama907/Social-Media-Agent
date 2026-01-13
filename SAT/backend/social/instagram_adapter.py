from .adapter import SocialAdapter
import time

class InstagramAdapter(SocialAdapter):
    def post_video(self, video_url: str, caption: str, extra: dict):
        # Real: use Meta Graph API / Instagram Content Publishing API: requires Business/Creator account linked to a Facebook Page.
        time.sleep(1)
        return {"success": True, "post_id": "ig_fake_"+str(int(time.time())), "raw": {"note":"stub"}}
