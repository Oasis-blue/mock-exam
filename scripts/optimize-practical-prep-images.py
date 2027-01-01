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
        if total / width > 48 and bright / width > 0.16:
            active_rows.append(y)
    if not active_rows:
        return rgb
    pad = max(2, int(height * 0.012))
    # Phone captures retain a small amount of status/navigation UI even when
    # those bars are light rather than black. Remove a conservative outer rim.
    top = max(int(height * 0.06), active_rows[0] - pad)
    bottom = min(int(height * 0.94), active_rows[-1] + pad + 1)
    if bottom - top < height * 0.28:
        top, bottom = int(height * 0.06), int(height * 0.94)
    # Some phone captures also have dark side gutters. Trim only columns that
    # are overwhelmingly dark, preserving genuine dark content in the image.
    left, right = int(width * 0.025), int(width * 0.975)
    for x in range(width // 3):
        dark_fraction = sum(
            1 for y in range(top, bottom) if max(pixels[x, y]) < 55
        ) / max(1, bottom - top)
        if dark_fraction < 0.92:
            left = x
            break
    for x in range(width - 1, width - width // 3 - 1, -1):
        dark_fraction = sum(
            1 for y in range(top, bottom) if max(pixels[x, y]) < 55
        ) / max(1, bottom - top)
        if dark_fraction < 0.92:
            right = x + 1
            break
    if right - left < width * 0.45:
        left, right = 0, width
    return rgb.crop((left, top, right, bottom))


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
