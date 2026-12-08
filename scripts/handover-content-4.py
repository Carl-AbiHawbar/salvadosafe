#!/usr/bin/env python3
"""Section 4 of the December 2026 handover: the blog index and four articles.

Writes content/blog.json. Copy is reproduced from the handover document
unchanged. Thumbnails are exclusive to /blog and heroes to their own article,
as the document's image-uniqueness rule requires.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BLOG = ROOT / "content" / "blog.json"

EDITORIAL = "/images/editorial"

CONTENT = {
    "index": {
        "seo": {
            "title": "Safes and Security Insights in Lebanon | Salvado",
            "description": (
                "Expert insights on certified safes, jewellery security, luxury safes and vault "
                "solutions from Salvado."
            ),
        },
        "eyebrow": "Security Insights",
        "title": "Security Insights",
        "intro": (
            "Expert insights from Salvado on certified safes, luxury security and professional "
            "vault solutions."
        ),
    },
    "articles": [
        {
            "slug": "buying-a-safe-in-lebanon",
            "title": "Buying a Safe in Lebanon? Start With Who You're Buying From",
            "seo": {
                "title": "Buying a Safe in Lebanon? Start With Who You're Buying From",
                "description": (
                    "Choose a reliable safe specialist in Lebanon: certified protection, honest advice, "
                    "professional installation and ongoing support."
                ),
            },
            "excerpt": (
                "What matters when choosing a safe: certified protection, honest advice and the company "
                "that stands behind your purchase."
            ),
            "thumbnail": {
                "src": f"{EDITORIAL}/salvado-storefront-orange-car.webp",
                "alt": "Salvado storefront with an orange sports car parked outside.",
            },
            "hero": {
                "src": f"{EDITORIAL}/salvado-showroom-range-blog.webp",
                "alt": "Salvado showroom with a range of high-security safes.",
            },
            "intro": [
                "Buying a safe is a long-term investment in security and peace of mind. While the product "
                "itself is important, the expertise, integrity and reliability of the company behind it "
                "are equally essential.",
                "With over 40 years of specialised experience and more than 40,000 clients served, Salvado "
                "has built its reputation on quality, honesty, professionalism and exceptional customer "
                "service.",
            ],
            "sections": [
                {
                    "heading": "Understanding the Protection You Are Buying",
                    "paragraphs": [
                        "Not all safes offer the same level of protection, even when they appear similar.",
                        "International certifications, manufacturing quality and documented testing are "
                        "important considerations when selecting a safe.",
                        "Our extensive range includes high-security safes certified under the European "
                        "EN 1143-1 standard, from Grade I to Grade V, as well as specialised fire-resistant "
                        "solutions, including selected models tested for two hours at 1,010°C.",
                        "Our specialists explain the differences clearly, allowing clients to make informed "
                        "decisions based on their actual requirements.",
                    ],
                },
                {
                    "heading": "Expert Advice Makes the Difference",
                    "paragraphs": [
                        "Whether you are purchasing your first safe or selecting an advanced security "
                        "solution for valuable assets, our approach is personalised.",
                        "We take the time to understand your requirements and recommend the most "
                        "appropriate solution from our extensive portfolio.",
                        "Our priority is not simply to sell a safe, but to provide the right security "
                        "solution.",
                    ],
                },
                {
                    "heading": "Beyond the Purchase",
                    "paragraphs": [
                        "At Salvado, our responsibility extends well beyond product selection.",
                        "From professional consultation and delivery to installation, maintenance and "
                        "long-term technical support, our experienced team ensures a complete service "
                        "throughout the ownership of your safe.",
                    ],
                },
                {
                    "heading": "A Reputation Built on Trust",
                    "paragraphs": [
                        "For decades, Salvado has been trusted by individuals, distinguished private "
                        "clients, prominent businesses and leading institutions.",
                        "Confidentiality, discretion and respect for our clients' privacy are fundamental "
                        "to the way we operate.",
                        "Our reputation is built not only on the products we offer, but on the quality of "
                        "service and commitment that accompany them.",
                    ],
                },
                {
                    "heading": "Invest in Security With Confidence",
                    "paragraphs": [
                        "Whether you are looking for a personal safe, a certified high-security safe, a "
                        "customised luxury safe or a comprehensive professional security solution, Salvado "
                        "offers the expertise, product quality and service you can depend on.",
                        "Visit our showroom or contact our specialists for a personalised consultation.",
                    ],
                },
            ],
            "cta": {"label": "Arrange a Consultation", "href": "/contact"},
            "links": [
                {"label": "High-Security Safes", "href": "/category/high-security-safes"},
                {"label": "Fire-Resistant Safes", "href": "/category/fire-resistant-safes"},
                {"label": "Custom Luxury Safes", "href": "/product/custom-luxury-safe"},
                {"label": "Professional Solutions", "href": "/professional-solutions"},
                {"label": "Services", "href": "/services"},
            ],
        },
        {
            "slug": "certified-safes-for-jewellery-stores-lebanon",
            "title": "Certified Safes for Jewellery Stores in Lebanon",
            "seo": {
                "title": "Certified Safes for Jewellery Stores in Lebanon | Salvado",
                "description": (
                    "Explore Grade I–V certified safes, vault systems and confidential consultation "
                    "and installation for jewellery and luxury retail."
                ),
            },
            "excerpt": (
                "Internationally certified safes, vault solutions and expert service for jewellery and "
                "luxury retail."
            ),
            "thumbnail": {
                "src": f"{EDITORIAL}/salvado-high-security-safe-open.webp",
                "alt": "Tall white Salvado high-security safe, open view.",
            },
            "hero": {
                "src": f"{EDITORIAL}/salvado-high-security-safe-closed.webp",
                "alt": "Tall white Salvado high-security safe, closed view.",
            },
            "intro": [
                "In the jewellery and luxury retail industry, security is an essential part of business "
                "operations. Choosing the right security solution requires specialist expertise, "
                "internationally recognised products and a company capable of providing dependable "
                "long-term support.",
                "At Salvado, we have decades of experience serving some of Lebanon's most established "
                "jewellers and luxury retailers, providing solutions tailored to their demanding security "
                "requirements.",
            ],
            "sections": [
                {
                    "heading": "Internationally Certified Security",
                    "paragraphs": [
                        "Our extensive range of European high-security safes includes Grade I to Grade V "
                        "models, certified under the EN 1143-1 standard.",
                        "We understand that every jewellery business has different requirements. Our "
                        "specialists recommend suitable solutions based on each client's needs, "
                        "professional environment and applicable insurance requirements.",
                    ],
                },
                {
                    "heading": "From Certified Safes to Complete Vault Rooms",
                    "paragraphs": [
                        "For businesses requiring larger storage capacities or more comprehensive security "
                        "solutions, we also offer internationally certified vault doors and complete vault "
                        "rooms.",
                        "Our expertise extends from individual retail establishments to complex commercial "
                        "projects and multi-branch operations.",
                    ],
                },
                {
                    "heading": "Complete Professional Service",
                    "paragraphs": [
                        "We manage every stage of the process, from initial consultation and product "
                        "selection to project coordination, professional delivery, installation and "
                        "ongoing technical support.",
                        "Our experience in the jewellery industry allows us to understand the importance "
                        "of reliability, efficiency and exceptional after-sales service.",
                    ],
                },
                {
                    "heading": "Confidentiality Without Compromise",
                    "paragraphs": [
                        "We recognise the sensitive nature of the jewellery and luxury retail industry.",
                        "Every consultation, delivery, installation and service intervention is conducted "
                        "with the utmost professionalism, discretion and respect for our clients' privacy.",
                    ],
                },
                {
                    "heading": "A Security Specialist You Can Depend On",
                    "paragraphs": [
                        "With over 40 years of specialised experience, Salvado continues to serve the "
                        "jewellery and luxury retail industry with internationally certified products, "
                        "expert recommendations and uncompromising service.",
                        "Contact our specialists to discuss your requirements in complete confidentiality.",
                    ],
                },
            ],
            "cta": {"label": "Arrange a Confidential Consultation", "href": "/contact"},
            "links": [
                {"label": "High-Security Safes", "href": "/category/high-security-safes"},
                {"label": "Vault Doors", "href": "/product/vault-doors"},
                {"label": "Vault Rooms", "href": "/product/vault-rooms"},
                {"label": "Professional Solutions", "href": "/professional-solutions"},
            ],
        },
        {
            "slug": "custom-luxury-safes-watches-jewellery-lebanon",
            "title": "Custom Luxury Safes for Watches and Jewellery in Lebanon",
            "seo": {
                "title": "Custom Luxury Safes for Watches and Jewellery | Salvado",
                "description": (
                    "Discover luxury safes with bespoke interiors, jewellery trays, watch winders, "
                    "personalised finishes and digital design previews."
                ),
            },
            "excerpt": (
                "Discover bespoke security, master craftsmanship, personalised interiors and digital "
                "design previews."
            ),
            "thumbnail": {
                "src": f"{EDITORIAL}/olle-luxury-safe-gallery-32.webp",
                "alt": "Olive-green luxury safe with watch winders.",
            },
            "hero": {
                "src": f"{EDITORIAL}/salvado-luxury-safe-walnut-watch-winders.webp",
                "alt": "Black luxury safe with illuminated wooden interior and watch winders.",
            },
            "intro": [
                "An exceptional collection deserves exceptional protection.",
                "At Salvado, we bring together internationally certified security, refined design and the "
                "expertise of master craftsmen to create luxury safes that reflect the individuality of "
                "their owners.",
            ],
            "sections": [
                {
                    "heading": "Certified Security Meets Luxury",
                    "paragraphs": [
                        "Our custom luxury safes are available in security Grades I to V, certified under "
                        "the European EN 1143-1 standard, with sizes ranging from approximately 35 cm to "
                        "over 170 cm in height.",
                        "Personalised exterior finishes are available even on our more compact models, "
                        "while fully customised interiors are available from approximately 50 cm in height.",
                    ],
                },
                {
                    "heading": "Virtually Unlimited Personalisation",
                    "paragraphs": [
                        "Every collection, preference and interior is different. Our customisation "
                        "possibilities extend far beyond standard configurations.",
                    ],
                    "groups": [
                        {
                            "label": "Exterior customisation",
                            "bullets": [
                                "An extensive selection of RAL colours.",
                                "Matte, high-gloss and metallic finishes.",
                                "Premium leather coverings.",
                                "Gold, silver or black hardware.",
                                "Personalised handles and finishing details.",
                            ],
                        },
                        {
                            "label": "Interior customisation",
                            "bullets": [
                                "Bespoke wooden interiors with personalised materials, colours and finishes.",
                                "Custom-made drawers with soft-close systems.",
                                "Individually designed jewellery trays, from their colours and materials to "
                                "the arrangement of each compartment.",
                                "Personalised watch storage and integrated automatic watch winders.",
                                "Adjustable glass shelving and integrated LED lighting.",
                                "Integrated power outlets and USB charging.",
                                "Interior layouts designed specifically around your collection and preferences.",
                            ],
                        },
                    ],
                    "closing": (
                        "Our master craftsmen bring exceptional attention to detail to every project, "
                        "offering virtually unlimited creative possibilities."
                    ),
                },
                {
                    "heading": "Bespoke Customisation Across Our Safe Range",
                    "paragraphs": [
                        "Our customisation expertise extends beyond our certified Grade I to V safes.",
                        "We also offer individually crafted interiors for safes across our wider product "
                        "range, including bespoke wooden furniture, soft-close drawers, personalised "
                        "jewellery trays and custom storage arrangements.",
                        "Depending on the selected model, exterior colours can also be personalised.",
                        "Whatever your preferences, our specialists work with you to develop a suitable "
                        "solution.",
                    ],
                },
                {
                    "heading": "Visualise Your Safe Before Confirming",
                    "paragraphs": [
                        "A Salvado specialist can present a personalised digital rendering of your selected "
                        "safe and proposed configuration before you confirm your order.",
                        "This allows you to visualise the finishes, materials, interior arrangement and "
                        "overall design, refine the details and move forward with confidence.",
                        "We work closely with architects and interior designers to ensure that each safe "
                        "integrates seamlessly into its surroundings, complementing the architecture, "
                        "materials and overall aesthetic of the space.",
                    ],
                },
                {
                    "heading": "Exclusivity, Expertise and Discretion",
                    "paragraphs": [
                        "With over 40 years of specialised experience and the trust of thousands of "
                        "distinguished private clients, Salvado understands that exceptional security must "
                        "be accompanied by exceptional service.",
                        "From the first design consultation to professional delivery, installation and "
                        "continuing technical support, every project is handled with complete "
                        "confidentiality and uncompromising attention to detail.",
                    ],
                },
                {
                    "heading": "Your Collection. Your Style. Your Safe.",
                    "paragraphs": [
                        "Discover the possibilities of bespoke security with Salvado.",
                        "Arrange a private consultation with our specialists and let us bring your vision "
                        "to life.",
                    ],
                },
            ],
            "cta": {"label": "Request a Private Consultation", "href": "/contact"},
            "links": [
                {"label": "Custom Luxury Safes", "href": "/product/custom-luxury-safe"},
                {"label": "Luxury Safes & Watch Storage", "href": "/category/luxury-safes-watch-storage"},
                {"label": "High-Security Safes", "href": "/category/high-security-safes"},
                {"label": "Professional Solutions", "href": "/professional-solutions"},
            ],
        },
        {
            "slug": "certified-vault-doors-vault-rooms-lebanon",
            "title": "Certified Vault Doors, Vault Rooms and Panic Rooms in Lebanon",
            "seo": {
                "title": "Certified Vault Doors, Vault Rooms and Panic Rooms | Salvado",
                "description": (
                    "Discover certified vault doors, modular strongrooms, panic-room solutions and "
                    "complete project implementation in Lebanon."
                ),
            },
            "excerpt": (
                "Certified vault doors, complete modular strongrooms and panic-room solutions, with "
                "A-to-Z project support."
            ),
            "thumbnail": {
                "src": f"{EDITORIAL}/wertheim-vault-door-installation-angle.webp",
                "alt": "Wertheim vault door installation in progress, angled view.",
            },
            "hero": {
                "src": f"{EDITORIAL}/wertheim-vault-door-installation-open.webp",
                "alt": "Wertheim vault door installation in progress, open view.",
                "caption": "Vault door installation in progress.",
            },
            "intro": [
                "Certain security requirements call for solutions that extend beyond a conventional safe.",
                "From private residences and luxury developments to jewellery businesses, banks and major "
                "institutions, Salvado provides advanced security solutions designed around the specific "
                "requirements of each project.",
            ],
            "sections": [
                {
                    "heading": "Internationally Certified Vault Doors",
                    "paragraphs": [
                        "As an exclusive dealer of Wertheim, Salvado combines internationally certified "
                        "Austrian engineering with over 40 years of specialised security expertise.",
                        "Our portfolio includes vault doors in resistance Grades I through XIII KB, with "
                        "VdS and ECB•S certifications according to the selected model, as well as "
                        "specialised options including EX classification where applicable.",
                        "Custom dimensions, finishes, locking configurations and additional features allow "
                        "each project to be tailored to individual requirements.",
                    ],
                },
                {
                    "heading": "Complete Vault Rooms and Modular Strongrooms",
                    "paragraphs": [
                        "For projects requiring greater storage capacity or a dedicated secure environment, "
                        "we provide complete certified vault room solutions.",
                        "Our modular strongroom systems offer flexibility in design and configuration, "
                        "making them suitable for both existing properties and new developments.",
                        "Each project is individually assessed, with careful consideration of its "
                        "architectural and security requirements.",
                    ],
                },
                {
                    "heading": "Personalised Panic Room Solutions",
                    "paragraphs": [
                        "For private residences and developments with demanding security requirements, we "
                        "also provide specialised solutions for panic rooms.",
                        "We work alongside architects, engineers and other project professionals to "
                        "coordinate security, architectural integration and essential supporting systems.",
                        "Our approach combines protection, functionality and discretion, with solutions "
                        "tailored to each project's requirements.",
                    ],
                },
                {
                    "heading": "Complete Project Management",
                    "paragraphs": [
                        "Our expertise extends far beyond supplying security products.",
                        "Salvado provides comprehensive support throughout every stage of the project:",
                    ],
                    "bullets": [
                        "Specialist consultation and project assessment.",
                        "Product selection and design coordination.",
                        "Coordination with architects, engineers and contractors.",
                        "Manufacturer coordination.",
                        "Professional transportation and installation.",
                        "Commissioning and ongoing technical support.",
                    ],
                },
                {
                    "heading": "Expertise, Reliability and Complete Confidentiality",
                    "paragraphs": [
                        "Every project is managed with the highest standards of professionalism, discretion "
                        "and attention to detail.",
                        "Whether you are planning a private secure room, a certified commercial strongroom "
                        "or a demanding institutional project, Salvado brings together the products, "
                        "expertise and professional capabilities required to deliver a complete solution.",
                        "Contact our specialists to discuss your project in complete confidentiality.",
                    ],
                },
            ],
            "cta": {"label": "Discuss Your Project", "href": "/contact"},
            "links": [
                {"label": "Vault Doors", "href": "/product/vault-doors"},
                {"label": "Vault Rooms", "href": "/product/vault-rooms"},
                {"label": "Professional Solutions", "href": "/professional-solutions"},
                {"label": "Services", "href": "/services"},
            ],
        },
    ],
}


def main() -> None:
    BLOG.write_text(json.dumps(CONTENT, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"content/blog.json written: {len(CONTENT['articles'])} articles")
    for a in CONTENT["articles"]:
        print(f"  /blog/{a['slug']}  ({len(a['sections'])} sections)")


if __name__ == "__main__":
    main()
