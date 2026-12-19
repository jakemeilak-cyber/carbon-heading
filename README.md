# Carbon Heading

EU ETS readiness advisory for aircraft operators and ship owners: carbonheading.com.

- `site/`: the finished static website. Upload this folder to any static host (Cloudflare Pages, Netlify, GitHub Pages). See `site/README.md` for launch steps and the brand.
- `src/`: page text, build script and tests. Rebuild with `python3 src/build.py`; test with `python3 src/test_site.py`, `node src/test_aviation.js` and `node src/test_marine.js`.

The calculators run entirely in the visitor's browser. No flight or voyage log is ever uploaded.
