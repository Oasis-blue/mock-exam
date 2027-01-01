#!/usr/bin/env python3
"""Generate smaller WebP derivatives while preserving original JPEG fallbacks.

Phone screenshots are cropped to the central image area so gallery cards do not
show phone status bars, share controls or large black margins.
"""
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
IMAGE_DIR = ROOT / "practical-prep" / "assets" / "images"


def crop_phone_screenshot(image):
    """Trim dark phone UI bars above and below a bright screenshot image."""
    width, height = image.size
    rgb = image.convert("RGB")
    pixels = rgb.load()
    active_rows = []
    for y in range(height):
        bright = 0
        total = 0
        for x in range(width):
            r, g, b = pixels[x, y]
            if max(r, g, b) > 65:
                bright += 1
            total += (r + g + b) / 3
        # The actual diagrams sit on a bright field; status/share bars do not.
        if total / width > 48 and bright / width > 0.16:
            active_rows.append(y)
    if not active_rows:
        return rgb
    pad = max(2, int(height * 0.012))
    top = max(0, active_rows[0] - pad)
    bottom = min(height, active_rows[-1] + pad + 1)
    # Guard against accidental over-cropping of an unusual screenshot.
    if bottom - top < height * 0.28:
        return rgb
    return rgb.crop((0, top, width, bottom))


def main():
    originals = sorted(p for p in IMAGE_DIR.glob("*.jpg") if p.is_file())
    if not originals:
        raise SystemExit(f"No source JPEGs found in {IMAGE_DIR}")

    source_bytes = 0
    output_bytes = 0
    generated = 0
    for source in originals:
        target = source.with_suffix(".webp")
        with Image.open(source) as opened:
            image = ImageOps.exif_transpose(opened).convert("RGB")
            if source.name.startswith("Screenshot_"):
                image = crop_phone_screenshot(image)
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
