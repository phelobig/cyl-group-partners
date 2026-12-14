# -*- coding: utf-8 -*-
"""Page hub Expertises."""

from common import (
    SERVICES,
    SITE,
    arrow,
    cta_band,
    icon,
    layout,
    page_hero,
    picture,
    section_head,
)


def render():
    title = "Expertises — CYL Group Partners"
    description = (
        "Audit, recrutement, formation, événementiel, voyages et qualité : les six "
        "expertises de CYL Group Partners, avec un diagnostic et un formulaire de "
        "commande sur chaque page."
    )

    cards = "".join(
        '<a class="service-card-lg reveal" href="%s" style="--delay:%dms">'
        '<span class="service-card-lg__media">%s</span>'
        '<span class="service-card-lg__body">'
        '<span class="service-card-lg__head"><span class="service-card-lg__num">%s</span>'
        '<span class="service-card-lg__icon">%s</span></span>'
        "<h3>%s</h3><p>%s</p>"
        '<span class="service-card-lg__link">Découvrir %s</span>'
        "</span></a>"
        % (
            service["file"],
            index * 60,
            picture(service["image"], service["alt"],
                    sizes="(max-width: 680px) 100vw, (max-width: 1080px) 50vw, 33vw"),
            service["num"],
            icon(service["icon"]),
            service["name"],
            service["short"],
            arrow(),
        )
        for index, service in enumerate(SERVICES)
    )

    content = (
        page_hero(
            "Des expertises qui se <em>répondent</em>.",
            "Conseil, recrutement, formation, événementiel, voyages et qualité : "
            "six métiers complémentaires, une seule exigence. Chaque expertise a sa "
            "page, son diagnostic et son formulaire de commande.",
            "community",
            "Une équipe soudée, à l’image de l’accompagnement CYL Group Partners",
            "Un partenaire, pas un prestataire",
            "Nos expertises",
            ["Expertises"],
            actions='<a class="btn btn--gold" href="#services">Choisir une expertise '
            + arrow() + '</a><a class="btn btn--ghost" href="contact.html">Prendre contact</a>',
        )
        + '<section class="section section--tight"><div class="container">'
        '<div class="intro-split reveal">'
        "<h2>Une maison, <em>six savoir-faire</em>.</h2>"
        '<div class="intro-split__body">'
        '<p class="lead">Nous intervenons là où l’expérience client se construit : '
        "dans la cuisine, en salle, derrière un bureau, sur le terrain d’un événement.</p>"
        "<p>Notre force est de pouvoir enchaîner un audit, un recrutement, une formation "
        "et un événement avec la même cohérence. Vous n’avez pas à multiplier les "
        "interlocuteurs : nous portons le fil conducteur, de A à Z.</p>"
        '<p><a class="link-arrow" href="#services">Parcourir les six expertises '
        + arrow() + "</a></p></div></div></div></section>"
        + '<section class="section" id="services"><div class="container">'
        + section_head(
            "Le catalogue",
            "Choisissez votre <em>point d’entrée</em>.",
            "Chaque page présente le périmètre, la méthode, un diagnostic express et "
            "un formulaire pour préparer votre commande.",
        )
        + '<div class="service-cards">' + cards + "</div>"
        "</div></section>"
        + '<section class="section section--dark"><div class="container">'
        + section_head(
            "Une logique de maison",
            "Un besoin en entraîne <em>souvent un autre</em>.",
            "Un audit révèle un poste à pourvoir. Une formation accompagne un "
            "recrutement. Un événement exige une équipe formée. Nous assemblons les "
            "expertises au lieu de les empiler.",
        )
        + '<div class="pillars">'
        '<article class="pillar reveal"><span class="pillar__num">01</span>'
        "<h3>Diagnostiquer</h3><p>Comprendre avant d’agir, avec un regard extérieur "
        "et des constats de terrain.</p></article>"
        '<article class="pillar reveal" style="--delay:80ms"><span class="pillar__num">02</span>'
        "<h3>Renforcer</h3><p>Recruter les bons profils et former les équipes qui "
        "porteront la promesse.</p></article>"
        '<article class="pillar reveal" style="--delay:160ms"><span class="pillar__num">03</span>'
        "<h3>Orchestrer</h3><p>Concevoir et coordonner les moments où l’expérience "
        "se joue vraiment.</p></article>"
        '<article class="pillar reveal" style="--delay:240ms"><span class="pillar__num">04</span>'
        "<h3>Durer</h3><p>Rester présents, mesurer les progrès et ajuster pour que "
        "l’excellence tienne.</p></article>"
        "</div></div></section>"
        + cta_band(
            "Vous hésitez sur l’entrée ?",
            "Commençons par <em>un échange</em>.",
            "Décrivez-nous votre contexte : nous vous dirons honnêtement quelle "
            "expertise est la plus utile aujourd’hui, et comment commencer.",
            ("contact.html", "Prendre contact"),
            ("https://wa.me/22674900515", "WhatsApp"),
        )
    )

    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage",
                "name": "Expertises — CYL Group Partners",
                "url": SITE + "expertises.html",
                "hasPart": [
                    {
                        "@type": "Service",
                        "name": service["name"],
                        "url": SITE + service["file"],
                        "description": service["meta_description"],
                    }
                    for service in SERVICES
                ],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Accueil",
                     "item": SITE},
                    {"@type": "ListItem", "position": 2, "name": "Expertises",
                     "item": SITE + "expertises.html"},
                ],
            },
        ],
    }

    return layout(
        "expertises",
        title,
        description,
        content,
        slug="expertises.html",
        jsonld=jsonld,
        preload='<link rel="preload" as="image" href="assets/images/community-960.avif" '
        'type="image/avif" media="(min-width: 900px)">',
    )
