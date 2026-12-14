# -*- coding: utf-8 -*-
"""Page d'accueil."""

from common import (
    SERVICES,
    arrow,
    cta_band,
    icon,
    layout,
    picture,
    section_head,
)


def render():
    title = "CYL Group Partners — L’excellence hôtelière, de A à Z"
    description = (
        "Conseil, recrutement, formation, événementiel et qualité pour l’hôtellerie "
        "et les entreprises. CYL Group Partners, votre partenaire à Ouagadougou."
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

    index_links = "".join(
        '<li><a href="%s"><span class="index-card__num">%s</span>'
        '<span>%s</span><span class="index-card__arrow">%s</span></a></li>'
        % (service["file"], service["num"], service["name"], arrow())
        for service in SERVICES
    )

    rows = "".join(
        '<a class="expertise-row reveal" href="%s" style="--delay:%dms">'
        '<span class="expertise-row__num">%s</span>'
        "<h3>%s</h3><p>%s</p>"
        '<span class="expertise-row__link">%s</span></a>'
        % (service["file"], index * 55, service["num"], service["name"],
           service["short"], arrow())
        for index, service in enumerate(SERVICES)
    )

    steps = [
        (
            "Écoute & diagnostic",
            "Nous prenons le temps de comprendre votre maison, vos équipes, vos exigences "
            "et vos contraintes. Un audit honnête, sans complaisance.",
        ),
        (
            "Proposition sur mesure",
            "Un dispositif clair, calibré et chiffré : les bonnes actions, au bon moment, "
            "avec des indicateurs de réussite partagés.",
        ),
        (
            "Déploiement",
            "Nous avançons à vos côtés, sur le terrain, avec discrétion et méthode, "
            "jusqu’à ce que les standards deviennent des réflexes.",
        ),
        (
            "Suivi & amélioration",
            "Un accompagnement dans la durée, des points réguliers et des ajustements "
            "continus pour que l’excellence s’installe durablement.",
        ),
    ]
    steps_html = "".join(
        '<li class="step reveal"><span class="step__num">%02d</span>'
        "<div><h3>%s</h3><p>%s</p></div></li>" % (index + 1, step[0], step[1])
        for index, step in enumerate(steps)
    )

    campaigns = [
        ("mariage", "Mariage", "Événementiel · Mariage", "Un mariage, une signature.",
         "assets/images/mariage-840.webp"),
        ("team-building", "Team building", "Entreprises · Cohésion", "Ensemble, plus loin.",
         "assets/images/team-building-840.webp"),
        ("formation", "Formation", "Formation · Savoir-être", "Le geste juste.",
         "assets/images/formation-840.webp"),
        ("solutions", "Savoir-faire", "Restauration · Qualité", "De A à Z.",
         "assets/images/solutions-840.webp"),
    ]
    campaign_html = "".join(
        '<button class="campaign reveal" type="button" style="--delay:%dms" '
        'data-lightbox data-full="%s" data-caption="%s — CYL Group Partners" '
        'aria-label="Agrandir : %s">'
        '<span class="campaign__media">%s'
        '<span class="campaign__veil" aria-hidden="true"></span>'
        '<span class="campaign__plus" aria-hidden="true">+</span></span>'
        '<span class="campaign__caption"><span class="campaign__label">%s</span>'
        '<span class="campaign__tag">%s</span></span></button>'
        % (
            index * 80,
            full,
            label,
            label,
            picture(name, alt, sizes="(max-width: 680px) 100vw, (max-width: 1080px) 50vw, 24vw"),
            label,
            tag,
        )
        for index, (name, label, tag, alt, full) in enumerate(campaigns)
    )

    content = (
        # Hero typographique
        '<section class="hero">'
        '<div class="container">'
        '<div class="hero__inner">'
        '<div class="hero__content">'
        '<p class="eyebrow" data-anim style="--delay:80ms">'
        "Ouagadougou · Burkina Faso</p>"
        '<h1 class="hero__title" data-anim style="--delay:160ms">'
        "L’art de recevoir,<br><em>de A à Z.</em></h1>"
        '<p class="hero__lead" data-anim style="--delay:280ms">'
        "Conseil, recrutement, formation et événementiel pour les hôtels, restaurants "
        "et entreprises qui considèrent l’excellence comme une évidence. Un partenaire, "
        "un standard, une même exigence du détail."
        "</p>"
        '<div class="hero__actions" data-anim style="--delay:380ms">'
        '<a class="btn btn--gold" href="contact.html">Prendre contact '
        + arrow()
        + "</a>"
        '<a class="btn btn--ghost" href="expertises.html">Nos expertises</a>'
        "</div>"
        '<p class="hero__note" data-anim style="--delay:460ms">'
        "Votre partenaire de confiance</p>"
        "</div>"
        '<aside class="hero__aside" data-anim style="--delay:320ms">'
        '<div class="index-card">'
        '<div class="index-card__head"><span>Les six expertises</span><span>01—06</span></div>'
        "<ol>" + index_links + "</ol>"
        '<p class="hero-panel__foot">Un seul interlocuteur, du premier diagnostic '
        "au dernier détail.</p></div></aside>"
        "</div>"
        '<div class="hero__stats">'
        '<div class="stat"><span class="stat__num">A—Z</span>'
        '<span class="stat__label">Solutions hôtelières<br>et événementielles</span></div>'
        '<div class="stat"><span class="stat__num">360°</span>'
        '<span class="stat__label">Un accompagnement<br>à chaque étape</span></div>'
        '<div class="stat"><span class="stat__num">1</span>'
        '<span class="stat__label">Interlocuteur dédié<br>à votre projet</span></div>'
        '<span class="hero__where">' + icon("pin") + " Ouagadougou, Burkina Faso</span>"
        "</div></div></section>"
        # Marquee
        + '<div class="marquee" aria-hidden="true"><div class="marquee__track">'
        '<div class="marquee__group">' + marquee + "</div>"
        '<div class="marquee__group">' + marquee + "</div>"
        "</div></div>"
        # Manifeste
        + '<section class="section manifesto" id="groupe"><div class="container">'
        '<div class="manifesto__grid">'
        '<div class="manifesto__left reveal">'
        '<p class="eyebrow">Le Groupe</p>'
        "<h2>Une maison de <em>confiance</em>, au service de l’hospitalité.</h2>"
        '<div class="manifesto__rule"></div>'
        '<p class="manifesto__place">Ouagadougou · Burkina Faso</p>'
        "</div>"
        '<div class="manifesto__body reveal" style="--delay:120ms">'
        '<p class="lead">« Nous ne vendons pas des prestations. Nous construisons des '
        "maisons où l’on a envie de revenir. »</p>"
        "<p>CYL Group Partners réunit le conseil, le recrutement, la formation, "
        "l’événementiel et la qualité autour d’une même conviction : l’hospitalité est "
        "un métier de précision. Chaque détail compte, chaque collaborateur incarne la "
        "promesse faite au client.</p>"
        "<p>De l’audit d’un établissement à l’organisation d’un mariage, d’un team "
        "building à la formation d’une brigade, nous intervenons là où se joue réellement "
        "l’expérience : sur le terrain, auprès des équipes, avec méthode et discrétion.</p>"
        '<div class="manifesto__signature">'
        '<img class="brand__signature" src="assets/images/logo.webp" '
        'alt="" width="700" height="200" loading="lazy" decoding="async">'
        "<div><strong>CYL Group Partners</strong>"
        "<span>Votre partenaire de confiance</span></div>"
        "</div></div></div></div></section>"
        # Expertises
        + '<section class="section" id="expertises"><div class="container">'
        + section_head(
            "Nos expertises",
            "Un accompagnement <em>complet</em>, pensé comme une maison.",
            "Six domaines complémentaires pour couvrir l’ensemble de vos besoins, "
            "de la stratégie au geste juste, de la cuisine à la salle.",
            ("expertises.html", "Voir toutes nos expertises"),
        )
        + '<div class="expertise-rows">' + rows + "</div>"
        '<div class="section-foot"><p class="text-muted" style="max-width:46ch;'
        'margin:0;font-size:.86rem;">Un besoin précis, un projet global ? Nous composons '
        'le dispositif qui vous ressemble.</p>'
        '<a class="link-arrow" href="contact.html">Parlons-en ' + arrow() + "</a></div>"
        "</div></section>"
        # Univers visuel
        + '<section class="section section--sand" id="univers"><div class="container">'
        + section_head(
            "L’univers CYL",
            "Une exigence qui <em>se voit</em>.",
            "Quelques repères de notre maison : les mots, les codes et les promesses "
            "qui guident chacune de nos interventions.",
        )
        + '<div class="campaigns">' + campaign_html + "</div>"
        '<div class="section-foot"><p class="text-muted" style="max-width:52ch;'
        'margin:0;font-size:.84rem;">Un aperçu de notre univers graphique et de nos '
        "engagements. Chaque projet bénéficie d’une attention qui ne se voit pas "
        "toujours, mais qui se ressent.</p>"
        '<a class="link-arrow" href="a-propos.html">Découvrir le groupe ' + arrow() + "</a>"
        "</div></div></section>"
        # Méthode
        + '<section class="section method"><div class="container"><div class="method__grid">'
        '<div class="method__intro reveal">'
        '<p class="eyebrow">Notre méthode</p>'
        "<h2>La rigueur au service de <em>l’émotion</em>.</h2>"
        "<p>Une approche simple et exigeante, éprouvée sur le terrain, qui transforme "
        "les intentions en résultats visibles.</p>"
        '<figure class="method__figure">'
        + picture(
            "community",
            "Une équipe soudée, image de la cohésion recherchée par CYL Group Partners",
            sizes="(max-width: 900px) 100vw, 340px",
        )
        + "</figure></div>"
        '<ol class="steps">' + steps_html + "</ol>"
        "</div></div></section>"
        # Citation
        + '<section class="quote"><div class="container">'
        '<p class="quote__mark" aria-hidden="true">“</p>'
        "<blockquote>Le vrai luxe n’est pas ce que l’on montre, c’est "
        "<em>la façon dont on reçoit.</em></blockquote>"
        '<p class="quote__by">La signature CYL Group Partners</p>'
        '<div class="quote__words"><span>Élégance</span><span>Précision</span>'
        "<span>Hospitalité</span><span>Confiance</span></div>"
        "</div></section>"
        # CTA
        + cta_band(
            "Un projet en tête ?",
            "Donnons-lui <em>de l’allure.</em>",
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
        "description": "Conseil, recrutement, formation, événementiel, voyages et qualité "
        "pour l’hôtellerie, la restauration et les entreprises.",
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
    )
