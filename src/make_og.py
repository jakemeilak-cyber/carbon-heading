# Renders the link preview images: python3 make_og.py  (needs Playwright and Chrome)
import re, asyncio, os
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.join(HERE, '..', 'site')
c = open(os.path.join(SITE, 'index.html')).read()
MAPS = re.findall(r'<svg class="art".*?</svg>', c, re.S)
LOGO = re.search(r'<a class="logo"[^>]*>(<svg.*?</svg>)', c, re.S).group(1)
CARDS = {
  'og.png': (0, 'Ready for the EU ETS before 2029', 'Free threshold checks for business aviation, yachts and smaller ships.', 'Proposed 1,000 t threshold'),
  'og-aviation.png': (0, 'Is your flying over 1,000 t of CO2?', 'Free EU ETS threshold check for business aviation. Your flight log never leaves your browser.', 'Expected from 2029'),
  'og-marine.png': (1, 'EU ETS for yachts and smaller ships', 'Free check for yachts over 24 m and ships under 5,000 GT, under every proposal.', 'Proposals from 2029'),
}
def page(m, h1, sub, pill):
    svg = MAPS[m].replace('viewBox="0 0 640 360"', 'viewBox="0 0 640 360" preserveAspectRatio="xMidYMid slice"', 1)
    f = 'file://' + os.path.abspath(os.path.join(SITE, 'assets', 'fonts'))
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:"Inter Tight";font-weight:700;src:url({f}/inter-tight-latin-700-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:400;src:url({f}/inter-latin-400-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:500;src:url({f}/inter-latin-500-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:600;src:url({f}/inter-latin-600-normal.woff2)}}
*{{margin:0;box-sizing:border-box}}
body{{width:1200px;height:630px;background:#021932;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#fff}}
.map{{position:absolute;left:430px;top:-10px;width:900px;height:650px}} .map svg{{width:100%;height:100%}}
.art .bg{{fill:#021932}} .art .grid{{fill:none;stroke:#0B2440;stroke-width:1}} .art .land{{fill:#143B63}}
.art .rt{{fill:none;stroke:#4D6A8C;stroke-width:1.1;opacity:.85}}
.art .hi{{fill:none;stroke:#fff;stroke-width:2.4;stroke-linecap:round;stroke-dasharray:6 6}}
.art .dot circle{{fill:#fff}} .art .code{{font:600 12px Inter;fill:#fff;letter-spacing:.04em}} .art .lbl,.art .cap{{display:none}}
.fade{{position:absolute;inset:0;background:linear-gradient(90deg,#021932 0,#021932 470px,rgba(2,25,50,.85) 560px,rgba(2,25,50,0) 760px)}}
.fade2{{position:absolute;inset:0;background:linear-gradient(0deg,rgba(2,25,50,.55),rgba(2,25,50,0) 18%)}}
.txt{{position:absolute;left:80px;top:72px;width:640px}}
.brand{{display:flex;align-items:center;gap:14px;font:700 30px "Inter Tight";letter-spacing:-.01em}}
.brand svg{{width:50px;height:50px}} .brand svg path:first-child{{fill:#fff}} .brand svg path:not(:first-child){{fill:#021932}}
h1{{font:700 64px/1.03 "Inter Tight";letter-spacing:-.03em;margin-top:100px}}
p{{font:400 24px/1.4 Inter;color:#B7C3D1;margin-top:22px;width:560px}}
.foot{{position:absolute;left:80px;bottom:62px;display:flex;gap:14px;align-items:center}}
.pill{{font:600 18px Inter;padding:10px 18px;border-radius:999px;background:#fff;color:#021932}} .url{{font:500 20px Inter;color:#93A3B6}}
</style></head><body><div class="map">{svg}</div><div class="fade"></div><div class="fade2"></div>
<div class="txt"><div class="brand">{LOGO}Carbon Heading</div><h1>{h1}</h1><p>{sub}</p></div>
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
