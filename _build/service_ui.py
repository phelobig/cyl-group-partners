# -*- coding: utf-8 -*-
"""Composants partagés des pages services : diagnostic et commande."""

from html import escape

from common import arrow, icon
from services import SERVICES, get

GENERIC_FIELDS = (
    ("name", "Nom & prénom", "text", "Votre nom", True),
    ("phone", "Téléphone ou WhatsApp", "tel", "+226 …", True),
    ("email", "Email (facultatif)", "email", "vous@exemple.com", False),
    ("organisation", "Établissement ou entreprise", "text", "Votre structure", False),
)


def _field(field, prefix):
    name = field["name"]
    label = field["label"]
    required = field.get("required")
    req = ' <span aria-hidden="true">*</span>' if required else ""
    req_attr = " required" if required else ""
    field_id = "%s-%s" % (prefix, name)
    if field["type"] == "select":
        options = ['<option value="">Choisir…</option>']
        options += ['<option value="%s">%s</option>' % (escape(opt), escape(opt))
                    for opt in field.get("options", [])]
        control = ('<select id="%s" name="%s"%s>%s</select>'
                   % (field_id, name, req_attr, "".join(options)))
    elif field["type"] == "textarea":
        control = ('<textarea id="%s" name="%s"%s placeholder="%s"></textarea>'
                   % (field_id, name, req_attr, escape(field.get("placeholder", ""))))
    else:
        extra = ""
        for attr in ("placeholder", "min", "max", "step"):
            if field.get(attr):
                extra += ' %s="%s"' % (attr, escape(str(field[attr])))
        control = ('<input id="%s" name="%s" type="%s"%s%s>'
                   % (field_id, name, field["type"], req_attr, extra))
    return (
        '<div class="field"><label for="%s">%s%s</label>%s'
        '<span class="field__error" aria-live="polite"></span></div>'
        % (field_id, escape(label), req, control)
    )


def offerings_section(service):
    blocks = []
    for index, (title, items) in enumerate(service["offerings"]):
        lis = "".join("<li>%s</li>" % item for item in items)
        blocks.append(
            '<article class="offering reveal" style="--delay:%dms">'
            '<span class="offering__num">%02d</span><h3>%s</h3><ul>%s</ul></article>'
            % (index * 80, index + 1, title, lis)
        )
    return (
        '<section class="section service-offerings"><div class="container">'
        '<div class="section-head reveal"><div><p class="eyebrow">Le périmètre</p>'
        '<h2>Ce que nous <em>prenons en charge</em>.</h2></div>'
        '<div class="section-head__body"><p>Un cadre lisible, des livrables identifiés '
        'et une équipe qui sait où elle va. Le détail est ajusté avec vous.</p></div></div>'
        '<div class="offerings">%s</div>'
        '</div></section>' % "".join(blocks)
    )


def steps_section(service):
    steps = "".join(
        '<li class="step reveal" style="--delay:%dms"><span class="step__num">%02d</span>'
        "<div><h3>%s</h3><p>%s</p></div></li>"
        % (index * 70, index + 1, title, text)
        for index, (title, text) in enumerate(service["steps"])
    )
    return (
        '<section class="section section--sand service-method"><div class="container">'
        '<div class="method__grid">'
        '<div class="method__intro reveal"><p class="eyebrow">Notre méthode</p>'
        "<h2>Quatre temps, <em>aucun faux pas</em>.</h2>"
        "<p>Une approche simple et exigeante, qui transforme les intentions en "
        "résultats visibles.</p></div>"
        '<ol class="steps">%s</ol></div></div></section>' % steps
    )


def survey_section(service):
    survey = service["survey"]
    slug = service["slug"]
    questions = []
    maximum = 0
    for q_index, (question, options) in enumerate(survey["questions"], start=1):
        labels = []
        for o_index, (label, score) in enumerate(options):
            maximum = max(maximum, score)
            input_id = "%s-q%d-%d" % (slug, q_index, o_index)
            labels.append(
                '<label class="survey__option" for="%s">'
                '<input id="%s" type="radio" name="sondage-q%d" value="%d" data-label="%s">'
                '<span class="survey__dot" aria-hidden="true"></span>'
                '<span class="survey__option-label">%s</span></label>'
                % (input_id, input_id, q_index, score, escape(label), label)
            )
        questions.append(
            '<fieldset class="survey__q" data-survey-q>'
            '<legend><span class="survey__num">%02d</span>%s</legend>'
            '<div class="survey__options">%s</div></fieldset>'
            % (q_index, question, "".join(labels))
        )
    maximum *= len(survey["questions"])
    bands = []
    for max_score, label, text in survey["bands"]:
        bands.append(
            '<div class="survey__band" data-survey-band data-max="%d" hidden>'
            '<p class="survey__band-label">%s</p><p>%s</p></div>'
            % (max_score, label, text)
        )
    return (
        '<section class="section survey" id="sondage"><div class="container">'
        '<div class="survey__grid">'
        '<div class="survey__intro reveal"><p class="eyebrow">%s</p>'
        "<h2>%s</h2><p class=\"survey__lead\">%s</p>"
        '<div class="survey__note">%s</div></div>'
        '<form class="survey__form reveal" data-survey data-survey-max="%d" '
        'style="--delay:120ms" novalidate>'
        "%s"
        '<div class="survey__actions"><button class="btn btn--gold" type="submit">'
        "Voir mon résultat %s</button>"
        '<button class="survey__reset" type="reset">Recommencer</button></div>'
        '<p class="survey__error" data-survey-error role="alert" hidden>'
        "Merci de répondre aux quatre questions pour afficher votre résultat.</p>"
        '<div class="survey__result" data-survey-result aria-live="polite" hidden>'
        '<p class="eyebrow eyebrow--plain">Votre lecture</p>'
        '<p class="survey__score"><strong data-survey-score>0</strong>'
        '<span>/ %d</span></p>'
        '<div data-survey-bands>%s</div>'
        '<div class="survey__result-actions">'
        '<button class="btn btn--dark" type="button" data-survey-report>'
        "Joindre ce diagnostic à ma demande %s</button>"
        '<a class="link-arrow" href="#devis">Aller à la commande</a>'
        "</div></div></form></div></div></section>"
        % (
            survey["eyebrow"],
            survey["title"],
            survey["intro"],
            "Ce diagnostic est indicatif : il ne remplace pas une visite de terrain.",
            maximum,
            "".join(questions),
            arrow(),
            maximum,
            "".join(bands),
            arrow(),
        )
    )


def quote_section(service):
    slug = service["slug"]
    form_data = service["form"]
    prefix = "devis-%s" % slug
    extras = "".join(_field(field, prefix) for field in form_data["extras"])
    generic = []
    for name, label, field_type, placeholder, required in GENERIC_FIELDS:
        generic.append(
            _field(
                {
                    "name": name,
                    "label": label,
                    "type": field_type,
                    "placeholder": placeholder,
                    "required": required,
                },
                prefix,
            )
        )
    return (
        '<section class="section section--sand service-order" id="devis">'
        '<div class="container"><div class="contact__grid">'
        '<aside class="contact-card reveal"><div class="contact-card__inner">'
        '<p class="eyebrow">Commande & devis</p>'
        "<h2>%s</h2>"
        '<p class="contact-card__note" style="margin-top:.8rem;font-size:.88rem;">%s</p>'
        '<div class="contact-card__item"><span class="contact-card__label">Par téléphone</span>'
        '<a class="contact-card__value" href="tel:+22674919515">+226 74 91 95 15</a>'
        '<a class="contact-card__value" href="tel:+22672832430">+226 72 83 24 30</a></div>'
        '<div class="contact-card__item"><span class="contact-card__label">WhatsApp</span>'
        '<a class="contact-card__value" href="https://wa.me/22674919515" target="_blank" '
        'rel="noopener">Écrire sur WhatsApp %s</a>'
        '<span class="contact-card__note">Le plus direct pour un premier échange.</span></div>'
        '<div class="contact-card__item"><span class="contact-card__label">Localisation</span>'
        '<span class="contact-card__value">Ouagadougou<br>Burkina Faso</span>'
        '<span class="contact-card__note">Interventions sur site et à distance, sur rendez-vous.</span>'
        "</div></div></aside>"
        '<form class="form service-form reveal" id="%s-form" data-service-form '
        'data-service="%s" data-slug="%s" style="--delay:120ms" novalidate>'
        '<div class="form__head"><p class="eyebrow">Formulaire de commande</p>'
        '<h2 class="form__title">Préparer ma demande.</h2>'
        "<p>Ce formulaire ne déclenche aucun paiement. Il compose un message WhatsApp "
        "avec vos informations ; vous gardez la main jusqu’à l’envoi.</p></div>"
        '<div class="form-grid">'
        "%s%s"
        '<div class="field field--full"><label for="%s-message">Votre besoin '
        '<span aria-hidden="true">*</span></label>'
        '<textarea id="%s-message" name="message" required '
        'placeholder="Contexte, attentes, contraintes, date ou budget…"></textarea>'
        '<span class="field__error" aria-live="polite"></span></div>'
        "</div>"
        '<input type="hidden" name="service" value="%s">'
        '<textarea name="diagnostic" hidden></textarea>'
        '<p class="service-form__chip" data-diagnostic-chip hidden>'
        '<span>Diagnostic joint à votre demande</span>'
        '<button type="button" data-diagnostic-clear aria-label="Retirer le diagnostic">'
        "Retirer</button></p>"
        '<div class="form__foot">'
        '<p class="form__hint">Vos informations ne sont pas enregistrées sur ce site. '
        "Elles servent uniquement à préparer votre message.</p>"
        '<button class="btn btn--dark" type="submit">Préparer ma commande %s</button>'
        "</div>"
        '<p class="form__status" data-form-status role="status" aria-live="polite" hidden></p>'
        '<p style="margin-top:1rem;"><a class="link-arrow" data-form-fallback hidden '
        'href="https://wa.me/22674919515" target="_blank" rel="noopener">Ouvrir WhatsApp '
        "%s</a></p></form></div></div></section>"
        % (
            form_data["title"],
            form_data["intro"],
            arrow(),
            prefix,
            service["name"],
            slug,
            "".join(generic),
            extras,
            prefix,
            prefix,
            service["name"],
            arrow(),
            arrow(),
        )
    )


def faq_section(service):
    faq = "".join(
        "<details%s><summary>%s</summary><p>%s</p></details>"
        % (" open" if index == 0 else "", question, answer)
        for index, (question, answer) in enumerate(service["faq"])
    )
    return (
        '<section class="section service-faq"><div class="container">'
        '<div class="intro-split" style="align-items:start;">'
        '<div class="reveal"><p class="eyebrow">Questions fréquentes</p>'
        "<h2>Avant de <em>commencer</em>.</h2>"
        '<p class="text-muted" style="margin-top:1.1rem;max-width:36ch;font-size:.9rem;">'
        "Une autre question ? Écrivez-nous : nous répondons simplement.</p>"
        '<p style="margin-top:1.4rem;"><a class="link-arrow" href="contact.html">Nous écrire '
        + arrow() + "</a></p></div>"
        '<div class="faq reveal" style="--delay:120ms">' + faq + "</div></div>"
        "</div></section>"
    )


def related_section(service):
    cards = []
    for index, slug in enumerate(service["related"]):
        item = get(slug)
        cards.append(
            '<a class="related-card reveal" href="%s" style="--delay:%dms">'
            '<span class="related-card__num">%s</span>'
            '<span class="related-card__icon">%s</span>'
            '<span class="related-card__body"><strong>%s</strong>'
            "<span>%s</span></span>"
            '<span class="related-card__arrow">%s</span></a>'
            % (item["file"], index * 80, item["num"], icon(item["icon"]),
               item["name"], item["short"], arrow())
        )
    return (
        '<section class="section section--tight service-related"><div class="container">'
        '<div class="section-head reveal"><div><p class="eyebrow">Aller plus loin</p>'
        "<h2>Ces expertises <em>se répondent</em>.</h2></div>"
        '<div class="section-head__body"><p>Un projet n’a pas toujours une seule entrée. '
        'Voici les services qui complètent le mieux celui-ci.</p></div></div>'
        '<div class="related-grid">%s</div></div></section>' % "".join(cards)
    )


def all_services_nav(current_slug=None):
    links = []
    for item in SERVICES:
        current = ' aria-current="page"' if item["slug"] == current_slug else ""
        links.append(
            '<a href="%s"%s><span>%s</span>%s</a>'
            % (item["file"], current, item["num"], item["name"])
        )
    return '<div class="service-crossnav">%s</div>' % "".join(links)
