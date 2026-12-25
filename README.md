# Atlas HVAC website

Static site for Atlas HVAC LLC, Vermont. The pages in this folder are the built site and can be served as they are.

- `src/build.py` writes the pages. It expects the site folder beside it as `site/`, so to rebuild, copy this folder's pages, `img/`, `fonts/`, `site.css` and `site.js` into `src/site/` and run `python3 src/build.py`.
- `src/gen_pmap.py` places the towns on the painted map.
- `vercel.json` asks search engines not to index the demo. Remove it at launch.

The quote form does not send anywhere yet.
