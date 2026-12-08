#!/usr/bin/env python3
"""Check that no photograph is published twice anywhere on the site.

The December 2026 handover requires that "each underlying photograph [appear]
exactly once at most across the entire website", counting crops, alternate
exports and resizes as the same photograph.

Compares every image referenced from content/ or hard-coded in app/ and
components/, using a perceptual hash so a re-export or resize still matches.
Files sitting unused in public/images are ignored: they are not published.
"""

import itertools
import json
import re
from pathlib import Path

from PIL import Image

Image.MAX_IMAGE_PIXELS = None

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
THRESHOLD = 5  # hamming distance at or below this means the same photograph

IMAGE_RE = re.compile(r"/images/[A-Za-z0-9._/@-]+\.(?:jpg|jpeg|png|webp)", re.I)


def referenced() -> dict[str, list[str]]:
    """Map each published image path to the files that reference it."""
    found: dict[str, list[str]] = {}
    sources = list((ROOT / "content").glob("*.json"))
    sources += [p for p in (ROOT / "components").rglob("*.tsx")]
    sources += [p for p in (ROOT / "app").rglob("*.tsx")]
    for source in sources:
        text = source.read_text(encoding="utf-8")
        for match in IMAGE_RE.findall(text):
            path = PUBLIC / match.lstrip("/")
            if path.exists():
                found.setdefault(str(path), []).append(source.name)
    return found


def flatten(path: str) -> Image.Image:
    im = Image.open(path)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, "white")
        bg.paste(im, mask=im.getchannel("A"))
        return bg
    return im.convert("RGB")


def colour_signature(path: str) -> tuple[float, float, float]:
    """Mean RGB of the image, to tell colourways apart.

    dhash works on luminance, so the same safe photographed in blue and in
    black hashes almost identically. Those are different products, not a
    republished photograph, so colour has to be compared separately.
    """
    im = flatten(path).resize((32, 32), Image.LANCZOS)
    px = list(im.getdata())
    n = len(px)
    return (
        sum(p[0] for p in px) / n,
        sum(p[1] for p in px) / n,
        sum(p[2] for p in px) / n,
    )


def colour_distance(a: tuple[float, float, float], b: tuple[float, float, float]) -> float:
    return max(abs(x - y) for x, y in zip(a, b))


def dhash(path: str, size: int = 16) -> int:
    im = flatten(path).convert("L").resize((size + 1, size), Image.LANCZOS)
    px = list(im.getdata())
    bits = 0
    for row in range(size):
        for col in range(size):
            left = px[row * (size + 1) + col]
            right = px[row * (size + 1) + col + 1]
            bits = (bits << 1) | (1 if left > right else 0)
    return bits


def main() -> None:
    refs = referenced()
    print(f"{len(refs)} published images referenced from content and code")
    hashes = {p: dhash(p) for p in refs}
    colours = {p: colour_signature(p) for p in refs}
    clashes, variants = [], []
    for a, b in itertools.combinations(sorted(refs), 2):
        distance = bin(hashes[a] ^ hashes[b]).count("1")
        if distance > THRESHOLD:
            continue
        tint = colour_distance(colours[a], colours[b])
        (clashes if tint <= 3 else variants).append((distance, tint, a, b))
    clashes.sort()

    def show(rows: list) -> None:
        for distance, tint, a, b in rows:
            short_a = a.split("images")[-1].replace("\\", "/")
            short_b = b.split("images")[-1].replace("\\", "/")
            print(f"  d={distance:<2} tint={tint:>5.1f}  {short_a}  [{', '.join(sorted(set(refs[a])))}]")
            print(f"                  {short_b}  [{', '.join(sorted(set(refs[b])))}]")

    if clashes:
        print(f"\n{len(clashes)} SAME PHOTOGRAPH published more than once:")
        show(clashes)
    else:
        print("\nno photograph is published twice")
    if variants:
        print(f"\n{len(variants)} same composition but different colour (treated as separate products):")
        show(variants)


if __name__ == "__main__":
    main()
