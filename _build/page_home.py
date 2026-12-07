# -*- coding: utf-8 -*-
"""Page d'accueil."""

from common import (
    WA_1,
    arrow,
    cta_band,
    icon,
    layout,
    picture,
    section_head,
)


def seal():
    return (
        '<div class="hero__seal" aria-hidden="true">'
        '<svg viewBox="0 0 200 200" fill="none">'
        '<defs><path id="sealPath" d="M100,100 m-78,0 a78,78 0 1,1 156,0 a78,78 0 1,1 -156,0"/></defs>'
        '<g class="hero__seal-ring">'
        '<text class="hero__seal-text"><textPath href="#sealPath" startOffset="0">'
        "CYL GROUP PARTNERS · OUAGADOUGOU · BURKINA FASO · "
        "</textPath></text></g>"
        '<circle cx="100" cy="100" r="96" stroke="rgba(200,164,92,.42)" stroke-width="1"/>'
        '<circle cx="100" cy="100" r="60" stroke="rgba(200,164,92,.24)" stroke-width="1"/>'
        "</svg>"
        '<span class="hero__seal-center">C</span>'
        "</div>"
    )


SERVICES = [
    (
        "audit",
        "Audit & conseil",
        "Un regard expert sur vos performances : audit général, culinaire, hygiène et sécurité, financier ou ressources humaines.",
        "expertises.html#audit",
    ),
    (
        "recruit",
        "Recrutement & placement",
        "Cuisine, salle, hébergement : des profils qualifiés, sélectionnés pour leur savoir-faire et leur sens du service.",
        "expertises.html#recrutement",
    ),
    (
        "training",
        "Formation",
        "Savoir-vivre, service, art de la table et management : des équipes qui élèvent naturellement le niveau.",
        "formation.html",
    ),
    (
        "events",
        "Événementiel",
        "Mariages, team building, réceptions privées et professionnelles : une organisation millimétrée, du premier échange au dernier détail.",
        "evenements.html",
    ),
    (
        "travel",
        "Voyages & tourisme",
        "Séjours, déplacements et découvertes organisés avec le même soin que vos plus belles réceptions.",
        "expertises.html#voyages",
    ),
    (
        "food",
        "Restauration & qualité",
        "Distribution, qualité agroalimentaire, traçabilité : le goût juste, dans le respect des normes.",
        "expertises.html#restauration",
    ),
]


def service_card(index, item):
    icon_name, title, text, href = item
    return (
        '<article class="service-card reveal" style="--delay:%dms">'
        '<div class="service-card__top"><span class="service-card__num">%02d</span>'
        '<span class="service-card__icon">%s</span></div>'
        "<h3>%s</h3><p>%s</p>"
        '<a class="service-card__link" href="%s">Découvrir %s</a>'
        "</article>" % (index * 60, index + 1, icon(icon_name), title, text, href, arrow())
    )


def gallery_item(name, label, caption, delay):
    return (
        '<button class="gallery__item reveal" type="button" style="--delay:%dms" '
        'data-lightbox data-full="assets/images/%s-760.webp" data-caption="%s" '
        'aria-label="Agrandir : %s">'
        "%s"
        '<span class="gallery__overlay"><span class="gallery__label">%s</span>'
        '<span class="gallery__plus" aria-hidden="true">+</span></span>'
        "</button>"
        % (
            delay,
            name,
            caption,
            caption,
            picture(name, caption, sizes="(max-width: 720px) 50vw, 32vw"),
            label,
        )
    )


def render():
    title = "CYL Group Partners — L'excellence hôtelière, de A à Z"
    description = (
        "Conseil, recrutement, formation, événementiel et qualité pour l'hôtellerie, "
        "la restauration et les entreprises. CYL Group Partners, votre partenaire de "
        "confiance à Ouagadougou, Burkina Faso."
    )

    marquee_words = [
        "Audit & conseil",
        "Recrutement",
        "Formation",
        "Événementiel",
        "Voyages",
        "Restauration",
        "Qualité agroalimentaire",
        "Team building",
    ]
    marquee = "".join(
        '<span class="marquee__item">%s</span>' % word for word in marquee_words
    )

    services = "".join(service_card(i, item) for i, item in enumerate(SERVICES))

    steps = [
        (
            "Écoute & diagnostic",
            "Nous prenons le temps de comprendre votre maison, vos équipes, vos exigences et vos contraintes. Un audit honnête, sans complaisance.",
        ),
        (
            "Proposition sur mesure",
            "Un dispositif clair, calibré et chiffré : les bonnes actions, au bon moment, avec des indicateurs de réussite partagés.",
        ),
        (
            "Déploiement",
            "Nous avançons à vos côtés, sur le terrain, avec discrétion et méthode, jusqu'à ce que les standards deviennent des réflexes.",
        ),
        (
            "Suivi & amélioration",
            "Un accompagnement dans la durée, des points réguliers et des ajustements continus pour que l'excellence s'installe durablement.",
        ),
    ]
    steps_html = "".join(
        '<li class="step reveal"><span class="step__num">%02d</span>'
        "<div><h3>%s</h3><p>%s</p></div></li>" % (index + 1, step[0], step[1])
        for index, step in enumerate(steps)
    )

    gallery = "".join(
        gallery_item(*item)
        for item in [
            ("gallery-audit", "Audit", "Un regard expert sur vos performances", 0),
            ("gallery-hospitality", "Hospitalité", "Accueillir, servir, satisfaire", 60),
            ("gallery-recruitment", "Recrutement", "Les bonnes personnes, au bon endroit", 120),
            ("gallery-training", "Formation", "Le savoir-être au cœur du savoir-faire", 180),
            ("gallery-quality", "Qualité", "Bien au-delà du goût", 240),
            ("gallery-direction", "Direction", "Une vision, une exigence", 300),
        ]
    )

    content = (
        # Hero
        '<section class="hero">'
        '<div class="hero__media">'
        + picture(
            "hero",
            "Deux élégantes invitées lors d'une réception organisée par CYL Group Partners",
            sizes="100vw",
            eager=True,
            style="object-position:center 30%",
        )
        + "</div>"
        '<div class="hero__veil" aria-hidden="true"></div>'
        '<div class="hero__grain" aria-hidden="true"></div>'
        '<div class="hero__inner">'
        '<div class="hero__content">'
        '<p class="eyebrow" data-anim style="--delay:120ms">Ouagadougou · Burkina Faso</p>'
        '<h1 class="hero__title" data-anim style="--delay:220ms">L\'art de recevoir,<br><em>de A à Z.</em></h1>'
        '<p class="hero__lead" data-anim style="--delay:340ms">'
        "Conseil, recrutement, formation et événementiel pour les hôtels, restaurants et "
        "entreprises qui considèrent l'excellence comme une évidence. Un partenaire, "
        "un standard, une même exigence du détail."
        "</p>"
        '<div class="hero__actions" data-anim style="--delay:440ms">'
        '<a class="btn btn--gold" href="contact.html">Prendre contact ' + arrow() + "</a>"
        '<a class="btn btn--ghost" href="expertises.html">Nos expertises</a>'
        "</div>"
        '<p class="hero__note" data-anim style="--delay:540ms">Votre partenaire de confiance</p>'
        "</div>"
        '<aside class="hero__aside">' + seal() + "</aside>"
        "</div>"
        '<div class="hero__stats">'
        '<div class="stat"><span class="stat__num">A—Z</span>'
        '<span class="stat__label">Solutions hôtelières<br>et événementielles</span></div>'
        '<div class="stat"><span class="stat__num">360°</span>'
        '<span class="stat__label">Un accompagnement<br>à chaque étape</span></div>'
        '<div class="stat"><span class="stat__num">1</span>'
        '<span class="stat__label">Interlocuteur dédié<br>à votre projet</span></div>'
        '<span class="hero__where">' + icon("pin") + " Ouagadougou, Burkina Faso</span>"
        "</div></section>"
        # Marquee
        + '<div class="marquee" aria-hidden="true"><div class="marquee__track">'
        '<div class="marquee__group">' + marquee + "</div>"
        '<div class="marquee__group">' + marquee + "</div>"
        "</div></div>"
        # Manifesto
        + '<section class="section manifesto" id="groupe"><div class="container">'
        '<div class="manifesto__grid">'
        '<div class="manifesto__left reveal">'
        '<p class="eyebrow">Le Groupe</p>'
        "<h2>Une maison de <em>confiance</em>, au service de l'hospitalité.</h2>"
        '<div class="manifesto__rule"></div>'
        '<p class="manifesto__place">Ouagadougou · Burkina Faso</p>'
        "</div>"
        '<div class="manifesto__body reveal" style="--delay:120ms">'
        '<p class="lead">« Nous ne vendons pas des prestations. Nous construisons des maisons où l\'on a envie de revenir. »</p>'
        "<p>CYL Group Partners réunit le conseil, le recrutement, la formation, l'événementiel "
        "et la qualité autour d'une même conviction : l'hospitalité est un métier de précision. "
        "Chaque détail compte, chaque collaborateur incarne la promesse faite au client.</p>"
        "<p>De l'audit d'un établissement à l'organisation d'un mariage, d'un team building "
        "à la formation d'une brigade, nous intervenons là où se joue réellement l'expérience : "
        "sur le terrain, auprès des équipes, avec méthode et discrétion.</p>"
        '<div class="manifesto__signature">'
        '<span class="brand__seal" aria-hidden="true"><span>C</span></span>'
        "<div><strong>CYL Group Partners</strong>"
        "<span>Votre partenaire de confiance</span></div>"
        "</div></div></div></div></section>"
        # Services
        + '<section class="services section" id="expertises"><div class="container">'
        + section_head(
            "Nos expertises",
            "Un accompagnement <em>complet</em>, pensé comme une maison.",
            "Six domaines complémentaires pour couvrir l'ensemble de vos besoins, "
            "de la stratégie au geste juste, de la cuisine à la salle.",
            ("expertises.html", "Voir toutes nos expertises"),
        )
        + '<div class="services__grid">' + services + "</div>"
        + '<div class="section-foot"><p class="text-muted" style="max-width:46ch;margin:0;font-size:.86rem;">'
        "Un besoin précis, un projet global ? Nous composons le dispositif qui vous ressemble."
        '</p><a class="link-arrow" href="contact.html">Parlons-en ' + arrow() + "</a></div>"
        "</div></section>"
        # Experiences
        + '<section class="section experiences"><div class="container">'
        + section_head(
            "Ils nous confient leurs plus beaux moments",
            "Des expériences qui <em>marquent</em>.",
            "Mariages, réceptions, cohésion d'équipe : nous orchestrons des moments où "
            "l'émotion et la rigueur avancent ensemble.",
        )
        + '<div class="experience-grid">'
        '<a class="experience-card reveal" href="evenements.html#mariage">'
        + picture(
            "mariage",
            "Mariage élégant orchestré par CYL Group Partners",
            sizes="(max-width: 900px) 100vw, 50vw",
        )
        + '<span class="experience-card__frame" aria-hidden="true"></span>'
        '<span class="experience-card__content">'
        '<span class="eyebrow">Événementiel · Mariage</span>'
        "<h3>Un mariage, une signature.</h3>"
        "<p>De la première intention au dernier éclat de rire, une scénographie "
        "et un service d'exception.</p>"
        '<span class="experience-card__link">Découvrir ' + arrow() + "</span></span></a>"
        '<a class="experience-card reveal" style="--delay:120ms" href="evenements.html#team-building">'
        + picture(
            "team-building",
            "Team building CYL Group Partners, ensemble plus loin",
            sizes="(max-width: 900px) 100vw, 50vw",
        )
        + '<span class="experience-card__frame" aria-hidden="true"></span>'
        '<span class="experience-card__content">'
        '<span class="eyebrow">Entreprises · Team building</span>'
        "<h3>Ensemble, plus loin.</h3>"
        "<p>Des formats sur mesure pour renforcer la cohésion, révéler les talents "
        "et célébrer les réussites.</p>"
        '<span class="experience-card__link">Découvrir ' + arrow() + "</span></span></a>"
        "</div>"
        '<div class="section-foot"><a class="link-arrow" href="evenements.html">Tout l\'événementiel '
        + arrow() + "</a>"
        '<p class="text-muted" style="margin:0;font-size:.8rem;">Loumbila · La Fabrique · Sopatel Silmandé · Azalaï · Tintilou · Ouaga 2000</p>'
        "</div></div></section>"
        # Method
        + '<section class="section method"><div class="container"><div class="method__grid">'
        '<div class="method__intro reveal">'
        '<p class="eyebrow">Notre méthode</p>'
        "<h2>La rigueur au service de <em>l'émotion</em>.</h2>"
        "<p>Une approche simple et exigeante, éprouvée sur le terrain, qui transforme "
        "les intentions en résultats visibles.</p>"
        '<figure class="method__figure">'
        + picture(
            "community",
            "Une équipe soudée, image de la cohésion recherchée par CYL Group Partners",
            sizes="(max-width: 1024px) 50vw, 340px",
        )
        + "</figure></div>"
        '<ol class="steps">' + steps_html + "</ol>"
        "</div></div></section>"
        # Gallery
        + '<section class="section gallery"><div class="container">'
        + section_head(
            "L'univers CYL",
            "Une exigence qui se <em>voit</em>.",
            "Quelques repères de notre maison : les mots, les codes et les promesses "
            "qui guident chacune de nos interventions.",
        )
        + '<div class="gallery__grid">' + gallery + "</div>"
        '<div class="gallery__foot"><p>Un aperçu de notre univers graphique et de nos engagements. '
        "Chaque projet bénéficie d'une attention qui ne se voit pas toujours, mais qui se ressent.</p>"
        '<a class="link-arrow" href="a-propos.html">Découvrir le groupe ' + arrow() + "</a></div>"
        "</div></section>"
        # Quote
        + '<section class="quote"><div class="container">'
        '<p class="quote__mark" aria-hidden="true">“</p>'
        "<blockquote>Le vrai luxe n'est pas ce que l'on montre, c'est <em>la façon dont on reçoit.</em></blockquote>"
        '<p class="quote__by">La signature CYL Group Partners</p>'
        '<div class="quote__words"><span>Élégance</span><span>Précision</span>'
        "<span>Hospitalité</span><span>Confiance</span></div>"
        "</div></section>"
        # CTA
        + cta_band(
            "Un projet en tête ?",
            "Donnons-lui <em>de l'allure.</em>",
            "Un audit, un recrutement, une formation ou un événement à orchestrer ? "
            "Parlons de votre ambition, nous construirons la suite ensemble.",
            ("contact.html", "Prendre contact"),
            ("https://wa.me/22674900515", "WhatsApp"),
        )
    )

    jsonld = {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "name": "CYL Group Partners",
        "description": "Conseil, recrutement, formation, événementiel, voyages et qualité pour l'hôtellerie, la restauration et les entreprises.",
        "url": "https://phelobig.github.io/cyl-group-partners/",
        "image": "https://phelobig.github.io/cyl-group-partners/assets/images/og-image.jpg",
        "logo": "https://phelobig.github.io/cyl-group-partners/assets/images/icon-512.png",
        "telephone": ["+226 74 90 05 15", "+226 72 85 24 30"],
        "areaServed": "Burkina Faso",
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Ouagadougou",
            "addressCountry": "BF",
        },
        "sameAs": ["https://wa.me/22674900515"],
    }

    return layout(
        "home",
        title,
        description,
        content,
        slug="",
        jsonld=jsonld,
        preload='<link rel="preload" as="image" href="assets/images/hero-1440.avif" '
        'type="image/avif" media="(min-width: 960px)" fetchpriority="high">',
    )
