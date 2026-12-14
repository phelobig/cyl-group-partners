# -*- coding: utf-8 -*-
"""Page Formation."""

from common import (
    arrow,
    cta_band,
    icon,
    layout,
    page_hero,
    picture,
    section_head,
)
from service_ui import quote_section, survey_section
from services import get

SERVICE = get("formation")

PROGRAMS = [
    (
        "spark",
        "Savoir-vivre & élégance",
        "Présentation, posture, politesse et usages : les codes qui mettent à l'aise et font bonne impression.",
    ),
    (
        "food",
        "Service & art de la table",
        "Placement, couverts, service à l'assiette ou au plateau : les gestes justes, au bon rythme.",
    ),
    (
        "check",
        "Hygiène & sécurité alimentaire",
        "Les bons réflexes en cuisine et en salle pour protéger les clients, les équipes et la réputation.",
    ),
    (
        "recruit",
        "Management & leadership",
        "Donner le cap, accompagner, recadrer avec justesse : un encadrement qui élève les équipes.",
    ),
    (
        "compass",
        "Communication professionnelle",
        "Écouter, dire, arbitrer : une parole claire et respectueuse, y compris dans les moments tendus.",
    ),
    (
        "events",
        "Cohésion & team building",
        "Des modules vivants pour se découvrir, collaborer et retrouver le plaisir de réussir ensemble.",
    ),
]

FAQ = [
    (
        "Où se déroulent les formations ?",
        "Dans votre établissement, dans un lieu partenaire ou sur le terrain d'un événement. "
        "Nous privilégions le contexte réel pour que les acquis deviennent immédiatement utiles.",
    ),
    (
        "Combien de participants par session ?",
        "Nous recommandons des groupes de taille raisonnable pour favoriser la pratique et "
        "l'attention individuelle. Le format exact est défini avec vous selon le programme.",
    ),
    (
        "Les formations peuvent-elles s'intégrer à un team building ?",
        "Oui. Le savoir-vivre et l'art de la table peuvent être intégrés à un programme de "
        "cohésion, avec des ateliers pratiques et un moment convivial.",
    ),
    (
        "Combien de temps dure un parcours ?",
        "D'une demi-journée à plusieurs sessions étalées dans le temps. Tout dépend de vos "
        "objectifs, de vos équipes et du rythme de votre activité.",
    ),
    (
        "Comment mesurez-vous les progrès ?",
        "Par l'observation, les mises en situation et les retours des équipes. Nous partageons "
        "avec vous des points d'étape et des ajustements concrets.",
    ),
    (
        "Comment démarrer ?",
        "Un échange suffit pour poser le besoin. Nous vous proposons ensuite un programme "
        "clair, un calendrier et les modalités d'intervention.",
    ),
]


def render():
    title = "Formation — CYL Group Partners"
    description = (
        "Formations en savoir-vivre, service, art de la table, hygiène et management "
        "pour les équipes hôtelières, restaurants et entreprises. CYL Group Partners, "
        "à Ouagadougou."
    )

    programs = "".join(
        '<article class="program reveal" style="--delay:%dms">'
        '<span class="program__num">%02d</span><span class="program__icon">%s</span>'
        "<h3>%s</h3><p>%s</p></article>"
        % (index * 60, index + 1, icon(icon_name), name, text)
        for index, (icon_name, name, text) in enumerate(PROGRAMS)
    )

    faq = "".join(
        "<details%s><summary>%s</summary><p>%s</p></details>"
        % (' open' if index == 0 else "", question, answer)
        for index, (question, answer) in enumerate(FAQ)
    )

    content = (
        page_hero(
            "Former celles et ceux qui <em>font la différence</em>.",
            "Le savoir-faire s'apprend. Le savoir-être se cultive. Nous formons les équipes "
            "qui incarnent votre promesse, au quotidien.",
            "formation",
            "Formation en hôtellerie et événementiel CYL Group Partners",
            "L'excellence s'apprend",
            "Formation",
            ["Formation"],
            actions='<a class="btn btn--gold" href="#devis">Commander une formation '
            + arrow() + '</a><a class="btn btn--ghost" href="#sondage">Faire le diagnostic</a>',
            variant="natural",
        )
        + '<section class="section"><div class="container"><div class="intro-split reveal">'
        "<h2>Un geste juste vaut <em>mille consignes</em>.</h2>"
        '<div class="intro-split__body">'
        '<p class="lead">Une équipe formée ne se contente pas d\'appliquer : elle comprend '
        "pourquoi elle agit, et transmet à son tour.</p>"
        "<p>Nos formations partent du réel : vos espaces, vos cartes, vos clients, vos pics "
        "d'activité. Nous privilégions la mise en situation, les feedbacks précis et les "
        "réflexes utiles dès le lendemain. Le tout dans une atmosphère exigeante et bienveillante, "
        "parce qu'on apprend mieux quand on se sent respecté.</p>"
        '<p><a class="link-arrow" href="#devis">Échanger sur vos besoins ' + arrow() + "</a></p>"
        "</div></div></div></section>"
        # Programs
        + '<section class="section programs"><div class="container">'
        + section_head(
            "Nos parcours",
            "Des compétences qui se <em>voient</em>.",
            "Six familles de programmes, assemblables selon vos priorités et le niveau "
            "de vos équipes.",
        )
        + '<div class="program-grid">' + programs + "</div>"
        '<div class="section-foot"><p class="text-muted" style="max-width:54ch;margin:0;font-size:.84rem;">'
        "Chaque parcours est adapté à votre établissement, à votre culture et à votre "
        "organisation. Aucun programme n'est dupliqué tel quel."
        '</p><a class="link-arrow" href="contact.html">Demander le détail ' + arrow() + "</a></div>"
        "</div></section>"
        # Savoir-vivre feature
        + '<section class="story"><div class="container"><div class="story__grid">'
        '<div class="story__media reveal">'
        + picture(
            "gallery-training",
            "Affiche CYL Group Partners sur le savoir-vivre et la tenue en public",
            sizes="(max-width: 900px) 100vw, 48vw",
        )
        + "</div>"
        '<div class="story__body reveal" style="--delay:120ms">'
        '<p class="eyebrow">Programme signature</p>'
        "<h2>Savoir-vivre, élégance et <em>bonnes manières</em>.</h2>"
        "<p>Comment se comporter en public, en société, dans une réunion ou à table ? "
        "Ce programme apprend aux collaborateurs à adopter une attitude respectueuse, "
        "élégante et professionnelle dans toutes les situations.</p>"
        '<ul class="story__features">'
        "<li>Présentation personnelle et apparence</li>"
        "<li>Salutations et règles de politesse</li>"
        "<li>Parler et écouter avec justesse</li>"
        "<li>Comportement dans les lieux publics</li>"
        "<li>Attitude en événement professionnel</li>"
        "<li>Repas, réceptions et art de la table</li>"
        "</ul>"
        '<p class="story__note">« Se tenir, se présenter, recevoir : trois gestes qui disent tout. »</p>'
        "</div></div></div></section>"
        # Approach
        + '<section class="section section--dark"><div class="container">'
        + section_head(
            "Notre pédagogie",
            "Apprendre en faisant, <em>ancrer dans le réel</em>.",
            "Pas de théorie hors sol. Des situations concrètes, des retours précis et "
            "des outils que les équipes peuvent s'approprier immédiatement.",
        )
        + '<div class="pillars">'
        '<article class="pillar reveal"><span class="pillar__num">01</span>'
        "<h3>Observer</h3><p>Nous partons de votre réalité : espaces, flux, gestes, "
        "points de friction et moments de vérité.</p></article>"
        '<article class="pillar reveal" style="--delay:80ms"><span class="pillar__num">02</span>'
        "<h3>Adapter</h3><p>Le contenu, le rythme et les exemples sont calibrés pour vos "
        "équipes, votre activité et votre niveau d'exigence.</p></article>"
        '<article class="pillar reveal" style="--delay:160ms"><span class="pillar__num">03</span>'
        "<h3>Pratiquer</h3><p>Mises en situation, jeux de rôle, exercices en salle et sur "
        "le terrain : on apprend avec le corps, pas seulement avec les mots.</p></article>"
        '<article class="pillar reveal" style="--delay:240ms"><span class="pillar__num">04</span>'
        "<h3>Ancrer</h3><p>Des repères simples, des feedbacks et un suivi pour que les "
        "nouveaux réflexes tiennent dans le temps.</p></article>"
        "</div></div></section>"
        # Diagnostic + commande
        + survey_section(SERVICE)
        + quote_section(SERVICE)
        # FAQ
        + '<section class="section"><div class="container"><div class="intro-split" style="align-items:start;">'
        '<div class="reveal"><p class="eyebrow">Questions fréquentes</p>'
        "<h2>Tout ce qu'il faut <em>savoir</em> avant de commencer.</h2>"
        '<p class="text-muted" style="margin-top:1.2rem;max-width:38ch;font-size:.9rem;">'
        "Une autre question ? Écrivez-nous, nous répondons simplement.</p>"
        '<p style="margin-top:1.4rem;"><a class="link-arrow" href="contact.html">Nous écrire '
        + arrow() + "</a></p></div>"
        '<div class="faq reveal" style="--delay:120ms">' + faq + "</div></div></div></section>"
        + cta_band(
            "Vos équipes méritent le meilleur",
            "Investissons dans <em>ce qui reste.</em>",
            "Une compétence acquise ne se perd pas. Parlons de vos priorités et construisons "
            "un parcours qui change vraiment le quotidien de vos équipes.",
            ("contact.html", "Prendre contact"),
            ("formation.html#top", "Revoir les parcours"),
        )
    )

    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Service",
                "name": SERVICE["name"],
                "serviceType": SERVICE["name"],
                "description": SERVICE["meta_description"],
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
                "url": "https://phelobig.github.io/cyl-group-partners/formation.html",
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Accueil",
                     "item": "https://phelobig.github.io/cyl-group-partners/"},
                    {"@type": "ListItem", "position": 2, "name": "Formation",
                     "item": "https://phelobig.github.io/cyl-group-partners/formation.html"},
                ],
            },
        ],
    }

    return layout(
        "formation",
        title,
        description,
        content,
        slug="formation.html",
        jsonld=jsonld,
        preload='<link rel="preload" as="image" href="assets/images/formation-840.avif" '
        'type="image/avif" media="(min-width: 900px)">',
    )
