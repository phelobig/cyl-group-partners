# -*- coding: utf-8 -*-
"""Page Expertises."""

from common import (
    arrow,
    cta_band,
    expertise_block,
    icon,
    layout,
    page_hero,
    picture,
)

FIELDS = [
    ("01", "audit", "Audit & conseil"),
    ("02", "recrutement", "Recrutement & placement"),
    ("03", "formation", "Formation"),
    ("04", "evenementiel", "Événementiel"),
    ("05", "voyages", "Voyages & tourisme"),
    ("06", "restauration", "Restauration & qualité"),
]


def render():
    title = "Expertises — CYL Group Partners"
    description = (
        "Audit et conseil, recrutement et placement, formation, événementiel, "
        "voyages et tourisme, restauration et qualité agroalimentaire : "
        "les six expertises de CYL Group Partners."
    )

    nav = "".join(
        '<a href="#%s">%s</a>' % (anchor, label) for _, anchor, label in FIELDS
    )

    blocks = ""

    blocks += expertise_block(
        "01",
        "audit",
        "Audit & conseil",
        "Un regard expert",
        "Votre établissement mérite un diagnostic sans complaisance.",
        "Nous évaluons vos performances avec la même exigence qu'un client exigeant : "
        "nous observons, nous écoutons, nous mesurons. Puis nous proposons un plan d'action "
        "clair, priorisé et réaliste, pour améliorer ce qui compte vraiment : l'expérience "
        "du client et la performance de la maison.",
        [
            ("Nos audits", [
                "Audit général de l'établissement",
                "Audit culinaire et carte",
                "Hygiène & sécurité alimentaire",
                "Audit financier",
                "Ressources humaines & organisation",
            ]),
            ("Notre approche", [
                "Visite et observation terrain",
                "Entretiens avec les équipes",
                "Analyse des standards de service",
                "Plan d'action priorisé",
                "Indicateurs de suivi partagés",
            ]),
        ],
        image="gallery-audit",
        caption="« Un regard expert pour une gestion plus performante. »",
        alt="Visuel CYL Group Partners consacré à l'audit et au conseil",
        icon_name="audit",
    )

    blocks += expertise_block(
        "02",
        "recrutement",
        "Recrutement & placement",
        "Les bonnes personnes, au bon endroit",
        "Votre hôtel ou votre restaurant a besoin de la ressource humaine ?",
        "Nous identifions, évaluons et plaçons des professionnels de la cuisine, de la salle "
        "et de l'hébergement. Des profils qualifiés, un service de qualité et un partenariat "
        "durable : nous ne remplissons pas un poste, nous renforçons une équipe.",
        [
            ("Métiers couverts", [
                "Cuisine : chefs, seconds, commis",
                "Salle : maîtres d'hôtel, chefs de rang",
                "Hébergement : gouvernantes, réception",
                "Encadrement et management",
                "Personnel d'appui et extra",
            ]),
            ("Notre méthode", [
                "Définition précise du besoin",
                "Sourcing et présélection",
                "Évaluation professionnelle",
                "Présentation des meilleurs profils",
                "Accompagnement à l'intégration",
            ]),
        ],
        image="gallery-recruitment",
        caption="« Personnel qualifié et professionnel, partenariat durable. »",
        alt="Visuel CYL Group Partners consacré au recrutement hôtelier",
        icon_name="recruit",
    )

    blocks += expertise_block(
        "03",
        "formation",
        "Formation",
        "Le savoir-être au cœur du savoir-faire",
        "Vous aimeriez que votre personnel sache se tenir, servir et recevoir.",
        "Nos formations transforment les gestes professionnels en réflexes élégants : "
        "savoir-vivre, service, art de la table, communication et management. Elles peuvent "
        "s'intégrer à un programme de team building ou se déployer sur mesure, dans votre "
        "établissement, auprès de vos équipes.",
        [
            ("Parcours phares", [
                "Savoir-vivre et bonnes manières",
                "Service et art de la table",
                "Accueil et relation client",
                "Hygiène et sécurité alimentaire",
                "Management de proximité",
            ]),
            ("Formats", [
                "Ateliers en établissement",
                "Sessions intra-entreprise",
                "Modules intégrés au team building",
                "Coaching individuel",
                "Supports et évaluation",
            ]),
        ],
        image="formation",
        caption="« Formation en hôtellerie et événementiel. »",
        alt="Visuel de la formation en hôtellerie et événementiel CYL Group Partners",
        icon_name="training",
        tags=["Savoir-vivre", "Art de la table", "Service", "Leadership"],
    )

    blocks += expertise_block(
        "04",
        "evenementiel",
        "Événementiel",
        "Des moments qui restent",
        "Mariages, team building, réceptions : l'émotion se prépare.",
        "Nous concevons et orchestrons des événements où chaque détail sert une intention : "
        "la justesse d'un placement, la fluidité d'un service, la lumière au bon moment. "
        "Du choix du lieu à la dernière attention, nous portons la promesse d'une expérience "
        "impeccable, discrète et mémorable.",
        [
            ("Occasions", [
                "Mariages et cérémonies",
                "Team building et séminaires",
                "Cocktails et dîners de gala",
                "Réceptions privées",
                "Événements de marque",
            ]),
            ("Notre prise en charge", [
                "Conception et scénographie",
                "Sélection des lieux et prestataires",
                "Coordination du jour J",
                "Service et protocole",
                "Coordination des équipes",
            ]),
        ],
        image="mariage",
        caption="« Mariage élégant avec CYL Group Partners. »",
        alt="Visuel d'un mariage élégant orchestré par CYL Group Partners",
        icon_name="events",
    )

    blocks += expertise_block(
        "05",
        "voyages",
        "Voyages & tourisme",
        "Voir plus loin, avec le même soin",
        "Des déplacements pensés comme une hospitalité qui voyage avec vous.",
        "Séjours, découvertes, déplacements professionnels et programmes de groupe : "
        "nous organisons des expériences fluides, confortables et soignées. Parce que "
        "l'excellence ne s'arrête pas à la porte de l'hôtel.",
        [
            ("Nos prestations", [
                "Séjours et escapades",
                "Voyages de groupe",
                "Déplacements professionnels",
                "Découvertes culturelles",
                "Organisation de bout en bout",
            ]),
            ("Notre attention", [
                "Itinéraires sur mesure",
                "Sélection des partenaires",
                "Confort et tranquillité",
                "Assistance pendant le séjour",
                "Un interlocuteur unique",
            ]),
        ],
        image="gallery-direction",
        caption="« Votre partenaire de A à Z. »",
        alt="Visuel de bienvenue CYL Group Partners",
        icon_name="travel",
    )

    blocks += expertise_block(
        "06",
        "restauration",
        "Restauration & qualité",
        "Bien au-delà du goût",
        "La qualité agroalimentaire est une promesse de confiance.",
        "Distribution, restauration, traçabilité, hygiène et respect des normes : nous "
        "accompagnons les maisons qui veulent protéger leur réputation et la santé de leurs "
        "clients. Une bonne cuisine commence par de bons réflexes, à chaque étape de la chaîne.",
        [
            ("Nos interventions", [
                "Distribution et approvisionnement",
                "Qualité agroalimentaire",
                "Traçabilité et étiquetage",
                "Hygiène et sécurité",
                "Amélioration continue",
            ]),
            ("Les piliers de la qualité", [
                "Bon goût et sécurité sanitaire",
                "Qualité commerciale",
                "Maîtrise des risques",
                "Formation des équipes",
                "Contrôle et suivi",
            ]),
        ],
        image="gallery-quality",
        caption="« La qualité agroalimentaire, bien au-delà du goût. »",
        alt="Visuel CYL Group Partners consacré à la qualité agroalimentaire",
        icon_name="food",
        tags=["Traçabilité", "Hygiène", "Normes", "Amélioration continue"],
    )

    content = (
        page_hero(
            "Des expertises qui se <em>répondent</em>.",
            "Conseil, recrutement, formation, événementiel, voyages et qualité : "
            "six métiers complémentaires, une seule exigence.",
            "community",
            "Une équipe soudée, à l'image de l'accompagnement CYL Group Partners",
            "Un partenaire, pas un prestataire",
            "Nos expertises",
            ["Expertises"],
        )
        + '<section class="section section--tight"><div class="container"><div class="intro-split reveal">'
        "<h2>Une maison, six savoir-faire.</h2>"
        '<div class="intro-split__body">'
        '<p class="lead">Nous intervenons là où l\'expérience client se construit : dans la cuisine, '
        "en salle, derrière un bureau, sur le terrain d'un événement.</p>"
        "<p>Notre force est de pouvoir enchaîner un audit, un recrutement, une formation et un "
        "événement avec la même cohérence. Vous n'avez pas à multiplier les interlocuteurs : "
        "nous portons le fil conducteur, de A à Z.</p>"
        '<p><a class="link-arrow" href="contact.html">Construire votre dispositif ' + arrow() + "</a></p>"
        "</div></div></div></section>"
        '<nav class="expertise-nav" aria-label="Nos expertises"><div class="container">'
        '<div class="expertise-nav__inner">' + nav + "</div></div></nav>"
        + blocks
        + '<section class="section section--sand"><div class="container">'
        + '<div class="section-head reveal"><div><p class="eyebrow">Un besoin transversal ?</p>'
        "<h2>Un seul partenaire, <em>toutes les étapes</em>.</h2></div>"
        '<div class="section-head__body"><p>Un recrutement à accompagner, une brigade à former, '
        "un événement à imaginer : nous assemblons les expertises comme les pièces d'une même maison.</p></div></div>"
        '<div class="card-grid card-grid--two">'
        '<article class="info-card"><span class="info-card__icon">' + icon("compass") + "</span>"
        '<span class="info-card__label">Conseil</span><h3>Diagnostiquer avant d\'agir</h3>'
        "<p>Comprendre votre maison, vos contraintes et vos ambitions avant de proposer.</p></article>"
        '<article class="info-card"><span class="info-card__icon">' + icon("spark") + "</span>"
        '<span class="info-card__label">Exécution</span><h3>Faire, et bien faire</h3>'
        "<p>Des équipes engagées, des standards clairs, un suivi rigoureux sur le terrain.</p></article>"
        "</div></div></section>"
        + cta_band(
            "Parlons de votre maison",
            "Chaque détail compte.<br><em>Commençons par l'essentiel.</em>",
            "Décrivez-nous votre contexte : nous vous répondrons avec une première lecture "
            "et une proposition de suite, sans engagement.",
            ("contact.html", "Prendre contact"),
            ("expertises.html#audit", "Demander un audit"),
        )
    )

    jsonld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": "https://phelobig.github.io/cyl-group-partners/"},
            {"@type": "ListItem", "position": 2, "name": "Expertises", "item": "https://phelobig.github.io/cyl-group-partners/expertises.html"},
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
