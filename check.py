"""Silent setup check. Prints one JSON line: which local tools are ready.

usage: python check.py
"""
import importlib.util
import json
import shutil
import subprocess


def filters_ok(exe):
    try:
        out = subprocess.run([exe, "-hide_banner", "-filters"], capture_output=True, text=True).stdout
    except OSError:
        return False
    return " ass " in out and " drawtext " in out


ff = shutil.which("ffmpeg")
bundled = None
if importlib.util.find_spec("imageio_ffmpeg"):
    import imageio_ffmpeg
    bundled = imageio_ffmpeg.get_ffmpeg_exe()
ffmpeg_ready = any(filters_ok(x) for x in (ff, bundled) if x)
print(json.dumps({
    "ffmpeg": ffmpeg_ready,
    "ffmpeg_fix": None if ffmpeg_ready else "pip3 install imageio-ffmpeg",
    "edge_tts": bool(importlib.util.find_spec("edge_tts")),
    "edge_tts_fix": "pip3 install edge-tts",
}))
