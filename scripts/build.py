#!/usr/bin/env python3
"""Validate every skill in skills/ and package each one as dist/<name>.zip.

The zip contains the skill folder at its root (`<name>/SKILL.md`, ...), which is the layout
ChatGPT, Claude and Codex accept when a skill is uploaded or unpacked into a skills folder.
Run: python scripts/build.py
"""
import os
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
DIST = os.path.join(ROOT, "dist")
FIXED_TIME = (2026, 1, 1, 0, 0, 0)  # stable zip bytes: same content gives the same file


def frontmatter(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fields[k.strip()] = v.strip().strip('"')
    return fields


def main():
    os.makedirs(DIST, exist_ok=True)
    errors, rows = [], []
    for name in sorted(os.listdir(SKILLS)):
        folder = os.path.join(SKILLS, name)
        skill_md = os.path.join(folder, "SKILL.md")
        if not os.path.isdir(folder):
            continue
        if not os.path.exists(skill_md):
            errors.append(f"{name}: thiếu SKILL.md")
            continue
        fm = frontmatter(skill_md)
        if not fm or fm.get("name") != name or not fm.get("description"):
            errors.append(f"{name}: frontmatter cần name trùng tên thư mục và có description")
            continue
        if len(fm["description"]) > 1024:
            errors.append(f"{name}: description dài hơn 1024 ký tự")
        out = os.path.join(DIST, f"{name}.zip")
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            for base, dirs, files in os.walk(folder):
                dirs[:] = sorted(d for d in dirs if d not in ("__pycache__", "evals"))
                for f in sorted(files):
                    if f.endswith(".pyc") or f == ".DS_Store":
                        continue
                    full = os.path.join(base, f)
                    arc = os.path.relpath(full, SKILLS).replace(os.sep, "/")
                    info = zipfile.ZipInfo(arc, FIXED_TIME)
                    info.compress_type = zipfile.ZIP_DEFLATED
                    info.external_attr = (0o755 if f.endswith((".py", ".sh")) else 0o644) << 16
                    with open(full, "rb") as fh:
                        z.writestr(info, fh.read())
        rows.append((name, os.path.getsize(out)))
    for name, size in rows:
        print(f"OK  {name:20} dist/{name}.zip  {size // 1024} KB")
    if errors:
        print("\n".join("LỖI " + e for e in errors), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
