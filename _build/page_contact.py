# -*- coding: utf-8 -*-
"""Page Contact."""

from common import (
    arrow,
    icon,
    layout,
    page_hero,
    picture,
)

FAQ = [
    (
        "Comment se déroule un premier échange ?",
        "Par téléphone ou sur WhatsApp, nous prenons le temps de comprendre votre besoin, "
        "votre contexte et vos priorités. Cet échange est sans engagement.",
    ),
    (
        "Intervenez-vous en dehors de Ouagadougou ?",
        "Notre ancrage est à Ouagadougou. Selon la nature du projet, nous étudions les "
        "interventions dans d'autres villes du Burkina Faso et de la sous-région.",
    ),
    (
        "Peut-on vous joindre sur WhatsApp ?",
        "Oui. C'est même souvent le moyen le plus simple pour un premier échange, "
        "partager quelques photos ou préciser un besoin rapidement.",
    ),
    (
        "Travaillez-vous avec les particuliers ?",
        "Oui, notamment pour l'événementiel : mariages, réceptions privées et cérémonies. "
        "Nous adaptons le dispositif à chaque projet.",
    ),
    (
        "Comment obtenir une proposition ?",
        "Après le premier échange, nous vous transmettons une proposition claire : "
        "périmètre, étapes, calendrier et modalités. Vous savez toujours où vous allez.",
    ),
]


def render():
    title = "Contact — CYL Group Partners"
    description = (
        "Contactez CYL Group Partners à Ouagadougou : téléphone, WhatsApp ou formulaire. "
        "Parlons de votre projet d'audit, de recrutement, de formation ou d'événement."
    )

    faq = "".join(
        "<details%s><summary>%s</summary><p>%s</p></details>"
        % (' open' if index == 0 else "", question, answer)
        for index, (question, answer) in enumerate(FAQ)
    )

    services_options = [
        "Audit & conseil",
        "Recrutement & placement",
        "Formation",
        "Événementiel",
        "Voyages & tourisme",
        "Restauration & qualité",
        "Autre projet",
    ]
    options = "".join(
        '<option value="%s">%s</option>' % (option, option) for option in services_options
    )

    content = (
        page_hero(
            "Parlons de <em>votre projet</em>.",
            "Un audit, un recrutement, une formation, un événement : dites-nous ce que "
            "vous avez en tête. Nous vous répondrons avec attention et simplicité.",
            "solutions",
            "Solutions hôtelières CYL Group Partners de A à Z",
            "Votre partenaire de A à Z",
            "Contact",
            ["Contact"],
            position="center 20%",
            actions='<a class="btn btn--gold" href="#formulaire">Écrire un message '
            + arrow() + '</a><a class="btn btn--ghost" href="https://wa.me/22674900515" '
            'target="_blank" rel="noopener">WhatsApp</a>',
        )
        + '<section class="section contact" id="formulaire"><div class="container">'
        '<div class="contact__grid">'
        # Contact card
        '<aside class="contact-card reveal">'
        '<div class="contact-card__inner">'
        '<div><p class="eyebrow">Nous joindre</p>'
        "<h2>Une maison ouverte,<br>une réponse attentive.</h2></div>"
        '<div class="contact-card__item"><span class="contact-card__label">Téléphone</span>'
        '<a class="contact-card__value" href="tel:+22674900515">+226 74 90 05 15</a>'
        '<a class="contact-card__value" href="tel:+22672852430">+226 72 85 24 30</a></div>'
        '<div class="contact-card__item"><span class="contact-card__label">WhatsApp</span>'
        '<a class="contact-card__value" href="https://wa.me/22674900515" target="_blank" rel="noopener">'
        "Écrire sur WhatsApp " + arrow() + "</a>"
        '<span class="contact-card__note">Le plus direct pour un premier échange.</span></div>'
        '<div class="contact-card__item"><span class="contact-card__label">Localisation</span>'
        '<span class="contact-card__value">Ouagadougou<br>Burkina Faso</span>'
        '<span class="contact-card__note">Interventions sur site et à distance, sur rendez-vous.</span></div>'
        '<div class="contact-card__item"><span class="contact-card__label">Disponibilité</span>'
        '<span class="contact-card__value contact-card__value--small">Sur rendez-vous. '
        "Pour un événement, contactez-nous le plus tôt possible afin de "
        "préparer sereinement chaque détail.</span></div>"
        "</div></aside>"
        # Form
        '<form class="form reveal" id="contact-form" style="--delay:120ms" novalidate>'
        '<div class="form__head"><p class="eyebrow">Formulaire</p>'
        "<h2>Racontez-nous l'essentiel.</h2>"
        "<p>Quelques lignes suffisent. Votre message sera préparé dans WhatsApp, "
        "puis envoyé par vos soins.</p></div>"
        '<div class="form-grid">'
        '<div class="field"><label for="name">Nom &amp; prénom <span>*</span></label>'
        '<input id="name" name="name" type="text" autocomplete="name" required '
        'placeholder="Votre nom"><span class="field__error" aria-live="polite"></span></div>'
        '<div class="field"><label for="phone">Téléphone <span>*</span></label>'
        '<input id="phone" name="phone" type="tel" autocomplete="tel" required '
        'placeholder="+226 ..."><span class="field__error" aria-live="polite"></span></div>'
        '<div class="field"><label for="email">Email <span>(facultatif)</span></label>'
        '<input id="email" name="email" type="email" autocomplete="email" '
        'placeholder="vous@exemple.com"><span class="field__error" aria-live="polite"></span></div>'
        '<div class="field"><label for="service">Votre besoin</label>'
        '<select id="service" name="service"><option value="">Choisir un domaine</option>'
        + options + "</select><span class=\"field__error\" aria-live=\"polite\"></span></div>"
        '<div class="field field--full"><label for="message">Votre message <span>*</span></label>'
        '<textarea id="message" name="message" required placeholder="Parlez-nous de votre projet, '
        'du lieu, de la date ou du nombre de participants…"></textarea>'
        '<span class="field__error" aria-live="polite"></span></div>'
        "</div>"
        '<div class="form__foot">'
        '<p class="form__hint">Aucune donnée n\'est enregistrée sur ce site. Le message est '
        "composé dans WhatsApp et reste sous votre contrôle.</p>"
        '<button class="btn btn--dark" type="submit">Préparer mon message ' + arrow() + "</button>"
        "</div>"
        '<p class="form__status" data-form-status role="status" aria-live="polite" hidden></p>'
        '<p style="margin-top:1rem;"><a class="link-arrow" data-form-fallback hidden '
        'href="https://wa.me/22674900515" target="_blank" rel="noopener">Ouvrir WhatsApp '
        + arrow() + "</a></p>"
        "</form></div></div></section>"
        # Map
        + '<section class="section section--tight"><div class="container"><div class="intro-split" '
        'style="align-items:center;"><div class="reveal"><p class="eyebrow">Nous trouver</p>'
        "<h2>Ancrés à Ouagadougou, <em>au plus près du terrain</em>.</h2>"
        '<p class="text-muted" style="margin-top:1.1rem;max-width:42ch;">Nos interventions '
        "se déroulent dans vos établissements, vos lieux d'événement ou à distance. Les "
        "rendez-vous sont fixés au préalable, pour vous garantir toute notre attention.</p>"
        '<div class="contact-cta__meta" style="border-color:var(--line);color:var(--muted);">'
        '<a href="tel:+22674900515">+226 74 90 05 15</a>'
        '<a href="tel:+22672852430">+226 72 85 24 30</a></div></div>'
        '<div class="map-card reveal" style="--delay:120ms" aria-label="Ouagadougou, Burkina Faso">'
        '<div class="map-card__grid" aria-hidden="true"></div>'
        '<span class="map-card__pin" aria-hidden="true"></span>'
        '<span class="map-card__label"><strong>Ouagadougou</strong>'
        "<span>Burkina Faso · Sur rendez-vous</span></span></div></div></div></section>"
        # FAQ
        + '<section class="section section--sand"><div class="container"><div class="intro-split" '
        'style="align-items:start;"><div class="reveal"><p class="eyebrow">Questions fréquentes</p>'
        "<h2>Avant de <em>nous écrire</em>.</h2>"
        '<p class="text-muted" style="margin-top:1.1rem;max-width:36ch;font-size:.9rem;">'
        "Les réponses aux questions que l'on nous pose le plus souvent.</p>"
        '<p style="margin-top:1.4rem;"><a class="link-arrow" href="https://wa.me/22674900515" '
        'target="_blank" rel="noopener">Poser une autre question ' + arrow() + "</a></p></div>"
        '<div class="faq reveal" style="--delay:120ms">' + faq + "</div></div></div></section>"
    )

    jsonld = {
        "@context": "https://schema.org",
        "@type": "ContactPage",
        "url": "https://phelobig.github.io/cyl-group-partners/contact.html",
        "mainEntity": {
            "@type": "Organization",
            "name": "CYL Group Partners",
            "contactPoint": [
                {
                    "@type": "ContactPoint",
                    "telephone": "+226 74 90 05 15",
                    "contactType": "customer service",
                    "availableLanguage": "French",
                },
                {
                    "@type": "ContactPoint",
                    "telephone": "+226 72 85 24 30",
                    "contactType": "customer service",
                    "availableLanguage": "French",
                },
            ],
            "address": {
                "@type": "PostalAddress",
                "addressLocality": "Ouagadougou",
                "addressCountry": "BF",
            },
        },
    }

    return layout(
        "contact",
        title,
        description,
        content,
        slug="contact.html",
        jsonld=jsonld,
        preload='<link rel="preload" as="image" href="assets/images/solutions-840.avif" '
        'type="image/avif" media="(min-width: 900px)">',
    )
