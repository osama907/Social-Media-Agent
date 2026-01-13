import tempfile, os
from moviepy.editor import VideoFileClip, vfx
from .storage import upload_file_bytes

FORMATS = {
    "square": {"w":1080,"h":1080},
    "vertical": {"w":1080,"h":1920},
    "landscape": {"w":1920,"h":1080},
}

def resize_for_platform(input_path: str, target: str):
    """Return bytes of resized video for given 'target' (square, vertical, landscape)."""
    size = FORMATS.get(target)
    if size is None:
        raise ValueError("Unknown target")
    clip = VideoFileClip(input_path)
    # resize & letterbox/crop approach
    # Use moviepy to resize while preserving aspect — center crop if necessary
    w,h = size["w"], size["h"]
    # first scale preserving aspect to fit
    clip_resized = clip.resize(height=h) if clip.h/clip.w > h/w else clip.resize(width=w)
    # then crop center
    clip_cropped = clip_resized.crop(x_center=clip_resized.w/2, y_center=clip_resized.h/2, width=w, height=h)
    # write to temp file
    tmp = tempfile.NamedTemporaryFile(suffix=".mp4", delete=False)
    out_path = tmp.name
    clip_cropped.write_videofile(out_path, codec="libx264", audio_codec="aac", threads=2, verbose=False, logger=None)
    tmp.close()
    with open(out_path,"rb") as f:
        data = f.read()
    os.unlink(out_path)
    return data

def prepare_all_formats(input_path: str, orig_filename: str):
    """
    Prepare a dict platform->(format, url) by generating bytes for required formats and uploading them.
    Returns a dict e.g. {'instagram':'https://...','tiktok': '...'}
    """
    mapping = {}
    # Example mapping - can be extended / improved
    platform_to_format = {
        "instagram":"square",
        "facebook":"landscape",
        "linkedin":"landscape",
        "twitter":"landscape",
        "tiktok":"vertical",
        "pinterest":"vertical",
    }
    for platform, fmt in platform_to_format.items():
        try:
            bytes_v = resize_for_platform(input_path, fmt)
            url = upload_file_bytes(bytes_v, f"{platform}_{orig_filename}", content_type="video/mp4")
            mapping[platform] = url
        except Exception as e:
            mapping[platform] = None
    return mapping
