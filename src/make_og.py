# Renders the link preview images: python3 make_og.py  (needs Playwright and Chrome)
import re, asyncio, os
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.join(HERE, '..', 'site')
c = open(os.path.join(SITE, 'index.html')).read()
MAPS = re.findall(r'<svg class="art".*?</svg>', c, re.S)
LOGO = re.search(r'<a class="logo"[^>]*>(<svg.*?</svg>)', c, re.S).group(1)
# General card: its own western Europe map (og_westmap.mjs with d3-geo, Natural Earth land) with one flight and one sea route
import json
WM = json.load(open(os.path.join(HERE, 'og_westmap.json')))
def general_map(_):
    (ax, ay), (bx, by), (sx, sy), (ex, ey) = WM['EGLF'], WM['LSGG'], WM['PMI'], WM['MON']
    return (f'<svg class="art big" viewBox="0 0 900 650"><rect width="900" height="650" class="bg"/>'
            f'<path d="{WM["grid"]}" class="grid"/><path d="{WM["d"]}" class="land"/>'
            f'<path d="M{ax} {ay}Q{(ax+bx)//2 + 55} {(ay+by)//2 - 45} {bx} {by}" class="fl"/><path d="{WM["seaPath"]}" class="sea"/>'
            f'<g class="dot"><circle cx="{ax}" cy="{ay}" r="5"/><circle cx="{bx}" cy="{by}" r="5"/></g>'
            f'<g class="sdot"><circle cx="{sx}" cy="{sy}" r="5"/><circle cx="{ex}" cy="{ey}" r="5"/></g>'
            f'<text x="{ax+14}" y="{ay+6}" class="code">EGLF</text><text x="{bx+14}" y="{by+6}" class="code">LSGG</text>'
            f'<text x="{sx-14}" y="{sy+28}" class="code sl" text-anchor="end">Palma</text><text x="{ex+14}" y="{ey+6}" class="code sl">Monaco</text></svg>')
CARDS = {
  'og.png': ('general', 'Ready for the EU ETS before 2029', 'Free threshold checks for business aviation, yachts and smaller ships.', 'Proposed 1,000 t threshold'),
  'og-aviation.png': (0, 'Is your flying over 1,000 t of CO2?', 'Free EU ETS threshold check for business aviation. Your flight log never leaves your browser.', 'Expected from 2029'),
  'og-marine.png': (1, 'EU ETS for yachts and smaller ships', 'Free check for yachts over 24 m and ships under 5,000 GT, under every proposal.', 'Proposals from 2029'),
}
def page(m, h1, sub, pill):
    svg = general_map(None) if m == 'general' else MAPS[m].replace('viewBox="0 0 640 360"', 'viewBox="0 0 640 360" preserveAspectRatio="xMidYMid slice"', 1)
    f = 'file://' + os.path.abspath(os.path.join(SITE, 'assets', 'fonts'))
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Sora;font-weight:300;src:url({f}/sora-latin-300-normal.woff2)}}@font-face{{font-family:Sora;font-weight:400;src:url({f}/sora-latin-400-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:400;src:url({f}/inter-latin-400-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:500;src:url({f}/inter-latin-500-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:600;src:url({f}/inter-latin-600-normal.woff2)}}
*{{margin:0;box-sizing:border-box}}
body{{width:1200px;height:630px;background:#0B2B26;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#fff}}
.map{{position:absolute;left:430px;top:-10px;width:900px;height:650px}} .map svg{{width:100%;height:100%}}
.art .bg{{fill:#0B2B26}} .art .grid{{fill:none;stroke:#0E302A;stroke-width:1}} .art .land{{fill:#1A4A40}}
.art .rt{{fill:none;stroke:#4F7A6D;stroke-width:1.1;opacity:.85}}
.art .hi{{fill:none;stroke:#fff;stroke-width:2.4;stroke-linecap:round;stroke-dasharray:6 6}}
.art .dot circle{{fill:#fff}} .art .fl{{fill:none;stroke:#fff;stroke-width:2.4;stroke-linecap:round}} .art .sea{{fill:none;stroke:#DBE64C;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:6 6}} .art .sdot circle{{fill:#DBE64C}} .art .sl{{fill:#DBE64C}} .art.big .code{{font-size:17px}} .art.big .grid{{stroke-width:1}} .art .code{{font:600 12px Inter;fill:#fff;letter-spacing:.04em}} .art .lbl,.art .cap{{display:none}}
.fade{{position:absolute;inset:0;background:linear-gradient(90deg,#0B2B26 0,#0B2B26 470px,rgba(11,43,38,.85) 560px,rgba(11,43,38,0) 760px)}}
.fade2{{position:absolute;inset:0;background:linear-gradient(0deg,rgba(11,43,38,.55),rgba(11,43,38,0) 18%)}}
.txt{{position:absolute;left:80px;top:72px;width:640px}}
.brand{{display:flex;align-items:center;gap:14px;font:400 30px Sora;letter-spacing:-.01em}}
.brand svg{{width:50px;height:50px}} .brand svg path:first-child{{fill:#F2F3EC}} .brand svg .cn{{fill:#DBE64C}} .brand svg .lt{{fill:#0B2B26}}
h1{{font:300 62px/1.06 Sora;letter-spacing:-.025em;margin-top:100px}}
p{{font:400 24px/1.4 Inter;color:#B5C7BE;margin-top:22px;width:560px}}
.foot{{position:absolute;left:80px;bottom:62px;display:flex;gap:14px;align-items:center}}
.pill{{font:600 18px Inter;padding:10px 18px;border-radius:4px;background:#DBE64C;color:#0B2B26}} .url{{font:500 20px Inter;color:#9DB5AC}}
</style></head><body><div class="map">{svg}</div><div class="fade"></div><div class="fade2"></div>
<div class="txt"><div class="brand">{LOGO}carbon heading</div><h1>{h1}</h1><p>{sub}</p></div>
<div class="foot"><span class="pill">{pill}</span><span class="url">carbonheading.com</span></div></body></html>'''
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1200, 'height': 630})
        for name, args in CARDS.items():
            tmp = os.path.join(SITE, 'assets', '_og.html'); open(tmp, 'w').write(page(*args))
            await pg.goto('file://' + os.path.abspath(tmp)); await pg.wait_for_timeout(600); os.remove(tmp)
            await pg.screenshot(path=os.path.join(SITE, 'assets', name)); print(name)
        await b.close()
asyncio.run(main())
