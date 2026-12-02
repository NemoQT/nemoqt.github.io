# nemoqt.github.io

Source of the portfolio of Diego Jimenez Hueso, live at **https://nemoqt.github.io**.

It is a static site, served by GitHub Pages. It uses no frameworks, web fonts, trackers or analytics, and has no runtime JavaScript.

## Structure

| Path | What it is |
|---|---|
| `_src/layout.html` | The shared page frame: head, header and footer |
| `_src/pages/` | Page bodies. Each starts with `title`, `description` and `path` lines, then `---`. |
| `_src/diagrams/` | Inline SVG diagrams, included with `<!--#svg name -->` |
| `assets/css/site.css` | All styles: light and dark themes, responsive layout |
| `assets/img/` | Screenshots and images. Every image is a real capture or an original drawing. |
| `build.py` | Builds the site (Python 3, standard library only) |
| `index.html`, `work/*/index.html`, `404.html` | Generated output. Edit `_src/` instead. |

## Update the site

```bash
python build.py         # rebuild every page from _src/
python -m http.server   # preview at http://localhost:8000
```

Commit `_src/` and the generated files together. GitHub Pages publishes the `main` branch automatically.

### Add a project

1. Create `_src/pages/work/<name>.html` with a header block:
   ```text
   title: <Project> — Diego Jimenez Hueso
   description: <one sentence>
   path: /work/<name>/
   ---
   ```
   Copy the structure of an existing case study: problem, role, approach, how AI was used, what was built, verified results, screenshots, lessons, links.
2. Add a card to the "Selected work" grid in `_src/pages/index.html`, and add the URL to `sitemap.xml`.
3. Put images in `assets/img/`. Strip their metadata first:
   ```bash
   ffmpeg -i in.png -map_metadata -1 -q:v 3 out.jpg
   ```
   Check every screenshot for names, emails, phone numbers, browser tabs and file paths before committing it.
4. Run `python build.py`.

### Update a figure

Every figure on the site carries a date. When you change a number, change its date too, and keep the definition next to it. For example: prospects are potential customers, not sales.

## License

The code (`build.py`, CSS, layout) is MIT-licensed. The text, screenshots and diagrams are © 2026 Diego Jimenez Hueso, all rights reserved.
