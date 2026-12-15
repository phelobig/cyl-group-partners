import json
import os

from PIL import Image

from services import SERVICES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "assets", "images")
SITE = "https://phelobig.github.io/cyl-group-partners/"
PHONE_1 = "+226 74 90 05 15"
PHONE_2 = "+226 72 85 24 30"
WA_1 = "https://wa.me/22674900515"
WA_2 = "https://wa.me/22672852430"

WIDTHS = {
    "mariage": [560, 840],
    "team-building": [560, 840],
    "formation": [560, 840],
    "solutions": [560, 840],
    "gallery-audit": [480, 760],
    "gallery-quality": [480, 760],
    "gallery-direction": [480, 760],
    "gallery-recruitment": [480, 760],
    "gallery-training": [480, 760],
}

_dims_cache = {}


def image_dims(name):
    if name not in _dims_cache:
        widths = WIDTHS[name]
        path = os.path.join(IMG, "%s-%d.webp" % (name, max(widths)))
        with Image.open(path) as im:
            _dims_cache[name] = im.size
    return _dims_cache[name]


def picture(name, alt, sizes="100vw", eager=False, cls="", widths=None, style=""):
    widths = widths or WIDTHS[name]
    width, height = image_dims(name)
    avif = ", ".join("assets/images/%s-%d.avif %dw" % (name, w, w) for w in widths)
    webp = ", ".join("assets/images/%s-%d.webp %dw" % (name, w, w) for w in widths)
    fallback = "assets/images/%s-%d.webp" % (name, max(widths))
    loading = "eager" if eager else "lazy"
    priority = ' fetchpriority="high"' if eager else ""
    klass = ' class="%s"' % cls if cls else ""
    sty = ' style="%s"' % style if style else ""
    return (
        "<picture>"
        '<source type="image/avif" srcset="%s" sizes="%s">'
        '<source type="image/webp" srcset="%s" sizes="%s">'
        '<img src="%s" srcset="%s" sizes="%s" width="%d" height="%d" alt="%s" '
        'loading="%s" decoding="async"%s%s%s>'
        "</picture>"
        % (avif, sizes, webp, sizes, fallback, webp, sizes, width, height, alt,
           loading, priority, klass, sty)
    )


ICONS = {
    "audit": '<path d="M5 3.5h9l4.5 4.5v12.5H5z"/><path d="M14 3.5V8h4.5"/><circle cx="11" cy="13" r="2.6"/><path d="m12.9 14.9 2.4 2.4"/>',
    "recruit": '<circle cx="9" cy="8" r="3"/><path d="M3.5 20c0-3 2.5-5.2 5.5-5.2s5.5 2.2 5.5 5.2"/><circle cx="17" cy="9.5" r="2.2"/><path d="M15.5 14.2c2.6.2 4.5 2.3 4.5 4.8"/>',
    "training": '<path d="M3.5 5.5c3-1.5 6-1.5 8.5 0v14c-2.5-1.5-5.5-1.5-8.5 0z"/><path d="M20.5 5.5c-3-1.5-6-1.5-8.5 0v14c2.5-1.5 5.5-1.5 8.5 0z"/>',
    "events": '<path d="M7 3.5h10l-1 6H8z"/><path d="M8.5 9.5 7 20.5M15.5 9.5 17 20.5"/><path d="M9 15h6"/><path d="M12 3.5V2"/>',
    "travel": '<circle cx="12" cy="12" r="8.5"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
    "food": '<path d="M4 18h16"/><path d="M6 18a6 6 0 0 1 12 0"/><path d="M12 9V7"/><circle cx="12" cy="5.5" r="1"/>',
    "calendar": '<rect x="3.5" y="5" width="17" height="15.5" rx="1"/><path d="M3.5 9.5h17M8 3v4M16 3v4"/><path d="M7.5 13h3M13.5 13h3M7.5 16.5h3M13.5 16.5h3"/>',
    "spark": '<path d="M12 2.5c.8 5.6 3.9 8.7 9.5 9.5-5.6.8-8.7 3.9-9.5 9.5-.8-5.6-3.9-8.7-9.5-9.5 5.6-.8 8.7-3.9 9.5-9.5Z"/>',
    "compass": '<circle cx="12" cy="12" r="9"/><path d="m15.8 8.2-2.3 5.3-5.3 2.3 2.3-5.3z"/>',
    "pin": '<path d="M12 21s7-6.1 7-11a7 7 0 1 0-14 0c0 4.9 7 11 7 11Z"/><circle cx="12" cy="10" r="2.5"/>',
    "phone": '<path d="M6.5 3.5h3l1.5 4-2 1.5a14 14 0 0 0 6 6l1.5-2 4 1.5v3c0 1.1-.9 2-2 2A17 17 0 0 1 4.5 5.5c0-1.1.9-2 2-2Z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="1"/><path d="m3.5 6 8.5 6 8.5-6"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
    "check": '<path d="m4.5 12.5 4.5 4.5 10-10"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "quote": '<path d="M9.5 6c-3 1.4-4.5 4-4.5 7.2V18h5.5v-5H7.2c.1-1.9 1-3.3 2.9-4.3zm9 0c-3 1.4-4.5 4-4.5 7.2V18h5.5v-5h-3.3c.1-1.9 1-3.3 2.9-4.3z"/>',
}


def icon(name, cls=""):
    klass = ' class="%s"' % cls if cls else ""
    return '<svg%s viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % (klass, ICONS[name])


def arrow(cls=""):
    return (
        '<svg%s viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M4 12h15M13 6l6 6-6 6"/></svg>' % (' class="%s"' % cls if cls else "")
    )


def arrow_up(cls=""):
    return (
        '<svg%s viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M12 20V4M6 10l6-6 6 6"/></svg>' % (' class="%s"' % cls if cls else "")
    )


def brand(href="index.html"):
    return (
        '<a class="brand" href="%s" aria-label="CYL Group Partners — accueil">'
        '<img class="brand__logo" src="assets/images/logo.webp" alt="CYL Group Partners" '
        'width="700" height="200" decoding="async">'
        "</a>" % href
    )


NAV = [
    ("index.html", "Accueil", "home"),
    ("expertises.html", "Expertises", "expertises"),
    ("evenements.html", "Événements", "evenements"),
    ("formation.html", "Formation", "formation"),
    ("a-propos.html", "Le Groupe", "a-propos"),
    ("contact.html", "Contact", "contact"),
]


def _caret():
    return (
        '<button class="nav__caret" type="button" aria-expanded="false" '
        'aria-controls="nav-expertises" aria-label="Ouvrir le menu Expertises">'
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="m6 9 6 6 6-6"/></svg></button>'
    )


def header(page, solid=False):
    links = []
    mobile = []
    for index, (href, label, key) in enumerate(NAV, start=1):
        active = " is-active" if key == page else ""
        current = ' aria-current="page"' if key == page else ""
        if key == "expertises":
            sub = "".join(
                '<a href="%s"><span>%s</span><span>%s</span></a>'
                % (service["file"], service["num"], service["nav"])
                for service in SERVICES
            )
            links.append(
                '<div class="nav__item nav__item--menu">'
                '<a class="nav__link%s" href="%s"%s>%s</a>%s'
                '<div class="nav__sub" id="nav-expertises">%s'
                '<a class="nav__sub-all" href="expertises.html">'
                "<span>Toutes les expertises</span><span>→</span></a></div></div>"
                % (active, href, current, label, _caret(), sub)
            )
            mobile.append(
                '<li><a class="mobile-menu__link%s" href="%s"%s>'
                '<span class="mobile-menu__num">%02d</span><span>%s</span></a>'
                '<ul class="mobile-menu__sub">%s</ul></li>'
                % (
                    active, href, current, index, label,
                    "".join(
                        '<li><a href="%s"><span>%s</span>%s</a></li>'
                        % (service["file"], service["num"], service["nav"])
                        for service in SERVICES
                    ),
                )
            )
            continue
        links.append(
            '<a class="nav__link%s" href="%s"%s>%s</a>' % (active, href, current, label)
        )
        mobile.append(
            '<li><a class="mobile-menu__link%s" href="%s"%s>'
            '<span class="mobile-menu__num">%02d</span><span>%s</span></a></li>'
            % (active, href, current, index, label)
        )
    solid_class = " is-solid" if solid else ""
    return (
        '<a class="skip-link" href="#main">Aller au contenu</a>'
        '<div class="scroll-progress" aria-hidden="true"><span data-progress></span></div>'
        '<header class="site-header%s">' % solid_class
        + '<div class="header__inner container">'
        + brand()
        + '<nav class="nav" aria-label="Navigation principale">'
        + "".join(links)
        + "</nav>"
        + '<div class="header__actions">'
        + '<a class="btn btn--gold btn--sm header__cta" href="contact.html">Prendre contact</a>'
        + '<button class="menu-toggle" type="button" data-menu-toggle aria-expanded="false" '
        'aria-controls="mobile-menu" aria-label="Ouvrir le menu">'
        '<span class="menu-toggle__lines" aria-hidden="true"><span></span><span></span></span>'
        "</button></div></div></header>"
        '<div class="mobile-menu" id="mobile-menu" aria-hidden="true">'
        "<nav aria-label=\"Navigation mobile\"><ul class=\"mobile-menu__links\">"
        + "".join(mobile)
        + "</ul></nav>"
        + '<div class="mobile-menu__foot">'
        + "<span>Ouagadougou · Burkina Faso</span>"
        + '<a href="tel:+22674900515">+226 74 90 05 15</a>'
        + '<a href="tel:+22672852430">+226 72 85 24 30</a>'
        + '<span style="color:var(--gold-soft);font-size:.58rem;letter-spacing:.18em;text-transform:uppercase;margin-top:.7rem;">Votre partenaire de confiance</span>'
        + "</div></div>"
    )


def footer():
    expertises = [(service["file"], service["nav"]) for service in SERVICES]
    expertises.append(("expertises.html", "Toutes les expertises"))
    links = "".join('<li><a href="%s">%s</a></li>' % item for item in expertises)
    nav = "".join(
        '<li><a href="%s">%s</a></li>' % (href, label) for href, label, _ in NAV
    )
    return (
        '<footer class="site-footer">'
        '<div class="container footer__main">'
        '<div class="footer__brand">'
        + brand()
        + '<p class="footer__tag">Conseil, recrutement, formation et événementiel pour les hôtels, restaurants et entreprises qui visent l’excellence.</p>'
        '<p class="footer__seal">Votre partenaire de confiance · Ouagadougou</p>'
        "</div>"
        '<div class="footer__col"><h2>Navigation</h2><ul>' + nav + "</ul></div>"
        '<div class="footer__col"><h2>Expertises</h2><ul>' + links + "</ul></div>"
        '<div class="footer__col"><h2>Contact</h2><ul class="footer__contact">'
        '<li><span>Téléphone</span><a href="tel:+22674900515">+226 74 90 05 15</a></li>'
        '<li><span>Téléphone</span><a href="tel:+22672852430">+226 72 85 24 30</a></li>'
        '<li><span>WhatsApp</span><a href="https://wa.me/22674900515" target="_blank" rel="noopener">Écrire sur WhatsApp</a></li>'
        '<li><span>Localisation</span><a href="contact.html">Ouagadougou, Burkina Faso</a></li>'
        "</ul></div></div>"
        '<div class="container footer__bottom">'
        '<span>© <span data-year>2026</span> CYL Group Partners. Tous droits réservés.</span>'
        '<span>Hospitalité · Événementiel · Formation</span>'
        '<a class="footer__top" href="#top">Haut de page ' + arrow_up() + "</a>"
        "</div></footer>"
    )


def lightbox():
    return (
        '<dialog class="lightbox" id="lightbox" aria-label="Galerie d’images">'
        '<div class="lightbox__inner">'
        '<div class="lightbox__close"><button class="lightbox__btn" type="button" data-lightbox-close aria-label="Fermer">'
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'
        "</button></div>"
        '<img class="lightbox__img" src="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==" alt="" width="1600" height="1067">'
        '<div class="lightbox__bar"><p class="lightbox__caption"></p>'
        '<div class="lightbox__nav">'
        '<button class="lightbox__btn" type="button" data-lightbox-prev aria-label="Image précédente">'
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>'
        '<button class="lightbox__btn" type="button" data-lightbox-next aria-label="Image suivante">'
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>'
        "</div></div></div></dialog>"
    )


def section_head(eyebrow, title, body, link=None):
    link_html = ""
    if link:
        link_html = '<a class="link-arrow" href="%s">%s %s</a>' % (link[0], link[1], arrow())
    return (
        '<div class="section-head reveal"><div><p class="eyebrow">%s</p>'
        "<h2>%s</h2></div>"
        '<div class="section-head__body"><p>%s</p>%s</div></div>'
        % (eyebrow, title, body, ('<p style="margin-top:1.2rem">%s</p>' % link_html) if link else "")
    )


def cta_band(eyebrow="Un projet en tête&nbsp;?", title="Donnons-lui <em>de l’allure.</em>",
             text="Un audit, un recrutement, une formation ou un événement à orchestrer ? Parlons de votre ambition, nous construirons la suite ensemble.",
             primary=("contact.html", "Prendre contact"), secondary=None):
    sec = ""
    if secondary:
        sec = '<a class="btn btn--ghost" href="%s">%s %s</a>' % (secondary[0], secondary[1], arrow())
    return (
        '<section class="contact-cta" id="contact-cta"><div class="container contact-cta__inner">'
        '<div><p class="eyebrow">%s</p><h2>%s</h2></div>'
        '<div class="contact-cta__body"><p>%s</p><div class="contact-cta__actions">'
        '<a class="btn btn--gold" href="%s">%s %s</a>%s</div>'
        '<div class="contact-cta__meta">'
        '<a href="tel:+22674900515">+226 74 90 05 15</a>'
        '<a href="tel:+22672852430">+226 72 85 24 30</a>'
        '<a href="https://wa.me/22674900515" target="_blank" rel="noopener">WhatsApp</a>'
        "</div></div></div></section>" % (eyebrow, title, text, primary[0], primary[1], arrow(), sec)
    )


def layout(page, title, description, content, solid=False, slug="", jsonld=None, preload=""):
    canonical = SITE + slug
    og = SITE + "assets/images/og-image.jpg"
    ld = ""
    if jsonld:
        ld = '<script type="application/ld+json">%s</script>' % json.dumps(jsonld, ensure_ascii=False)
    return (
        "<!doctype html>\n"
        '<html lang="fr">\n<head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        "<title>%s</title>\n"
        '<meta name="description" content="%s">\n'
        '<link rel="canonical" href="%s">\n'
        '<meta name="theme-color" content="#061a3a">\n'
        '<meta name="robots" content="index, follow">\n'
        '<meta property="og:type" content="website">\n'
        '<meta property="og:locale" content="fr_FR">\n'
        '<meta property="og:site_name" content="CYL Group Partners">\n'
        '<meta property="og:title" content="%s">\n'
        '<meta property="og:description" content="%s">\n'
        '<meta property="og:url" content="%s">\n'
        '<meta property="og:image" content="%s">\n'
        '<meta property="og:image:width" content="1200">\n'
        '<meta property="og:image:height" content="630">\n'
        '<meta property="og:image:alt" content="CYL Group Partners — l’excellence hôtelière, de A à Z">\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
        '<meta name="twitter:title" content="%s">\n'
        '<meta name="twitter:description" content="%s">\n'
        '<meta name="twitter:image" content="%s">\n'
        '<link rel="icon" href="assets/images/favicon.svg" type="image/svg+xml">\n'
        '<link rel="apple-touch-icon" href="assets/images/apple-touch-icon.png">\n'
        '<link rel="manifest" href="manifest.webmanifest">\n'
        '<link rel="preload" href="assets/fonts/manrope-latin.woff2" as="font" type="font/woff2" crossorigin>\n'
        '<link rel="preload" href="assets/fonts/cormorant-garamond-latin.woff2" as="font" type="font/woff2" crossorigin>\n'
        "%s"
        '<link rel="stylesheet" href="css/styles.css?v=3">\n'
        '<script>document.documentElement.classList.add("js");</script>\n'
        "%s\n</head>\n"
        '<body id="top">\n'
        "%s\n"
        '<main id="main">\n%s\n</main>\n'
        "%s\n"
        "%s\n"
        '<script src="js/site.js?v=3" defer></script>\n'
        "</body>\n</html>\n"
        % (title, description, canonical, title, description, canonical, og, title, description, og,
           preload, ld, header(page, solid), content, footer(), lightbox())
    )


def breadcrumb(*items):
    parts = ['<a href="index.html">Accueil</a>']
    for item in items:
        parts.append('<span aria-hidden="true">/</span>')
        if isinstance(item, tuple):
            parts.append('<a href="%s">%s</a>' % item)
        else:
            parts.append("<span>%s</span>" % item)
    return '<nav class="page-hero__breadcrumb" aria-label="Fil d’Ariane">%s</nav>' % "".join(parts)


def page_hero(title, lead, image=None, alt="", caption="", eyebrow="", crumbs=(), actions="", position="center 22%", variant=""):
    head = (
        '<p class="eyebrow">%s</p><h1>%s</h1><p class="page-hero__lead">%s</p>%s'
        % (eyebrow, title, lead, actions)
    )
    media_html = ""
    if image:
        media = picture(
            image,
            alt,
            sizes="(max-width: 900px) 100vw, 48vw",
            eager=True,
            style="object-position:%s" % position,
        )
        media_class = "page-hero__media"
        if variant:
            media_class += " page-hero__media--%s" % variant
        media_html = (
            '<div class="%s">' % media_class
            + media
            + '<span class="page-hero__frame" aria-hidden="true"></span>'
            + '<span class="page-hero__caption">%s</span></div>' % caption
        )
    hero_class = "page-hero" + ("" if image else " page-hero--simple")
    return (
        '<section class="%s">' % hero_class
        + '<div class="page-hero__content">'
        + crumb_html(crumbs)
        + head
        + "</div>"
        + media_html
        + "</section>"
    )


def crumb_html(crumbs):
    html = ['<a href="index.html">Accueil</a>']
    for crumb in crumbs:
        html.append('<span aria-hidden="true">/</span>')
        if isinstance(crumb, tuple):
            html.append('<a href="%s">%s</a>' % crumb)
        else:
            html.append("<span>%s</span>" % crumb)
    return '<nav class="page-hero__breadcrumb" aria-label="Fil d’Ariane">%s</nav>' % "".join(html)


def expertise_block(num, anchor, title, eyebrow, lead, text, lists, image=None, caption="", alt="", tags=None, icon_name="compass"):
    list_html = ""
    for heading, items in lists:
        lis = "".join("<li>%s</li>" % item for item in items)
        list_html += '<div class="expertise__list"><h3>%s</h3><ul>%s</ul></div>' % (heading, lis)
    tags_html = ""
    if tags:
        tags_html = '<div class="expertise__tags">%s</div>' % "".join(
            '<span class="tag">%s</span>' % tag for tag in tags
        )
    fig = ""
    if image:
        fig = (
            '<figure class="expertise__figure">%s<figcaption>%s</figcaption></figure>'
            % (picture(image, alt, sizes="(max-width: 900px) 100vw, 55vw"), caption)
        )
    return (
        '<article class="expertise" id="%s"><div class="container"><div class="expertise__grid">'
        '<aside class="expertise__aside"><span class="expertise__num">%s</span>'
        '<p class="eyebrow" style="margin:1rem 0 .4rem">%s</p><h2>%s</h2>'
        '<span class="service-card__icon">%s</span></aside>'
        '<div class="expertise__body"><p class="expertise__lead">%s</p>'
        '<p class="expertise__text">%s</p>'
        '<div class="expertise__lists">%s</div>%s%s</div>'
        "</div></div></article>"
        % (anchor, num, eyebrow, title, icon(icon_name), lead, text, list_html, tags_html, fig)
    )
