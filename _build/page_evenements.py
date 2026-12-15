# -*- coding: utf-8 -*-
"""Page Événements."""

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

SERVICE = get("evenementiel")

VENUES = [
    (
        "Loumbila",
        "Détente & plein air",
        "Une journée complète ou une résidentielle au bord de l'eau : jeux collectifs, "
        "relais, activités sportives, déjeuner buffet, animation musicale et détente autour de la piscine.",
        "Loumbila Beach · Complexe Dunia Hôtel · Centre d'accueil de la Croix-Rouge",
    ),
    (
        "La Fabrique",
        "Créativité & professionnalisme",
        "Ateliers de réflexion et de communication, défis collectifs, jeux de résolution "
        "de problèmes, activités de leadership, conférences et cocktail de clôture.",
        "La Fabrique Burkina Faso · espaces modulables, jusqu'à 500 personnes assises",
    ),
    (
        "Sopatel Silmandé",
        "Cadre hôtelier & détente",
        "Jeux de cohésion, activités sportives, ateliers de développement personnel, "
        "déjeuner ou dîner de gala, animation DJ et soirée de récompenses.",
        "Hôtel 5 étoiles à Ouagadougou · salles modulables",
    ),
    (
        "Azalaï Hôtel",
        "Prestige & convivialité",
        "Jeux de connaissance et de confiance, challenges interservices, conférences "
        "et ateliers, cocktail professionnel, dîner de gala et remise de distinctions.",
        "Ouagadougou · 11 salles de réunion et de conférence",
    ),
    (
        "Oasis Saint Michel de Tintilou",
        "Évasion & nature",
        "Jeux en plein air, challenges sportifs, activités de cohésion, animation musicale, "
        "repas convivial et soirée récréative.",
        "À environ 30 km de Ouagadougou · salles de réunion",
    ),
    (
        "Jardin des Saveurs",
        "Nature & festivité",
        "Jeux d'intégration, concours entre départements, défis culinaires, animation "
        "musicale, buffet en plein air et soirée de fin d'année.",
        "Ouaga 2000 · grande pelouse, paillotes et espaces aménageables",
    ),
]


def render():
    title = "Événements — CYL Group Partners"
    description = (
        "Mariages, team building, séminaires et réceptions à Ouagadougou : "
        "CYL Group Partners conçoit et orchestre des événements élégants, "
        "fluides et mémorables."
    )

    venue_cards = "".join(
        '<article class="info-card reveal" style="--delay:%dms">'
        '<span class="info-card__label">%s</span><h3>%s</h3><p>%s</p>'
        '<p style="margin-top:.7rem;font-size:.62rem;font-weight:600;letter-spacing:.1em;'
        'text-transform:uppercase;color:var(--gold-deep);">%s</p></article>'
        % (index * 60, label, name, text, place)
        for index, (name, label, text, place) in enumerate(VENUES)
    )

    formats = [
        ("events", "Mariages", "Cérémonies, réceptions et soirées : une scénographie juste, un service fluide, des souvenirs intacts."),
        ("recruit", "Team building", "Des formats qui rassemblent vraiment : cohésion, communication, leadership et plaisir d'être ensemble."),
        ("calendar", "Séminaires & conférences", "Un cadre soigné, une logistique sans faille et une attention constante portée à vos invités."),
        ("spark", "Cocktails & dîners de gala", "Des tables élégantes, un protocole maîtrisé et ce supplément d'âme qui fait la différence."),
        ("compass", "Réceptions privées", "Anniversaires, célébrations familiales, moments intimes : nous traitons chaque détail avec discrétion."),
        ("training", "Événements de marque", "Lancements, soirées partenaires et expériences sur mesure, pensés comme une extension de votre image."),
    ]
    formats_html = "".join(
        '<article class="program reveal" style="--delay:%dms">'
        '<span class="program__num">%02d</span><span class="program__icon">%s</span>'
        "<h3>%s</h3><p>%s</p></article>"
        % (index * 60, index + 1, icon(name), title, text)
        for index, (name, title, text) in enumerate(formats)
    )

    content = (
        page_hero(
            "Des événements <em>à la hauteur</em> de vos promesses.",
            "Mariages, team building, séminaires et réceptions : nous orchestrons "
            "l'expérience autant que le programme.",
            "mariage",
            "Mariage élégant avec CYL Group Partners",
            "L'émotion se prépare",
            "Événementiel",
            ["Événements"],
            actions='<a class="btn btn--gold" href="#devis">Commander votre événement '
            + arrow() + '</a><a class="btn btn--ghost" href="#sondage">Faire le diagnostic</a>',
            variant="natural",
        )
        + '<section class="section"><div class="container"><div class="intro-split reveal">'
        "<h2>L'élégance n'est jamais un hasard.</h2>"
        '<div class="intro-split__body">'
        '<p class="lead">Un événement réussi se mesure à ce que l\'on ressent : la fluidité, '
        "la lumière, le service qui arrive au bon moment sans se faire remarquer.</p>"
        "<p>Nous concevons chaque projet comme une maison éphémère : une intention claire, "
        "des prestataires choisis avec soin, des équipes briefées et un œil sur chaque détail. "
        "Notre rôle est de rendre l'exceptionnel naturel — pour vous comme pour vos invités.</p>"
        "</div></div></div></section>"
        # Mariage
        + '<section class="story" id="mariage"><div class="container"><div class="story__grid">'
        '<div class="story__media reveal">'
        + picture("mariage", "Décor et ambiance d'un mariage élégant", sizes="(max-width: 900px) 100vw, 48vw")
        + "</div>"
        '<div class="story__body reveal" style="--delay:120ms">'
        '<p class="eyebrow">Mariage</p>'
        "<h2>Le plus beau jour mérite <em>le plus juste</em>.</h2>"
        "<p>Du choix du lieu à la dernière attention, nous créons une ambiance qui vous ressemble "
        "et un déroulé qui laisse place à l'émotion. Vous profitez, nous veillons.</p>"
        '<ul class="story__features">'
        "<li>Conception et direction artistique</li>"
        "<li>Sélection des lieux et prestataires</li>"
        "<li>Coordination du jour J</li>"
        "<li>Service et protocole</li>"
        "<li>Décoration et mise en scène</li>"
        "<li>Gestion des invités et du timing</li>"
        "</ul>"
        '<p class="story__note">« Un mariage, une signature. »</p>'
        "</div></div></div></section>"
        # Team building
        + '<section class="story story--reverse" id="team-building"><div class="container"><div class="story__grid">'
        '<div class="story__media reveal">'
        + picture("team-building", "Affiche team building de CYL Group Partners", sizes="(max-width: 900px) 100vw, 48vw")
        + "</div>"
        '<div class="story__body reveal" style="--delay:120ms">'
        '<p class="eyebrow">Entreprises · Team building</p>'
        "<h2>Ensemble, <em>plus loin</em>.</h2>"
        "<p>Renforcer la cohésion, améliorer la communication entre les services, développer "
        "le leadership et la solidarité, récompenser les équipes et préparer les défis de demain : "
        "un team building réussi change la façon dont on travaille ensemble.</p>"
        '<ul class="story__features">'
        "<li>Renforcer la cohésion</li>"
        "<li>Améliorer la performance</li>"
        "<li>Favoriser l'esprit d'équipe</li>"
        "<li>Stimuler la créativité</li>"
        "<li>Créer des souvenirs communs</li>"
        "<li>Célébrer les réussites</li>"
        "</ul>"
        '<p><a class="link-arrow" href="#devis">Construire votre programme ' + arrow() + "</a></p>"
        "</div></div></div></section>"
        # Venues
        + '<section class="section section--sand"><div class="container">'
        + section_head(
            "Nos terrains d'expression",
            "Des lieux choisis pour <em>ce qu'ils racontent</em>.",
            "Selon votre intention, votre budget et le nombre de participants, nous "
            "proposons des cadres qui servent le programme au lieu de le contraindre.",
        )
        + '<div class="card-grid">' + venue_cards + "</div>"
        '<div class="section-foot"><p class="text-muted" style="max-width:56ch;margin:0;font-size:.82rem;">'
        "Ces lieux sont donnés à titre indicatif et selon disponibilité. Nous étudions toute "
        "autre adresse pertinente pour votre projet."
        '</p><a class="link-arrow" href="contact.html">Demander une proposition ' + arrow() + "</a></div>"
        "</div></section>"
        # Formats
        + '<section class="section"><div class="container">'
        + section_head(
            "Nos formats",
            "Une occasion, <em>un dispositif</em>.",
            "Chaque rendez-vous a sa propre grammaire. Nous adaptons le format, "
            "le rythme et les attentions à ce que vous souhaitez faire ressentir.",
        )
        + '<div class="program-grid">' + formats_html + "</div></div></section>"
        # Orchestration
        + '<section class="section section--dark"><div class="container">'
        + section_head(
            "Notre orchestration",
            "Quatre temps, <em>aucun faux pas</em>.",
            "Une méthode discrète et rigoureuse, pour que le jour J ne ressemble "
            "jamais à une improvisation.",
        )
        + '<div class="pillars">'
        '<article class="pillar reveal"><span class="pillar__num">01</span>'
        "<h3>Comprendre</h3><p>Votre intention, vos invités, votre budget, vos contraintes : "
        "nous posons les bonnes questions avant de dessiner.</p></article>"
        '<article class="pillar reveal" style="--delay:80ms"><span class="pillar__num">02</span>'
        "<h3>Concevoir</h3><p>Scénographie, déroulé, prestataires, protocole : une proposition "
        "claire, cohérente et fidèle à votre image.</p></article>"
        '<article class="pillar reveal" style="--delay:160ms"><span class="pillar__num">03</span>'
        "<h3>Orchestrer</h3><p>Briefs précis, répétitions, coordination sur place : le jour J "
        "se déroule sans que vous ayez à y penser.</p></article>"
        '<article class="pillar reveal" style="--delay:240ms"><span class="pillar__num">04</span>'
        "<h3>Veiller</h3><p>Jusqu'au dernier invité, nous restons attentifs aux détails qui "
        "font qu'un moment devient un souvenir.</p></article>"
        "</div></div></section>"
        # Diagnostic + commande
        + survey_section(SERVICE)
        + quote_section(SERVICE)
        + cta_band(
            "Votre événement commence ici",
            "Racontez-nous <em>votre moment.</em>",
            "Une date, une envie, une contrainte : dites-nous tout. Nous vous répondrons "
            "avec une première intention et les prochaines étapes.",
            ("contact.html", "Prendre contact"),
            ("https://wa.me/22674919515", "WhatsApp"),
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
                    "telephone": ["+226 74 91 95 15", "+226 72 83 24 30"],
                    "areaServed": "Burkina Faso",
                    "address": {
                        "@type": "PostalAddress",
                        "addressLocality": "Ouagadougou",
                        "addressCountry": "BF",
                    },
                },
                "url": "https://phelobig.github.io/cyl-group-partners/evenements.html",
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Accueil",
                     "item": "https://phelobig.github.io/cyl-group-partners/"},
                    {"@type": "ListItem", "position": 2, "name": "Événements",
                     "item": "https://phelobig.github.io/cyl-group-partners/evenements.html"},
                ],
            },
        ],
    }

    return layout(
        "evenements",
        title,
        description,
        content,
        slug="evenements.html",
        jsonld=jsonld,
        preload='<link rel="preload" as="image" href="assets/images/mariage-840.avif" '
        'type="image/avif" media="(min-width: 900px)">',
    )
