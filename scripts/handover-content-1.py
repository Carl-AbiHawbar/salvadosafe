#!/usr/bin/env python3
"""Sections 1.1 and 1.2 of the December 2026 handover: the vault page bodies.

Writes content/pages.json -> "vaultDoors" and "vaultRooms". Both keep their
existing URLs; the product route renders these bodies instead of the standard
product template.

Copy is the document's approved text. Image placement follows its instructions:
VD1 is the hero, VD2 sits above the configuration cards, VD5 beside the day
door card, VD6 beside the project section and VD9 is the single installation
photograph, labelled work in progress. Vault Rooms uses VR1 as its hero only
and stays shorter than Vault Doors.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = ROOT / "content" / "pages.json"
P = "/images/products"

CERT_LINE = "Grade I to XIII KB  |  EN 1143-1  |  VdS & ECB•S certification options"

VAULT_DOORS = {
    "seo": {
        "title": "Certified Vault Doors in Lebanon | Salvado",
        "description": (
            "Certified vault doors up to Grade XIII KB, with specialist project coordination, "
            "professional installation and long-term support."
        ),
    },
    "hero": {
        "eyebrow": "Vault Doors",
        "title": "Certified High-Security Vault Doors",
        "tagline": (
            "Advanced security solutions for the most demanding private, commercial and "
            "institutional projects, with complete implementation by Salvado."
        ),
        "certification": CERT_LINE,
        "image": {
            "src": f"{P}/wertheim-vault-doors-range.webp",
            "alt": "Wertheim vault door range, Grades I to XIII KB.",
        },
        "buttons": [
            {"label": "Request a Confidential Consultation", "href": "/contact"},
            {"label": "Explore Vault Rooms", "href": "/product/vault-rooms"},
        ],
    },
    "sections": [
        {
            "heading": "Engineered for Exceptional Security",
            "paragraphs": [
                "At Salvado, we provide internationally certified vault doors designed to meet the "
                "highest security requirements.",
                "From private vaults in luxury residences to major banking and institutional projects, "
                "every solution is individually specified according to the required resistance grade, "
                "architectural requirements and intended application.",
            ],
        },
        {
            "heading": "Independently Tested and Certified",
            "paragraphs": [
                "Our vault door range is tested according to the European EN 1143-1 burglary-resistance "
                "standard, with independent certifications from VdS and ECB•S covering resistance "
                "grades from I to XIII KB, according to the selected model.",
                "Additional certified protection against explosive attacks (EX) is available on "
                "applicable models, alongside optional tested fire protection on selected vault doors "
                "from Grade III upwards.",
            ],
        },
        {
            "heading": "Configurations and Customisation",
            "paragraphs": [
                "A comprehensive range of configurations is available to meet different security, "
                "operational and architectural requirements:",
            ],
            # VD2: one wide image immediately above the configuration cards.
            "image": {
                "src": f"{P}/wertheim-vault-door-configurations.webp",
                "alt": "Standard, separate emergency and integrated emergency vault doors.",
                "caption": "Left to right: standard door, separate emergency door, integrated emergency door.",
                "wide": True,
            },
            "bullets": [
                "Standard high-security vault doors.",
                "Vault doors with integrated emergency doors (door-in-door).",
                "Separate emergency doors.",
                "Steel and glass day doors.",
                "Custom dimensions and RAL colour finishes.",
                "Multiple locking configurations.",
                "Internal emergency locking options.",
                "Alarm system preparation and optional door monitoring.",
            ],
            # VD5 sits beside the day door configuration.
            "sideImage": {
                "src": f"{P}/wertheim-vault-day-door.webp",
                "alt": "Wertheim vault door with integrated emergency door and day gate.",
                "caption": "Day door configuration.",
            },
            "closing": (
                "Each configuration is tailored to the project's specific requirements and applicable "
                "certification."
            ),
        },
        {
            "heading": "Security Beyond the Vault Door",
            "paragraphs": [
                "The effectiveness of a vault depends on more than the door itself. The surrounding "
                "construction, access arrangements and installation must all be considered as part of a "
                "complete security solution.",
                "For certified vault room projects, the resistance grades of the enclosure and vault door "
                "must correspond.",
                "For panic room projects, we also coordinate requirements relating to ventilation, "
                "internal emergency access and communication systems.",
            ],
        },
        {
            "heading": "Applications",
            "bullets": [
                "Banks and financial institutions.",
                "Jewellery and precious metal businesses.",
                "Luxury residences and private vaults.",
                "Corporate and governmental institutions.",
                "High-security storage facilities.",
                "Panic rooms and protected spaces.",
            ],
        },
        {
            "heading": "From Concept to Completion",
            "paragraphs": [
                "With over 40 years of experience specialising in physical security, Salvado manages "
                "vault projects from the initial consultation through to completion.",
                "We work closely with clients, architects and engineering consultants from the earliest "
                "stages of project development, ensuring that security requirements are properly "
                "integrated into the architectural design.",
                "Our comprehensive services include:",
            ],
            "bullets": [
                "Professional consultation and site assessment.",
                "Technical planning and product specification.",
                "Coordination with architects, engineers and contractors.",
                "Manufacturer coordination and project management.",
                "Specialised transportation and professional installation.",
                "Commissioning, maintenance and dedicated after-sales support.",
            ],
            "closing": (
                "Salvado is an exclusive dealer of Wertheim, combining internationally certified Austrian "
                "engineering with over 40 years of specialised security expertise."
            ),
            # VD6 beside the project section.
            "sideImage": {
                "src": f"{P}/salvado-vault-door.webp",
                "alt": "Salvado-branded vault door.",
                "caption": "Salvado vault door.",
            },
        },
    ],
    # VD9, the single installation photograph, labelled work in progress.
    "installation": {
        "src": f"{P}/wertheim-vault-door-installation-team.webp",
        "alt": "Wertheim vault door installation in progress with a technician.",
        "caption": "Wertheim vault door installation in progress.",
    },
    "cta": {
        "title": "Discuss Your Project",
        "text": (
            "Whether you are planning a private vault, a banking facility or a high-security commercial "
            "project, our specialists are available to assist you throughout every stage."
        ),
        "button": {"label": "Speak to a Vault Specialist", "href": "/contact"},
    },
    "crossLink": {
        "title": "Looking for a Complete Vault Room?",
        "text": (
            "Discover our certified vault room and prefabricated strongroom solutions, designed around "
            "your project's requirements."
        ),
        "button": {"label": "Explore Vault Rooms", "href": "/product/vault-rooms"},
    },
    "links": [
        {"label": "Professional Solutions", "href": "/professional-solutions"},
        {"label": "Services", "href": "/services"},
    ],
}

VAULT_ROOMS = {
    "seo": {
        "title": "Certified Vault Rooms and Strongrooms in Lebanon | Salvado",
        "description": (
            "Certified modular vault rooms and strongrooms, with professional planning, installation "
            "and ongoing technical support."
        ),
    },
    "hero": {
        "eyebrow": "Vault Rooms",
        "title": "Certified Vault Rooms & Modular Strongrooms",
        "tagline": (
            "Complete high-security environments, individually designed to meet the most demanding "
            "private, commercial and institutional requirements."
        ),
        "certification": CERT_LINE,
        "image": {
            "src": f"{P}/wertheim-modular-vault-room.webp",
            "alt": "Wertheim modular vault room, Grades I to XIII KB.",
        },
        "buttons": [
            {"label": "Request a Private Consultation", "href": "/contact"},
            {"label": "Explore Our Certified Vault Doors", "href": "/product/vault-doors"},
        ],
    },
    "sections": [
        {
            "heading": "Security on a Larger Scale",
            "paragraphs": [
                "When conventional safes are no longer sufficient, Salvado offers complete vault room "
                "solutions designed around the client's security requirements, available space and "
                "intended use.",
                "From private walk-in vaults to large-scale institutional facilities, our solutions "
                "combine certified protection with architectural flexibility.",
            ],
        },
        {
            "heading": "The Advantages of Modular Construction",
            "paragraphs": [
                "Our prefabricated vault rooms integrate seamlessly into suitable new and existing "
                "buildings, offering significant advantages over conventional strongroom construction:",
            ],
            "bullets": [
                "Certified burglary resistance from Grade I to XIII KB.",
                "Custom dimensions and configurations.",
                "Optimised use of interior space.",
                "Reduced construction time.",
                "Flexible architectural integration.",
                "Possibility of future relocation, subject to technical assessment.",
            ],
            "closing": "Additional EX protection is available on applicable configurations.",
        },
        {
            "heading": "A Complete Security Environment",
            "paragraphs": [
                "Each project can incorporate certified vault doors, safe deposit box systems, "
                "customised interiors, access management and other project-specific requirements.",
                "Whether designed for a financial institution, jewellery business, private collection or "
                "luxury residence, every solution is developed according to its intended application.",
            ],
        },
        {
            "heading": "One Specialist. Complete Project Execution.",
            "paragraphs": [
                "Salvado is an exclusive dealer of Wertheim, combining internationally certified Austrian "
                "engineering with over 40 years of specialised security expertise.",
                "Our professional team works alongside clients, architects and engineers throughout the "
                "entire project, from initial consultation and technical planning to delivery, "
                "installation, commissioning and dedicated after-sales support.",
            ],
        },
    ],
    "cta": {
        "title": "Planning a Secure Space?",
        "text": "Discuss your project with our specialists and discover the possibilities of a purpose-built vault room.",
        "button": {"label": "Discuss Your Project", "href": "/contact"},
    },
    "crossLink": {
        "title": "Certified Vault Doors",
        "text": "Explore our internationally certified vault door range, from Grade I to Grade XIII KB.",
        "button": {"label": "Explore Our Certified Vault Doors", "href": "/product/vault-doors"},
    },
    "links": [
        {"label": "Professional Solutions", "href": "/professional-solutions"},
        {"label": "Services", "href": "/services"},
    ],
}


def main() -> None:
    pages = json.loads(PAGES.read_text(encoding="utf-8"))
    pages["vaultDoors"] = VAULT_DOORS
    pages["vaultRooms"] = VAULT_ROOMS
    PAGES.write_text(json.dumps(pages, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for name, page in (("vaultDoors", VAULT_DOORS), ("vaultRooms", VAULT_ROOMS)):
        words = sum(len(p.split()) for s in page["sections"] for p in s.get("paragraphs", []))
        print(f"  {name}: {len(page['sections'])} sections, ~{words} words of copy")


if __name__ == "__main__":
    main()
