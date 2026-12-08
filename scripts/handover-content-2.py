#!/usr/bin/env python3
"""Section 2 of the December 2026 handover: the Custom Luxury Safes page.

Writes content/pages.json -> "customLuxurySafe". The page keeps its existing
URL, /product/custom-luxury-safe; the product route renders this bespoke body
instead of the standard template.

All 38 approved images are placed in the document's groups and order: L01 is
the hero, L02-L20 the collection gallery, L21-L26 plus L36 the craftsmanship
section, L27-L35 the finishes section, and L37-L38 the wider-range interiors.
Alt text is the document's own.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = ROOT / "content" / "pages.json"
LUX = "/images/luxury"

# (file name, alt text) in the document's L-order.
ALT = {
    "L01": ("01-champagne-safe-quilted-exterior.webp", "Champagne luxury safe with a quilted exterior and silver hardware"),
    "L02": ("02-champagne-safe-wood-drawers.webp", "Open champagne luxury safe with wood drawers and a cream quilted door lining"),
    "L03": ("03-champagne-tall-safe-exterior.webp", "Tall champagne luxury safe with its door slightly open"),
    "L04": ("04-champagne-safe-watch-winders-quilted-interior.webp", "Champagne luxury safe with watch winders, wood drawers and a teal quilted door lining"),
    "L05": ("05-graphite-safe-exterior.webp", "Graphite luxury safe with silver locking hardware and handle"),
    "L06": ("06-graphite-safe-watch-storage.webp", "Open graphite safe with watch winders, drawers and a quilted door lining"),
    "L07": ("07-navy-blue-safe-watch-winders.webp", "Navy-blue luxury safe with watch winders, shelving and drawers"),
    "L08": ("08-charcoal-compact-safe-closed.webp", "Compact charcoal luxury safe with black hardware"),
    "L09": ("09-charcoal-compact-safe-ajar.webp", "Charcoal compact luxury safe with door ajar"),
    "L10": ("10-charcoal-compact-safe-wood-drawers.webp", "Open charcoal compact luxury safe with warm wood drawers and cream interior"),
    "L11": ("11-olive-green-safe-exterior.webp", "Olive green luxury safe with black hardware"),
    "L12": ("12-olive-green-safe-watch-winders.webp", "Open olive green safe with watch winders and warm wood interior"),
    "L13": ("13-black-gloss-safe-light-wood.webp", "Gloss black luxury safe with watch winders and light wood drawers"),
    "L14": ("14-black-tall-safe-exterior.webp", "Tall dark luxury safe with a matching handle"),
    "L15": ("15-black-tall-safe-watch-collection.webp", "Open dark luxury safe with individual watch winders and wood shelves"),
    "L16": ("16-silver-tall-safe-light-wood-interior.webp", "Tall silver luxury safe with watch winders, illuminated wood drawers and shelves"),
    "L17": ("17-champagne-safe-shelves-watch-winders.webp", "Open champagne safe with watch winders, shelves and drawers"),
    "L18": ("18-turquoise-safe-white-interior.webp", "Turquoise safe with white interior, watch winders and drawers"),
    "L19": ("19-silver-compact-safe-led-drawers.webp", "Open light metallic compact safe with illuminated drawers"),
    "L20": ("20-champagne-compact-safe-glass-shelves.webp", "Open champagne compact safe with glass shelves and quilted door lining"),
    "L21": ("21-wood-drawers-jewellery-storage.webp", "Rich wood drawers and fitted jewellery tray inside a luxury safe"),
    "L22": ("22-dark-drawer-jewellery-compartments.webp", "Fitted jewellery compartments within a dark luxury safe drawer"),
    "L23": ("23-white-drawer-jewellery-tray.webp", "White pull-out drawer with fitted jewellery compartments"),
    "L24": ("24-white-drawer-watch-and-jewellery-tray.webp", "White drawer with fitted compartments and padded storage roll"),
    "L25": ("25-cream-drawer-fitted-tray.webp", "Cream soft-close drawer with bespoke fitted tray"),
    "L26": ("26-integrated-power-and-usb.webp", "Integrated power outlets and charging connections inside a luxury safe"),
    "L27": ("27-champagne-quilted-door-hinge.webp", "Close-up of champagne quilted door finish and matching hinge"),
    "L28": ("28-graphite-quilted-door-detail.webp", "Close-up of graphite luxury safe with quilted door lining and watch storage"),
    "L29": ("29-graphite-safe-quilted-door.webp", "Open graphite safe showcasing its quilted door panel and matching interior"),
    "L30": ("30-champagne-door-finish.webp", "Close-up of champagne lacquer and door finish"),
    "L31": ("31-gold-metallic-finish-detail.webp", "Close-up of gold-toned safe door finish and polished metal details"),
    "L32": ("32-gold-toned-hinge-detail.webp", "Close-up of gold-toned hinge and metallic exterior"),
    "L33": ("33-silver-hinge-detail.webp", "Silver safe hinge and metallic finish close-up"),
    "L34": ("34-silver-safe-interior-detail.webp", "Close-up of silver door finish and watch storage"),
    "L35": ("35-turquoise-hinge-detail.webp", "Close-up of turquoise lacquer and matching hinge"),
    "L36": ("salvado-gold-custom-safe-interior.webp", "Golden custom safe with wooden drawers and watch winders"),
    "L37": ("salvado-custom-wooden-drawers.webp", "Bespoke wooden drawers in a wide safe"),
    "L38": ("salvado-custom-vertical-interior.webp", "Bespoke interior with wooden compartments and drawers"),
}


def img(ident: str) -> dict:
    name, alt = ALT[ident]
    return {"src": f"{LUX}/{name}", "alt": alt}


def group(*idents: str) -> list[dict]:
    return [img(i) for i in idents]


CONTENT = {
    "seo": {
        "title": "Custom Luxury Safes for Watches and Jewellery | Salvado",
        "description": (
            "Explore Grade I–V luxury safes, bespoke interiors, personalised finishes and digital "
            "renderings with Salvado in Lebanon."
        ),
    },
    "hero": {
        "eyebrow": "The Bespoke Collection",
        "title": "Custom Luxury Safes",
        "tagline": "Exceptional security. Refined craftsmanship. Individually designed.",
        "intro": (
            "At Salvado, we combine certified high-security protection with virtually unlimited design "
            "possibilities, creating exceptional safes tailored to your lifestyle, personal collection "
            "and architectural environment."
        ),
        "buttons": [
            {"label": "Request a Private Consultation", "href": "/contact"},
            {"label": "Explore the collection", "href": "#collection"},
        ],
        "image": img("L01"),
    },
    "trustStrip": [
        {"value": "Grade I–V", "label": "EN 1143-1 certified security"},
        {"value": "35–170+ cm", "label": "Available sizes"},
        {"value": "Bespoke", "label": "Personalised design"},
    ],
    "intro": {
        "title": "Security Without Compromising Design",
        "text": (
            "Our custom safes are available in EN 1143-1 certified resistance grades from I to V, with "
            "sizes ranging from approximately 35 cm to over 170 cm in height. Exterior personalisation is "
            "available from 35 cm, while customised interior configurations are available from 50 cm "
            "upwards."
        ),
    },
    "gallery": {
        "heading": "Safe Designs",
        "images": group(*[f"L{n:02d}" for n in range(2, 21)]),
    },
    "craftsmanship": {
        "title": "Crafted by Master Craftsmen",
        "text": (
            "Our master craftsmen create exceptional interiors with meticulous attention to every detail. "
            "With virtually unlimited combinations of materials, colours and configurations, every safe "
            "becomes a unique creation."
        ),
        "bullets": [
            "Custom drawer dimensions and configurations.",
            "Premium wood and leather finishes.",
            "Soft-close drawers.",
            "Individually designed jewellery trays, from materials and colours to the arrangement of each compartment.",
            "Dedicated watch and accessory compartments.",
            "Automatic watch winders.",
            "Adjustable glass shelves.",
            "Integrated LED lighting.",
            "Power outlets and USB charging.",
        ],
        # L36 is the newly supplied golden safe; the document places it after L26.
        "images": group("L21", "L22", "L23", "L24", "L25", "L26", "L36"),
    },
    "finishes": {
        "title": "Every Detail Matters",
        "text": "A distinctive finish tailored to your space and personal taste.",
        "bullets": [
            "Extensive RAL colour selection.",
            "Matte, high-gloss, metallic and leather finishes.",
            "Gold, silver and black chrome hardware.",
            "Personalised handles, hinges and decorative details.",
        ],
        "images": group(*[f"L{n}" for n in range(27, 36)]),
    },
    "bespokeRange": {
        "title": "Bespoke Customisation Across Our Safe Range",
        "paragraphs": [
            "Our customisation expertise extends beyond our certified Grade I to V safes. We also offer "
            "individually crafted interiors for safes across our wider product range, including bespoke "
            "wooden furniture, soft-close drawers, personalised jewellery trays and custom storage "
            "arrangements.",
            "Depending on the selected model, exterior colours can also be personalised. Our specialists "
            "guide you through the possibilities for your chosen safe.",
        ],
        "images": group("L37", "L38"),
        # The document is explicit that these must not be given a grade label.
        "note": "Examples of wider-range custom interiors.",
    },
    "closing": [
        {
            "heading": "Visualise Your Safe Before Confirming",
            "paragraphs": [
                "A Salvado specialist can present a personalised digital rendering of your selected safe "
                "and proposed configuration before you confirm your order.",
                "Visualise the finishes, materials, interior arrangement and overall design, refine the "
                "details and move forward with confidence.",
            ],
        },
        {
            "heading": "Designed for Exceptional Spaces",
            "paragraphs": [
                "Whether integrated into a luxury residence, walk-in wardrobe, dressing room or private "
                "collection space, our safes are designed to complement the surrounding interior.",
                "We work closely with architects and interior designers to ensure that each safe integrates "
                "seamlessly into its surroundings, complementing the architecture, materials and overall "
                "aesthetic of the space.",
                "Our specialists manage the entire process from initial consultation and design to "
                "professional delivery, installation and dedicated after-sales support, with complete "
                "confidentiality.",
            ],
        },
    ],
    "cta": {
        "title": "Your Collection. Your Design. Your Safe.",
        "text": "Discuss your requirements with our specialists.",
        "button": {"label": "Request a Private Consultation", "href": "/contact"},
    },
    "links": [
        {"label": "High-Security Safes", "href": "/category/high-security-safes"},
        {"label": "Luxury Safes & Watch Storage", "href": "/category/luxury-safes-watch-storage"},
        {"label": "Professional Solutions", "href": "/professional-solutions"},
    ],
}


def main() -> None:
    pages = json.loads(PAGES.read_text(encoding="utf-8"))
    pages["customLuxurySafe"] = CONTENT
    PAGES.write_text(json.dumps(pages, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    total = (
        1
        + len(CONTENT["gallery"]["images"])
        + len(CONTENT["craftsmanship"]["images"])
        + len(CONTENT["finishes"]["images"])
        + len(CONTENT["bespokeRange"]["images"])
    )
    print(f"customLuxurySafe written: {total} images placed")
    assert total == 38, f"expected 38 images, placed {total}"
    print("  all 38 approved images accounted for")


if __name__ == "__main__":
    main()
