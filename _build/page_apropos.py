# -*- coding: utf-8 -*-
"""Page Le Groupe / À propos."""

from common import (
    arrow,
    cta_band,
    icon,
    layout,
    page_hero,
    picture,
    section_head,
)

VALUES = [
    ("Excellence", "Le détail n'est pas un supplément d'âme : c'est notre manière de travailler."),
    ("Confiance", "Nous disons ce que nous faisons, et nous faisons ce que nous disons."),
    ("Partage", "Le savoir se transmet. C'est ainsi qu'une maison grandit."),
    ("Engagement", "Nous restons présents, y compris quand le rideau est tombé."),
    ("Bien-être", "Une équipe considérée prend soin, à son tour, de ceux qu'elle accueille."),
]

DIFFERENCES = [
    ("Un interlocuteur unique", "Un seul fil conducteur, de la première question à la dernière attention."),
    ("Une exigence de terrain", "Nous travaillons au contact des équipes, pas depuis un bureau."),
    ("Des solutions de A à Z", "Conseil, recrutement, formation, événementiel et qualité, sans rupture."),
    ("Une confidentialité absolue", "Vos enjeux, vos équipes, vos projets : rien ne sort de la maison."),
    ("Une approche sur mesure", "Aucune solution toute faite. Chaque contexte mérite sa propre réponse."),
    ("Un réseau de confiance", "Des lieux et des partenaires choisis avec soin, à Ouagadougou et au-delà."),
]


def render():
    title = "Le Groupe — CYL Group Partners"
    description = (
        "CYL Group Partners, maison de conseil et d'hospitalité à Ouagadougou : "
        "une conviction, des valeurs et un accompagnement de A à Z pour les hôtels, "
        "restaurants et entreprises."
    )

    values = "".join(
        '<article class="value reveal" style="--delay:%dms"><span class="value__num">%02d</span>'
        "<h3>%s</h3><p>%s</p></article>"
        % (index * 70, index + 1, name, text)
        for index, (name, text) in enumerate(VALUES)
    )

    differences = "".join(
        '<article class="difference reveal" style="--delay:%dms">'
        '<span class="difference__mark" aria-hidden="true">◆</span>'
        "<div><h3>%s</h3><p>%s</p></div></article>" % (index * 60, title_, text)
        for index, (title_, text) in enumerate(DIFFERENCES)
    )

    content = (
        page_hero(
            "Une maison de <em>confiance</em>, ancrée à Ouagadougou.",
            "CYL Group Partners réunit le conseil, l'hospitalité et l'événementiel autour "
            "d'une même conviction : la qualité d'un accueil change la qualité d'une relation.",
            "community",
            "Rassemblement ouest-africain, image des valeurs de partage de CYL Group Partners",
            "Ensemble, construisons un avenir meilleur",
            "Le Groupe",
            ["Le Groupe"],
        )
        # Story
        + '<section class="section"><div class="container"><div class="manifesto__grid">'
        '<div class="manifesto__left reveal"><p class="eyebrow">Notre histoire</p>'
        "<h2>Née d'une conviction, <em>portée par le terrain</em>.</h2>"
        '<div class="manifesto__rule"></div>'
        '<p class="manifesto__place">Ouagadougou · Burkina Faso</p></div>'
        '<div class="manifesto__body reveal" style="--delay:120ms">'
        '<p class="lead">« L\'hospitalité n\'est pas un décor. C\'est une attention constante, '
        'un savoir-faire et une manière d\'être ensemble. »</p>'
        "<p>CYL Group Partners est une maison de conseil et de services dédiée à l'hôtellerie, "
        "à la restauration, à l'événementiel et aux entreprises. Nous accompagnons celles et ceux "
        "qui veulent faire mieux : mieux recruter, mieux former, mieux recevoir, mieux organiser.</p>"
        "<p>Notre approche est simple : comprendre avant de proposer, proposer avec clarté, "
        "exécuter avec rigueur, puis rester présents pour que les progrès tiennent. Cette "
        "continuité est notre signature — et la raison pour laquelle nos clients nous confient "
        "des projets qui comptent.</p>"
        '<div class="manifesto__signature">'
        '<img class="brand__signature" src="assets/images/logo.webp" alt="" width="700" '
        'height="200" loading="lazy" decoding="async">'
        "<div><strong>CYL Group Partners</strong>"
        "<span>Votre partenaire de confiance</span></div></div>"
        "</div></div></div></section>"
        # Pillars
        + '<section class="section section--dark"><div class="container">'
        + section_head(
            "Ce qui nous structure",
            "Quatre piliers, <em>une même maison</em>.",
            "Nos interventions se répondent. C'est cette cohérence qui permet d'aller "
            "au-delà d'une prestation ponctuelle.",
        )
        + '<div class="pillars">'
        '<article class="pillar reveal"><span class="pillar__num">01</span>'
        '<h3>Conseil & accompagnement</h3><p>Un regard extérieur, honnête et utile pour '
        "éclairer vos décisions et prioriser vos efforts.</p></article>"
        '<article class="pillar reveal" style="--delay:80ms"><span class="pillar__num">02</span>'
        "<h3>Recrutement & placement</h3><p>Des professionnels évalués avec soin, "
        "pour renforcer la qualité de service dès la première impression.</p></article>"
        '<article class="pillar reveal" style="--delay:160ms"><span class="pillar__num">03</span>'
        "<h3>Formation & transmission</h3><p>Des équipes qui comprennent, progressent et "
        "deviennent elles-mêmes des passeurs d'exigence.</p></article>"
        '<article class="pillar reveal" style="--delay:240ms"><span class="pillar__num">04</span>'
        "<h3>Événementiel & expériences</h3><p>Des moments conçus avec justesse, où "
        "l'organisation se met discrètement au service de l'émotion.</p></article>"
        "</div></div></section>"
        # Values
        + '<section class="section"><div class="container">'
        + section_head(
            "Nos valeurs",
            "Ce qui ne se <em>négocie pas</em>.",
            "Cinq repères simples, qui guident nos choix et notre manière d'être "
            "auprès de vos équipes.",
        )
        + '<div class="values-grid">' + values + "</div></div></section>"
        # Difference
        + '<section class="section section--dark"><div class="container">'
        + section_head(
            "Notre différence",
            "Ce que vous pouvez <em>attendre de nous</em>.",
            "Pas de promesses spectaculaires. Des engagements tenables, et tenus.",
        )
        + '<div class="difference-list">' + differences + "</div></div></section>"
        # Brand spread
        + '<section class="section section--sand"><div class="container"><div class="brand-spread">'
        '<figure class="brand-spread__figure reveal">'
        + picture("brand-board", "Identité visuelle et logo CYL Group Partners",
                  sizes="(max-width: 900px) 100vw, 60vw")
        + '<figcaption class="brand-spread__caption">Une identité pensée comme une maison : '
        "des lignes sobres, une typographie noble, une signature constante.</figcaption></figure>"
        '<div class="brand-spread__body reveal" style="--delay:120ms">'
        '<p class="eyebrow">Notre signature</p>'
        "<h2>Une élégance qui ne <em>s'explique pas</em>, qui se ressent.</h2>"
        "<p>Du choix des mots à la dernière assiette, nous cultivons une même idée du soin : "
        "ce qui est fait avec attention se voit, même quand on ne sait pas nommer pourquoi.</p>"
        "<p>Notre identité s'inspire de l'hospitalité ouest-africaine : une main tendue, "
        "une table généreuse, un sens profond du respect. Nous y ajoutons la méthode, la "
        "discrétion et l'exigence des grandes maisons.</p>"
        '<p><a class="link-arrow" href="contact.html">Rencontrer CYL Group Partners '
        + arrow() + "</a></p></div>"
        "</div></div></section>"
        # Quote
        + '<section class="quote"><div class="container">'
        '<p class="quote__mark" aria-hidden="true">“</p>'
        "<blockquote>Ensemble, construisons <em>un avenir meilleur.</em></blockquote>"
        '<p class="quote__by">CYL Group Partners · Ouagadougou</p>'
        '<div class="quote__words"><span>Solidarité</span><span>Partage</span>'
        "<span>Engagement</span><span>Excellence</span></div>"
        "</div></section>"
        + cta_band(
            "Faisons connaissance",
            "Une maison se choisit <em>sur la confiance.</em>",
            "Prenez quelques minutes pour nous raconter votre projet. Nous vous dirons "
            "honnêtement comment nous pouvons aider — et comment commencer.",
            ("contact.html", "Prendre contact"),
            ("expertises.html", "Découvrir nos expertises"),
        )
    )

    jsonld = {
        "@context": "https://schema.org",
        "@type": "AboutPage",
        "name": "Le Groupe — CYL Group Partners",
        "url": "https://phelobig.github.io/cyl-group-partners/a-propos.html",
        "about": {
            "@type": "Organization",
            "name": "CYL Group Partners",
            "description": "Conseil, recrutement, formation, événementiel et qualité pour l'hôtellerie et les entreprises.",
            "areaServed": "Burkina Faso",
            "address": {
                "@type": "PostalAddress",
                "addressLocality": "Ouagadougou",
                "addressCountry": "BF",
            },
        },
    }

    return layout(
        "a-propos",
        title,
        description,
        content,
        slug="a-propos.html",
        jsonld=jsonld,
        preload='<link rel="preload" as="image" href="assets/images/community-960.avif" '
        'type="image/avif" media="(min-width: 900px)">',
    )
