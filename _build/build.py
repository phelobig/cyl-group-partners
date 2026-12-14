# -*- coding: utf-8 -*-
"""Génère le site statique CYL Group Partners."""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import page_apropos
import page_contact
import page_evenements
import page_expertises
import page_formation
import page_home
import page_service

SITE = "https://phelobig.github.io/cyl-group-partners/"

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" fill="#061a3a"/>
  <rect x="5" y="5" width="54" height="54" fill="none" stroke="#f0a800" stroke-width="1.4"/>
  <path d="M32 11 52 32 32 52 12 32Z" fill="none" stroke="#f0a800" stroke-width="0.8" opacity="0.5"/>
  <text x="32" y="43" text-anchor="middle" font-family="Georgia, 'Times New Roman', serif"
        font-size="34" fill="#f6b91e">C</text>
</svg>
"""

MANIFEST = """{
  "name": "CYL Group Partners",
  "short_name": "CYL Group",
  "description": "Conseil, recrutement, formation, événementiel et qualité pour l'hôtellerie et les entreprises.",
  "lang": "fr",
  "start_url": "./index.html",
  "scope": "./",
  "display": "standalone",
  "background_color": "#faf6ec",
  "theme_color": "#061a3a",
  "icons": [
    { "src": "assets/images/icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "assets/images/icon-512.png", "sizes": "512x512", "type": "image/png" },
    { "src": "assets/images/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable" }
  ]
}
"""

PAGES = [
    ("index.html", "1.0", "2026-12-14"),
    ("expertises.html", "0.9", "2026-12-14"),
    ("expertise-audit-conseil.html", "0.8", "2026-12-14"),
    ("expertise-recrutement-placement.html", "0.8", "2026-12-14"),
    ("formation.html", "0.9", "2026-12-14"),
    ("evenements.html", "0.9", "2026-12-14"),
    ("expertise-voyages-tourisme.html", "0.8", "2026-12-14"),
    ("expertise-restauration-qualite.html", "0.8", "2026-12-14"),
    ("a-propos.html", "0.7", "2026-12-14"),
    ("contact.html", "0.8", "2026-12-14"),
]


def write(name, content):
    path = os.path.join(ROOT, name)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(content)
    print("wrote", name, len(content), "chars")


def build_sitemap():
    entries = "".join(
        "  <url>\n"
        "    <loc>%s%s</loc>\n"
        "    <lastmod>%s</lastmod>\n"
        "    <changefreq>monthly</changefreq>\n"
        "    <priority>%s</priority>\n"
        "  </url>\n" % (SITE, slug, lastmod, priority)
        for slug, priority, lastmod in PAGES
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + entries
        + "</urlset>\n"
    )


def build_404():
    from common import arrow, icon, layout

    content = (
        '<div class="error-page"><div>'
        '<p class="error-page__code" aria-hidden="true">404</p>'
        "<h1>Cette page s'est égarée.</h1>"
        "<p>Le lien que vous avez suivi n'existe plus, ou l'adresse comporte une petite "
        "erreur. Revenons ensemble à l'essentiel.</p>"
        '<div style="display:flex;flex-wrap:wrap;gap:.8rem;justify-content:center;">'
        '<a class="btn btn--gold" href="index.html">Retour à l\'accueil ' + arrow() + "</a>"
        '<a class="btn btn--ghost" href="contact.html">Nous contacter</a>'
        "</div></div></div>"
    )
    return layout(
        "",
        "Page introuvable — CYL Group Partners",
        "La page que vous cherchez n'existe pas ou a été déplacée.",
        content,
        solid=True,
        slug="404.html",
    )


def main():
    write("index.html", page_home.render())
    write("expertises.html", page_expertises.render())
    write("expertise-audit-conseil.html", page_service.render("audit-conseil"))
    write(
        "expertise-recrutement-placement.html",
        page_service.render("recrutement-placement"),
    )
    write("evenements.html", page_evenements.render())
    write("formation.html", page_formation.render())
    write(
        "expertise-voyages-tourisme.html",
        page_service.render("voyages-tourisme"),
    )
    write(
        "expertise-restauration-qualite.html",
        page_service.render("restauration-qualite"),
    )
    write("a-propos.html", page_apropos.render())
    write("contact.html", page_contact.render())
    write("404.html", build_404())
    write("sitemap.xml", build_sitemap())
    write(
        "robots.txt",
        "User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % SITE,
    )
    write("manifest.webmanifest", MANIFEST)
    write("assets/images/favicon.svg", FAVICON)
    write(".nojekyll", "")


if __name__ == "__main__":
    main()
