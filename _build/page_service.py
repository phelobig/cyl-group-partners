# -*- coding: utf-8 -*-
"""Pages détaillées des expertises (audit, recrutement, voyages, qualité)."""

from common import SITE, WIDTHS, arrow, cta_band, layout, page_hero
from service_ui import (
    faq_section,
    offerings_section,
    quote_section,
    related_section,
    steps_section,
    survey_section,
)
from services import get


def render(slug):
    service = get(slug)
    title = "%s — CYL Group Partners" % service["name"]
    description = service["meta_description"]

    intro_body = "".join("<p>%s</p>" % paragraph for paragraph in service["intro_text"])
    intro = (
        '<section class="section section--tight service-intro"><div class="container">'
        '<div class="intro-split reveal">'
        "<h2>%s</h2>"
        '<div class="intro-split__body"><p class="lead">%s</p>%s'
        '<p><a class="link-arrow" href="#devis">Demander une proposition %s</a></p>'
        "</div></div></div></section>"
        % (service["intro_title"], service["intro_lead"], intro_body, arrow())
    )

    content = (
        page_hero(
            service["hero_title"],
            service["hero_lead"],
            service["image"],
            service["alt"],
            service["caption"],
            service["name"],
            [("expertises.html", "Expertises"), service["name"]],
            actions=(
                '<a class="btn btn--gold" href="#devis">Commander cette prestation '
                + arrow()
                + '</a><a class="btn btn--ghost" href="#sondage">Faire le diagnostic</a>'
            ),
            variant="natural",
        )
        + intro
        + offerings_section(service)
        + steps_section(service)
        + survey_section(service)
        + quote_section(service)
        + faq_section(service)
        + related_section(service)
        + cta_band(
            "Un projet plus large ?",
            "Une seule maison, <em>toutes les étapes</em>.",
            "Un audit qui mène à un recrutement, une formation qui accompagne un "
            "événement : nous assemblons les expertises selon votre besoin réel.",
            ("expertises.html", "Voir toutes les expertises"),
            ("contact.html", "Prendre contact"),
        )
    )

    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Service",
                "name": service["name"],
                "serviceType": service["name"],
                "description": service["meta_description"],
                "provider": {
                    "@type": "ProfessionalService",
                    "name": "CYL Group Partners",
                    "telephone": ["+226 74 90 05 15", "+226 72 85 24 30"],
                    "areaServed": "Burkina Faso",
                    "address": {
                        "@type": "PostalAddress",
                        "addressLocality": "Ouagadougou",
                        "addressCountry": "BF",
                    },
                },
                "url": SITE + service["file"],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Accueil",
                     "item": SITE},
                    {"@type": "ListItem", "position": 2, "name": "Expertises",
                     "item": SITE + "expertises.html"},
                    {"@type": "ListItem", "position": 3, "name": service["name"],
                     "item": SITE + service["file"]},
                ],
            },
        ],
    }

    widths = WIDTHS[service["image"]]
    preload = (
        '<link rel="preload" as="image" href="assets/images/%s-%d.avif" '
        'type="image/avif" media="(min-width: 900px)">'
        % (service["image"], max(widths))
    )

    return layout(
        "expertises",
        title,
        description,
        content,
        slug=service["file"],
        jsonld=jsonld,
        preload=preload,
    )
