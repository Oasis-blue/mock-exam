#!/usr/bin/env python3
"""Generate smaller WebP derivatives while preserving the original JPEGs."""
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
IMAGE_DIR = ROOT / "practical-prep" / "assets" / "images"

def main():
    originals = sorted(IMAGE_DIR.glob("image-*.jpg"))
    if not originals:
        raise SystemExit(f"No source JPEGs found in {IMAGE_DIR}")

    source_bytes = 0
    output_bytes = 0
    generated = 0
    for source in originals:
        target = source.with_suffix(".webp")
        with Image.open(source) as opened:
            image = ImageOps.exif_transpose(opened).convert("RGB")
            image.save(target, "WEBP", quality=82, method=6)
        source_bytes += source.stat().st_size
        output_bytes += target.stat().st_size
        generated += 1

    saved = source_bytes - output_bytes
    percent = (saved / source_bytes * 100) if source_bytes else 0
    print(f"Generated {generated} WebP images")
    print(f"JPEG source total: {source_bytes:,} bytes")
    print(f"WebP derivative total: {output_bytes:,} bytes")
    print(f"WebP-only saving: {saved:,} bytes ({percent:.1f}%)")

if __name__ == "__main__":
    main()
