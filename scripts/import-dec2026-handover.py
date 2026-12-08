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
LUXURY_DIR = ROOT / "public" / "images" / "luxury"
EDITORIAL_DIR = ROOT / "public" / "images" / "editorial"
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


# Section 2: the 38 Custom Luxury Safes images, in the document's order.
# L01-L26 run image5..image30; L27-L35 run image32..image40; L36-L38 are the
# three newly supplied Salvado interiors.
LUXURY_IMAGES: list[tuple[str, str, str]] = [
    ("L01", "image5.png", "01-champagne-safe-quilted-exterior.webp"),
    ("L02", "image6.png", "02-champagne-safe-wood-drawers.webp"),
    ("L03", "image7.png", "03-champagne-tall-safe-exterior.webp"),
    ("L04", "image8.png", "04-champagne-safe-watch-winders-quilted-interior.webp"),
    ("L05", "image9.png", "05-graphite-safe-exterior.webp"),
    ("L06", "image10.png", "06-graphite-safe-watch-storage.webp"),
    ("L07", "image11.png", "07-navy-blue-safe-watch-winders.webp"),
    ("L08", "image12.png", "08-charcoal-compact-safe-closed.webp"),
    ("L09", "image13.png", "09-charcoal-compact-safe-ajar.webp"),
    ("L10", "image14.png", "10-charcoal-compact-safe-wood-drawers.webp"),
    ("L11", "image15.png", "11-olive-green-safe-exterior.webp"),
    ("L12", "image16.png", "12-olive-green-safe-watch-winders.webp"),
    ("L13", "image17.png", "13-black-gloss-safe-light-wood.webp"),
    ("L14", "image18.png", "14-black-tall-safe-exterior.webp"),
    ("L15", "image19.png", "15-black-tall-safe-watch-collection.webp"),
    ("L16", "image20.png", "16-silver-tall-safe-light-wood-interior.webp"),
    ("L17", "image21.png", "17-champagne-safe-shelves-watch-winders.webp"),
    ("L18", "image22.png", "18-turquoise-safe-white-interior.webp"),
    ("L19", "image23.png", "19-silver-compact-safe-led-drawers.webp"),
    ("L20", "image24.png", "20-champagne-compact-safe-glass-shelves.webp"),
    ("L21", "image25.png", "21-wood-drawers-jewellery-storage.webp"),
    ("L22", "image26.png", "22-dark-drawer-jewellery-compartments.webp"),
    ("L23", "image27.png", "23-white-drawer-jewellery-tray.webp"),
    ("L24", "image28.png", "24-white-drawer-watch-and-jewellery-tray.webp"),
    ("L25", "image29.png", "25-cream-drawer-fitted-tray.webp"),
    ("L26", "image30.png", "26-integrated-power-and-usb.webp"),
    ("L27", "image32.jpg", "27-champagne-quilted-door-hinge.webp"),
    ("L28", "image33.png", "28-graphite-quilted-door-detail.webp"),
    ("L29", "image34.png", "29-graphite-safe-quilted-door.webp"),
    ("L30", "image35.png", "30-champagne-door-finish.webp"),
    ("L31", "image36.png", "31-gold-metallic-finish-detail.webp"),
    ("L32", "image37.png", "32-gold-toned-hinge-detail.webp"),
    ("L33", "image38.png", "33-silver-hinge-detail.webp"),
    ("L34", "image39.png", "34-silver-safe-interior-detail.webp"),
    ("L35", "image40.png", "35-turquoise-hinge-detail.webp"),
    ("L36", "image31.jpg", "salvado-gold-custom-safe-interior.webp"),
    ("L37", "image41.jpg", "salvado-custom-wooden-drawers.webp"),
    ("L38", "image42.jpg", "salvado-custom-vertical-interior.webp"),
]

# Sections 3 and 4. Thumbnails are exclusive to /blog, heroes to their article.
EDITORIAL_IMAGES = {
    "PS1": ("image43.png", "salvado-crane-delivery.webp"),
    "R1": ("image46.png", "salvado-storefront-orange-car.webp"),
    "B2T": ("image52.jpg", "salvado-high-security-safe-open.webp"),
    "B3T": ("image58.jpg", "olle-luxury-safe-gallery-32.webp"),
    "VD8": ("image3.jpg", "wertheim-vault-door-installation-angle.webp"),
    "B1H": ("image53.jpg", "salvado-showroom-range-blog.webp"),
    "B2H": ("image54.jpg", "salvado-high-security-safe-closed.webp"),
    "B3H": ("image55.png", "salvado-luxury-safe-walnut-watch-winders.webp"),
    "VD7": ("image2.jpg", "wertheim-vault-door-installation-open.webp"),
}

# image44, image51, image56 and image57 are the document's reserve assets
# (B1, VR0, R2, R3). They are deliberately not imported: "Do not publish
# reserve images unless Salvado approves them."


def section_2_4_images() -> list[str]:
    changed: list[str] = []
    for ident, source, name in LUXURY_IMAGES:
        target = LUXURY_DIR / name
        if not target.exists():
            convert(source, target)
            changed.append(f"2  {ident} -> luxury/{name}")
    for ident, (source, name) in EDITORIAL_IMAGES.items():
        target = EDITORIAL_DIR / name
        if not target.exists():
            convert(source, target)
            changed.append(f"3/4  {ident} -> editorial/{name}")
    return changed


def main() -> None:
    pages = json.loads(PAGES.read_text(encoding="utf-8"))
    products = json.loads(PRODUCTS.read_text(encoding="utf-8"))
    LUXURY_DIR.mkdir(parents=True, exist_ok=True)
    EDITORIAL_DIR.mkdir(parents=True, exist_ok=True)
    changed = section_0(pages) + section_1(products) + section_2_4_images()
    PAGES.write_text(json.dumps(pages, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    PRODUCTS.write_text(json.dumps(products, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("\n".join(changed) if changed else "nothing to change")
    print(f"\n{len(changed)} changes applied")


if __name__ == "__main__":
    main()
