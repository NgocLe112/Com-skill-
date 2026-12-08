"""Build COM Buffer plugin and mirror its skill into the shared skill catalog."""
from pathlib import Path
import json
import shutil
import zipfile
ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/com-buffer"
def main():
    manifest = json.loads((PLUGIN / "plugin.json").read_text("utf-8"))
    assert manifest["name"] == "com-buffer"
    source = PLUGIN / "skills/com-buffer"
    shutil.copytree(source, ROOT / "skills/com-buffer", dirs_exist_ok=True)
    out = ROOT / "dist-plugins/com-buffer.zip"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(PLUGIN.rglob("*")):
            if not p.is_file() or "__pycache__" in p.parts or p.suffix == ".pyc":
                continue
            if p.is_symlink() or p.name.startswith(".env") or p.suffix in (".token", ".sqlite", ".mp4"):
                raise RuntimeError("Unexpected private/runtime file: " + p.name)
            info = zipfile.ZipInfo("com-buffer/" + p.relative_to(PLUGIN).as_posix(), (2026,12,8,0,0,0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, p.read_bytes())
    print(out)
if __name__ == "__main__":
    main()
