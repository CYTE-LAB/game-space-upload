import argparse
import io
import json
import zipfile
from pathlib import Path
from PIL import Image, ImageOps

parser = argparse.ArgumentParser()
parser.add_argument("frames", nargs="+", type=Path)
for key in ("cover", "icon", "background", "web"):
    parser.add_argument("--" + key, type=Path)
parser.add_argument("--output", type=Path, default=Path("submission.zip"))
args = parser.parse_args()
mib = 1024 ** 2
manifest = Path("submission.json").read_bytes()
data = json.loads(manifest.decode("utf-8"))
if len(manifest) > 60000 or data["version"] != 1 or len(args.frames) > 12:
    raise ValueError("Check manifest version, size and screenshot count (1–12)")
files = {"submission.json": manifest}

def image_bytes(path, size=None):
    with Image.open(path) as src:
        image = ImageOps.exif_transpose(src).convert("RGB")
    if size:
        image = ImageOps.fit(image, size, method=Image.Resampling.LANCZOS)
    else:
        image.thumbnail((1920, 1080), Image.Resampling.LANCZOS)
    for quality in (92, 85, 75):
        out = io.BytesIO()
        image.save(out, "JPEG", quality=quality, optimize=True)
        if out.tell() <= 4 * mib:
            return out.getvalue()
    raise ValueError("Compress image below 4 MiB")

files["icon.jpg"] = image_bytes(args.icon or args.frames[0], (1024, 1024))
files["cover.jpg"] = image_bytes(args.cover or args.frames[0], (940, 430))
if args.background:
    files["background.jpg"] = image_bytes(args.background)
for index, frame in enumerate(args.frames, 1):
    files[f"screenshot-{index:02}.jpg"] = image_bytes(frame)
    if sum(map(len, files.values())) > 16 * mib:
        raise ValueError("Reduce screenshot count or quality")
if args.web:
    ext = args.web.suffix.lower()
    if data["playLinkMode"] != "zip" or data["form"].get("gameStatus") == "coming_soon":
        raise ValueError("Check web play mode and release status")
    if ext not in (".html", ".zip") or not 0 < args.web.stat().st_size <= 8 * mib:
        raise ValueError("Use a separately hosted build")
    if ext == ".zip":
        with zipfile.ZipFile(args.web) as web:
            entries = web.infolist()
            if len(entries) > 128 or sum(x.file_size for x in entries) > 16 * mib:
                raise ValueError("Web export exceeds limits")
            if sum(x.filename == "index.html" for x in entries) != 1:
                raise ValueError("Put index.html at the web ZIP root")
            allowed = "html js mjs css json txt wasm png jpg jpeg webp gif mp3 wav ogg mp4 webm woff woff2 ttf otf bin data".split()
            for item in entries:
                if item.is_dir():
                    continue
                if not item.file_size:
                    raise ValueError(f"Remove or rebuild the empty web asset: {item.filename}")
                if Path(item.filename).suffix.lower()[1:] not in allowed or item.file_size > 8 * mib:
                    raise ValueError("Check web export files")
    files["game" + ext] = args.web.read_bytes()

buffer = io.BytesIO()
with zipfile.ZipFile(buffer, "w", zipfile.ZIP_STORED) as package:
    for name, body in files.items():
        package.writestr(name, body)
if buffer.tell() > 16 * mib:
    raise ValueError("Omit web build or reduce screenshot count")
with zipfile.ZipFile(buffer) as package:
    if package.testzip() is not None:
        raise ValueError("ZIP verification failed")
with args.output.open("xb") as output:
    output.write(buffer.getvalue())
print(args.output.resolve(), buffer.tell(), list(files))
