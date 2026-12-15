# Usage: python resize_images.py   (run from this folder; needs: pip install pillow)
# Shrinks every photo in ./images to max 1800 px wide/tall, keeping the same file names.
import os
from PIL import Image, ImageOps
for f in os.listdir("images"):
    p = os.path.join("images", f)
    ext = f.lower().rsplit(".", 1)[-1]
    if ext not in ("jpg", "jpeg", "png"): continue
    im = ImageOps.exif_transpose(Image.open(p))
    im.thumbnail((1800, 1800))
    if ext == "png": im.save(p, optimize=True)
    else: im.convert("RGB").save(p, "JPEG", quality=82, optimize=True)
    print(f, os.path.getsize(p) // 1024, "KB")
