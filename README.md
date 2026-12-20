# Carbon Heading

EU ETS readiness advisory for aircraft operators and ship owners: carbonheading.com.

- `site/`: the finished static website. Upload this folder to any static host (Cloudflare Pages, Netlify, GitHub Pages). See `site/README.md` for launch steps and the brand.
- `src/`: page text, build script and tests. `python3 src/build.py` builds pages with .html links (for local preview); `python3 src/clean_urls.py <built folder> site` writes the deployed copy with clean addresses (/aviation, not /aviation.html). Tests: `python3 src/test_site.py`, `node src/test_aviation.js`, `node src/test_marine.js`.
- `api/contact.js`: the contact form endpoint. It emails enquiries through Resend and needs `RESEND_API_KEY` set in Vercel.
- `vercel.json`: serves `site/` with clean addresses; old .html links redirect permanently.

The calculators run entirely in the visitor's browser. No flight or voyage log is ever uploaded.
