# Terra Scape Builders and Design website

Static site for Terra Scape Builders and Design (construction, renovation and property services, South Florida). No build step: plain HTML, CSS and JavaScript, ready for GitHub Pages.

## Structure
- `index.html` landing page, projects, partners, contact card and meeting request form
- `styles.css`, `script.js` styles and the small amount of page logic (project gallery, partner list, form)
- `assets/img/` project photos, `assets/logo/` logo options (SVG, text outlined)
- `logos.html` logo review sheet (excluded from search via robots)
- `robots.txt`, `sitemap.xml`, Open Graph/Twitter tags and schema.org `HomeAndConstructionBusiness` data for search

## Before launch
1. Remove the preview banner block at the top of `index.html` and the logo switcher at the end of `script.js`.
2. Replace every element with class `tbd` (phone, email, address, trade-partner note) with confirmed details, and update `contact.vcf`.
3. Add partner logo files to `assets/partners/` and set their paths in `script.js` once permission is received.
4. Add `email` and `address` (telephone is done) to the JSON-LD block in `index.html`.
5. Hosting: enable GitHub Pages (Settings > Pages > Deploy from branch `main`, root). Pointing terrascapebuilders.com at GitHub Pages is a separate DNS step at GoDaddy, done only when approved.

## Logos
`tools/make_logos.py` regenerates all logo SVGs from open-licensed fonts (Hanken Grotesk, Fraunces, Archivo).
