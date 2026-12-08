"""
Shrink every photo in bw/static/assets so pages load fast.

Run it once with:  python shrink_images.py

Photos straight from a camera are 4000 to 6000 pixels wide and 2 to 6 MB
each. A web page never shows them that big, so we resize them to at most
1400 pixels and save them at 78% JPEG quality. Our 37 photos went from
about 100 MB to about 6 MB, and they still look sharp.
"""
from pathlib import Path

from PIL import Image, ImageOps

ASSETS = Path(__file__).resolve().parent / "bw" / "static" / "assets"
MAX_SIZE = (1400, 1400)

for photo in ASSETS.rglob("*"):
    if photo.suffix.lower() not in {".jpg", ".jpeg"}:
        continue
    before = photo.stat().st_size
    image = ImageOps.exif_transpose(Image.open(photo)).convert("RGB")  # keep phone photos the right way up
    image.thumbnail(MAX_SIZE)  # keeps the shape, only ever makes it smaller
    image.save(photo, "JPEG", quality=78, optimize=True, progressive=True)
    after = photo.stat().st_size
    print(f"{photo.name}: {before // 1024} KB -> {after // 1024} KB")
