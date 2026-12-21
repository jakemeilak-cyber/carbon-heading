# Renders LinkedIn artwork (1200x1500, 4:5): python3 make_social.py  (needs Playwright and Chrome)
import re, asyncio, os
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.join(HERE, '..', 'site')
OUT = os.path.join(HERE, 'social'); os.makedirs(OUT, exist_ok=True)
c = open(os.path.join(SITE, 'index.html')).read()
LOGO = re.search(r'<a class="logo"[^>]*>(<svg.*?</svg>)', c, re.S).group(1)
F = 'file://' + os.path.abspath(os.path.join(SITE, 'assets', 'fonts'))

STEPS = [
    ('Early 2027', 'Parliament votes on the proposal', False),
    ('Next', 'Ministers agree a position, then a final deal', False),
    ('Before 2029', 'Monitoring plan approved, fuel data in place', False),
    ('2029', 'The first year that counts', True),
    ('31 Mar 2030', 'First emissions report', False),
    ('30 Sep 2030', 'First allowances surrendered', False),
]

def page():
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:"Inter Tight";font-weight:600;src:url({F}/inter-tight-latin-600-normal.woff2)}}
@font-face{{font-family:"Inter Tight";font-weight:700;src:url({F}/inter-tight-latin-700-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:400;src:url({F}/inter-latin-400-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:500;src:url({F}/inter-latin-500-normal.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:1500px;background:#021932;color:#fff;font-family:Inter,sans-serif;position:relative;overflow:hidden}}
.top{{position:absolute;left:100px;top:96px;display:flex;align-items:center;gap:20px;font:600 40px "Inter Tight";letter-spacing:-.015em}}
.top svg{{width:64px;height:64px}} .top svg .lt{{fill:#021932}}
.q{{position:absolute;left:100px;top:290px;font:600 64px/1.1 "Inter Tight";color:#B9C7D8;letter-spacing:-.02em}}
.big{{position:absolute;left:92px;top:360px;font:700 330px/1 "Inter Tight";letter-spacing:-.06em}}
.big small{{font-size:150px;letter-spacing:-.03em;margin-left:18px}}
.unit{{position:absolute;left:100px;top:740px;font:600 60px "Inter Tight";letter-spacing:-.02em}}
.fuel{{position:absolute;left:100px;top:830px;font:400 44px Inter;color:#B9C7D8}}
.tl{{position:absolute;left:100px;right:100px;top:975px;display:grid;grid-template-columns:repeat(3,1fr);border-top:3px solid #4D6A8C}}
.tl div{{padding-top:34px;position:relative}}
.tl div:before{{content:"";position:absolute;left:0;top:-13px;width:22px;height:22px;border-radius:50%;background:#4D6A8C}}
.tl b{{display:block;font:700 72px "Inter Tight";letter-spacing:-.03em;color:#8FA5BF}}
.tl span{{display:block;font:500 38px/1.25 Inter;color:#DCE4EE;margin-top:10px}}
.tl .k:before{{background:#fff;width:30px;height:30px;top:-17px}} .tl .k b{{color:#fff}}
.foot{{position:absolute;left:100px;right:100px;bottom:96px}}
.cta{{font:600 50px "Inter Tight";letter-spacing:-.02em}}
.note{{font:400 32px Inter;color:#8FA5BF;margin-top:16px}}
</style></head><body>
<div class="top">{LOGO}Carbon Heading</div>
<div class="q">Business jet operators over</div>
<div class="big">1,000<small>t</small></div>
<div class="unit">of CO2 a year would join the EU ETS</div>
<div class="fuel">About 316 t of fuel. Proposed from 2029.</div>
<div class="tl"><div><b>2027</b><span>Parliament<br>votes</span></div><div class="k"><b>2029</b><span>First year<br>that counts</span></div><div><b>2030</b><span>First report<br>and payment</span></div></div>
<div class="foot"><div class="cta">Check yours free at carbonheading.com</div><div class="note">A proposal, not yet law.</div></div>
</body></html>'''

async def main():
    tmp = os.path.join(SITE, 'assets', '_social.html')
    open(tmp, 'w').write(page())
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1200, 'height': 1500})
        await pg.goto('file://' + tmp); await pg.wait_for_timeout(400)
        await pg.screenshot(path=os.path.join(OUT, 'linkedin-2029-aviation-v2.png'))
        await b.close()
    os.remove(tmp)
asyncio.run(main())
