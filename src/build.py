import re
#!/usr/bin/env python3
"""Builds the Carbon Heading static site into ../site"""
import json, os, html, datetime
from pages import PAGES, BASE, UPDATED, G, ANSWERS
import i18n

ROOT = os.path.join(os.path.dirname(__file__), '..', 'site')
LOGO = ('<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M10 0H35L48 13V38A10 10 0 0 1 38 48H10A10 10 0 0 1 0 38V10A10 10 0 0 1 10 0Z" fill="currentColor"/>'
        '<path class="lt" d="M17.09 33.26Q15.00 33.26 13.50 32.37Q12.00 31.47 11.19 29.89Q10.39 28.31 10.39 26.23Q10.39 24.13 11.20 22.55Q12.01 20.96 13.51 20.07Q15.02 19.18 17.09 19.18Q18.87 19.18 20.21 19.82Q21.55 20.47 22.33 21.64Q23.11 22.81 23.18 24.40H19.62Q19.52 23.72 19.20 23.20Q18.88 22.69 18.36 22.41Q17.84 22.13 17.14 22.13Q16.26 22.13 15.61 22.60Q14.95 23.07 14.59 23.98Q14.23 24.89 14.23 26.18Q14.23 27.48 14.59 28.41Q14.95 29.33 15.61 29.82Q16.26 30.31 17.14 30.31Q18.12 30.31 18.79 29.69Q19.46 29.08 19.62 27.99H23.18Q23.10 29.55 22.34 30.74Q21.58 31.93 20.25 32.60Q18.92 33.26 17.09 33.26Z M27.19 25.11V33.0H23.42V14.81H27.07V21.78H27.24Q27.70 20.57 28.73 19.87Q29.77 19.18 31.32 19.18Q32.73 19.18 33.79 19.79Q34.86 20.41 35.45 21.56Q36.04 22.70 36.04 24.32V33.0H32.26V24.99Q32.26 23.73 31.61 23.02Q30.97 22.31 29.81 22.31Q29.03 22.31 28.45 22.65Q27.86 22.99 27.53 23.61Q27.19 24.23 27.19 25.11Z" fill="#F6F6F7"/></svg>')

ORG = {"@type": "ProfessionalService", "@id": BASE + "#org", "name": "Carbon Heading", "url": BASE,
       "logo": BASE + "assets/icon-512.png", "email": "hello@carbonheading.com",
       "description": "EU ETS compliance advisers for aircraft operators and ship owners: threshold checks, monitoring plans and readiness for the 2029 changes.",
       "sameAs": ["https://www.linkedin.com/company/carbon-heading"], "areaServed": "Europe", "address": {"@type": "PostalAddress", "addressCountry": "MT"},
       "knowsAbout": ["EU Emissions Trading System", "EU ETS aviation", "EU ETS maritime", "MRV", "CORSIA", "FuelEU Maritime"]}

MENU = [
  ('Aviation', 'aviation.html', [('Aviation threshold check', 'aviation.html'), ('The 1,000 t threshold', 'eu-ets-1000-tonne-threshold.html'), ('Compliance, step by step', 'eu-ets-business-aviation-compliance.html'), ('The Small Emitters Tool', 'eu-ets-small-emitters-tool.html'), ('Ops platform guides', 'flight-log-export.html')]),
  ('Marine', 'marine.html', [('Marine ETS check', 'marine.html'), ('EU ETS for yachts', 'eu-ets-superyachts.html'), ('Ships under 5,000 GT', 'eu-ets-ships-under-5000-gt.html'), ('MRV for superyachts', 'superyacht-mrv.html'), ('FuelEU Maritime and yachts', 'fueleu-maritime-yachts.html')]),
  ('Services', 'services.html', None),
  ('Resources', 'guides.html', [('Readiness planner', 'readiness-planner.html'), ('2029 readiness checklist', 'readiness-checklist.html'), ('All guides', 'guides.html'), ('Questions and answers', 'questions.html'), ('Law updates', 'updates.html'), ('Who regulates you?', 'competent-authorities.html'), ('How the calculators work', 'methodology.html')]),
  ('About', 'about.html', None),
]
CARET = '<svg class="caret" width="10" height="10" viewBox="0 0 10 10" aria-hidden="true"><path d="M2 3.5 5 6.5 8 3.5" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
def nav(active):
    def cur(h): return ' aria-current="page"' if h == active else ''
    def is_in(h, sub): return h == active or any(x == active for _, x in (sub or []))
    items = ''
    for t, h, sub in MENU:
        if not sub:
            items += f'<a class="l" href="{h}"{cur(h)}>{t}</a>'
        else:
            on = ' on' if is_in(h, sub) else ''
            items += (f'<div class="dd{on}"><a class="l" href="{h}" aria-haspopup="true">{t}{CARET}</a><div class="ddm"><div>'
                      + ''.join(f'<a href="{x}"{cur(x)}>{n}</a>' for n, x in sub) + '</div></div></div>')
    mob = ''
    for t, h, sub in MENU:
        if not sub: mob += f'<a href="{h}"{cur(h)}>{t}</a>'
        else: mob += f'<p class="mh">{t}</p>' + ''.join(f'<a class="sub" href="{x}"{cur(x)}>{n}</a>' for n, x in sub)
    return (f'<a class="skip" href="#main">Skip to content</a><header class="top"><div class="wrap">'
            f'<a class="logo" href="index.html" aria-label="Carbon Heading home">{LOGO}Carbon Heading</a><nav class="mainnav" aria-label="Main">{items}</nav>'
            f'<a class="btn go" href="contact.html?service=check">Free threshold check</a>'
            f'<button class="menu" type="button" aria-expanded="false" aria-controls="mnav">Menu</button></div>'
            f'<nav class="mnav" id="mnav" aria-label="Menu"><div class="wrap">{mob}'
            '<a class="btn go" href="contact.html?service=check">Book a free threshold check</a></div></nav></header>')

def nav_i18n(p):
    L, t, pre = p['lang'], i18n.T[p['lang']], '../'
    S = i18n.SLUG
    en = next((g['en'] for g in i18n.ALTS if g.get(L) == p['file']), 'index.html')
    links = (f'<a class="l" href="{pre}{S["threshold"][L]}">{t["nav_threshold"]}</a><a class="l" href="{pre}{S["yachts"][L]}">{t["nav_yachts"]}</a>'
             f'<a class="l opt" href="{pre}{en}" hreflang="en" lang="en">{t["english"]}</a>')
    return (f'<a class="skip" href="#main">Skip to content</a><header class="top"><div class="wrap">'
            f'<a class="logo" href="{pre}{S["home"][L]}" aria-label="Carbon Heading">{LOGO}Carbon Heading</a>{links}<a class="btn go" href="{pre}contact.html?service=check">{t["cta"]}</a></div></header>')

def footer_i18n(p):
    L, t, pre, S = p['lang'], i18n.T[p['lang']], '../', i18n.SLUG
    langs = ''.join(f'<li><a href="{pre}{S["home"][k]}" hreflang="{k}" lang="{k}"{" aria-current=\"page\"" if k == L else ""}>{n}</a></li>' for k, n in i18n.NAMES.items())
    return f'''<footer><div class="wrap"><div class="g">
<div><a class="logo" href="{pre}{S["home"][L]}">{LOGO}Carbon Heading</a><p>{t["foot_blurb"]}</p></div>
<div><h3>{t["foot_guides"]}</h3><ul><li><a href="{pre}{S["threshold"][L]}">{t["nav_threshold"]}</a></li><li><a href="{pre}{S["yachts"][L]}">{t["nav_yachts"]}</a></li></ul></div>
<div><h3>{t["foot_site"]}</h3><ul><li><a href="{pre}aviation.html">{t["foot_calc_air"]}</a></li><li><a href="{pre}marine.html">{t["foot_calc_sea"]}</a></li><li><a href="{pre}services.html">{t["foot_services"]}</a></li><li><a href="{pre}contact.html">{t["foot_contact"]}</a></li><li><a href="{pre}privacy.html">{t["foot_privacy"]}</a></li></ul></div>
<div><h3>{t["lang_h"]}</h3><ul>{langs}</ul></div>
</div><div class="bottom"><span>© {datetime.date.today().year} Carbon Heading · {t["foot_legal"]}</span></div></div></footer>'''

def alternates(file):
    for g in i18n.ALTS:
        if file in g.values():
            tags = ''.join(f'<link rel="alternate" hreflang="{k}" href="{BASE}{"" if f == "index.html" else f}">' for k, f in g.items())
            return tags + f'<link rel="alternate" hreflang="x-default" href="{BASE}{"" if g["en"] == "index.html" else g["en"]}">'
    return ''

def mbar(file):
    if file == 'contact.html': return ''
    check = 'aviation.html#check' if file not in ('marine.html',) else 'marine.html#check'
    if file in ('aviation.html', 'marine.html'): check = '#check'
    if file == 'index.html': check = '#quick'
    if file in ('services.html', 'contact.html'): check = 'services.html#chooser' if file == 'contact.html' else '#chooser'
    return f'<div class="mbar noprint"><a class="btn go" href="{check}">Run the check</a><a class="btn line" href="services.html">Services</a></div>'



PLIMSOLL = '<svg class="plimsoll" width="18" height="18" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="7" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M1 10h18" stroke="currentColor" stroke-width="1.6"/></svg>'
FOOTER = f'''<footer><div class="wrap"><div class="g">
<div class="fb"><a class="logo" href="index.html">{LOGO}Carbon Heading</a><p>Independent EU ETS advisers for business aviation, yachts and smaller ships. Based in Malta, working across Europe.</p><p>Our calculators run in your browser. Your logs are never uploaded or stored.</p><p><a class="btn go" href="contact.html?service=check">Book a free threshold check</a></p><p class="social"><a href="https://www.linkedin.com/company/carbon-heading" rel="noopener" target="_blank"><svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M20.45 20.45h-3.56v-5.57c0-1.33-.03-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.34V9h3.42v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z"/></svg>Follow us on LinkedIn</a></p></div>
<div><h3>Aviation</h3><ul><li><a href="aviation.html">Aviation threshold check</a></li><li><a href="eu-ets-1000-tonne-threshold.html">The 1,000 t threshold</a></li><li><a href="eu-ets-business-aviation-compliance.html">Compliance, step by step</a></li><li><a href="flight-log-export.html">Ops platform guides</a></li></ul></div>
<div><h3>Marine <span title="The Plimsoll mark: the sea's original line you must not cross." >{PLIMSOLL}</span></h3><ul><li><a href="marine.html">Marine ETS check</a></li><li><a href="eu-ets-superyachts.html">EU ETS for yachts</a></li><li><a href="eu-ets-ships-under-5000-gt.html">Ships under 5,000 GT</a></li><li><a href="superyacht-mrv.html">MRV for superyachts</a></li></ul></div>
<div><h3>Resources</h3><ul><li><a href="readiness-planner.html">Readiness planner</a></li><li><a href="readiness-checklist.html">2029 readiness checklist</a></li><li><a href="questions.html">Questions and answers</a></li><li><a href="updates.html">Law updates</a></li></ul></div>
<div><h3>Company</h3><ul><li><a href="services.html">Services and prices</a></li><li><a href="about.html">About</a></li><li><a href="partners.html">For partners</a></li><li><a href="contact.html">Contact</a></li></ul></div>
</div><div class="bottom"><span>© {datetime.date.today().year} Carbon Heading. Screening estimates, not legal advice.</span><span class="fl"><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a><a href="methodology.html">Methodology</a></span><span class="fl"><a href="it/index.html" hreflang="it" lang="it">Italiano</a><a href="fr/index.html" hreflang="fr" lang="fr">Français</a><a href="de/index.html" hreflang="de" lang="de">Deutsch</a></span></div></div></footer>'''

# Link preview image by sector: marine pages get the yacht map, aviation pages the flight map, the rest the general card.
MARINE = {i18n.SLUG['yachts'][k] for k in i18n.LANGS} | {'marine.html'} | {h for s, h, *_ in G if s == 'Marine'} | {f'{a[0]}.html' for a in ANSWERS if a[1] == 'Marine'}
AVIATION = {i18n.SLUG['threshold'][k] for k in i18n.LANGS} | {'aviation.html'} | {h for s, h, *_ in G if s == 'Aviation'} | {f'{a[0]}.html' for a in ANSWERS if a[1] == 'Aviation'}
def og_image(f):
    return 'og-marine.png' if f in MARINE else 'og-aviation.png' if f in AVIATION else 'og.png'

def page(p):
    url = BASE + ('' if p['file'] == 'index.html' else p['file'])
    L = p.get('lang', 'en'); pre = '../' if '/' in p['file'] else ''
    graph = [ORG] + json.loads(html.unescape(json.dumps(p.get('ld', []))))
    if p.get('crumbs'):
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + ('' if h == 'index.html' else h)} for i, (n, h) in enumerate(p['crumbs'])]})
    if p.get('faq'):
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": html.unescape(a)}} for q, a in p['faq']]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=None).replace('</', '<\\/')
    robots = '<meta name="robots" content="noindex">' if p.get('noindex') else '<meta name="robots" content="index,follow,max-image-preview:large">'
    scripts = ''.join(f'<script src="assets/{s}" defer></script>' for s in p.get('scripts', []))
    t = html.escape(html.unescape(p['title'])); d = html.escape(html.unescape(p['desc']))
    return f'''<!DOCTYPE html>
<html lang="{L if L != 'en' else 'en-GB'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{url}">
{robots}
<meta name="theme-color" content="#F6F6F7" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#021932" media="(prefers-color-scheme: dark)">
<meta property="og:site_name" content="Carbon Heading">
<meta property="og:type" content="{p.get('ogtype','website')}">
<meta property="og:title" content="{html.escape(html.unescape(p.get('og', p['title'])))}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}assets/{og_image(p['file'])}?v=4">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{i18n.T[L]["locale"] if L != 'en' else 'en_GB'}">
{alternates(p['file'])}
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="{pre}assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{pre}assets/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="{pre}assets/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="{pre}assets/fonts/inter-tight-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{pre}assets/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}assets/site.css">
<script src="{pre}assets/site.js"></script>
{scripts}
<script type="application/ld+json">{ld}</script>
{'<base target="_blank">' if p.get('bare') else ''}
</head>
<body{' class="bare"' if p.get('bare') else ''}>
{'' if p.get('bare') else nav_i18n(p) if L != 'en' else nav(p['file'])}
<main id="main">
{p['body']}
</main>
{'' if p.get('bare') else footer_i18n(p) if L != 'en' else FOOTER}
{'' if L != 'en' or p.get('bare') else mbar(p['file'])}
</body>
</html>
'''

import hashlib
_H = {}
def _ver(name):
    if name not in _H:
        fp = os.path.join(ROOT, 'assets', name)
        _H[name] = hashlib.sha1(open(fp, 'rb').read()).hexdigest()[:8] if os.path.exists(fp) else None
    return _H[name]
def bust(html):
    # Adds ?v=<content hash> to our CSS and JS so browsers never mix a new page with an old stylesheet
    def r(m):
        v = _ver(m.group(2))
        return m.group(0) if not v else f'{m.group(1)}{m.group(2)}?v={v}"'
    return re.sub(r'((?:src|href)="[^"]*assets/)([\w.-]+\.(?:css|js))"', r, html)

def main():
    for p in PAGES:
        os.makedirs(os.path.dirname(os.path.join(ROOT, p['file'])), exist_ok=True)
        with open(os.path.join(ROOT, p['file']), 'w') as f:
            f.write(bust(page(p)))
    # The dashboard page is hand-written: version its CSS and JS links too
    ap = os.path.join(ROOT, 'admin.html')
    if os.path.exists(ap):
        h = re.sub(r'(assets/[\w.-]+\.(?:css|js))\?v=\w+"', r'\1"', open(ap).read())
        open(ap, 'w').write(bust(h))
    urls = [p for p in PAGES if not p.get('noindex')]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
        f'  <url><loc>{BASE}{"" if p["file"] == "index.html" else p["file"]}</loc><lastmod>{UPDATED}</lastmod><priority>{p.get("prio","0.7")}</priority></url>\n' for p in urls) + '</urlset>\n'
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(sm)
    open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
    fav = LOGO.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"').replace('currentColor', '#021932').replace(' class="lt"', '')
    open(os.path.join(ROOT, 'assets', 'favicon.svg'), 'w').write(fav)
    print('built', len(PAGES), 'pages')

if __name__ == '__main__':
    main()
