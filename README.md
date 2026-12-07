# CYL Group Partners — Site officiel

Site vitrine statique de **CYL Group Partners**, cabinet de conseil, recrutement,
formation et événementiel dédié aux hôtels, restaurants et entreprises.

Ouagadougou · Burkina Faso — +226 74 90 05 15 / +226 72 85 24 30

## Pages

| Page | Fichier | Contenu |
| --- | --- | --- |
| Accueil | `index.html` | Positionnement, expertises, univers, témoignages de méthode |
| Expertises | `expertises.html` | Audit, recrutement, formation, voyages, restauration, qualité |
| Événements | `evenements.html` | Mariages, team building, séminaires et réceptions |
| Formation | `formation.html` | Savoir-vivre, service, art de la table, hygiène |
| Le Groupe | `a-propos.html` | Histoire, conviction, méthode, implantations |
| Contact | `contact.html` | Coordonnées, formulaire WhatsApp, accès |

## Technique

- HTML, CSS et JavaScript natifs — aucun framework, aucune dépendance au chargement.
- Polices **Cormorant Garamond** et **Manrope** auto-hébergées (`assets/fonts`).
- Images déclinées en **AVIF / WebP** avec dimensions explicites (`assets/images`).
- Formulaire de contact sans back-end : composition d'un message WhatsApp.
- Accessibilité : contrastes AA, navigation clavier, `prefers-reduced-motion`.

## Génération

Les pages sont produites par les modules Python de `_build/` :

```bash
python _build/build.py
```

La sortie (`*.html`, `sitemap.xml`, `robots.txt`, `manifest.webmanifest`) est écrite
à la racine du dépôt, publiée via GitHub Pages.

## Déploiement

https://phelobig.github.io/cyl-group-partners/
