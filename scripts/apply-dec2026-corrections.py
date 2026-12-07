#!/usr/bin/env python3
"""Apply the December 2026 existing-website corrections task list.

Source: "Salvado_Existing_Website_Corrections_Revised (1).docx", 7 December 2026.

Covers the data-side items. Two items are code rather than content and are
handled in their own files: the opening hours in the business structured data
(lib/seo.ts) and the dimensions on product cards (components/product-card.tsx).

  1  services installation gallery captions          content/pages.json
  3  three graded safe sizes added                   content/grades.json
  4  AP-2LE internal depth corrected                 content/grades.json
  5  S-59, SA-25, S-167 text fixes                   content/products.json
  6  SLX shelves/drawers and fire-test wording       content/products.json
  7  warranty periods per range                      content/products.json
  8  About page showroom-product count               content/pages.json

Model counts on the grade pages are derived from models.length, so items 3's
"update the count to 15/9 models" needs no separate edit.

Re-running is safe: each change is checked before being applied.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = ROOT / "content" / "pages.json"
PRODUCTS = ROOT / "content" / "products.json"
GRADES = ROOT / "content" / "grades.json"

DEGREE = "°"

# --- 1. Installation gallery captions, by grid position (3 across, 2 rows) ----
# Verified against the photographs themselves: the existing captions had the
# vault door and the anchoring shot swapped.
CAPTIONS = [
    "Professional Delivery and Installation of High-Security Safes",
    "High-Security Vault Door Installation",
    "Specialised Delivery for Challenging Access Conditions",
    "Professional Safe Installation and Anchoring",
    "Technical Servicing and Preventive Maintenance",
    "Specialised Crane-Assisted Safe Delivery",
]
# The alt text carried the same mix-up on the fourth photo.
ALT_FIXES = {3: "Salvado technician anchoring a safe during installation"}

# --- 3. New graded models ----------------------------------------------------
# Specs follow the existing model shape; lock and features are inherited from
# the series so the comparison tables stay consistent.
NEW_MODELS = {
    "grade-ii": [
        ("AM-4LE", {
            "name": "AM-45LE",
            "specs": {
                "external": "800 x 700 x 550", "internal": "700 x 600 x 395",
                "weight": "425", "volume": "166 L", "shelves": "3", "bolts": "12",
            },
        }),
        ("AM-8LE", {
            "name": "AM-85LE",
            "specs": {
                "external": "1400 x 800 x 650", "internal": "1300 x 700 x 495",
                "weight": "820", "volume": "450 L", "shelves": "5", "bolts": "16",
            },
        }),
    ],
    "grade-iv": [
        ("AP-2LE", {
            "name": "AP-25LE",
            "specs": {
                "external": "500 x 550 x 550", "internal": "400 x 450 x 395",
                "weight": "280", "volume": "71 L", "shelves": "2", "bolts": "12",
            },
        }),
    ],
}

# --- 4. AP-2LE internal depth: 395 -> 295 ------------------------------------
AP2LE_INTERNAL = "400 x 350 x 295"

# --- 6. SLX shelves / drawers ("shelves / drawers") and fire wording ---------
SLX_SHELVES = {"slx-28": "0 / 1", "slx-29": "0 / 1", "slx-36": "0 / 1", "slx-50": "1 / 1"}

# --- 7. Warranty by series ---------------------------------------------------
WARRANTY_BY_SUB = {
    "S Series": "5 years",
    "SLX Series": "5 years",
    "Cobra Series": "5 years",
    "SA1600 Series": "3 years",
    "SA2600 Series": "3 years",
    "Daily-Use Home Safes": "2 years",
}


def split_warranty_and_handle(features: list[str]) -> list[str]:
    """"5-year warranty. Stainless steel handle" -> two separate bullets."""
    out: list[str] = []
    for f in features:
        if f.startswith("5-year warranty.") and "handle" in f.lower():
            out.append("5-year warranty")
            out.append("Stainless-steel handle")
        else:
            out.append(f)
    return out


def main() -> None:
    pages = json.loads(PAGES.read_text(encoding="utf-8"))
    products = json.loads(PRODUCTS.read_text(encoding="utf-8"))
    grades = json.loads(GRADES.read_text(encoding="utf-8"))
    by_slug = {p["slug"]: p for p in products}
    changed: list[str] = []

    # 1 -- captions + the one wrong alt
    gallery = pages["services"]["installationGallery"]
    if len(gallery) != len(CAPTIONS):
        raise SystemExit(f"expected {len(CAPTIONS)} gallery photos, found {len(gallery)}")
    for i, caption in enumerate(CAPTIONS):
        if gallery[i]["caption"] != caption:
            gallery[i]["caption"] = caption
            changed.append(f"1  caption[{i}] -> {caption}")
    for i, alt in ALT_FIXES.items():
        if gallery[i]["alt"] != alt:
            gallery[i]["alt"] = alt
            changed.append(f"1  alt[{i}] -> {alt}")

    # 3 -- insert the new graded models after their stated neighbours
    for slug, additions in NEW_MODELS.items():
        grade = next(g for g in grades if g["slug"] == slug)
        template = grade["models"][0]
        for after, model in additions:
            if any(m["name"] == model["name"] for m in grade["models"]):
                continue
            idx = next(i for i, m in enumerate(grade["models"]) if m["name"] == after)
            full = {
                "name": model["name"],
                "specs": {
                    **model["specs"],
                    "lock": template["specs"]["lock"],
                    "warranty": template["specs"]["warranty"],
                },
                "features": list(template["features"]),
            }
            grade["models"].insert(idx + 1, full)
            changed.append(f"3  {slug}: {model['name']} inserted after {after} "
                           f"({len(grade['models'])} models)")

    # 4 -- AP-2LE internal depth
    giv = next(g for g in grades if g["slug"] == "grade-iv")
    ap2 = next(m for m in giv["models"] if m["name"] == "AP-2LE")
    if ap2["specs"]["internal"] != AP2LE_INTERNAL:
        changed.append(f"4  AP-2LE internal {ap2['specs']['internal']} -> {AP2LE_INTERNAL}")
        ap2["specs"]["internal"] = AP2LE_INTERNAL

    # 5 -- individual product text
    for slug in ("s-59", "s-167"):
        p = by_slug[slug]
        new = split_warranty_and_handle(p["features"])
        if new != p["features"]:
            p["features"] = new
            changed.append(f"5  {slug}: warranty and handle split into two bullets")
    s167 = by_slug["s-167"]
    if s167["specs"].get("shelves") != "6 height-adjustable metal shelves":
        s167["specs"]["shelves"] = "6 height-adjustable metal shelves"
        changed.append("5  s-167: shelves -> 6 height-adjustable metal shelves")
    sa25 = by_slug["sa-25"]
    sentence = " One product page with color options."
    for i, f in enumerate(sa25["features"]):
        if sentence.strip() in f:
            sa25["features"][i] = f.replace(sentence, "").replace(sentence.strip(), "").strip()
            changed.append("5  sa-25: removed 'One product page with color options.'")

    # 6 -- SLX shelves/drawers and fire-test wording
    for slug, shelves in SLX_SHELVES.items():
        p = by_slug[slug]
        if p["specs"].get("shelves") != shelves:
            changed.append(f"6  {slug}: shelves/drawers {p['specs'].get('shelves')} -> {shelves}")
            p["specs"]["shelves"] = shelves
        old, new = f"1000{DEGREE}C", f"1010{DEGREE}C"
        if old in (p["specs"].get("fireRating") or ""):
            p["specs"]["fireRating"] = p["specs"]["fireRating"].replace(old, new)
            changed.append(f"6  {slug}: fireRating -> {p['specs']['fireRating']}")
        feats = [f.replace(old, new) for f in p["features"]]
        if feats != p["features"]:
            p["features"] = feats
            changed.append(f"6  {slug}: fire-test wording in features -> {new}")

    # 7 -- warranty per series, in specs and as a feature bullet
    for p in products:
        want = WARRANTY_BY_SUB.get(p.get("sub") or "")
        if not want:
            continue
        if p["specs"].get("warranty") != want:
            changed.append(f"7  {p['slug']}: warranty {p['specs'].get('warranty')} -> {want}")
            p["specs"]["warranty"] = want
        years = want.split()[0]
        bullet = f"{years}-year warranty"
        if not any(b.lower().startswith(bullet.lower()) for b in p["features"]):
            p["features"].append(bullet)
            changed.append(f"7  {p['slug']}: added feature '{bullet}'")

    # 8 -- About page showroom-product count.
    # This counts stock in the showroom, not catalogue listings, so it includes
    # the high-security grade models that isPublicProduct hides from browsing.
    # Rounded down to the nearest five, as the previous 145+ was.
    count = f"{len(products) // 5 * 5}+"
    for stat in pages["about"]["stats"]:
        if "Showroom" in stat["label"] and stat["value"] != count:
            changed.append(f"8  about stat: {stat['value']} -> {count} ({len(products)} products)")
            stat["value"] = count

    PAGES.write_text(json.dumps(pages, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    PRODUCTS.write_text(json.dumps(products, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    GRADES.write_text(json.dumps(grades, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print("\n".join(changed) if changed else "nothing to change")
    print(f"\n{len(changed)} changes applied")


if __name__ == "__main__":
    main()
