#!/usr/bin/env python3
"""Import the December 2026 handover: "Salvado Developer Handover FInal.docx".

Source images are the docx's own embedded media, extracted to
_dec2026-handover/ (word/media/imageNN.*), referenced here by the document's
image IDs (B1A, VD1, L01 ...) so each step can be traced back to the spec.

Sections are applied one at a time as they are built:

  0  homepage showroom slider: retire the red Ferrari, lead with B1A
  1  vault category: two text-only cards, Prefabricated merged into Vault Rooms

The document requires that each underlying photograph appear exactly once
across the site, so a retired photo is removed rather than left in place.

Re-running is safe: each step checks before it writes.
"""

import json
import shutil
from pathlib import Path

from PIL import Image

Image.MAX_IMAGE_PIXELS = None

ROOT = Path(__file__).resolve().parents[1]
MEDIA = ROOT / "_dec2026-handover"
BRAND = ROOT / "public" / "images" / "brand"
PRODUCT_IMAGES = ROOT / "public" / "images" / "products"
PAGES = ROOT / "content" / "pages.json"
PRODUCTS = ROOT / "content" / "products.json"

MAX_SIDE = 1600
WEBP_QUALITY = 82


def convert(source: str, target: Path) -> None:
    """Resize into the site's size budget and write WebP, as the spec asks."""
    with Image.open(MEDIA / source) as im:
        im.load()
        longest = max(im.size)
        if longest > MAX_SIDE:
            scale = MAX_SIDE / longest
            im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
        im.convert("RGB").save(target, "WEBP", quality=WEBP_QUALITY, method=6)


def section_0(pages: dict) -> list[str]:
    """B1A replaces the red Ferrari storefront photo and leads the slider.

    The document calls the red Ferrari "the first photograph", but it actually
    sits second; the first slide is a showroom interior. Both of its other
    statements -- that B1A is "reserved exclusively for the first showroom
    slide" and that the remaining slide order is preserved -- are satisfied by
    retiring the red Ferrari and inserting B1A at the front.
    """
    changed: list[str] = []
    target = BRAND / "salvado-storefront-yellow-car.webp"
    if not target.exists():
        convert("image45.png", target)
        changed.append(f"0  imported B1A -> {target.name} ({target.stat().st_size // 1024} KB)")

    slides = pages["home"]["showroom"]["images"]
    retired = "/images/brand/showroom-carousel-2.jpg"
    before = len(slides)
    slides[:] = [s for s in slides if s["src"] != retired]
    if len(slides) != before:
        changed.append("0  retired the red Ferrari slide (showroom-carousel-2.jpg)")

    src = f"/images/brand/{target.name}"
    if not any(s["src"] == src for s in slides):
        slides.insert(0, {
            "src": src,
            "alt": "Salvado showroom exterior with yellow Ferrari and branded service vehicle.",
            "caption": "Visit Lebanon's leading safe showroom in Zalka and explore solutions in person.",
            "imgClass": "object-[center_32%]",
            "captionOverlay": False,
        })
        changed.append("0  B1A inserted as the first showroom slide")
    return changed


# Vault imagery, by the document's image IDs.
VAULT_IMAGES = {
    "VD1": ("image47.png", "wertheim-vault-doors-range.webp"),
    "VD2": ("image48.png", "wertheim-vault-door-configurations.webp"),
    "VD5": ("image49.png", "wertheim-vault-day-door.webp"),
    "VD6": ("image1.jpg", "salvado-vault-door.webp"),
    "VD9": ("image4.jpg", "wertheim-vault-door-installation-team.webp"),
    "VR1": ("image50.png", "wertheim-modular-vault-room.webp"),
}


def section_1(products: list[dict]) -> list[str]:
    """Two vault products, each with a text-only category card.

    The category cards carry no photograph, but the pages themselves do, so the
    images stay on the products and a textOnlyCard flag suppresses them in the
    grid. Prefabricated Vault Rooms is merged into Vault Rooms; its URL keeps
    working through MERGED_PRODUCT_MAP in lib/legacy-redirects.ts.
    """
    changed: list[str] = []
    for ident, (source, name) in VAULT_IMAGES.items():
        target = PRODUCT_IMAGES / name
        if not target.exists():
            convert(source, target)
            changed.append(f"1  imported {ident} -> {name} ({target.stat().st_size // 1024} KB)")

    before = len(products)
    products[:] = [p for p in products if p["slug"] != "prefabricated-vault-rooms"]
    if len(products) != before:
        changed.append("1  merged Prefabricated Vault Rooms into Vault Rooms")

    by_slug = {p["slug"]: p for p in products}
    spec = {
        "vault-doors": {
            "desc": "Internationally certified vault doors for demanding private, "
                    "commercial and institutional projects.",
            "image": "/images/products/wertheim-vault-doors-range.webp",
            "gallery": [
                "/images/products/wertheim-vault-doors-range.webp",
                "/images/products/wertheim-vault-door-configurations.webp",
                "/images/products/wertheim-vault-day-door.webp",
                "/images/products/salvado-vault-door.webp",
                "/images/products/wertheim-vault-door-installation-team.webp",
            ],
        },
        "vault-rooms": {
            "desc": "Complete certified vault rooms and prefabricated modular strongrooms, "
                    "with professional project implementation.",
            "image": "/images/products/wertheim-modular-vault-room.webp",
            "gallery": ["/images/products/wertheim-modular-vault-room.webp"],
        },
    }
    for slug, values in spec.items():
        product = by_slug[slug]
        for key, value in values.items():
            if product.get(key) != value:
                product[key] = value
                changed.append(f"1  {slug}: {key} updated")
        if not product.get("textOnlyCard"):
            product["textOnlyCard"] = True
            changed.append(f"1  {slug}: category card set to text-only")
    return changed


def main() -> None:
    pages = json.loads(PAGES.read_text(encoding="utf-8"))
    products = json.loads(PRODUCTS.read_text(encoding="utf-8"))
    changed = section_0(pages) + section_1(products)
    PAGES.write_text(json.dumps(pages, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    PRODUCTS.write_text(json.dumps(products, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("\n".join(changed) if changed else "nothing to change")
    print(f"\n{len(changed)} changes applied")


if __name__ == "__main__":
    main()
