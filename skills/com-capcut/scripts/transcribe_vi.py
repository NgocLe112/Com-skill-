"""Boc loi tieng Viet thanh .srt bang faster-whisper (chay tren may).
Dung: python transcribe_vi.py VIDEO [OUT.srt]
"""
import sys, os, time

video = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(video)[0] + ".srt"
MAX_CHARS = 40

from faster_whisper import WhisperModel
import shutil, subprocess
import numpy as np

def find_tool(n):
    t = shutil.which(n)
    if t:
        return t
    c = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "WinGet", "Links", n + ".exe")
    return c if os.path.exists(c) else n

def load_audio(path):
    raw = subprocess.run([find_tool("ffmpeg"), "-v", "error", "-i", path, "-vn", "-ac", "1",
                          "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0

t0 = time.time()
print("Dang tai/nap model large-v3-turbo (lan dau ~1.6 GB)...", flush=True)
model = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
print(f"Nap model xong sau {time.time()-t0:.0f}s. Dang boc loi...", flush=True)
segments, info = model.transcribe(load_audio(video), language="vi", word_timestamps=True,
                                  vad_filter=True, beam_size=5)

def ts(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h:02}:{m:02}:{s:06.3f}".replace(".", ",")

cues = []
for seg in segments:
    words = list(seg.words or [])
    if not words:
        cues.append((seg.start, seg.end, seg.text.strip()))
        continue
    cur, start = "", None
    for w in words:
        word = w.word.strip()
        if not word:
            continue
        cand = (cur + " " + word).strip()
        if cur and len(cand) > MAX_CHARS:
            cues.append((start, prev_end, cur))
            cur, start = word, w.start
        else:
            if start is None:
                start = w.start
            cur = cand
        prev_end = w.end
    if cur:
        cues.append((start, prev_end, cur))

with open(out, "w", encoding="utf-8") as f:
    for i, (a, b, t) in enumerate(cues, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{t}\n\n")
print(f"XONG: {len(cues)} dong phu de -> {out} ({time.time()-t0:.0f}s)", flush=True)
