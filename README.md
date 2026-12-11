# How To | إزاي تعمل

A bilingual (Arabic + English) website of simple, practical how-to guides for the ordinary person — how to fix things at home, how things work, and how to handle everyday situations. No complications, just clear steps.

Live site: https://hishamrmadaneg.github.io/how-to/

Owner: Hisham Ramadan — https://hisham.heshamrabea.com

## How the site is built

The site is **data-driven** so it can grow to 1000+ guides:

- `data/guides.json` — one object per guide: `slug`, `titleAr`, `titleEn`, `introAr`, `introEn`, `stepsAr`, `stepsEn`, `tipsAr`, `tipsEn`, `warningAr` (or `null`), `warningEn` (or `null`), `image` (filename under `assets/images/`).
- `build.py` — plain Python (no dependencies). It reads `data/guides.json` and renders every page from templates: `index.html`, `en/index.html`, `guides/ar/<slug>.html`, `guides/en/<slug>.html`.
- `assets/style.css` — one shared stylesheet.
- `assets/images/` — one real photo per guide.
- `data/topics-backlog.md` — more everyday guide ideas for future batches.

## How to add a guide

1. Add one object to `data/guides.json` (same fields as the others).
2. Add its photo to `assets/images/<slug>.jpg` (or run `python3 tools/fetch_images.py` to fetch images for guides missing one).
3. Run `python3 build.py`.
4. Commit and push — GitHub Pages serves the site.

## License

Content © Hisham Ramadan. Free to read and share with attribution.
