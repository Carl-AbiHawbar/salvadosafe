#!/usr/bin/env python3
"""Section 3 of the December 2026 handover: the Professional Solutions page.

Writes the approved copy into content/pages.json under "professionalSolutions".
The page itself is app/professional-solutions/page.tsx.

Copy is reproduced from the handover document unchanged; the six sectors keep
the document's order, icons and link sets.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = ROOT / "content" / "pages.json"

CONTENT = {
    "seo": {
        "title": "Professional Security Solutions in Lebanon | Salvado",
        "description": (
            "Certified safes, vault doors, vault rooms and specialist security services for "
            "jewellery retailers, banks, developers, hotels and institutions."
        ),
    },
    "hero": {
        "eyebrow": "Professional Solutions",
        "title": "Professional Security Solutions",
        "tagline": "Specialised expertise. Internationally certified protection. Complete project execution.",
        "paragraphs": [
            "With over 40 years of specialised experience, Salvado has established itself as a leader "
            "in physical security, earning the trust of thousands of VIP clients, prominent businesses "
            "and institutions.",
            "Our expertise is built on extensive practical experience across multiple industries, "
            "serving individual establishments, major developments and multi-location organisations.",
            "From professional recommendations and technical consultation to delivery, installation and "
            "continuing after-sales support, we maintain the highest standards of quality, reliability "
            "and service.",
        ],
        "stats": [
            {"value": "40+", "label": "Years of specialised experience"},
            {"value": "Thousands", "label": "Of VIP clients served"},
            {"value": "A–Z", "label": "Complete project execution"},
        ],
    },
    "sectorsHeading": "Industries We Serve",
    "sectors": [
        {
            "icon": "gem",
            "title": "Jewellery & Luxury Retail",
            "paragraphs": [
                "Salvado provides advanced security solutions for jewellers, luxury watch retailers, "
                "precious metal businesses and high-value inventory.",
                "Our internationally certified safe range extends from Grade I to Grade V, complemented "
                "by certified vault doors and complete vault rooms for projects requiring even higher "
                "levels of protection.",
                "We understand the security requirements of the jewellery industry and provide "
                "professional solutions backed by discretion, expertise and dedicated technical support.",
            ],
            "links": [
                {"label": "High-Security Safes", "href": "/category/high-security-safes"},
                {"label": "Vault Doors", "href": "/product/vault-doors"},
                {"label": "Vault Rooms", "href": "/product/vault-rooms"},
            ],
        },
        {
            "icon": "landmark",
            "title": "Banks & Financial Institutions",
            "paragraphs": [
                "We provide specialised security solutions for banks, financial institutions, exchange "
                "offices and cash-handling businesses.",
                "Our extensive range includes certified high-security safes, vault doors and vault rooms "
                "up to Grade XIII KB, safe deposit box systems, deposit safes and professional "
                "cash-handling equipment.",
            ],
            "links": [
                {"label": "High-Security Safes", "href": "/category/high-security-safes"},
                {"label": "Vault Doors", "href": "/product/vault-doors"},
                {"label": "Vault Rooms", "href": "/product/vault-rooms"},
                {"label": "Cash Handling Solutions", "href": "/category/cash-handling-solutions"},
            ],
        },
        {
            "icon": "construction",
            "title": "Developers & Contractors",
            "paragraphs": [
                "Salvado works alongside developers, contractors and project consultants throughout "
                "residential, commercial and institutional developments.",
                "From initial planning and product specification to specialised delivery and professional "
                "installation, our team coordinates security requirements with the wider project.",
            ],
            "links": [
                {"label": "High-Security Safes", "href": "/category/high-security-safes"},
                {"label": "Concealed & Camouflage Safes", "href": "/category/concealed-camouflage-safes"},
                {"label": "Custom Luxury Safes", "href": "/product/custom-luxury-safe"},
                {"label": "Vault Doors", "href": "/product/vault-doors"},
                {"label": "Vault Rooms", "href": "/product/vault-rooms"},
                {"label": "Services", "href": "/services"},
            ],
        },
        {
            "icon": "building",
            "title": "Corporate, Governmental & International Institutions",
            "paragraphs": [
                "With extensive experience serving corporate and institutional clients, Salvado provides "
                "professional security solutions for companies, government bodies, embassies and "
                "international organisations.",
                "Our range addresses the protection of important records, valuable assets and sensitive "
                "materials, supported by professional installation, maintenance and dedicated technical "
                "assistance.",
            ],
            "links": [
                {"label": "High-Security Safes", "href": "/category/high-security-safes"},
                {"label": "Fire-Resistant Safes", "href": "/category/fire-resistant-safes"},
                {"label": "Vault Rooms", "href": "/product/vault-rooms"},
                {"label": "Services", "href": "/services"},
            ],
        },
        {
            "icon": "hotel",
            "title": "Hotels & Hospitality",
            "paragraphs": [
                "We provide comprehensive security solutions for hotels, resorts, serviced apartments and "
                "hospitality developments.",
                "From dedicated guest-room safes to management security, cash-handling equipment and "
                "fire-resistant storage, Salvado supports both individual establishments and large-scale "
                "hospitality projects.",
            ],
            "links": [
                {"label": "Hotel Safes", "href": "/category/hotel-safes"},
                {"label": "Fire-Resistant Safes", "href": "/category/fire-resistant-safes"},
                {"label": "Cash Handling Solutions", "href": "/category/cash-handling-solutions"},
                {"label": "Services", "href": "/services"},
            ],
        },
        {
            "icon": "compass",
            "title": "Architects & Interior Designers",
            "paragraphs": [
                "Salvado works closely with architects and interior designers to integrate security into "
                "exceptional spaces.",
                "Our extensive range includes concealed and camouflage safes, built-in wall safes, "
                "certified high-security safes and bespoke luxury safes with virtually unlimited "
                "customisation possibilities.",
                "Our reliability, technical expertise and attention to detail make us a trusted choice for "
                "demanding architectural and interior design projects.",
            ],
            "links": [
                {"label": "Custom Luxury Safes", "href": "/product/custom-luxury-safe"},
                {"label": "Concealed & Camouflage Safes", "href": "/category/concealed-camouflage-safes"},
                {"label": "High-Security Safes", "href": "/category/high-security-safes"},
                {"label": "Vault Doors", "href": "/product/vault-doors"},
                {"label": "Services", "href": "/services"},
            ],
        },
    ],
    "expertise": {
        "title": "Expertise You Can Rely On. Confidentiality You Can Trust.",
        "intro": (
            "At Salvado, we understand that professional security requires more than exceptional "
            "products. It demands experience, technical expertise, reliability and absolute discretion."
        ),
        "points": [
            "Over 40 years of specialised security expertise.",
            "Extensive experience across commercial and institutional projects.",
            "Internationally certified security solutions.",
            "Dedicated, highly trained technical professionals.",
            "Complete project execution from consultation to installation.",
            "Coordinated supply and installation across multiple locations.",
            "Long-term maintenance and after-sales support.",
            "Strict confidentiality and respect for client privacy.",
        ],
        "closing": (
            "We stand behind the quality of our products, the professionalism of our team and the "
            "excellence of our service."
        ),
        # PS1. The document makes this conditional on client-site privacy approval;
        # the layout falls back to text and icons when it is absent.
        "image": {
            "src": "/images/editorial/salvado-crane-delivery.webp",
            "alt": "Salvado specialised crane-assisted delivery of a safe.",
            "caption": "Specialised crane-assisted delivery.",
        },
    },
    "cta": {
        "title": "Discuss Your Project",
        "text": "Work with an established specialist that understands the demands of professional security.",
        "button": {"label": "Discuss Your Project", "href": "/contact"},
    },
}


def main() -> None:
    pages = json.loads(PAGES.read_text(encoding="utf-8"))
    changed = pages.get("professionalSolutions") != CONTENT
    pages["professionalSolutions"] = CONTENT
    PAGES.write_text(json.dumps(pages, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("professionalSolutions written" if changed else "nothing to change")
    print(f"  sectors: {len(CONTENT['sectors'])}")


if __name__ == "__main__":
    main()
