# Renders the downloadable PDFs: python3 make_pdfs.py  (needs Playwright and Chrome)
#   site/downloads/eu-ets-2029-readiness-checklist.pdf  (sent by email in exchange for an address)
#   site/downloads/sample-threshold-note.pdf            (public example of the free check's output)
import os, re, asyncio
from playwright.async_api import async_playwright
import pages

HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.join(HERE, '..', 'site')
OUT = os.path.join(SITE, 'downloads'); os.makedirs(OUT, exist_ok=True)
FONTS = 'file://' + os.path.abspath(os.path.join(SITE, 'assets', 'fonts'))
LOGO = re.search(r'<a class="logo"[^>]*>(<svg.*?</svg>)', open(os.path.join(SITE, 'index.html')).read(), re.S).group(1)
DATE = '21 December 2026'
LEGAL = 'Carbon Heading · carbonheading.com · hello@carbonheading.com'

CSS = f'''
@font-face{{font-family:Sora;font-weight:300;src:url({FONTS}/sora-latin-300-normal.woff2)}}
@font-face{{font-family:Sora;font-weight:400;src:url({FONTS}/sora-latin-400-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:400;src:url({FONTS}/inter-latin-400-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:500;src:url({FONTS}/inter-latin-500-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:600;src:url({FONTS}/inter-latin-600-normal.woff2)}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0}}
body{{font:400 10pt/1.5 Inter,sans-serif;color:#26413A;background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:210mm;height:297mm;padding:0 17mm 14mm;position:relative;page-break-after:always;overflow:hidden}}
.pg:last-child{{page-break-after:auto}}
.hd{{display:flex;justify-content:space-between;align-items:center;margin:0 -17mm 11mm;padding:7mm 17mm;background:#0B2B26;color:#C9D6CF}}
.brand{{display:flex;align-items:center;gap:9px;font:400 12pt/1 Sora;color:#F2F3EC;letter-spacing:-.01em}} .brand svg{{width:24px;height:24px;color:#F2F3EC}} .brand svg .lt{{fill:#0B2B26}} .brand svg .cn{{fill:#DBE64C}}
.tag{{font:400 8.5pt Inter;color:#9DB5AC}}
.kick{{display:flex;align-items:center;gap:3mm;font:500 8.5pt Inter;color:#1F6B55;margin-bottom:3mm}} .kick::before{{content:"";width:8mm;height:1px;background:#1F6B55}}
h1{{font:300 28pt/1.08 Sora;letter-spacing:-.02em;color:#0B2B26;margin-bottom:4mm}}
h2{{font:400 13pt/1.25 Sora;color:#0B2B26;margin:7mm 0 3mm;letter-spacing:-.01em}}
.lede{{font-size:11pt;color:#26413A;max-width:150mm}}
.muted{{color:#55675F}} .small{{font-size:8.5pt}}
.box{{background:#F2F3EC;border-left:2px solid #1F6B55;padding:4.5mm 5mm;margin:6mm 0}}
.box h3{{font:600 10pt Inter;color:#0B2B26;margin-bottom:2mm}}
.box ul{{padding-left:4.5mm}} .box li{{margin:1mm 0}}
.steps{{list-style:none;padding:0;border-top:1px solid #0B2B26}}
.steps li{{display:grid;grid-template-columns:7mm 1fr 34mm;gap:3mm;padding:3.3mm 0;border-bottom:1px solid #DDE2DA;align-items:start}}
.cb{{width:4.4mm;height:4.4mm;border:1.2px solid #0B2B26;border-radius:.6mm;margin-top:.6mm}}
.steps b{{font:600 10pt Inter;color:#0B2B26;display:block}} .steps span{{color:#55675F}}
.when{{font:500 8pt Inter;color:#1F6B55;border:1px solid #9DB5AC;border-radius:3px;padding:.8mm 2.4mm;justify-self:end;white-space:nowrap}}
table{{width:100%;border-collapse:collapse;font-size:9.5pt}} th{{text-align:left;font:500 8.5pt Inter;color:#55675F;border-bottom:1px solid #0B2B26;padding:1.6mm 2mm 1.6mm 0}}
td{{border-bottom:1px solid #DDE2DA;padding:2.2mm 2mm 2.2mm 0;vertical-align:top}} td.n,th.n{{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}}
.cta{{position:absolute;left:17mm;right:17mm;bottom:22mm;background:#0B2B26;color:#F2F3EC;border-radius:3px;padding:6mm 7mm;display:flex;justify-content:space-between;align-items:center;gap:8mm;overflow:hidden}}
.cta b{{font:300 15pt/1.2 Sora;display:block;margin-bottom:1.5mm;letter-spacing:-.01em}} .cta p{{color:#C9D6CF;font-size:9.5pt}}
.cta .btn{{background:#DBE64C;color:#0B2B26;font:600 10pt Inter;padding:3mm 5mm;border-radius:3px;white-space:nowrap;text-decoration:none}}
.ft{{position:absolute;left:17mm;right:17mm;bottom:9mm;display:flex;justify-content:space-between;font-size:7.5pt;color:#55675F;border-top:1px solid #DDE2DA;padding-top:2.5mm}}
.kpis{{display:grid;grid-template-columns:repeat(3,1fr);gap:0;margin:5mm 0;border-top:1px solid #0B2B26;border-bottom:1px solid #DDE2DA}}
.kpi{{padding:4mm 4mm 4mm 0}} .kpi+.kpi{{border-left:1px solid #DDE2DA;padding-left:4mm}} .kpi .l{{font:500 8.5pt Inter;color:#55675F}} .kpi b{{display:block;font:300 22pt/1.1 Sora;color:#0B2B26;margin:1.5mm 0 1mm;letter-spacing:-.01em}}
.pill{{display:inline-block;font:600 8.5pt Inter;padding:.6mm 2.6mm;border-radius:3px;color:#fff;letter-spacing:0}} .ok{{background:#1F6B55}} .bad{{background:#A3302A}}
.sample{{font:600 8pt Inter;color:#A3302A;border:1px solid #A3302A;border-radius:3px;padding:1mm 3mm}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:7mm}}
'''

def head(tag):
    return f'<div class="hd"><div class="brand">{LOGO}carbon heading</div><div class="tag">{tag}</div></div>'
def foot(n, of):
    return f'<div class="ft"><span>{LEGAL}</span><span>{n} / {of}</span></div>'

# ------------------------------------------------------------------ checklist
WHEN = ['Now', 'Now', 'Early 2027', 'Early 2027', 'During 2027', 'During 2027', 'Early 2028', 'By mid-2028', 'After approval', 'During 2028', 'Late 2028', 'From 2029']
def checklist():
    rows = [f'<li><div class="cb"></div><div><b>{i + 1}. {t}</b><span>{d}</span></div><div class="when">{WHEN[i]}</div></li>' for i, (t, d) in enumerate(pages.CHECK)]
    p1 = f'''<div class="pg">{head("Readiness checklist · " + DATE)}
<p class="kick">Free readiness checklist</p><h1>The EU ETS 2029<br>readiness checklist</h1>
<p class="lede">Twelve steps from your first threshold check to your first surrender of allowances, in the order they need doing. For aircraft operators and ship owners coming into the scheme.</p>
<div class="box"><h3>Where things stand, {DATE}</h3><ul>
<li><b>Aviation:</b> the Commission proposes one 1,000 t CO2 threshold for every aircraft operator, expected from the 2029 monitoring year. Today most small commercial operators are exempt under the 243-flight test.</li>
<li><b>Yachts and ships:</b> Parliament&#39;s environment committee wants motorised private yachts over 24 m from 2029; the Commission proposes selected ships from 400 GT from 2031.</li>
<li><b>Not law yet:</b> EU ministers did not agree their position on 11 December 2026. Negotiations continue in 2027.</li></ul></div>
<h2>Steps 1 to 6: know where you stand</h2><ol class="steps">{"".join(rows[:6])}</ol>
{foot(1, 2)}</div>'''
    p2 = f'''<div class="pg">{head("Readiness checklist · " + DATE)}
<h2 style="margin-top:0">Steps 7 to 12: get approved and ready</h2><ol class="steps">{"".join(rows[6:])}</ol>
<div class="two" style="margin-top:6mm"><div><h2>Every year, once you are in</h2><table><tbody>
<tr><td>1 January to 31 December</td><td>Monitor emissions</td></tr><tr><td>31 March</td><td>Annual emissions report for the previous year</td></tr>
<tr><td>30 June</td><td>Ships: Document of Compliance</td></tr><tr><td>30 September</td><td>Surrender allowances for the previous year</td></tr></tbody></table></div>
<div><h2>Budget for allowances</h2><p>Tonnes of CO2 with a surrender duty, times the allowance price. At around €85 a tonne in December 2026, 1,000 t costs about <b>€85,000 a year</b> (€70,000 to €100,000 at €70 to €100). The first payment for 2029 is due by 30 September 2030.</p></div></div>
<div class="cta"><div><b>Not sure if you are over 1,000 t?</b><p>Our free threshold check confirms it from a year of flights or voyages, with a one-page note for your accountable manager or owner.</p></div><a class="btn" href="https://carbonheading.com/contact?service=check">Book your free check</a></div>
<p class="small muted" style="margin-top:6mm">General information, not legal advice. The 2029 rules are proposals and may change before they become law.</p>
{foot(2, 2)}</div>'''
    return p1 + p2

# ------------------------------------------------------------------ sample note
def note():
    return f'''<div class="pg">{head("EU ETS threshold note · " + DATE)}
<p class="muted small" style="margin-bottom:2mm">Prepared for the accountable manager of Example Aviation Ltd &nbsp;<span class="sample">Sample: fictional operator</span></p>
<h1 style="font-size:20pt">Exempt today. Covered from 2029<br>if the 1,000 t threshold is adopted.</h1>
<p class="lede" style="font-size:10.5pt">Based on 600 flights in 2026 by three aircraft, Example Aviation emits an estimated 1,848 t of CO2 a year on flights that count toward the EU ETS thresholds.</p>
<div class="kpis" style="margin:4mm 0"><div class="kpi"><span class="l">Estimated CO2 a year</span><b>1,848 t</b><span class="small muted">2026, 600 flights</span></div>
<div class="kpi"><span class="l">Today&#39;s rules</span><b><span class="pill ok">Exempt</span></b><span class="small muted">Under 243 flights in each period and under 10,000 t</span></div>
<div class="kpi"><span class="l">Proposed 1,000 t threshold</span><b><span class="pill bad">Covered</span></b><span class="small muted">Expected from the 2029 monitoring year</span></div></div>
<div class="two"><div><h2 style="margin-top:2mm">The numbers</h2><table><tbody>
<tr><td>Flights per four-month period</td><td class="n">198 · 204 · 198</td></tr>
<tr><td>CO2 on flights with a surrender duty</td><td class="n">about 1,181 t</td></tr>
<tr><td>Allowance cost a year, at €85</td><td class="n">about €100,000</td></tr>
<tr><td>Range at €70 to €100</td><td class="n">€83,000 to €118,000</td></tr>
<tr><td>Small Emitters Tool</td><td class="n">Eligible</td></tr>
<tr><td>Non-CO2 monitoring</td><td class="n">206 jet flights</td></tr>
<tr><td>CORSIA</td><td class="n">Does not apply</td></tr></tbody></table></div>
<div><h2 style="margin-top:2mm">By aircraft</h2><table><thead><tr><th>Aircraft</th><th>Type</th><th class="n">Flights</th><th class="n">t CO2</th></tr></thead><tbody>
<tr><td>9H-XAB</td><td>Challenger 350</td><td class="n">200</td><td class="n">1,324</td></tr><tr><td>9H-XAA</td><td>Citation CJ3+</td><td class="n">200</td><td class="n">324</td></tr><tr><td>9H-XAC</td><td>King Air 350</td><td class="n">200</td><td class="n">199</td></tr></tbody></table>
<p class="small muted" style="margin-top:2mm">The Challenger produces 72% of the total. A second Challenger flying the same hours would add about 1,300 t a year.</p></div></div>
<h2 style="margin:5mm 0 2mm">What this means for you</h2><ol style="padding-left:5mm;font-size:9.5pt;line-height:1.45">
<li>No action is needed under today&#39;s rules, but keep the flight count under 243 in every period.</li>
<li>If the threshold is adopted, you need an approved monitoring plan before 1 January 2029. Plan to submit it during 2028.</li>
<li>Use EUROCONTROL&#39;s Small Emitters Tool: below 25,000 t its report counts as verified, so no paid verifier.</li>
<li>Open a Union Registry account once the plan is approved, and budget about €100,000 a year from 2030.</li>
<li>Make Fuel used a mandatory Journey Log field now, so 2029 data is right from the first flight.</li></ol>
<p class="small muted" style="margin-top:3mm">Screening estimate from block times and average burn rates, checked by us against the flight log. Not a verified figure and not legal advice. The 2029 rules are proposals and may change.</p>
{foot(1, 1)}</div>'''

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page()
        for name, body, title in (('eu-ets-2029-readiness-checklist.pdf', checklist(), 'EU ETS 2029 readiness checklist'),
                                  ('sample-threshold-note.pdf', note(), 'Sample EU ETS threshold note')):
            tmp = os.path.join(SITE, 'assets', '_pdf.html')
            open(tmp, 'w').write(f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>')
            await pg.goto('file://' + tmp); await pg.wait_for_timeout(500)
            await pg.pdf(path=os.path.join(OUT, name), format='A4', print_background=True, margin={'top': '0', 'right': '0', 'bottom': '0', 'left': '0'})
            await pg.screenshot(path=f'/tmp/{name}.png', full_page=True)
            os.remove(tmp); print(name)
        await b.close()
asyncio.run(main())
