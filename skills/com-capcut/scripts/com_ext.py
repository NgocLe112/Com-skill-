"""Mo rong MCP VectCutAPI cho COM Design.

Them tool: transcribe_vi, normalize_video, check_draft.
Sua: add_subtitle mac dinh chu ngang (vertical=False), nhan dung kieu bool.
Nap tu cuoi mcp_server.py bang: import com_ext; com_ext.install(globals())
"""
import os
import sys
import json
import glob
import shutil
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
_MODEL = {}

NEW_TOOLS = [
    {
        "name": "transcribe_vi",
        "description": "Boc loi tieng Viet tu video/audio tren may thanh file .srt bang faster-whisper (offline). "
                       "Tra ve duong dan .srt va noi dung de bien tap. Video 1 phut mat khoang 1 phut.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "video_path": {"type": "string", "description": "Duong dan video/audio tren may"},
                "out_srt": {"type": "string", "description": "Noi luu .srt (mac dinh: canh video)"},
                "model": {"type": "string", "default": "large-v3-turbo", "description": "Model whisper"},
                "max_chars": {"type": "integer", "default": 40, "description": "So ky tu toi da moi dong"}
            },
            "required": ["video_path"]
        }
    },
    {
        "name": "normalize_video",
        "description": "Chuyen video (vd. iPhone co co xoay) thanh MP4 doc 1080x1920 H.264 de dung ban nhap. "
                       "Khong sua file goc. Tra ve duong dan va do dai.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "video_path": {"type": "string", "description": "Duong dan video goc"},
                "out_path": {"type": "string", "description": "Noi luu (mac dinh: <ten>_1080x1920.mp4)"},
                "width": {"type": "integer", "default": 1080},
                "height": {"type": "integer", "default": 1920}
            },
            "required": ["video_path"]
        }
    },
    {
        "name": "check_draft",
        "description": "Kiem tra ban nhap da luu: liet ke track, file media thieu, chu doc/ngang. "
                       "Goi sau save_draft vi save_draft van bao success khi thieu file.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "draft_id": {"type": "string", "description": "draft_id (thu muc dfd_... trong VectCutAPI)"},
                "project_name": {"type": "string", "description": "Hoac ten du an trong CapCut"}
            }
        }
    }
]


def _tool(name):
    t = shutil.which(name)
    if t:
        return t
    c = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "WinGet", "Links", name + ".exe")
    return c if os.path.exists(c) else name


def _duration(path):
    out = subprocess.run([_tool("ffprobe"), "-v", "error", "-show_entries", "format=duration",
                          "-of", "default=nw=1:nk=1", path], capture_output=True, text=True)
    try:
        return float(out.stdout.strip())
    except ValueError:
        return None


def _ts(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h:02}:{m:02}:{s:06.3f}".replace(".", ",")


def transcribe_vi(video_path, out_srt=None, model="large-v3-turbo", max_chars=40):
    import numpy as np
    from faster_whisper import WhisperModel
    if not os.path.isfile(video_path):
        raise FileNotFoundError(video_path)
    out_srt = out_srt or os.path.splitext(video_path)[0] + ".srt"
    if model not in _MODEL:
        _MODEL[model] = WhisperModel(model, device="cpu", compute_type="int8")
    raw = subprocess.run([_tool("ffmpeg"), "-v", "error", "-i", video_path, "-vn", "-ac", "1",
                          "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
    segments, _ = _MODEL[model].transcribe(audio, language="vi", word_timestamps=True,
                                           vad_filter=True, beam_size=5)
    cues = []
    for seg in segments:
        words = [w for w in (seg.words or []) if w.word.strip()]
        if not words:
            cues.append((seg.start, seg.end, seg.text.strip()))
            continue
        cur, start, end = "", None, None
        for w in words:
            word = w.word.strip()
            cand = (cur + " " + word).strip()
            if cur and len(cand) > max_chars:
                cues.append((start, end, cur))
                cur, start = word, w.start
            else:
                start = w.start if start is None else start
                cur = cand
            end = w.end
        if cur:
            cues.append((start, end, cur))
    text = "".join(f"{i}\n{_ts(a)} --> {_ts(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(cues, 1))
    with open(out_srt, "w", encoding="utf-8") as f:
        f.write(text)
    return {"srt_path": out_srt, "lines": len(cues), "duration": _duration(video_path), "srt": text}


def normalize_video(video_path, out_path=None, width=1080, height=1920):
    if not os.path.isfile(video_path):
        raise FileNotFoundError(video_path)
    out_path = out_path or os.path.splitext(video_path)[0] + f"_{width}x{height}.mp4"
    vf = (f"scale={width}:{height}:force_original_aspect_ratio=decrease,"
          f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,setsar=1")
    subprocess.run([_tool("ffmpeg"), "-y", "-v", "error", "-i", video_path, "-vf", vf,
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out_path],
                   check=True, capture_output=True)
    return {"out_path": out_path, "duration": _duration(out_path), "width": width, "height": height}


def check_draft(draft_id=None, project_name=None):
    cands = []
    if draft_id:
        cands.append(os.path.join(HERE, draft_id))
    if project_name:
        cands.append(os.path.join(os.environ.get("LOCALAPPDATA", ""), "CapCut", "User Data",
                                  "Projects", "com.lveditor.draft", project_name))
    folder = next((c for c in cands if os.path.isdir(c)), None)
    if not folder:
        raise FileNotFoundError("Khong tim thay ban nhap: " + ", ".join(cands))
    info = None
    for name in ("draft_info.json", "draft_content.json"):
        p = os.path.join(folder, name)
        if os.path.isfile(p):
            try:
                info = json.load(open(p, encoding="utf-8"))
                break
            except Exception:
                continue
    if info is None:
        raise ValueError("Khong doc duoc draft_info.json/draft_content.json (co the CapCut da ma hoa)")
    m = info.get("materials", {})
    media, missing = [], []
    for kind in ("videos", "audios"):
        for it in m.get(kind, []):
            p = it.get("path", "")
            ok = bool(p) and os.path.isfile(p)
            media.append({"type": it.get("type", kind), "path": p, "exists": ok})
            if not ok:
                missing.append(p or it.get("material_name", "?"))
    texts = m.get("texts", [])
    return {
        "folder": folder,
        "ok": not missing and not any(t.get("typesetting") == 1 for t in texts),
        "canvas": info.get("canvas_config"),
        "duration_s": (info.get("duration") or 0) / 1e6,
        "tracks": [{"type": t.get("type"), "name": t.get("name"), "segments": len(t.get("segments", []))}
                   for t in info.get("tracks", [])],
        "missing_files": missing,
        "vertical_texts": sum(1 for t in texts if t.get("typesetting") == 1),
        "media": media,
    }


def _as_bool(v):
    if isinstance(v, str):
        return v.strip().lower() in ("1", "true", "yes", "y")
    return bool(v)


def install(g):
    tools = g["TOOLS"]
    for t in tools:
        props = t["inputSchema"]["properties"]
        if t["name"] == "add_subtitle":
            props["vertical"] = {"type": "boolean", "default": False, "description": "Chu doc (mac dinh ngang)"}
            props["font"]["description"] = "Font, vd Inter_Black (nen dat de tranh loi)"
        if t["name"] == "add_video":
            props["duration"] = {"type": "number", "description": "Do dai video goc (giay), nen truyen"}
    tools.extend(NEW_TOOLS)
    original = g["execute_tool"]
    handlers = {"transcribe_vi": transcribe_vi, "normalize_video": normalize_video, "check_draft": check_draft}

    def execute_tool(tool_name, arguments):
        arguments = dict(arguments or {})
        if tool_name in handlers:
            old = sys.stdout
            sys.stdout = sys.stderr
            try:
                return {"success": True, "result": handlers[tool_name](**arguments)}
            except Exception as e:
                return {"success": False, "error": f"{type(e).__name__}: {e}"}
            finally:
                sys.stdout = old
        if tool_name == "add_subtitle":
            arguments["vertical"] = _as_bool(arguments.get("vertical", False))
            if not arguments.get("font"):
                arguments["font"] = "Inter_Black"
        return original(tool_name, arguments)

    g["execute_tool"] = execute_tool
