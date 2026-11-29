#!/usr/bin/env python3
"""COM Design video editor: cut silences, burn Vietnamese subtitles, normalise loudness,
and export a vertical 1080x1920 short. Needs only Python 3.8+ and FFmpeg (no internet).

Examples
  python com_video.py check
  python com_video.py edit in.mp4 -o out.mp4 --cut-silence --srt phu_de.srt --vertical --loudnorm
  python com_video.py edit in.mp4 -o out.mp4 --vertical --logo logo.png
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.normpath(os.path.join(HERE, "..", "assets", "fonts"))


def fail(msg):
    print("LỖI: " + msg, file=sys.stderr)
    sys.exit(1)


def tool(name):
    path = shutil.which(name)
    if not path:
        fail(
            f"không tìm thấy {name}. Cài FFmpeg: Windows `winget install Gyan.FFmpeg`, "
            "macOS `brew install ffmpeg`, Ubuntu `sudo apt install ffmpeg`."
        )
    return path


def run(cmd):
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        fail("FFmpeg báo lỗi:\n" + proc.stderr[-2000:])
    return proc


def probe(path):
    out = run([tool("ffprobe"), "-v", "error", "-print_format", "json", "-show_format",
               "-show_streams", path]).stdout
    data = json.loads(out)
    video = next((s for s in data["streams"] if s["codec_type"] == "video"), None)
    audio = next((s for s in data["streams"] if s["codec_type"] == "audio"), None)
    if not video:
        fail("tệp không có hình")
    return {
        "duration": float(data["format"]["duration"]),
        "width": int(video["width"]),
        "height": int(video["height"]),
        "has_audio": audio is not None,
    }


def detect_speech(path, duration, noise_db, min_silence, margin):
    """Return the (start, end) ranges to keep: everything except silences longer than min_silence."""
    proc = run([tool("ffmpeg"), "-hide_banner", "-nostats", "-i", path, "-af",
                f"silencedetect=noise={noise_db}dB:d={min_silence}", "-f", "null", "-"])
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", proc.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", proc.stderr)]
    silences = list(zip(starts, ends + [duration] * (len(starts) - len(ends))))
    keep, cursor = [], 0.0
    for s, e in silences:
        s_cut, e_cut = s + margin, e - margin
        if s_cut - cursor > 0.05:
            keep.append((cursor, s_cut))
        cursor = max(cursor, e_cut)
    if duration - cursor > 0.05:
        keep.append((cursor, duration))
    return keep or [(0.0, duration)]


def esc(path):
    """Escape a path for use inside an FFmpeg filter argument."""
    return path.replace("\\", "/").replace(":", r"\:").replace("'", r"\'")


def shift_srt(srt_text, keep):
    """Re-time subtitles after silence cuts so they stay in sync with the shortened video."""
    def to_s(t):
        h, m, rest = t.split(":")
        sec, ms = rest.split(",")
        return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000

    def to_t(x):
        x = max(0.0, x)
        ms = int(round(x * 1000))
        return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"

    def remap(t):
        out = 0.0
        for a, b in keep:
            if t <= a:
                return out
            if t <= b:
                return out + (t - a)
            out += b - a
        return out

    blocks, n = [], 0
    for block in re.split(r"\n\s*\n", srt_text.strip()):
        lines = block.strip().splitlines()
        timing = next((l for l in lines if "-->" in l), None)
        if not timing:
            continue
        a, b = [x.strip() for x in timing.split("-->")]
        start, end = remap(to_s(a)), remap(to_s(b))
        if end - start < 0.2:
            continue
        text = lines[lines.index(timing) + 1:]
        n += 1
        blocks.append(f"{n}\n{to_t(start)} --> {to_t(end)}\n" + "\n".join(text))
    return "\n\n".join(blocks) + "\n"


def edit(args):
    info = probe(args.input)
    keep = [(0.0, info["duration"])]
    if args.cut_silence:
        if not info["has_audio"]:
            fail("không có tiếng nên không cắt im lặng được")
        keep = detect_speech(args.input, info["duration"], args.noise, args.min_silence, args.margin)

    work = tempfile.mkdtemp(prefix="comvideo_")
    cut = len(keep) > 1 or keep[0] != (0.0, info["duration"])
    expr = "+".join(f"between(t,{a:.3f},{b:.3f})" for a, b in keep)
    graph, v = [], "[0:v]"

    if cut:
        graph.append(f"{v}select='{expr}',setpts=N/FRAME_RATE/TB[vc]")
        v = "[vc]"
    if args.vertical and abs(info["width"] / info["height"] - 9 / 16) < 0.02:
        # Already 9:16: just bring it to 1080x1920, no blurred frame around it.
        graph.append(f"{v}scale=1080:1920,setsar=1[vv]")
        v = "[vv]"
    elif args.vertical:
        w, h = 1080, 1920
        graph += [
            f"{v}split[va][vb]",
            f"[va]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},boxblur=20:2[bg]",
            f"[vb]scale={w}:{h}:force_original_aspect_ratio=decrease[fg]",
            "[bg][fg]overlay=(W-w)/2:(H-h)/2[vv]",
        ]
        v = "[vv]"
    if args.srt:
        with open(args.srt, encoding="utf-8-sig") as f:
            srt = f.read()
        if cut:
            srt = shift_srt(srt, keep)
        srt_path = os.path.join(work, "sub.srt")
        with open(srt_path, "w", encoding="utf-8") as f:
            f.write(srt)
        style = (f"FontName=Inter,Bold=1,FontSize={args.font_size},PrimaryColour=&H00FFFFFF,"
                 "OutlineColour=&H00000000,BorderStyle=1,Outline=3,Shadow=0,Alignment=2,MarginV=60")
        graph.append(f"{v}subtitles='{esc(srt_path)}':fontsdir='{esc(FONT_DIR)}':force_style='{style}'[vs]")
        v = "[vs]"
    inputs = ["-i", args.input]
    if args.logo:
        inputs += ["-i", args.logo]
        out_w, out_h = (1080, 1920) if args.vertical else (info["width"], info["height"])
        # Default: 20% of the shorter side (216px on 1080x1920, 144px on 1280x720).
        logo_w = args.logo_width or max(80, round(min(out_w, out_h) * 0.2))
        margin = max(16, round(min(out_w, out_h) * 0.035))
        graph += [f"[1:v]scale={logo_w}:-1[lg]", f"{v}[lg]overlay=W-w-{margin}:{margin}[vl]"]
        v = "[vl]"

    a = None
    if info["has_audio"]:
        chain = []
        if cut:
            chain += [f"aselect='{expr}'", "asetpts=N/SR/TB"]
        if args.loudnorm:
            chain.append("loudnorm=I=-14:TP=-1.5:LRA=11")
        if chain:
            graph.append("[0:a]" + ",".join(chain) + "[ao]")
            a = "[ao]"
        else:
            a = "0:a"

    cmd = [tool("ffmpeg"), "-hide_banner", "-y"] + inputs
    if graph:
        cmd += ["-filter_complex", ";".join(graph)]
    cmd += ["-map", v if v != "[0:v]" else "0:v"]
    if a:
        cmd += ["-map", a, "-c:a", "aac", "-b:a", "160k"]
    # -shortest: loudnorm pads ~0.1s of audio; end the file with the video.
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
            "-shortest", "-movflags", "+faststart", args.output]
    run(cmd)
    out = probe(args.output)
    print(json.dumps({
        "input_seconds": round(info["duration"], 2),
        "output_seconds": round(out["duration"], 2),
        "kept_segments": [[round(a, 2), round(b, 2)] for a, b in keep],
        "size": f'{out["width"]}x{out["height"]}',
        "output": args.output,
    }, ensure_ascii=False, indent=1))
    shutil.rmtree(work, ignore_errors=True)


def check(_args):
    for name in ("ffmpeg", "ffprobe"):
        print(name, "OK:", tool(name))
    font = os.path.join(FONT_DIR, "Inter-Bold.otf")
    print("font OK:" if os.path.exists(font) else "THIẾU font:", font)


def main():
    p = argparse.ArgumentParser(description="COM Design video editor")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check", help="kiểm tra FFmpeg và font").set_defaults(func=check)
    e = sub.add_parser("edit", help="dựng video")
    e.add_argument("input")
    e.add_argument("-o", "--output", required=True)
    e.add_argument("--cut-silence", action="store_true", help="cắt khoảng im lặng")
    e.add_argument("--noise", type=float, default=-35, help="ngưỡng im lặng dB (mặc định -35)")
    e.add_argument("--min-silence", type=float, default=0.6, help="im lặng tối thiểu để cắt, giây")
    e.add_argument("--margin", type=float, default=0.12, help="giữ lại bao nhiêu giây quanh lời nói")
    e.add_argument("--srt", help="tệp phụ đề .srt tiếng Việt (UTF-8)")
    e.add_argument("--font-size", type=int, default=13)
    e.add_argument("--vertical", action="store_true", help="xuất 1080x1920 nền mờ")
    e.add_argument("--loudnorm", action="store_true", help="chuẩn âm lượng -14 LUFS")
    e.add_argument("--logo", help="ảnh logo PNG trong suốt đặt góc trên phải")
    e.add_argument("--logo-width", type=int, default=None, help="độ rộng logo (px); mặc định 20%% cạnh ngắn")
    e.set_defaults(func=edit)
    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
