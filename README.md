# sanmuhansingh.me

My portfolio. Plain HTML, CSS and JavaScript with no build step, hosted on GitHub Pages.

- `index.html`: the current site
- `assets/`: fonts and the Matter.js physics library, with their licences
- `versions/`: earlier versions, each in its own folder
- `CNAME`: the custom domain. Don't delete it.

Run it locally with `python3 -m http.server`, then open http://localhost:8000.

## Archiving a version before an overhaul

1. Create `versions/3/` (use the next number). Copy in `index.html`, `assets/`
   and a 640 x 400 screenshot named `thumb.webp`.
2. In that copy, add `<meta name="robots" content="noindex">` to the head and
   `<script src="../bar.js"></script>` just before `</body>`. Remove the
   canonical link and the `versions/list.js` script line.
3. Add one line to the end of `versions/list.js`.
4. Keep the `versions/list.js` script and the "Past lives" block in the new site.
