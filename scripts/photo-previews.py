"""Generate lightweight thumbnails for the curated photo list (requires Pillow)."""
from pathlib import Path
import json
import subprocess

from PIL import Image, ImageOps

root = Path(__file__).resolve().parents[1]
images = root / "public/images/photography"
previews = images / "previews"
photos = json.loads(subprocess.check_output([
    "node", "--input-type=module", "-e",
    "import {photos} from './src/content/photography.js'; console.log(JSON.stringify(photos))",
], cwd=root))

if len({p["file"] for p in photos}) != len(photos):
    raise ValueError("Duplicate photo in src/content/photography.js")

sizes = {}
for photo in photos:
    name = photo["file"]
    path = (images / name).resolve()
    if images not in path.parents or previews in path.parents:
        raise ValueError(f"Invalid photo path: {name}")
    target = previews / (name + ".webp")
    target.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(path) as original:
        thumb = ImageOps.exif_transpose(original).convert("RGB")
        thumb.thumbnail((720, 1080), Image.Resampling.LANCZOS)
        thumb.save(target, "WEBP", quality=82)
        sizes[name] = thumb.size

(root / "src/content/photo-sizes.json").write_text(
    json.dumps(sizes, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print(f"Prepared {len(sizes)} thumbnails")
