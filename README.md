# ROCK Technical Consulting

Website for ROCK Technical Consulting — Jodi Rock's residential drafting and
technical consulting practice, serving Vancouver and the Sunshine Coast, BC.

It is a single static page: no build step, no dependencies.

## Files

| Path | What it is |
|---|---|
| `index.html` | The page: hero, about, background, services, process and service area, contact form |
| `styles.css` | All styling, including the mobile menu drawer and the wide-screen section rail |
| `script.js` | Contact form handling and navigation behaviour |
| `images/` | Portrait photo and the line drawings used as imagery |
| `tools/generate_drawings.py` | Script that generates the SVG drawings in `images/` |

## Viewing it locally

Open `index.html` in a browser, or serve the folder:

```sh
python3 -m http.server 8080
```

then visit <http://localhost:8080>.

## Contact form

The form has no backend yet. Two settings at the top of `script.js` control it:

- `CONTACT_EMAIL` — currently a placeholder (`hello@example.com`). With no
  endpoint set, submitting the form opens the visitor's email program
  addressed to this.
- `FORM_ENDPOINT` — set this to the URL of a form-to-email service that accepts
  a JSON POST (Formspree, Web3Forms or similar) to have messages sent directly.

## Regenerating the drawings

The drawings are decorative illustrations, not project drawings. To change
them, edit the generator and run:

```sh
python3 tools/generate_drawings.py images
```

## Hosting

The site is set up for GitHub Pages, served from the root of the `main` branch
(Settings → Pages → Deploy from a branch → `main`, `/ (root)`). Once that is
enabled, every push to `main` republishes the site. The empty `.nojekyll` file
tells GitHub to serve the files as they are.

## Before launch

- Replace the placeholder contact email.
- Confirm the business name used throughout the page.
