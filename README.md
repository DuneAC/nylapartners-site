# NYLA PARTNERS website

Static site served by GitHub Pages from the `docs/` folder.

## Layout

- `docs/` - the published site: four HTML pages, `style.css`, `logo.jpg`.
- `build.py` - writes the four HTML pages into `docs/`. All page text lives here.
- `serve.py` - local preview at http://localhost:8765/ with caching off.

## Change the site

1. Text or page structure: edit `build.py`, then run `python3 build.py`.
2. Look and layout: edit `docs/style.css`. After a style change, raise the number in
   `style.css?v=` in `build.py` and rebuild, so browsers fetch the new file.
3. Preview with `python3 serve.py`.
4. Commit and push to `main`. GitHub Pages republishes within a few minutes.

## Layout rules worth knowing

- On screens wider than 640px every page is exactly one window tall. Sizes scale with the
  window height (`vh`) inside the `@media (min-width: 641px)` block at the end of `style.css`.
- Ethos bullet text is sized from the tile width so each bullet fits on one line where the
  window allows. Longer bullets need a smaller divisor in that `font-size` rule.
- Tiles put both faces in one grid cell, so a tile is as tall as its longer face and the
  page height does not change when a tile opens. The navy face slides up over the front.
