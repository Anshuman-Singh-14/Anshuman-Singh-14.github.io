# sanmuhansingh.me

My portfolio. Plain HTML, CSS and JavaScript with no build step, hosted on GitHub Pages.

- `index.html`: the whole site, with its fonts and physics library built in
- `resume/`: dated résumé PDFs
- `versions/`: earlier versions of the site
- `CNAME`: the custom domain. Don't delete it.

## Updating the résumé

Add the new PDF to `resume/`, then change the file name and date in `index.html`
(search for `resume/`; it appears twice).

## Projects and certificates

- Each project is an `<article class="proj">` in `index.html`. Its recording (`.mp4`, muted, about
  960 x 640) and its first picture (`.webp`) are in `assets/projects/`.
- To add a certificate, follow the comment above the list in the Certificates section.

## Contribution graph

`.github/workflows/contributions.yml` saves the public GitHub calendar to the `data` branch once a day,
and the page reads it from there. If that fails, it shows the copy in `assets/contributions.json`.

## Archiving a version before an overhaul

1. Copy the current `index.html` to `versions/5/index.html` (use the next number),
   with a 640 x 400 screenshot beside it named `thumb.webp`.
2. In that copy, add `<meta name="robots" content="noindex">` to the head, add
   `<script src="../bar.js"></script>` just before `</body>`, change `resume/` and `assets/`
   links to start with `../../`, and remove the canonical link and the `versions/list.js` script line.
3. Add one line to the end of `versions/list.js`.

## Credits

TeX Gyre Heros, GUST Font License. Matter.js, MIT License.
