# LinkedIn artwork, 1200x1500: python3 make_social2.py
import re, asyncio, os
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.join(HERE, '..', 'site')
OUT = os.path.join(SITE, 'assets', 'social'); os.makedirs(OUT, exist_ok=True)
LOGO = re.search(r'<a class="logo"[^>]*>(<svg.*?</svg>)', open(os.path.join(SITE, 'index.html')).read(), re.S).group(1)
F = 'file://' + os.path.abspath(os.path.join(SITE, 'assets', 'fonts'))
BASE = f'''@font-face{{font-family:"Inter Tight";font-weight:600;src:url({F}/inter-tight-latin-600-normal.woff2)}}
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
.tl .k:before{{background:ACC;width:30px;height:30px;top:-17px}} .tl .k b{{color:ACC}}
.foot{{position:absolute;left:100px;right:100px;bottom:96px}}
.cta{{font:600 50px "Inter Tight";letter-spacing:-.02em}}
.note{{font:400 32px Inter;color:#8FA5BF;margin-top:16px}}
'''
def yacht():
    css = BASE.replace('ACC', '#8EC3EA')
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
<div class="top">{LOGO}Carbon Heading</div>
<div class="q">Private yachts over</div>
<div class="big" style="color:#8EC3EA">24<small>m</small></div>
<div class="unit">could join the EU ETS from 2029</div>
<div class="fuel">The Parliament committee&#39;s position, 7 Dec 2026.</div>
<div class="tl"><div><b>2027</b><span>Parliament<br>votes</span></div><div class="k"><b>2029</b><span>Yachts, if the<br>committee wins</span></div><div><b>2031</b><span>Commission:<br>400 GT ships</span></div></div>
<div class="foot"><div class="cta">Check your yacht free at carbonheading.com</div><div class="note">Proposals, not yet law.</div></div></body></html>'''
def fields():
    css = BASE.replace('ACC', '#FFFFFF')
    items = ['Date', 'Registration', 'Aircraft type', 'Departure', 'Arrival', 'Block time', 'Fuel used']
    li = ''.join(f'<li><i>{i+1}</i>{t}</li>' for i, t in enumerate(items))
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}
.h{{position:absolute;left:100px;top:270px;right:100px;font:700 96px/1.02 "Inter Tight";letter-spacing:-.035em}}
.h span{{color:#8FA5BF}}
ol{{position:absolute;left:100px;right:100px;top:640px;list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:0 40px;border-top:3px solid #4D6A8C}}
ol li{{display:flex;align-items:center;gap:22px;font:500 44px Inter;color:#DCE4EE;padding:26px 0;border-bottom:1px solid #143B63}}
ol li i{{font:700 36px "Inter Tight";font-style:normal;color:#8FA5BF;width:40px}}
ol li:last-child{{font-weight:600;color:#fff}}
.plat{{position:absolute;left:100px;right:100px;top:1170px;font:500 36px/1.4 Inter;color:#B9C7D8}}
</style></head><body>
<div class="top">{LOGO}Carbon Heading</div>
<div class="h">Your ops platform already holds your EU ETS data. <span>Seven fields.</span></div>
<ol>{li}</ol>
<div class="plat">Export guides for Leon, FL3XX, ForeFlight, Schedaero, myairops and spreadsheets.</div>
<div class="foot"><div class="cta">carbonheading.com/flight-log-export</div><div class="note">Free. Your file never leaves your browser.</div></div></body></html>'''

def cost():
    css = BASE.replace('ACC', '#FFFFFF')
    rows = [('1,000 t', '€86,000'), ('2,500 t', '€215,000'), ('5,000 t', '€430,000')]
    tr = ''.join(f'<li><span>{a}</span><b>{b}</b></li>' for a, b in rows)
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}
.big2{{position:absolute;left:92px;top:360px;font:700 250px/1 "Inter Tight";letter-spacing:-.055em}}
.sub2{{position:absolute;left:100px;top:640px;font:600 60px "Inter Tight";letter-spacing:-.02em}}
ul{{position:absolute;left:100px;right:100px;top:800px;list-style:none;border-top:3px solid #4D6A8C}}
ul li{{display:flex;justify-content:space-between;align-items:baseline;padding:26px 0;border-bottom:1px solid #143B63}}
ul li span{{font:500 46px Inter;color:#B9C7D8}} ul li b{{font:700 60px "Inter Tight";letter-spacing:-.02em}}
</style></head><body>
<div class="top">{LOGO}Carbon Heading</div>
<div class="q">1,000 t of CO2 a year could cost</div>
<div class="big2">€86,000</div>
<div class="sub2">a year in EU allowances</div>
<ul>{tr}</ul>
<div class="foot"><div class="cta">Estimate yours free at carbonheading.com</div><div class="note">At €86 a tonne (S&amp;P Global Platts, 18 Dec 2026). A proposal, not yet law.</div></div></body></html>'''

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1200, 'height': 1500})
        for name, fn in (('linkedin-yachts-24m.png', yacht), ('linkedin-seven-fields.png', fields), ('linkedin-allowance-cost.png', cost)):
            tmp = os.path.join(SITE, 'assets', '_s.html'); open(tmp, 'w').write(fn())
            await pg.goto('file://' + tmp); await pg.wait_for_timeout(400)
            await pg.screenshot(path=os.path.join(OUT, name)); os.remove(tmp)
        await b.close()
asyncio.run(main())
