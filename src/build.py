import re
#!/usr/bin/env python3
"""Builds the Carbon Heading static site into ../site"""
import json, os, html, datetime
from pages import PAGES, BASE, UPDATED, G, ANSWERS
import i18n

ROOT = os.path.join(os.path.dirname(__file__), '..', 'site')
LOGO = ('<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M0 0H33.6L48 14.4V48H0Z" fill="currentColor"/><path class="cn" d="M33.6 0L48 14.4V0Z" fill="#DBE64C"/><path class="lt" d="M13.31 40.74Q11.74 40.74 10.6 40.21Q9.46 39.68 8.7 38.8Q7.94 37.91 7.56 36.81Q7.19 35.71 7.19 34.56V34.14Q7.19 32.92 7.58 31.81Q7.96 30.69 8.74 29.82Q9.51 28.95 10.64 28.43Q11.78 27.91 13.28 27.91Q14.85 27.91 16.09 28.52Q17.32 29.13 18.06 30.21Q18.8 31.29 18.89 32.72H15.91Q15.8 31.8 15.13 31.18Q14.45 30.56 13.28 30.56Q12.27 30.56 11.59 31.05Q10.92 31.53 10.59 32.38Q10.26 33.23 10.26 34.34Q10.26 35.4 10.58 36.26Q10.9 37.12 11.57 37.6Q12.25 38.09 13.31 38.09Q14.1 38.09 14.67 37.8Q15.25 37.52 15.59 37.01Q15.93 36.5 16.02 35.86H19Q18.91 37.32 18.15 38.41Q17.39 39.5 16.14 40.12Q14.9 40.74 13.31 40.74ZM21.01 40.32V24.2H24.08V33.61H23.55Q23.55 31.8 24.01 30.54Q24.48 29.28 25.39 28.62Q26.31 27.96 27.72 27.96H27.86Q29.91 27.96 30.97 29.37Q32.03 30.78 32.03 33.48V40.32H28.96V33.19Q28.96 32.04 28.31 31.38Q27.66 30.72 26.6 30.72Q25.47 30.72 24.78 31.45Q24.08 32.19 24.08 33.39V40.32Z" fill="#F2F3EC"/></svg>')

ORG = {"@type": "ProfessionalService", "@id": BASE + "#org", "name": "Carbon Heading", "url": BASE,
       "logo": BASE + "assets/icon-512.png", "email": "hello@carbonheading.com",
       "description": "EU ETS compliance advisers for aircraft operators and ship owners: threshold checks, monitoring plans and readiness for the 2029 changes.",
       "sameAs": ["https://www.linkedin.com/company/carbon-heading"], "areaServed": "Europe", "address": {"@type": "PostalAddress", "addressCountry": "MT"},
       "knowsAbout": ["EU Emissions Trading System", "EU ETS aviation", "EU ETS maritime", "MRV", "CORSIA", "FuelEU Maritime"]}

MENU = [
  ('Aviation', 'aviation.html', [('Aviation check', 'aviation.html'), ('The 1,000 t threshold', 'eu-ets-1000-tonne-threshold.html'), ('What it will cost from 2029', 'eu-ets-allowance-cost-2029.html'), ('Compliance, step by step', 'eu-ets-business-aviation-compliance.html'), ('The Small Emitters Tool', 'eu-ets-small-emitters-tool.html'), ('Ops platform guides', 'flight-log-export.html')]),
  ('Marine', 'marine.html', [('Marine check', 'marine.html'), ('EU ETS for yachts', 'eu-ets-superyachts.html'), ('Ships under 5,000 GT', 'eu-ets-ships-under-5000-gt.html'), ('Who pays: owner or manager', 'who-pays-eu-ets-for-a-yacht.html'), ('MRV for superyachts', 'superyacht-mrv.html'), ('FuelEU Maritime', 'fueleu-maritime-yachts.html')]),
  ('Services', 'services.html', None),
  ('Resources', 'guides.html', [('Plan', None), ('Readiness planner', 'readiness-planner.html'), ('Readiness checklist (PDF)', 'readiness-checklist.html'), ('Deadlines each year', 'eu-ets-deadlines.html'), ('Learn', None), ('All guides', 'guides.html'), ('Questions and answers', 'questions.html'), ('Law updates', 'updates.html'), ('Who regulates you?', 'competent-authorities.html')]),
  ('About', 'about.html', None),
]
CARET = '<svg class="caret" width="10" height="10" viewBox="0 0 10 10" aria-hidden="true"><path d="M2 3.5 5 6.5 8 3.5" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
def nav(active):
    def cur(h): return ' aria-current="page"' if h == active else ''
    def is_in(h, sub): return h == active or any(x == active for _, x in (sub or []))
    def cols(sub):
        # split a submenu into labelled groups: a (label, None) item starts a new group
        gs, g = [], None
        for n, x in sub:
            if x is None: g = [n, []]; gs.append(g)
            else:
                if g is None: g = ['', []]; gs.append(g)
                g[1].append((n, x))
        return gs
    items = ''
    for t, h, sub in MENU:
        if not sub:
            items += f'<a class="l" href="{h}"{cur(h)}>{t}</a>'
        else:
            on = ' on' if is_in(h, sub) else ''
            gs = cols(sub)
            links = lambda gi: ''.join(f'<a href="{x}"{cur(x)}>{n}</a>' for n, x in gi)
            inner = ('<div class="ddc">' + ''.join(f'<div class="ddg"><p class="ddh">{gl}</p>{links(gi)}</div>' for gl, gi in gs) + '</div>') if len(gs) > 1 else f'<div>{links(gs[0][1])}</div>'
            items += (f'<div class="dd{on}"><a class="l" href="{h}" aria-haspopup="true">{t}{CARET}</a><div class="ddm{" cols" if len(gs) > 1 else ""}">{inner}</div></div>')
    mob = ''
    for t, h, sub in MENU:
        if not sub: mob += f'<a class="mtop" href="{h}"{cur(h)}>{t}</a>'
        else:
            opn = ' open' if is_in(h, sub) else ''
            body = ''
            for gl, gi in cols(sub):
                if gl: body += f'<p class="mgh">{gl}</p>'
                body += ''.join(f'<a class="sub" href="{x}"{cur(x)}>{n}</a>' for n, x in gi)
            mob += f'<details class="mg"{opn}><summary>{t}</summary><div class="mgb">{body}</div></details>'
    return (f'<a class="skip" href="#main">Skip to content</a><header class="top"><div class="wrap">'
            f'<a class="logo" href="index.html" aria-label="Carbon Heading home">{LOGO}carbon heading</a><nav class="mainnav" aria-label="Main">{items}</nav>'
            f'<a class="btn go" href="contact.html?service=check">Book a free check</a>'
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
            f'<a class="logo" href="{pre}{S["home"][L]}" aria-label="Carbon Heading">{LOGO}carbon heading</a>{links}<a class="btn go" href="{pre}contact.html?service=check">{t["cta"]}</a></div></header>')

def footer_i18n(p):
    L, t, pre, S = p['lang'], i18n.T[p['lang']], '../', i18n.SLUG
    langs = ''.join(f'<li><a href="{pre}{S["home"][k]}" hreflang="{k}" lang="{k}"{" aria-current=\"page\"" if k == L else ""}>{n}</a></li>' for k, n in i18n.NAMES.items())
    return f'''<footer><div class="wrap"><div class="g">
<div><a class="logo" href="{pre}{S["home"][L]}">{LOGO}carbon heading</a><p>{t["foot_blurb"]}</p></div>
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
<div class="fb"><a class="logo" href="index.html">{LOGO}carbon heading</a><p>Independent EU ETS advisers for business aviation, yachts and smaller ships. Based in Malta, working across Europe.</p><p>Our calculators run in your browser. Your logs are never uploaded or stored.</p></div>
<div><h3>Aviation</h3><ul><li><a href="aviation.html">Aviation check</a></li><li><a href="eu-ets-1000-tonne-threshold.html">The 1,000 t threshold</a></li><li><a href="eu-ets-business-aviation-compliance.html">Compliance, step by step</a></li><li><a href="flight-log-export.html">Ops platform guides</a></li></ul></div>
<div><h3>Marine <span title="The Plimsoll mark: the sea's original line you must not cross." >{PLIMSOLL}</span></h3><ul><li><a href="marine.html">Marine check</a></li><li><a href="eu-ets-superyachts.html">EU ETS for yachts</a></li><li><a href="eu-ets-ships-under-5000-gt.html">Ships under 5,000 GT</a></li><li><a href="superyacht-mrv.html">MRV for superyachts</a></li></ul></div>
<div><h3>Resources</h3><ul><li><a href="readiness-planner.html">Readiness planner</a></li><li><a href="readiness-checklist.html">Readiness checklist (PDF)</a></li><li><a href="eu-ets-deadlines.html">Deadlines each year</a></li><li><a href="questions.html">Questions and answers</a></li><li><a href="updates.html">Law updates</a></li></ul></div>
<div><h3>Company</h3><ul><li><a href="services.html">Services and prices</a></li><li><a href="about.html">About</a></li><li><a href="partners.html">For partners</a></li><li><a href="contact.html">Contact</a></li><li><a href="methodology.html">How the calculators work</a></li></ul></div>
</div><div class="bottom"><span>© {datetime.date.today().year} Carbon Heading. Screening estimates, not legal advice.</span><span class="fl"><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a><a href="methodology.html">Methodology</a></span><span class="fl"><a class="li" href="https://www.linkedin.com/company/carbon-heading" rel="noopener" target="_blank" aria-label="Carbon Heading on LinkedIn" title="LinkedIn"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M20.45 20.45h-3.56v-5.57c0-1.33-.03-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.34V9h3.42v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z"/></svg></a><a href="it/index.html" hreflang="it" lang="it">Italiano</a><a href="fr/index.html" hreflang="fr" lang="fr">Français</a><a href="de/index.html" hreflang="de" lang="de">Deutsch</a></span></div></div></footer>'''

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
<meta name="theme-color" content="#F2F3EC" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0B2B26" media="(prefers-color-scheme: dark)">
<meta property="og:site_name" content="Carbon Heading">
<meta property="og:type" content="{p.get('ogtype','website')}">
<meta property="og:title" content="{html.escape(html.unescape(p.get('og', p['title'])))}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}assets/{og_image(p['file'])}?v=5">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{i18n.T[L]["locale"] if L != 'en' else 'en_GB'}">
{alternates(p['file'])}
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico?v=3" sizes="48x48">
<link rel="icon" href="{pre}assets/favicon.svg?v=3" type="image/svg+xml">
<link rel="icon" href="{pre}assets/icon-192.png?v=3" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="{pre}assets/apple-touch-icon.png?v=3">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="{pre}assets/fonts/sora-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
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
    # favicon.svg is a hand-made file in assets (adapts to dark browser tabs)
    print('built', len(PAGES), 'pages')

if __name__ == '__main__':
    main()
