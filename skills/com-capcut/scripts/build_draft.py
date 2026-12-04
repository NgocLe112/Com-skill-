"""Dung ban nhap CapCut 9:16 tu 1 video + 1 file .srt bang VectCutAPI.
Dung: python build_draft.py VIDEO SRT TEN_DU_AN
Chay tu thu muc VectCutAPI (de nap config.json va template).
"""
import sys, os, json, subprocess

video, srt, name = sys.argv[1], sys.argv[2], sys.argv[3]
here = os.path.dirname(os.path.abspath(__file__))
app = os.path.join(here, "VectCutAPI") if os.path.isdir(os.path.join(here, "VectCutAPI")) else here
os.chdir(app)
sys.path.insert(0, app)

from create_draft import get_or_create_draft
from add_video_track import add_video_track
from add_subtitle_impl import add_subtitle_impl
from save_draft_impl import save_draft_impl

def find_tool(n):
    import shutil
    t = shutil.which(n)
    if t:
        return t
    c = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "WinGet", "Links", n + ".exe")
    return c if os.path.exists(c) else n

FFMPEG, FFPROBE = find_tool("ffmpeg"), find_tool("ffprobe")

def probe_duration(p):
    try:
        out = subprocess.run([FFPROBE, "-v", "error", "-show_entries", "format=duration",
                              "-of", "default=nw=1:nk=1", p], capture_output=True, text=True)
        return float(out.stdout.strip())
    except Exception:
        return None

# Ban doc that 1080x1920 (bo co xoay cua iPhone), khong dung vao file goc
norm = os.path.splitext(video)[0] + "_1080x1920.mp4"
if video.endswith("_1080x1920.mp4"):
    norm = video
elif not os.path.exists(norm):
    print("Dang chuyen video sang 1080x1920...", flush=True)
    subprocess.run([FFMPEG, "-y", "-v", "error", "-i", video,
                    "-vf", "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", norm], check=True)
video = norm
dur = probe_duration(video)
print("Do dai video:", dur)

draft_id, _ = get_or_create_draft(width=1080, height=1920)
print("draft_id:", draft_id)

r = add_video_track(video_url=video, draft_id=draft_id, width=1080, height=1920,
                    start=0, end=dur, duration=dur, track_name="main")
print("add_video:", r)

r = add_subtitle_impl(srt_path=srt, draft_id=draft_id, track_name="subtitle", font="Inter_Black", vertical=False,
                      font_size=7.0, bold=True, font_color="#FFFFFF",
                      border_color="#000000", border_width=40.0, border_alpha=1.0,
                      transform_y=-0.55, width=1080, height=1920)
print("add_subtitle:", r)

r = save_draft_impl(draft_id, project_name=name, auto_deploy=True)
print("save_draft:", json.dumps(r, ensure_ascii=False))
