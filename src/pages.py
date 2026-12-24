EMAIL = 'hello@carbonheading.com'
import json, html
BASE = 'https://carbonheading.com/'
UPDATED = '2026-12-20'
UPDATED_TEXT = '20 December 2026'
PAGES = []

def add(**p):
    PAGES.append(p)

LOCK = '<svg width="16" height="16" viewBox="0 0 18 18" aria-hidden="true"><rect x="3" y="8" width="12" height="9" rx="1.5" fill="currentColor"/><path d="M6 8V5.5a3 3 0 0 1 6 0V8" stroke="currentColor" stroke-width="2" fill="none"/></svg>'
TICK = '<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8.5l3.2 3L13 4.5" fill="none" stroke="currentColor" stroke-width="2"/></svg>'

GRAT = '<svg class="hero-art" viewBox="0 0 1400 700" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><circle cx="1060" cy="330" r="300" class="ring"/><circle cx="1060" cy="330" r="210" class="ring"/><path d="M1060.0 52.0L1060.0 30.0M1085.3 41.1L1086.1 31.1M1110.4 44.4L1112.1 34.6M1135.1 49.9L1137.6 40.2M1159.2 57.5L1162.6 48.1M1182.6 67.2L1186.8 58.1M1199.0 89.2L1210.0 70.2M1226.3 92.4L1232.1 84.3M1246.4 107.8L1252.8 100.2M1265.1 124.9L1272.1 117.9M1282.2 143.6L1289.8 137.2M1297.6 163.7L1305.7 157.9M1300.8 191.0L1319.8 180.0M1322.8 207.4L1331.9 203.2M1332.5 230.8L1341.9 227.4M1340.1 254.9L1349.8 252.4M1345.6 279.6L1355.4 277.9M1348.9 304.7L1358.9 303.9M1338.0 330.0L1360.0 330.0M1348.9 355.3L1358.9 356.1M1345.6 380.4L1355.4 382.1M1340.1 405.1L1349.8 407.6M1332.5 429.2L1341.9 432.6M1322.8 452.6L1331.9 456.8M1300.8 469.0L1319.8 480.0M1297.6 496.3L1305.7 502.1M1282.2 516.4L1289.8 522.8M1265.1 535.1L1272.1 542.1M1246.4 552.2L1252.8 559.8M1226.3 567.6L1232.1 575.7M1199.0 570.8L1210.0 589.8M1182.6 592.8L1186.8 601.9M1159.2 602.5L1162.6 611.9M1135.1 610.1L1137.6 619.8M1110.4 615.6L1112.1 625.4M1085.3 618.9L1086.1 628.9M1060.0 608.0L1060.0 630.0M1034.7 618.9L1033.9 628.9M1009.6 615.6L1007.9 625.4M984.9 610.1L982.4 619.8M960.8 602.5L957.4 611.9M937.4 592.8L933.2 601.9M921.0 570.8L910.0 589.8M893.7 567.6L887.9 575.7M873.6 552.2L867.2 559.8M854.9 535.1L847.9 542.1M837.8 516.4L830.2 522.8M822.4 496.3L814.3 502.1M819.2 469.0L800.2 480.0M797.2 452.6L788.1 456.8M787.5 429.2L778.1 432.6M779.9 405.1L770.2 407.6M774.4 380.4L764.6 382.1M771.1 355.3L761.1 356.1M782.0 330.0L760.0 330.0M771.1 304.7L761.1 303.9M774.4 279.6L764.6 277.9M779.9 254.9L770.2 252.4M787.5 230.8L778.1 227.4M797.2 207.4L788.1 203.2M819.2 191.0L800.2 180.0M822.4 163.7L814.3 157.9M837.8 143.6L830.2 137.2M854.9 124.9L847.9 117.9M873.6 107.8L867.2 100.2M893.7 92.4L887.9 84.3M921.0 89.2L910.0 70.2M937.4 67.2L933.2 58.1M960.8 57.5L957.4 48.1M984.9 49.9L982.4 40.2M1009.6 44.4L1007.9 34.6M1034.7 41.1L1033.9 31.1" class="tk"/><path d="M1060 330L1385.3 4.7" class="hdg"/></svg>'

PROOF_SVC = f'<div class="proof"><span>{TICK}Fixed fee in writing first</span><span>{TICK}Reply within two working days</span><span>{TICK}You sign and submit everything</span></div>'
PROOF = f'<div class="proof"><span>{TICK}Free and instant</span><span>{TICK}Your data never leaves your browser</span><span>{TICK}Fixed fees, no obligation</span></div>'

def quick(mode='air', today=True, lead=True):
    return f"""<div class="inst{'' if today else ' no-today'}" id="quick" data-mode="{mode}">
<h2>Quick check</h2><p class="sub"></p>
<div class="seg2" role="group" aria-label="Sector"><button type="button" data-m="air" aria-pressed="true">Aircraft</button><button type="button" data-m="sea" aria-pressed="false">Yacht or ship</button></div>
<div class="air">
<div class="opsel" role="group" aria-label="How you operate"><span>You fly</span><label><input type="radio" name="qop" value="com" checked><span>Commercially (AOC)</span></label><label><input type="radio" name="qop" value="pvt"><span>Privately</span></label></div>
<div class="fleethead" aria-hidden="true"><span>Aircraft type</span><span>Block hours a year</span><span></span></div>
<div class="fleet"></div><button type="button" class="add">Add another aircraft</button></div>
<div class="sea" hidden><div class="grid2" style="margin-bottom:12px"><label>Vessel type<select class="mt"><option value="yacht_private">Private yacht</option><option value="yacht_commercial">Charter yacht</option><option value="general">General cargo</option><option value="offshore">Offshore / supply</option><option value="tanker">Tanker</option><option value="ropax">Ferry / ro-pax</option></select></label><label>Length, m<input class="ml" type="number" min="0" value="45" inputmode="decimal"></label></div>
<div class="grid2"><label>Fuel a year, litres<input class="mf" type="number" min="0" step="1000" value="300000" inputmode="numeric"></label><label>Gross tonnage<input class="mg" type="number" min="0" value="499" inputmode="numeric"></label></div></div>
<div class="resbox"><p class="rlabel">Estimated emissions</p><div class="readline"><span class="num">0</span><span class="u">t CO2 a year, estimated</span></div>
<div class="tape" aria-hidden="true"><div class="bar"></div><div class="tk tk1" style="left:33.3%"><span>1,000 t</span></div><div class="tk" style="left:66.6%"><span>10,000 t</span></div><div class="tk" style="left:79.9%"><span>25,000 t</span></div><div class="ptr" style="left:0"></div></div>
<dl class="stand" aria-live="polite"><div><dt class="r1">Today</dt><dd class="s1"></dd></div><div><dt class="r2">From 2029, as proposed</dt><dd class="s2"></dd></div></dl>
<p class="costline" aria-live="polite"></p></div>
<p class="fine"></p>
<a class="btn go full" href="aviation.html#check">Check with your flight log</a>
{'<p class="confirm">Near the line or over it? <a href="contact.html?service=check">Have us confirm it, free</a></p>' if lead else ''}
{('<details class="erd"><summary>Email me this result</summary>' + emailres(True) + '</details>') if lead else ''}
<p class="egg" aria-live="polite"></p>
</div>"""

def emailres(dark=False, inres=False):
    """'Email me this result' form. The server writes the email from the numbers the calculator passes, never from page text."""
    return f"""<form class="emailres{' dark' if dark else ''}{' inres' if inres else ''}" novalidate><p class="erh">Email me this result</p>
<div class="erow"><input type="email" name="email" autocomplete="email" placeholder="you@company.com" aria-label="Your email address" required><button type="submit">Send</button></div>
<label class="chk"><input type="checkbox" name="alerts"><span>Also email me when the rules change</span></label>
<label class="chk"><input type="checkbox" name="follow"><span>Carbon Heading may follow up about this result</span></label>
<input class="hpf" name="ch_botcheck" type="text" tabindex="-1" autocomplete="off" aria-hidden="true" data-lpignore="true" data-1p-ignore>
<p class="erst" role="status"></p></form>"""

def alerts(sector='both', compact=False):
    opts = ''.join(f'<option value="{v}"{" selected" if v == sector else ""}>{t}</option>' for v, t in (('aviation', 'Aviation'), ('marine', 'Marine'), ('both', 'Both')))
    form = f"""<form class="alerts" novalidate>
<div class="arow"><input type="email" name="email" autocomplete="email" placeholder="you@company.com" aria-label="Your email address" required><select name="sector" aria-label="Sector">{opts}</select><button type="submit">Sign me up</button></div>
<label class="chk"><input type="checkbox" name="consent" required><span>Email me EU ETS rule changes for my sector. Unsubscribe any time.</span></label>
<input class="hpf" name="ch_botcheck" type="text" tabindex="-1" autocomplete="off" aria-hidden="true" data-lpignore="true" data-1p-ignore>
<p class="erst" role="status"></p></form>"""
    if compact:
        return f'<div class="panel alertsbox"><h3>Get an email when the rules change</h3><p>A vote, a deal or a new deadline. Nothing else.</p>{form}</div>'
    return checklist_offer(sector)

def checklist_form(sector='both'):
    opts = ''.join(f'<option value="{v}"{" selected" if v == sector else ""}>{t}</option>' for v, t in (('aviation', 'Aviation'), ('marine', 'Marine'), ('both', 'Both')))
    return f"""<form class="checklist" novalidate>
<div class="arow"><input type="email" name="email" autocomplete="email" placeholder="you@company.com" aria-label="Your email address" required><select name="sector" aria-label="Sector">{opts}</select><button type="submit">Email me the checklist</button></div>
<label class="chk"><input type="checkbox" name="alerts"><span>Also email me when the EU ETS rules change for my sector. Unsubscribe any time.</span></label>
<input class="hpf" name="ch_botcheck" type="text" tabindex="-1" autocomplete="off" aria-hidden="true" data-lpignore="true" data-1p-ignore>
<p class="erst" role="status"></p></form>"""

def checklist_offer(sector='both'):
    return f"""<section id="alerts" class="alertsband"><div class="wrap offer">
<a href="readiness-planner.html" class="planmock" aria-hidden="true" tabindex="-1"><span class="pm-sheet"><span class="pm-sk">Checklist PDF</span><span class="pm-st">The EU ETS 2029 readiness checklist</span></span><span class="pm-doc">
<span class="pm-hd"><span>Readiness plan</span><span>Aircraft operator</span></span>
<span class="pm-t">First monitoring year 2029</span>
<span class="pm-bar"><i></i></span><span class="pm-p">3 of 12 steps done</span>
<span class="pm-y">2027</span>
<span class="pm-r done"><i></i><b>Run the threshold check</b><em>Done</em></span>
<span class="pm-r done"><i></i><b>Name an owner for compliance</b><em>Done</em></span>
<span class="pm-r done"><i></i><b>Find your administering authority</b><em>Done</em></span>
<span class="pm-r next"><i></i><b>Choose your monitoring route</b><em>Oct 2027</em></span>
<span class="pm-y">2028</span>
<span class="pm-r"><i></i><b>Submit the plan for approval</b><em>Mid-2028</em></span>
<span class="pm-r"><i></i><b>Open the Union Registry account</b><em>After approval</em></span>
<span class="pm-y">2029</span>
<span class="pm-r key"><i></i><b>First monitoring year starts</b><em>1 Jan 2029</em></span>
</span></a>
<div><p class="kicker" style="margin:0 0 10px">Free readiness planner</p><h2>Your EU ETS plan, with dates</h2><p class="muted" style="margin:14px 0 22px">Answer five questions and get every step from today to your first surrender of allowances, dated for your start year, with your competent authority and the guide for each step. Tick steps off, add the dates to your calendar, print it for the board.</p>
<p><a class="btn go" href="readiness-planner.html{'#s=ship' if sector == 'marine' else ''}">Build my plan</a></p>
<details class="pdfalt"><summary>Prefer a PDF? Get the two-page checklist by email</summary>{checklist_form(sector)}</details></div></div></section>
"""

def why_now(sector='air'):
    sea = sector == 'sea'
    r1 = ('<h3>Monitoring starts before the law feels real</h3><p>Under Parliament&#39;s position, private yachts over 24 m start monitoring on 1 January 2029. Under the Commission&#39;s, selected ships from 400 GT follow in 2031. Either way, the monitoring plan comes first, and every voyage counts from day one.</p>'
          if sea else
          '<h3>Your plan must be approved before day one</h3><p>Monitoring is expected to start on 1 January 2029. Your monitoring plan needs your authority&#39;s approval before then, and every flight from that date counts.</p>')
    r2 = ('<h3>This year&#39;s voyages show where you stand</h3><p>A full year of fuel and voyage data tells you whether you are in, out or close, while there is still time to plan around it.</p>'
          if sea else
          '<h3>This year&#39;s flying shows where you stand</h3><p>The threshold is tested on a full calendar year. A year of real data now tells you whether you are in, out or close, while there is still time to plan around it.</p>')
    r3 = '<h3>Data habits take a season to fix</h3><p>' + ('Fuel per voyage, port calls and time at berth' if sea else 'Fuel per flight, exclusions and callsigns') + ' need recording the same way every time. A practice year finds the gaps before a verifier does.</p>'
    r4 = '<h3>Everyone else starts at the same time</h3><p>Newly covered operators across Europe will all need plans, registry accounts and verifiers in the same months. Early operators are not queuing behind them.</p>'
    yr = '1 January 2029 or 2031' if sea else '1 January 2029'
    rows = [('2027', 'Know your number', 'Run a full year through the check, tidy how fuel is recorded and choose the simplest route you qualify for.'),
            ('2028', 'Get approved', 'Monitoring plan submitted and approved, Union Registry account opened, a practice report on your own data, and allowances in the budget.'),
            (yr, 'Monitoring starts', 'Every ' + ('EU voyage and day at berth' if sea else 'flight to, from or within the EEA') + ' counts.'),
            ('31 March, the year after', 'First report', 'Your emissions report for the first year is due.'),
            ('30 September, the year after', 'First allowances due', 'Allowances for the first year are surrendered. At &euro;80 a tonne, 1,000 t is about &euro;80,000.')]
    plan = ''.join(f'<li><span class="when">{w}</span><b>{t}</b><span>{d}</span></li>' for w, t, d in rows)
    return f"""<section id="why-now"><div class="wrap">
<div class="split"><h2>Why start planning now</h2><p>The rules are not final yet, but the deadlines they lead to are already close. Starting now means setting up calmly, on your own data, instead of in a rush once the final text lands.</p></div>
<div class="principles why">{''.join(f'<div>{r}</div>' for r in (r1, r2, r3, r4))}</div>
<h3 class="planh">Working back from the first deadline</h3>
<ol class="plan">{plan}</ol>
<div class="row" style="margin-top:32px"><a class="btn go" href="contact.html?service=check">Start with the free check</a><a class="btn line" href="services.html#readiness">See the readiness pack</a></div>
</div></section>
"""

def faq_html(items, heading='Questions operators ask', eyebrow=None):
    rows = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items)
    return f"""<section id="faq"><div class="wrap"><div class="split"><h2>{heading}</h2><p>Short answers, as the rules stand on {UPDATED_TEXT}. The proposals can still change before they become law.</p></div><div class="faq">{rows}</div></div></section>"""


def _timeline():
    import datetime as _d
    start, end = _d.date(2026, 7, 1), _d.date(2030, 7, 1)
    pos = lambda d: round((d - start).days / (end - start).days * 100, 1)
    now = pos(min(max(_d.date.today(), start), end))
    ms = [(_d.date(2027, 3, 1), 'Q1 2027', 'Parliament vote expected'), (_d.date(2028, 1, 1), '2028', 'Trial year with real data'),
          (_d.date(2029, 1, 1), '1 Jan 2029', 'First monitoring year'), (_d.date(2030, 4, 30), '30 Apr 2030', 'First report and surrender')]
    yrs = ''.join(f'<span class="tl-y" style="left:{pos(_d.date(y,1,1))}%"></span>' for y in range(2027, 2031))
    m = ''.join(f'<div class="tl-m{" key" if i == 2 else ""}{" last" if i == 3 else ""}" style="left:{pos(d)}%"><i></i><b>{a}</b><span>{b}</span></div>' for i, (d, a, b) in enumerate(ms))
    return (f'<div class="tline" role="img" aria-label="Timeline: Parliament vote expected in the first quarter of 2027, trial year 2028, first monitoring year from 1 January 2029, first report and surrender by 30 April 2030">'
            f'<div class="tl-track"><div class="tl-done" style="width:{now}%"></div></div>{yrs}'
            f'<div class="tl-now" style="left:{now}%"><span>Today</span></div>{m}</div>')
TIMELINE = _timeline()


BAND = f"""<section class="band" id="countdown"><div class="wrap">
<div class="bhead"><div><p class="kicker">Free threshold check</p><h2>Near the line or over it? We&#39;ll confirm it, free.</h2></div><div><p>Send us a year of flights or voyages. You get a confirmed result, a one-page note for your accountable manager or owner, and a plan if you are coming into scope.</p><div class="row"><a class="btn go" href="contact.html?service=check">Book a free threshold check</a><a class="btn line" href="readiness-checklist.html">Get the readiness checklist</a></div><span class="bnote">No obligation. Reply within two working days.</span></div></div>
<div class="clock"><div class="count"><div class="cd-d"><span data-d>–</span><small>days to the expected first monitoring year</small></div><div class="cd-w"><span data-w>–</span><small>weeks</small></div></div>{TIMELINE}</div>
</div></section>"""

def article(file, title, h1, desc, crumb, lede, body, aside, sources, faq=None, related=None, og=None):
    rel = ''.join(f'<li><a href="{h}">{t}</a></li>' for t, h in (related or []))
    src = ' · '.join(f'<a href="{u}" rel="noopener">{t}</a>' for t, u in sources)
    b = f"""<div class="wrap"><div class="article"><article class="prose">
<p class="crumbs"><a href="index.html">Home</a> / <a href="{crumb[1]}">{crumb[0]}</a></p>
<h1>{h1}</h1>
{f'<p class="lede">{lede}</p>' if lede else ''}
<p class="meta">Carbon Heading. Updated {UPDATED_TEXT}.</p>
{body}
<p class="src">Sources: {src}. This guide is general information, not legal advice.</p>
</article>
<aside class="aside">{aside}{alerts(compact=True)}<div class="panel"><h3>Keep reading</h3><ul>{rel}</ul></div></aside></div></div>"""
    if faq:
        b += faq_html(faq, 'Common questions')
    b += BAND
    add(file=file, title=title, desc=desc, body=b, ogtype='article', og=h1,
        crumbs=[('Home', 'index.html'), crumb, (h1, file)], faq=faq,
        ld=[{"@type": "Article", "headline": h1, "description": desc, "datePublished": UPDATED, "dateModified": UPDATED,
             "author": {"@id": BASE + "#org"}, "publisher": {"@id": BASE + "#org"},
             "mainEntityOfPage": BASE + file, "image": BASE + "assets/og.png", "inLanguage": "en-GB"}])

AV_ASIDE = """<div class="panel dark"><h3>Are you over 1,000 t?</h3><p>Load a year of flights and see whether you are covered today and under the proposal. Runs in your browser.</p><a class="btn" href="aviation.html#check">Run the aviation check</a></div>"""
MA_ASIDE = """<div class="panel dark"><h3>Is your vessel in scope?</h3><p>Enter yearly fuel use, or load a voyage log, and see which proposals would catch it.</p><a class="btn" href="marine.html#check">Run the marine check</a></div>"""

ROUTE = f"""<div class="route">
<div class="wp done"><div class="when">17 July 2026</div><h3>Commission proposal</h3><p>One 1,000 t threshold for aircraft operators. Selected ship types from 400 GT from 2031.</p></div>
<div class="wp done"><div class="when">December 2026</div><h3>First positions</h3><p>Parliament&#39;s environment committee adds private yachts over 24 m. EU ministers fail to agree their position on 11 December, so talks continue.</p></div>
<div class="wp next"><div class="when">2027</div><h3>Positions and deal</h3><p>Parliament votes in plenary, expected in January or February. Ministers try again for a Council position, then both sides negotiate the final text.</p></div>
<div class="wp"><div class="when">1 January 2029, expected</div><h3>First monitoring year</h3><p>Newly covered operators monitor, report and surrender allowances.</p></div>
</div>"""

# ---------------------------------------------------------------- home
HOME_FAQ = [
    ('What is the EU ETS?', 'The EU Emissions Trading System is the EU&#39;s carbon market. Covered operators monitor and report their emissions every year and hand in one allowance for every tonne of CO2 (or CO2 equivalent) they emit. Aviation has been in it since 2012 and shipping since 2024.'),
    ('Which aircraft operators will be covered from 2029?', 'The European Commission has proposed a single threshold of 1,000 t CO2 a year for every aircraft operator, replacing the flight-count test that exempts most small commercial operators today. EU ministers have not yet agreed their own position: talks on 11 December 2026 ended without a deal and continue in 2027. Industry estimates put the number of newly covered operators at around 400.'),
    ('Will yachts and smaller ships be covered?', 'Today the EU ETS covers ships of 5,000 GT and above. The Commission has proposed adding selected cargo and offshore ship types from 400 GT from 2031, and the European Parliament&#39;s environment committee wants motorised private yachts over 24 m included from 2029. Neither is law yet.'),
    ('Do you file reports or buy allowances for us?', 'No. We are advisers. Your company signs and submits its own monitoring plan and reports and holds its own registry account. We prepare, check and train, so you stay in control and never depend on us to log in.'),
    ('We use Leon. Does that help?', 'Yes. Leon already records the fuel and Journey Log data the EU ETS needs. Our aviation check reads a Leon report export directly, and we have a <a href="leon-eu-ets-export.html">step-by-step guide</a> to setting it up.'),
    ('Is my data safe in the calculators?', 'Yes. Both calculators run entirely in your browser. Your flight or voyage log is never uploaded, stored or sent to us, and it is gone when you close the page.'),
]

DELIVER_HTML = f"""<section id="deliver"><div class="wrap dgrid">
<a class="notemock" href="downloads/sample-threshold-note.pdf?v=2" aria-label="Open a sample threshold note (PDF)"><span class="nm-doc">
<span class="nm-hd"><span class="nm-brand">carbon heading</span><span>EU ETS threshold note</span></span>
<span class="nm-for">Prepared for the accountable manager of Example Aviation Ltd <i>Sample</i></span>
<span class="nm-t">Exempt today. Covered from 2029 if the 1,000&nbsp;t threshold is adopted.</span>
<span class="nm-kpis"><span><em>Estimated CO2 a year</em><b>1,848&nbsp;t</b></span><span><em>Today</em><b class="nm-ok">Exempt</b></span><span><em>From 2029</em><b class="nm-bad">Covered</b></span></span>
<span class="nm-rows"><span><em>Allowance cost a year, at &euro;85</em><b>about &euro;100,000</b></span><span><em>Small Emitters Tool</em><b>Eligible</b></span><span><em>Monitoring plan needed by</em><b>1 January 2029</b></span></span>
<span class="nm-next"><em>What this means for you</em><span>Plan to submit a monitoring plan during 2028. Use the Small Emitters Tool, so no paid verifier.</span></span>
</span></a>
<div class="dcopy"><p class="kicker">What the free check gives you</p><h2>One page your accountable manager can act on</h2>
<ul class="dlist"><li><b>Where you stand</b><span>Today, and under every proposal on the table, from a full year of your own flights or voyages.</span></li>
<li><b>What it would cost</b><span>Tonnes with a surrender duty, priced at today&#39;s allowance price, with a range.</span></li>
<li><b>What to do next</b><span>The simplest route you qualify for, and the dates to work back from.</span></li></ul>
<p class="dmeta">Free &middot; Within two working days &middot; No obligation</p>
<div class="row"><a class="btn go" href="contact.html?service=check">Book a free threshold check</a><a class="btn line" href="downloads/sample-threshold-note.pdf?v=2">See a sample (PDF)</a></div></div>
</div></section>"""
PHOTO_HTML = """<section class="photoband" aria-label="Flight operations"><picture><source media="(max-width:900px)" srcset="assets/photo-apron-900.jpg"><img src="assets/photo-apron.jpg" width="1717" height="960" alt="A business jet taxiing on a wet apron at dusk" loading="lazy" decoding="async"></picture>
<div class="wrap pb-copy"><p class="kicker">Built around operations</p><p class="pb-q">Compliance should fit the way your operation already runs. Not the other way round.</p><p class="pb-s">We start from the data your ops platform already records: block times, fuel and the journey log.</p></div></section>"""

add(file='index.html', prio='1.0',
    title='Carbon Heading: EU ETS advisers for aircraft and ship operators',
    desc='Free EU ETS threshold checks for business aviation, yachts and small ships, and fixed-fee readiness for the 2029 changes. Calculators run in your browser.',
    og='EU ETS advisers for aircraft and ship operators',
    scripts=['aviation-calc.js', 'marine-calc.js', 'quick.js'], faq=HOME_FAQ,
    ld=[{"@type": "WebSite", "@id": BASE + "#site", "name": "Carbon Heading", "alternateName": ["CarbonHeading", "carbonheading.com", "Carbon Heading EU ETS"], "url": BASE, "publisher": {"@id": BASE + "#org"}, "inLanguage": "en-GB"}],
    body=f"""<div class="hero hhome">{GRAT}<div class="wrap"><div class="g">
<div><p class="kicker">EU ETS readiness for aviation and shipping</p>
<h1>Will the EU ETS cover you from 2029? <span class="thin">Find out in twenty seconds.</span></h1>
<p class="lede">From 2029 the EU plans one 1,000&nbsp;t threshold for every aircraft operator, and large yachts and smaller ships could follow. We check where you stand for free, then set you up to run compliance yourselves.</p>
<div class="row"><a class="btn go" href="#quick">Try the quick check</a><a class="btn line" href="contact.html">Book a free threshold check</a></div>
{PROOF}</div>
{quick('air', today=False)}
</div></div></div>

<div class="facts" aria-label="Key figures"><div class="wrap">
<div><b>1,000&nbsp;t</b><span>Proposed threshold for every aircraft operator</span></div>
<div><b>2028&ndash;29</b><span>When business flights could come into scope</span></div>
<div><b>&euro;80&ndash;85</b><span>Price of one allowance (1&nbsp;t CO2), December 2026</span></div>
<div><b>Q1 2027</b><span>Parliament vote expected, then talks on the final text</span></div>
</div><div class="wrap srcrow"><span>Built on official sources</span><a href="https://climate.ec.europa.eu/eu-action/transport-decarbonisation/reducing-emissions-aviation_en" rel="noopener">European Commission proposal</a><a href="https://www.eurocontrol.int/tool/small-emitters-tool" rel="noopener">EUROCONTROL Small Emitters Tool</a><a href="https://www.emsa.europa.eu/reducing-emissions/extension-ets/faq-extension-ets.html" rel="noopener">EMSA maritime ETS guidance</a><em>Independent. No affiliation.</em></div></div>

<section id="sectors"><div class="wrap">
<div class="split"><h2>Two checks, one rulebook</h2><p>Each full check reads your own data in the browser and shows your position under today&#39;s rules and under every proposal on the table.</p></div>
<div class="sectors">
<a class="sector" href="aviation.html"><svg class="art" viewBox="0 0 640 360" role="img" aria-label="Map of Europe with business aviation flight tracks, one highlighted from Malta to Paris–Le Bourget"><rect width="640" height="360" class="bg"/><path d="M71 0V360M149 0V360M228 0V360M307 0V360M385 0V360M464 0V360M542 0V360M621 0V360M0 347H640M0 240H640M0 133H640M0 26H640" class="grid"/><path d="M524 336L529 334L530 336L528 337L531 337L532 339L538 338L550 341L554 340L555 344L561 343L563 341L562 346L561 347L539 349L538 345L534 344L520 342L520 336L522 336L523 333L524 336ZM518 262L519 265L529 269L531 278L536 280L535 283L530 280L527 274L521 273L521 271L513 265L509 265L515 261L518 262ZM199 245L204 245L204 246L199 254L198 255L193 253L191 250L189 251L187 248L193 243L199 241L199 245ZM301 221L304 229L301 234L302 240L300 258L292 256L290 262L285 263L282 257L281 251L284 243L282 242L283 234L278 226L279 220L284 222L288 220L294 213L301 218L300 220L301 221ZM298 180L300 194L294 210L288 206L289 204L286 202L287 199L285 199L286 196L284 192L286 191L284 189L286 185L293 181L296 182L297 175L298 176L298 180ZM394 278L389 287L387 294L390 303L387 308L387 311L378 309L372 302L366 301L356 294L350 292L346 290L345 287L347 282L350 279L352 282L356 279L359 279L366 283L377 282L382 279L387 280L393 277L395 277L394 278ZM100 -8L177 -8L161 -8L164 -8L156 -6L163 -3L172 -4L171 1L166 3L164 6L162 6L153 9L146 8L137 9L127 6L128 8L126 10L117 10L118 12L117 13L111 13L102 10L96 12L91 21L83 17L75 19L67 25L64 23L61 25L60 23L65 20L72 14L77 9L78 5L82 4L84 0L100 0L107 -7L111 -8L103 -7L98 -4L93 -5L88 -8L100 -8ZM-8 -8L648 -8L648 368L-3 368L41 368L43 366L49 352L56 330L64 327L66 328L65 331L69 337L77 343L81 344L91 341L96 343L99 342L103 338L105 344L119 345L128 339L135 333L143 329L149 329L154 322L169 315L190 313L196 309L205 309L209 307L224 307L233 312L245 307L251 302L253 304L258 306L263 305L263 302L266 303L274 307L288 304L293 300L302 297L304 298L304 301L305 299L310 300L310 304L312 307L311 309L313 310L322 303L323 303L324 307L319 315L315 319L314 322L316 328L322 334L324 342L317 354L308 364L307 367L309 368L648 368L648 306L648 325L648 313L641 308L631 307L628 320L625 319L616 322L609 319L605 310L602 311L594 308L593 311L590 312L591 310L584 311L581 310L590 308L593 304L578 305L579 302L582 301L582 299L577 296L575 290L577 289L578 283L563 277L565 275L564 271L565 269L567 271L569 276L570 274L572 275L576 273L572 273L570 268L574 264L571 262L572 259L569 255L572 250L560 251L560 250L561 240L563 239L570 231L578 230L581 233L585 233L587 232L585 230L588 229L589 230L589 232L605 232L606 231L602 229L605 226L619 224L611 223L607 220L606 218L608 214L620 215L626 214L634 217L641 216L648 206L648 196L648 220L648 84L648 146L648 101L646 100L648 100L648 101L648 85L648 98L645 97L646 95L643 98L634 100L631 106L625 114L615 117L615 120L617 126L614 136L606 138L607 133L604 134L602 142L604 142L600 148L598 165L597 167L592 167L588 172L588 181L581 187L585 190L589 196L589 200L593 207L606 214L605 218L602 219L592 217L588 219L582 219L578 225L570 229L561 238L562 233L571 227L560 227L558 224L556 222L544 219L539 222L534 220L528 224L523 224L525 231L530 233L532 237L525 232L522 233L526 238L526 241L521 235L518 234L518 238L522 241L517 240L516 235L509 231L509 229L510 227L505 229L505 239L516 258L513 259L514 256L510 255L508 256L509 258L510 261L512 261L508 264L504 264L515 269L522 275L526 277L527 280L527 290L519 282L512 285L514 291L517 292L519 295L514 297L510 293L507 292L507 293L512 307L512 312L514 316L507 309L505 309L503 316L502 316L501 311L497 304L495 305L494 310L489 303L490 296L481 285L486 279L490 279L493 276L510 284L509 282L513 281L513 279L508 278L502 273L500 275L495 274L487 276L485 272L484 275L481 275L479 269L476 264L478 263L481 264L481 261L476 261L469 254L462 239L454 234L453 231L455 231L453 226L455 220L455 209L457 202L451 198L446 192L442 189L443 188L441 188L430 180L417 175L420 175L428 179L415 167L407 164L401 165L400 162L388 151L387 149L393 148L385 141L384 139L383 131L378 126L374 126L369 136L367 136L364 131L362 123L366 119L364 116L361 118L357 116L354 119L346 123L345 123L346 121L342 123L342 128L346 134L344 137L342 136L342 139L344 149L349 154L363 163L370 182L378 192L388 199L404 199L403 202L400 205L399 208L418 217L432 226L440 235L440 238L438 244L434 241L430 234L424 233L420 229L416 230L411 237L409 245L410 248L414 249L418 253L419 261L418 263L416 263L411 266L409 274L405 278L402 284L397 284L395 282L395 279L398 276L399 272L399 270L400 268L404 267L404 263L396 240L390 239L384 235L384 230L382 226L375 227L377 224L374 223L370 223L365 214L354 213L348 208L335 195L332 191L327 188L325 189L325 186L318 177L315 176L315 171L312 165L310 155L295 147L287 145L284 147L275 157L264 161L255 168L253 171L246 174L234 171L233 168L229 168L229 166L223 168L216 165L213 163L201 172L197 179L198 184L201 191L199 192L200 198L182 212L166 217L161 222L163 225L159 227L144 250L146 260L153 267L141 276L137 288L138 291L129 292L124 296L119 305L115 310L111 308L106 310L100 309L81 310L76 315L68 317L65 323L64 322L63 324L61 325L54 322L51 313L49 312L49 310L52 306L49 308L41 300L41 298L40 300L32 301L26 304L14 302L8 304L11 295L11 289L10 284L11 276L10 273L13 274L11 272L4 273L4 269L8 267L9 261L11 260L9 261L6 267L2 268L0 266L2 254L6 250L10 238L10 234L13 218L11 207L12 204L10 202L11 198L10 198L10 195L13 191L11 191L12 188L11 187L11 183L7 184L9 180L4 176L5 172L10 169L15 169L20 166L20 163L28 159L38 164L57 162L78 167L93 165L102 168L104 166L113 169L118 168L124 166L126 164L130 142L132 139L131 138L130 140L132 121L136 125L139 131L141 133L137 123L131 118L130 116L133 117L131 105L121 100L116 93L118 89L115 87L116 84L122 85L118 83L110 83L111 80L106 79L106 77L101 77L100 75L88 72L82 72L80 69L76 68L81 65L77 62L83 62L80 61L75 61L75 57L99 51L102 52L107 57L111 55L117 55L118 56L119 54L121 55L128 55L125 51L124 43L121 37L120 33L130 33L131 39L147 41L156 38L151 36L152 32L171 24L174 20L174 10L177 6L188 3L203 -4L216 -4L206 -5L204 -7L204 -8L210 -8L214 -5L217 -6L216 -7L212 -8L215 -8L211 -8L648 -8L-8 -8ZM374 325L373 325L374 324L374 325ZM369 225L367 224L369 225ZM339 309L337 309L337 308L339 309ZM411 176L418 176L420 178L418 178L413 178L411 176ZM420 173L412 173L407 171L420 173ZM413 170L409 170L408 167L414 168L415 169L413 170ZM110 37L109 38L108 37L110 37ZM118 42L118 43L115 43L114 43L114 41L118 42ZM648 107L645 105L645 103L648 107ZM587 327L585 327L585 322L588 318L593 316L593 318L591 324L587 327ZM577 337L576 338L575 337L575 334L576 330L577 330L577 337ZM587 314L586 313L587 312L587 314ZM574 305L573 305L572 302L573 303L574 305ZM573 310L578 306L579 307L573 310ZM551 305L550 306L548 303L551 300L551 305ZM547 303L545 304L545 302L547 301L547 303ZM550 317L548 318L549 316L550 317ZM548 311L547 309L549 310L548 311ZM571 287L574 288L575 289L571 290L567 289L571 287ZM559 293L560 291L563 290L559 293ZM556 309L554 309L556 308L558 306L559 306L556 309ZM565 313L563 315L562 313L563 313L564 312L565 313ZM532 292L531 293L532 290L533 290L532 292ZM534 297L533 298L533 295L534 296L534 297ZM535 309L535 311L532 312L532 310L535 309ZM542 294L541 296L542 294ZM542 288L542 289L538 285L539 283L542 285L542 288ZM546 291L545 293L542 290L546 291ZM538 306L537 304L538 306ZM560 278L558 279L556 277L558 275L556 271L558 270L561 271L560 278ZM565 254L567 259L567 261L566 260L567 262L561 261L560 260L562 258L561 257L559 259L557 258L556 257L557 255L561 253L565 254ZM523 259L521 259L520 257L523 259ZM525 258L526 256L525 258ZM537 266L535 266L534 264L534 262L537 266ZM553 231L551 231L549 230L551 229L553 231ZM549 240L548 244L546 242L544 244L543 240L547 241L550 239L549 240ZM539 227L537 228L535 226L536 223L539 224L539 227ZM558 237L553 237L556 235L558 237ZM327 352L324 354L326 351L327 352ZM131 113L130 115L128 111L131 113ZM133 11L130 13L126 11L129 9L133 11ZM313 179L313 182L309 181L309 180L313 179ZM283 260L282 262L281 259L283 260ZM280 218L278 219L279 216L281 216L280 218ZM217 243L210 241L210 239L216 239L217 243ZM174 268L171 268L172 267L174 268ZM172 263L172 264L169 263L170 261L174 259L175 260L172 263ZM378 329L376 330L375 326L378 329ZM389 153L386 151L389 153ZM382 133L380 134L376 131L378 128L382 133ZM383 138L380 138L380 137L381 136L383 138ZM388 147L384 144L381 139L388 147ZM388 156L387 156L383 151L388 156ZM391 155L392 156L390 155L389 154L391 155ZM377 140L374 135L375 129L377 133L377 140ZM426 181L428 182L423 180L426 181ZM473 275L476 281L472 281L471 278L469 279L470 276L472 276L473 273L473 275ZM478 287L479 289L478 289L477 290L474 287L475 284L478 287ZM475 270L473 270L473 267L475 265L475 270ZM476 276L474 273L476 276ZM465 252L465 253L462 252L458 246L459 244L463 245L461 247L463 251L465 252ZM520 284L518 284L519 283L520 284ZM512 322L510 322L510 318L513 320L512 322ZM549 295L547 295L548 293L550 294L549 295ZM535 302L533 301L534 300L535 302Z" class="land"/><path d="M263 162Q246 92 188 48M245 106Q193 168 192 250M295 123Q382 245 526 284M335 61Q281 99 263 162M410 66Q346 192 377 329M93 230Q191 195 245 106M192 250Q266 205 295 123M377 329Q350 225 263 162M188 48Q296 97 410 66M93 230Q139 258 192 250" class="rt"/><path d="M377 329Q316 166 188 48" class="hi"/><g class="dot"><circle cx="377" cy="329" r="3.5"/><circle cx="263" cy="162" r="3.5"/><circle cx="245" cy="106" r="3.5"/><circle cx="188" cy="48" r="3.5"/><circle cx="295" cy="123" r="3.5"/><circle cx="335" cy="61" r="3.5"/><circle cx="192" cy="250" r="3.5"/><circle cx="526" cy="284" r="3.5"/><circle cx="410" cy="66" r="3.5"/><circle cx="93" cy="230" r="3.5"/></g><text x="385" y="323" class="code">LMML</text><text x="196" y="42" class="code">LFPB</text></svg><h3>Business and private aviation</h3><div class="fig">1,000&nbsp;t<small>proposed single threshold for every aircraft operator, expected from 2029</small></div><ul><li>Reads a flight log from your ops platform, including Leon exports</li><li>Today&#39;s exemption, the proposal, simplified reporting and CORSIA</li><li>Results per aircraft and per flight</li></ul><span class="go">Run the aviation check</span></a>
<a class="sector" href="marine.html"><svg class="art" viewBox="0 0 640 360" role="img" aria-label="Map of the central Mediterranean with a yacht track from Valletta past Naples to Monaco"><rect width="640" height="360" class="bg"/><path d="M124 0V360M262 0V360M400 0V360M538 0V360M0 180H640" class="grid"/><path d="M644 341L648 341L648 339L648 349L648 362L648 352L638 352L636 349L636 345L637 340L639 341L641 336L644 341ZM632 218L635 223L648 228L648 248L648 238L638 236L638 232L627 223L621 221L617 222L628 215L632 218ZM73 188L81 189L82 191L76 202L73 204L71 205L63 202L62 198L59 196L55 199L52 197L52 194L63 185L73 181L74 181L74 184L73 188ZM252 148L257 162L252 170L254 179L250 210L248 211L236 207L233 217L231 219L225 219L218 209L218 199L219 190L222 190L222 186L218 183L220 169L217 162L212 157L213 147L217 150L223 149L229 146L241 135L242 137L247 139L251 143L250 146L252 148ZM248 79L247 84L249 88L250 102L245 111L245 120L240 130L229 123L231 119L227 117L227 111L224 111L226 106L222 100L225 98L222 95L227 88L236 84L238 82L243 82L244 71L247 73L248 79ZM416 244L406 260L403 271L403 276L406 279L405 280L408 286L403 294L403 299L394 298L388 296L382 289L376 284L370 284L367 283L349 271L343 267L338 268L332 264L329 258L332 250L337 245L342 251L346 249L349 245L354 246L355 247L367 253L374 251L380 251L386 250L394 246L403 247L414 242L417 242L416 244ZM-8 -8L648 -8L648 368L648 145L648 368L-8 368L-8 322L-5 318L13 308L21 305L58 302L68 296L83 295L90 292L117 292L132 301L144 295L153 293L159 290L161 286L165 285L168 288L177 291L186 289L185 285L191 286L204 293L229 288L238 281L253 276L257 277L256 280L257 283L259 281L259 279L264 279L267 281L267 287L271 293L270 296L273 298L278 292L283 290L288 286L291 285L293 293L289 297L284 306L276 312L275 318L278 328L290 337L291 348L293 351L286 364L281 368L263 368L648 368L648 -8L648 177L648 144L648 154L642 153L641 156L645 160L643 163L644 165L648 165L648 175L648 169L646 167L643 167L640 170L647 176L648 179L647 181L643 179L639 172L632 171L631 172L633 177L639 182L638 183L631 180L629 172L618 166L616 162L618 159L610 162L611 167L609 176L609 179L616 187L618 193L627 203L629 210L625 212L624 211L625 207L620 204L618 205L616 207L617 210L620 215L622 215L615 220L609 221L621 225L624 228L628 228L631 233L636 234L639 239L647 242L648 244L648 264L634 251L621 256L625 259L626 266L631 267L634 272L625 276L623 275L623 272L619 269L614 267L613 268L622 293L622 301L625 308L620 305L614 296L613 295L610 296L606 304L606 308L605 307L603 305L603 299L595 287L592 288L590 297L586 293L581 285L581 281L584 277L584 274L581 268L574 264L573 260L569 256L574 251L576 245L584 246L588 240L592 240L618 253L618 250L624 249L626 247L625 246L616 244L605 236L602 239L592 237L578 240L574 234L574 239L570 240L568 238L565 228L562 224L559 223L559 221L559 219L562 218L568 220L570 219L569 215L559 216L551 207L546 204L543 196L538 190L538 187L534 178L521 170L519 165L522 167L523 165L519 156L523 146L523 136L522 129L526 121L526 116L515 110L514 106L507 99L500 94L500 92L497 92L478 79L471 78L456 71L461 71L475 77L452 58L438 52L427 53L426 48L414 39L405 30L403 27L408 26L413 26L399 14L397 11L397 1L396 -3L390 -8L380 -8L371 6L370 6L362 -4L361 -8L359 -8L366 -8L323 -8L325 -7L328 -1L332 1L330 6L328 7L325 6L324 10L328 28L336 36L342 39L360 51L367 66L373 83L377 90L396 106L405 110L426 110L432 112L432 117L425 122L425 126L443 136L458 142L468 150L481 156L492 167L495 172L496 176L492 186L485 182L479 170L468 169L462 166L460 162L456 162L453 164L446 175L442 185L442 189L444 193L450 195L458 202L460 216L458 219L454 218L448 220L444 223L443 226L442 237L435 243L429 254L420 254L418 251L418 246L419 243L423 241L425 235L424 230L427 226L433 225L433 218L430 215L428 203L419 180L416 178L408 178L398 171L398 169L399 166L398 163L395 157L393 156L382 158L385 154L381 151L374 151L374 149L368 139L365 136L352 134L347 135L346 134L341 129L335 127L319 110L312 105L307 98L298 93L293 94L292 93L295 92L294 89L288 81L284 79L282 74L276 73L276 65L274 59L271 54L267 38L255 32L242 25L228 21L222 24L207 40L187 47L171 59L167 65L155 69L146 68L143 66L135 64L133 60L126 59L126 56L116 59L103 55L98 51L94 52L76 65L70 75L71 87L77 98L74 99L73 102L76 105L76 110L69 116L50 127L44 134L15 142L6 150L11 154L6 157L3 158L-8 176L-8 323L-8 -8L-8 0L-8 -8L648 -8L-8 -8ZM381 323L378 322L380 321L381 323ZM371 155L369 155L369 153L371 153L371 155ZM319 297L315 296L316 294L318 294L319 297ZM445 72L458 73L460 75L457 75L448 75L445 72ZM460 67L446 68L438 64L442 64L447 66L460 67ZM449 62L441 62L439 61L440 58L450 59L452 61L449 62ZM642 212L641 213L639 213L637 209L642 212ZM645 210L644 211L645 208L647 206L645 210ZM273 77L274 82L271 81L266 81L266 79L272 78L273 77ZM220 214L218 217L217 212L220 214ZM215 143L213 144L214 140L216 140L215 143ZM105 186L93 182L92 178L98 177L103 179L105 184L105 186ZM30 228L25 228L25 225L26 224L30 228ZM26 219L25 221L20 219L22 215L23 213L29 212L31 213L31 215L26 219ZM388 329L384 330L382 329L382 325L385 326L388 329ZM406 34L402 31L406 34ZM395 1L391 2L384 -4L388 -8L395 1ZM395 9L396 10L391 8L391 6L393 6L395 9ZM405 24L404 25L397 19L393 11L407 23L405 24ZM405 39L405 40L404 39L396 30L405 39ZM410 37L412 40L408 37L407 36L410 37ZM386 12L386 14L384 12L381 4L382 -1L380 -5L381 -6L385 1L386 12ZM472 80L476 83L466 79L472 80ZM555 238L555 242L560 247L559 249L552 248L550 244L547 246L549 240L552 240L553 235L555 238ZM562 259L565 262L563 262L560 264L555 258L557 255L559 257L562 259ZM557 230L553 231L554 225L557 222L557 230ZM559 240L557 241L556 237L555 235L556 235L559 240ZM540 200L541 202L535 199L528 190L530 187L533 187L536 188L533 192L537 199L540 200ZM636 255L633 255L633 254L634 252L636 255ZM622 317L622 319L619 318L619 311L623 315L622 317Z" class="land"/><path d="M386 328C388 324 396 314 400 306C404 298 409 287 412 277C415 267 417 256 417 248C417 240 414 238 411 230C408 222 402 208 397 198C392 188 386 177 383 169C380 161 385 155 379 151C373 147 358 150 345 144C332 138 316 125 303 115C290 105 279 95 270 86C261 77 260 69 251 63C242 57 228 53 218 50C208 47 196 47 191 46" class="hi dash"/><g class="dot"><circle cx="386" cy="328" r="4"/><circle cx="379" cy="150" r="4"/><circle cx="191" cy="46" r="4"/></g><text x="324" y="332" class="code">Valletta</text><text x="388" y="154" class="code">Naples</text><text x="137" y="37" class="code">Monaco</text></svg><h3>Yachts and ships under 5,000&nbsp;GT</h3><div class="fig">24&nbsp;m<small>private yachts above this length in the Parliament committee&#39;s position, from 2029</small></div><ul><li>Quick estimate from yearly fuel, or a full voyage log</li><li>100&nbsp;% and 50&nbsp;% voyage rules, berth emissions, methane and nitrous oxide</li><li>Today&#39;s rules, the Commission proposal and the Parliament position</li></ul><span class="go">Run the marine check</span></a>
</div>
<p class="opsrow">Step-by-step export guides for <a href="leon-eu-ets-export.html">Leon</a><a href="fl3xx-eu-ets-export.html">FL3XX</a><a href="foreflight-eu-ets-export.html">ForeFlight</a><a href="schedaero-eu-ets-export.html">Schedaero</a><a href="myairops-eu-ets-export.html">myairops</a><a href="spreadsheet-eu-ets-flight-log.html">spreadsheets</a><small>Independent guides. No affiliation with these platforms.</small></p>
</div></section>

{DELIVER_HTML}

{PHOTO_HTML}


<section id="services"><div class="wrap">
<div class="split"><h2>Set up once. Run it yourselves.</h2><p>Fixed fees, delivered remotely. Your company signs and submits every plan and report: we prepare, check and train.</p></div>
<div class="fares">
<div class="fare"><span class="tag">Start here</span><h3>Threshold check</h3><div class="price">Free</div><ul><li>Your full year run through the check and confirmed by us</li><li>A one-page note for your accountable manager or owner (<a href="downloads/sample-threshold-note.pdf?v=2">see a sample</a>)</li><li>A yearly re-check and alerts as the law changes</li></ul><div class="meta">Remote, within two working days</div><a class="btn" href="contact.html?service=check">Book your free check</a></div>
<div class="fare pick"><span class="tag">Most operators start here once in scope</span><h3>Readiness pack</h3><div class="price">€2,500 <small>from, one-off</small></div><ul><li>Monitoring plan using the simplest route you qualify for</li><li>Help opening your Union Registry account</li><li>Emissions procedure, data checks and half-day training</li><li>Yearly allowance budget</li></ul><div class="meta">Remote, fixed fee</div><a class="btn go" href="contact.html?service=readiness">Ask for a quote</a></div>
<div class="fare"><span class="tag">Every year</span><h3>Ongoing support</h3><div class="price">€150 <small>a month, from</small></div><ul><li>Reminders before every deadline</li><li>Help with the annual report and verification</li><li>Plan updates when your fleet changes</li><li>Notes on rule changes that affect you</li></ul><div class="meta">Monthly, cancel any time</div><a class="btn line" href="contact.html?service=support">Ask about support</a></div>
</div>
<div class="more"><div><h3>Also available</h3><p>An annual report check, a simplified reporting review for operators already in the ETS, ops platform set-up, CORSIA and non-CO2, marine readiness and team training.</p></div><a class="btn line" href="services.html">See every service and price</a></div>
<a class="planrow" href="readiness-planner.html"><span class="pr-k">Free readiness planner</span><b>Your EU ETS plan, with dates</b><span class="pr-t">Five questions, every step dated to your first surrender, added to your calendar.</span><span class="pr-go">Build my plan</span></a>
<p class="small" style="margin-top:20px">Prices exclude VAT. Marine readiness is quoted per fleet.</p>
</div></section>

<section class="dkband lawband" id="trust"><div class="wrap">
<div class="lawhead"><div><p class="kicker">Guides, kept current</p><h2>Where the law stands</h2></div><p>Plain-English guides to the proposals, checked against the official texts and updated when anything moves. Last update {UPDATED_TEXT}.</p></div>
<div class="lawcards">
<a href="eu-ets-1000-tonne-threshold.html"><span class="lc-k">Aviation</span><b>The 1,000&nbsp;t threshold: who it would catch, and when</b><span class="lc-f">Read the guide</span></a>
<a href="eu-ets-superyachts.html"><span class="lc-k">Marine</span><b>Yachts and the EU ETS: what the review does and doesn&#39;t say</b><span class="lc-f">Read the guide</span></a>
<a href="leon-eu-ets-export.html"><span class="lc-k">Ops platforms</span><b>Exporting an EU ETS flight log from Leon, step by step</b><span class="lc-f">Read the guide</span></a>
</div>
<p class="lawmore"><a href="updates.html">Law updates</a><a href="is-the-eu-ets-extension-law-yet.html">Is it law yet?</a><a href="guides.html">All guides</a><a href="eu-ets-deadlines.html">EU ETS deadlines</a><a href="readiness-planner.html">Readiness planner</a></p>
<div class="principles">
<div><h3>Advisory only</h3><p>We never file on your behalf or hold your registry credentials.</p></div>
<div><h3>Independent</h3><p>No link to verifiers, ops platforms or allowance brokers, and we never verify work we prepared.</p></div>
<div><h3>Built around operations</h3><p>We start from the data your ops platform already records, not from a blank template.</p></div>
</div>
</div></section>
""" + faq_html(HOME_FAQ) + BAND)

AV_FAQ = [
    ('Is my operation exempt from the EU ETS today?', 'A commercial operator is exempt if it operates fewer than 243 flights in each of three consecutive four-month periods, or emits less than 10,000 t CO2 a year on counted flights. A non-commercial operator is exempt below 1,000 t a year. The check tests all three.'),
    ('What does the 1,000 t threshold mean in flying hours?', 'About 316 t of jet fuel. On counted flights that is roughly 390 block hours in a Challenger 350, 540 in a Citation XLS, 870 in a CJ3, or about 1,050 in a King Air 350.'),
    ('Which flights count toward the threshold?', 'Every flight departing from or arriving at an airport in the European Economic Area, including arrivals from Switzerland and the UK. Flights by aircraft under 5,700 kg maximum take-off mass, and excluded flights such as medical or search and rescue, do not count.'),
    ('How accurate is the check?', 'It is a screening estimate. When your log has actual fuel figures it uses them; otherwise it uses block time and an average burn rate per type, which you can change. Official reporting uses EUROCONTROL&#39;s Small Emitters Tool or an approved monitoring plan.'),
    ('What period should my flight log cover?', 'One full calendar year, from 1 January to 31 December, because the threshold is tested per calendar year. Use your latest complete year. If you load several years, each one gets its own result. A shorter log is scaled up to a year, so treat that as an estimate.'),
    ('Does my flight log leave my computer?', 'No. The file is read by your browser and never uploaded, stored or sent anywhere. Close the page and it is gone.'),
]
AV_BODY = f'''<div class="hero">{GRAT}<div class="wrap"><div class="g">
<div><p class="kicker">EU ETS threshold check for business aviation</p>
<h1>The exemption is set to shrink to 1,000&nbsp;t. <span class="thin">Know where you stand.</span></h1>
<p class="lede">From 2029 the EU plans one emissions threshold for every aircraft operator, and the 243-flight exemption goes. Estimate your fleet in twenty seconds, or load a year of flights for the real answer.</p>
<div class="row"><a class="btn go" href="#check">Check with your flight log</a><a class="btn line" href="eu-ets-1000-tonne-threshold.html">Read the guide</a></div>
{PROOF}</div>
{quick('air')}
</div></div></div>

<section id="check"><div class="wrap">
<div class="head"><div><p class="kicker">Full check</p><h2>Check your operation</h2></div><p>Upload a flight log exported from your ops platform. Several files, such as four quarterly exports, are combined. You&#39;ll see today&#39;s position, the position under the proposal and what it would take to comply.</p></div>
<p class="period"><b>Which period?</b> One full calendar year, 1 January to 31 December, because the EU ETS threshold is tested per calendar year. Use your latest complete year. Load several years and you get a result for each. A shorter log still works: anything over a month is scaled up to a year, but a full year gives the real answer.</p>
<div class="tool">
<div class="controls">
  <label>Operator<input type="text" id="opname" placeholder="Your company"></label>
  <div class="seg" role="radiogroup" aria-label="Operator type">
    <label><input type="radio" name="optype" id="opcom" value="c" checked> Commercial (AOC)</label>
    <label><input type="radio" name="optype" id="opnon" value="n"> Non-commercial</label>
  </div>
  <label>Allowance price, € per t<input type="number" id="price" min="0" step="1" value="85" style="width:150px"></label>
  <label id="yearwrap" hidden>Year<select id="year"></select></label>
  <span class="file"><button type="button" tabindex="-1">Upload flight log (CSV)</button><input type="file" id="file" multiple accept=".csv,text/csv" aria-label="Upload flight log CSV"></span>
  <button class="line" type="button" id="pastebtn">Paste</button>
  <button class="line" type="button" id="samplebtn">Show example</button>
  <div class="priv">{LOCK}<span>Your file is read on this device only. Nothing is uploaded, stored or sent to us. <span id="source"></span></span></div>
</div>
<div id="pastebox" class="pastebox" hidden>
  <label for="paste" class="small">Paste CSV with a header row: Date, Registration, Type, From, To, Block hours, Fuel kg, Excluded</label>
  <textarea id="paste" rows="7"></textarea>
  <button type="button" id="pastego" style="margin-top:10px">Check pasted log</button>
</div>
<div id="mapbox" class="pastebox" hidden>
  <h3 style="font-size:22px;margin:4px 0 4px">Match your columns</h3>
  <p class="small" style="margin:0 0 14px">We didn&#39;t recognise every column name in your file. Tell us which column holds what; nothing is uploaded.</p>
  <div class="form" id="mapgrid" style="padding:0;border:0"></div>
  <div class="row" style="margin-top:16px"><button type="button" id="mapgo">Use these columns</button><button type="button" class="line" id="mapcancel">Cancel</button><span class="small" id="maperr" style="color:var(--bad)"></span></div>
</div>
<div id="warn" class="warn" role="status"></div>
<div class="readout" aria-live="polite">
  <div class="dial">
    <div class="small">Estimated CO2 a year, on flights counted for the thresholds</div>
    <div><span class="big" id="bigco2">–</span> <span class="unit">t CO2</span></div>
    <div class="small" id="dialsub"></div>
    <div class="verdict">
      <div class="v" id="vnow"><span>Today&#39;s rules</span><b>–</b></div>
      <div class="v" id="vprop"><span>Proposed 1,000 t threshold</span><b>–</b></div>
    </div>
    <div class="small" id="sampleflag" hidden>Example data for a fictional operator with three aircraft.</div>
    ''' + emailres(True) + '''
  </div>
  <div class="strips">
    <div class="strip"><div><h3>Against the thresholds</h3><div class="small">t CO2 a year, log scale</div></div><div class="scale" id="scale"></div></div>
    <div class="strip"><div><h3>Flights per four-month period</h3><div class="small">commercial exemption needs all under 243</div></div><div class="bars" id="periods"></div></div>
    <div class="strip"><div><h3>Allowance cost</h3><div class="small">a year, for flights with a surrender duty</div></div><div><div class="val" id="allow">–</div><div class="small" id="allowsub"></div></div></div>
    <div class="strip"><div><h3>Simplified reporting</h3><div class="small">EUROCONTROL Small Emitters Tool</div></div><div><div class="val" id="simple">–</div><div class="small" id="simplesub"></div></div></div>
    <div class="strip"><div><h3>Non-CO2 monitoring</h3><div class="small">jet flights inside the EEA</div></div><div><div class="val" id="nonco2">–</div><div class="small">Turboprops are not subject to it.</div></div></div>
    <div class="strip"><div><h3>CORSIA</h3><div class="small">over 10,000 t on international flights</div></div><div><div class="val" id="corsia">–</div><div class="small" id="corsiasub"></div></div></div>
  </div>
</div>
<div class="cta"><p id="ctatext"></p><a class="btn" id="ctabtn" href="contact.html?topic=aviation&amp;service=check">Talk to us about 2029</a></div>
</div>
<div class="two">
  <div class="panel"><h3>Your result in words</h3><div class="note" id="note"></div>
    <div class="row" style="margin-top:16px"><button type="button" class="line" id="copynote">Copy</button><span class="small" id="copied"></span></div></div>
  <div class="panel"><h3>By aircraft</h3>
    <div class="scroll"><table class="stack" id="aircraft"><thead><tr><th>Registration</th><th>Type</th><th class="n">Flights</th><th class="n">t CO2</th></tr></thead><tbody></tbody></table></div>
    <h3 style="margin-top:28px">Burn rates</h3>
    <p class="small" style="margin-top:-6px">Average fuel per block hour, used when a flight has no fuel figure. Enter your own averages for a closer result.</p>
    <div class="scroll"><table id="rates"><thead><tr><th>Type</th><th>Model</th><th class="n">kg per hour</th></tr></thead><tbody></tbody></table></div>
  </div>
</div>
<div class="tool" style="margin-top:24px"><details><summary>Every flight and how it was counted</summary>
  <div class="row"><button type="button" class="line" id="copycsv">Copy results as CSV</button><span class="small" id="copied2"></span></div>
  <div class="scroll"><table id="flights" class="tbl-small"><thead><tr><th>Date</th><th>Reg</th><th>Type</th><th>From</th><th>To</th><th>Scope</th><th class="n">Fuel kg</th><th class="n">t CO2</th><th>Note</th></tr></thead><tbody></tbody></table></div>
  <div class="row"><button type="button" class="line" id="more" hidden>Show all flights</button></div>
</details>
<details><summary>Flight log format</summary>
  <p>One row per flight with a header row, comma or semicolon separated. Most ops platforms can export this. Column names can vary a little (ADEP, ADES, Tail).</p>
  <pre id="template" class="mono">Date,Registration,Type,From,To,Block hours,Fuel kg,Excluded
2026-03-02,9H-ABC,CL35,LMML,LIRF,1:25,,
2026-03-02,9H-ABC,CL35,LIRF,LMML,1.4,1150,
2026-03-04,9H-XYZ,C25B,LMML,LICC,0.6,,medical</pre>
  <div class="row"><button type="button" class="line" id="copytpl">Copy template</button><span class="small" id="copied3"></span></div>
  <ul><li><b>Date</b>: YYYY-MM-DD or DD/MM/YYYY. <b>Type</b>: ICAO type designator. <b>From / To</b>: ICAO airport codes.</li>
  <li><b>Block hours</b>: decimal or h:mm, used with the burn rate. <b>Fuel kg</b>: actual fuel used, if known; takes priority.</li>
  <li><b>Excluded</b>: any text (medical, training, state) removes a flight that falls under an ETS exclusion.</li></ul>
  <p>Any ops platform works: if your column names differ, the check asks you to match them. See <a href="flight-log-export.html">exporting from your ops software</a>.</p>
  <p><b>Using Leon?</b> Build a flight report with Date ADEP [JL][UTC], Registration, ICAO aircraft type, ADEP ICAO [JL], ADES ICAO [JL], Block time [JL][DEC], Fuel used [JL][kg] and EU ETS Annex I exceptions [CO2 report], export it as CSV and load it here as it is. Journey Log values are used ahead of planned ones.</p>
</details>
<details><summary>How the check works</summary>
  <ul><li>CO2 = fuel (t) × 3.16, the standard factor for Jet A-1.</li>
  <li><b>Counted for the thresholds</b>: every flight departing or arriving at an EEA airport, including arrivals from Switzerland and the UK.</li>
  <li><b>Allowances</b>: flights with a surrender duty today: within the EEA (except between an outermost region and its own country, exempt to 2030), and from the EEA to Switzerland or the UK.</li>
  <li><b>Today</b>: a commercial operator is exempt with fewer than 243 flights in each four-month period, or under 10,000 t CO2 a year; a non-commercial operator under 1,000 t.</li>
  <li><b>Proposal</b>: one threshold of 1,000 t for all operators, no flight test (European Commission proposal COM(2026) 616).</li>
  <li>Aircraft under 5,700 kg maximum take-off mass are left out. A log shorter than about 11 months is scaled up to a year.</li></ul>
</details></div>
</div></section>

<section id="change"><div class="wrap">
<div class="split"><h2>Most small operators are outside the ETS today. That is about to change.</h2>
<p>The Commission has proposed one threshold of 1,000 t CO2 a year for every operator. EU environment ministers have not yet agreed their position: talks on 11 December 2026 ended without a deal. Industry estimates put the number of newly covered operators at around 400.</p></div>
{ROUTE}
<p style="margin-top:40px"><a class="btn line" href="eu-ets-1000-tonne-threshold.html">Read the full guide</a></p>
</div></section>
''' + why_now() + alerts('aviation') + faq_html(AV_FAQ) + BAND
AV_BODY = AV_BODY.replace('{ROUTE}', ROUTE).replace('{LOCK}', LOCK)
add(file='aviation.html', prio='0.9',
    title='EU ETS threshold check for business aviation | Carbon Heading',
    desc='Free calculator: load your flight log and see if you are exempt from the EU ETS today and under the proposed 1,000 t threshold from 2029. Runs in your browser.',
    og='EU ETS threshold check for business aviation',
    scripts=['aviation-calc.js', 'marine-calc.js', 'quick.js', 'sample-flights.js', 'aviation-app.js'], faq=AV_FAQ,
    crumbs=[('Home', 'index.html'), ('Aviation', 'aviation.html')],
    ld=[{"@type": "WebApplication", "name": "EU ETS threshold check for business aviation", "url": BASE + "aviation.html", "applicationCategory": "BusinessApplication", "operatingSystem": "Any (runs in the browser)", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "provider": {"@id": BASE + "#org"}}],
    body=AV_BODY)

# ---------------------------------------------------------------- marine tool
MA_FAQ = [
    ('Are yachts covered by the EU ETS?', 'Not today. The EU ETS covers ships of 5,000 GT and above that carry cargo or passengers for commercial purposes. The European Parliament&#39;s environment committee voted on 7 December 2026 to add motorised private yachts over 24 m from 2029. That is a negotiating position, not law: the Council and Parliament still have to agree the final text.'),
    ('Which smaller ships could be brought in?', 'The Commission has proposed bringing selected cargo and offshore ship types from 400 GT into the EU ETS from 2031. General cargo and offshore ships of 400 to 5,000 GT already report their emissions under the EU MRV Regulation since 2025.'),
    ('How much of a voyage counts?', '100 % of emissions on voyages between two EU or EEA ports and at berth in them, and 50 % of emissions on voyages between an EU or EEA port and a port outside. Voyages between an outermost region, such as the Canaries or Madeira, and its own country are exempt from allowances until 2030.'),
    ('Which greenhouse gases count for ships?', 'Carbon dioxide, and from 2026 also methane and nitrous oxide, converted to CO2 equivalent. The check uses standard factors for each fuel, including methane slip for LNG engines.'),
    ('Does my voyage log leave my computer?', 'No. Everything is calculated in your browser. Nothing is uploaded, stored or sent to us.'),
]
FUEL_OPTS = ''.join(f'<option value="{k}"{" selected" if k == "MGO" else ""}>{n}</option>' for k, n in [('MGO', 'Marine gas oil / diesel (MGO/MDO)'), ('HFO', 'Heavy fuel oil (HFO)'), ('VLSFO', 'Very low sulphur fuel oil'), ('LNG', 'LNG (dual-fuel)'), ('METHANOL', 'Methanol')])
TYPE_OPTS = ''.join(f'<option value="{k}"{" selected" if k == "yacht_private" else ""}>{n}</option>' for k, n in [('yacht_private', 'Yacht (private)'), ('yacht_commercial', 'Yacht (commercial charter)'), ('general', 'General cargo'), ('bulk', 'Bulk carrier'), ('tanker', 'Tanker'), ('container', 'Container ship'), ('roro', 'Ro-ro cargo'), ('ropax', 'Ro-pax / ferry'), ('passenger', 'Passenger ship'), ('cruise', 'Cruise ship'), ('offshore', 'Offshore / supply'), ('other', 'Other')])
MA_BODY = f'''<div class="hero">{GRAT}<div class="wrap"><div class="g">
<div><p class="kicker">EU ETS check for yachts and ships</p>
<h1>Yachts over 24&nbsp;m. Ships from 400&nbsp;GT. <span class="thin">Will yours be in?</span></h1>
<p class="lede">The EU is negotiating whether to bring large yachts and smaller ships into its carbon market. Estimate one vessel now, or load a voyage log and see where your fleet lands under each proposal.</p>
<div class="row"><a class="btn go" href="#check">Check your vessel in detail</a><a class="btn line" href="eu-ets-superyachts.html">Read the yacht guide</a></div>
{PROOF}</div>
{quick('sea')}
</div></div></div>

<section id="check"><div class="wrap">
<div class="head"><div><p class="kicker">Full check</p><h2>Check your vessel or fleet</h2></div><p>Start with one vessel and your own fuel split. If you have a voyage log, the fleet check counts every voyage the way the rules do.</p></div>
<div class="tool">
<div class="tabs" role="tablist"><button type="button" role="tab" id="tab-quick" aria-selected="true" aria-controls="pane-quick">One vessel</button><button type="button" role="tab" id="tab-log" aria-selected="false" aria-controls="pane-log">Whole fleet, from a voyage log</button></div>

<div id="pane-quick" role="tabpanel" aria-labelledby="tab-quick">
<div class="form">
  <label>Vessel type<select id="q_type">{TYPE_OPTS}</select></label>
  <label>Gross tonnage (GT)<input type="number" id="q_gt" min="0" step="1" value="499"></label>
  <label>Length overall, m<input type="number" id="q_len" min="0" step="0.1" value="50"></label>
  <label>Main fuel<select id="q_fuel">{FUEL_OPTS}</select></label>
  <label>Fuel used in a year<span class="row" style="gap:6px;flex-wrap:nowrap"><input type="number" id="q_amount" min="0" step="1" value="350000" style="flex:1"><select id="q_unit" aria-label="Fuel unit"><option value="l" selected>litres</option><option value="t">tonnes</option></select></span></label>
  <label>Allowance price, € per t<input type="number" id="q_price" min="0" step="1" value="85"></label>
  <label>% burnt between EU/EEA ports<span class="hint">100 % counted</span><input type="number" id="q_intra" min="0" max="100" step="1" value="55"></label>
  <label>% burnt to or from non-EU ports<span class="hint">50 % counted (Monaco, Montenegro, Turkey, UK…)</span><input type="number" id="q_extra" min="0" max="100" step="1" value="20"></label>
  <label>% burnt at berth in EU/EEA ports<span class="hint">100 % counted (generators, hotel load)</span><input type="number" id="q_berth" min="0" max="100" step="1" value="15"></label>
  <div class="sum full"><span id="q_sum"></span></div>
  <div class="priv full">{LOCK}<span>Calculated on this device. Nothing you enter is sent anywhere.</span></div>
</div>
<div class="readout" aria-live="polite">
  <div class="dial">
    <div class="small">Emissions a year that would need allowances</div>
    <div><span class="big" id="q_big">–</span> <span class="unit">t CO2e</span></div>
    <div class="small" id="q_sub"></div>
    <div class="verdict">
      <div class="v" id="q_now"><span>Today&#39;s rules · 5,000 GT+</span><b>–</b></div>
      <div class="v" id="q_comm"><span>Commission · 400 GT+, from 2031</span><b>–</b></div>
      <div class="v" id="q_parl"><span>Parliament committee · yachts over 24 m, from 2029</span><b>–</b></div>
    </div>
    ''' + emailres(True) + '''
  </div>
  <div class="strips">
    <div class="strip"><div><h3>Reported under MRV</h3><div class="small">all voyages touching an EU/EEA port</div></div><div><div class="val" id="q_mrv">–</div><div class="small">The reporting base. Allowances apply to the share above.</div></div></div>
    <div class="strip"><div><h3>Yearly allowance cost</h3><div class="small">at the price you enter</div></div><div><div class="val" id="q_cost">–</div><div class="small" id="q_costsub"></div></div></div>
    <div class="strip"><div><h3>FuelEU Maritime</h3><div class="small">greenhouse gas intensity limits</div></div><div><div class="val">5,000 GT and above</div><div class="small">A separate regulation. Smaller vessels are outside it today.</div></div></div>
    <div class="strip"><div><h3>In words</h3><div class="small">for your owner or manager</div></div><div><div class="small note" id="q_note" style="color:var(--ink)"></div><div class="row" style="margin-top:10px"><button type="button" class="line" id="q_copy">Copy</button><span class="small" id="q_copied"></span></div></div></div>
  </div>
</div>
<div class="cta"><p id="q_cta"></p><a class="btn" id="q_ctabtn" href="contact.html?topic=marine&amp;service=check">Talk to us</a></div>
</div>

<div id="pane-log" role="tabpanel" aria-labelledby="tab-log" hidden>
<div class="controls">
  <label>Allowance price, € per t<input type="number" id="l_price" min="0" step="1" value="85" style="width:150px"></label>
  <label id="l_yearwrap" hidden>Year<select id="l_year"></select></label>
  <span class="file"><button type="button" tabindex="-1">Upload voyage log (CSV)</button><input type="file" id="l_file" accept=".csv,text/csv" aria-label="Upload voyage log CSV"></span>
  <button class="line" type="button" id="l_pastebtn">Paste</button>
  <button class="line" type="button" id="l_samplebtn">Show example</button>
  <div class="priv">{LOCK}<span>Your file is read on this device only. Nothing is uploaded, stored or sent to us. <span id="l_source"></span></span></div>
</div>
<div id="l_pastebox" class="pastebox" hidden>
  <label for="l_paste" class="small">Paste CSV with a header row: Date, Ship, GT, Ship type, Length m, From, To, Fuel type, Fuel t, Berth fuel t</label>
  <textarea id="l_paste" rows="7"></textarea>
  <button type="button" id="l_pastego" style="margin-top:10px">Check pasted log</button>
</div>
<div id="l_warn" class="warn" role="status"></div>
<div class="statrow" aria-live="polite">
  <div><div class="small">All vessels, in EU ETS scope</div><div class="stat" id="l_all">–</div></div>
  <div><div class="small">Covered under today&#39;s rules</div><div class="stat" id="l_today">–</div></div>
  <div><div class="small">Under the Commission proposal</div><div class="stat" id="l_comm">–</div></div>
  <div><div class="small">Under the Parliament committee position</div><div class="stat" id="l_parl">–</div></div>
</div>
<div style="padding:16px 20px;border-bottom:1px solid var(--line)"><div class="small" id="l_period"></div><div class="small" id="l_costline"></div><div class="small" id="l_sample" hidden>Example data for a fictional Malta-based fleet: a 52 m private yacht, a general cargo ship, an offshore supply vessel and a container feeder.</div></div>
<div class="scroll" style="padding:0 20px 8px"><table class="stack" id="l_ships"><thead><tr><th>Vessel</th><th>Type</th><th class="n">GT</th><th class="n">Length m</th><th class="n">Voyages</th><th class="n">t CO2e in scope</th><th>Today</th><th>Commission</th><th>Parliament</th></tr></thead><tbody></tbody></table></div>
<div id="l_rateswrap" style="padding:0 20px 16px" hidden><h3 style="font-size:16px;margin:16px 0 4px">Fuel per sea hour</h3><p class="small" style="margin-top:0">Some voyages have hours but no fuel. Enter each vessel&#39;s average tonnes per sea hour.</p><table id="l_rates"><thead><tr><th>Vessel</th><th class="n">t per hour</th></tr></thead><tbody></tbody></table></div>
<div class="cta"><p id="l_cta"></p><a class="btn" id="l_ctabtn" href="contact.html?topic=marine&amp;service=check">Talk to us</a></div>
''' + emailres(inres=True) + '''
<div style="padding:0 20px">
<details><summary>Every voyage and how it was counted</summary>
  <div class="scroll"><table id="l_voyages" class="tbl-small"><thead><tr><th>Date</th><th>Vessel</th><th>From</th><th>To</th><th>Scope</th><th>Fuel</th><th class="n">Sea t</th><th class="n">Berth t</th><th class="n">t CO2e in scope</th><th>Note</th></tr></thead><tbody></tbody></table></div>
  <div class="row"><button type="button" class="line" id="l_more" hidden>Show all voyages</button></div>
</details>
<details><summary>Voyage log format</summary>
  <p>One row per voyage (port of call to port of call), with a header row. Vessel details only need to appear once per vessel.</p>
  <pre id="l_template" class="mono">Date,Ship,GT,Ship type,Length m,From,To,Fuel type,Fuel t,Berth fuel t
2026-06-01,MY Example,499,Motor yacht,52,MTMLA,ITCTA,MGO,3.1,0.6
2026-06-04,MY Example,,,,ITCTA,MCMON,MGO,9.8,1.2</pre>
  <div class="row"><button type="button" class="line" id="l_copytpl">Copy template</button><span class="small" id="l_copied"></span></div>
  <ul><li><b>From / To</b>: 5-letter UN/LOCODE port codes, such as MTMLA (Valletta) or ITGOA (Genoa).</li>
  <li><b>Fuel t</b>: fuel burnt on the voyage. <b>Berth fuel t</b>: fuel burnt at berth in the arrival port. If you only have hours, add a <b>Sea hours</b> column and a rate per vessel.</li>
  <li><b>Fuel type</b>: HFO, VLSFO, LFO, MGO (or MDO), LNG or methanol. Blank means MGO.</li></ul>
</details>
<details><summary>How the check works</summary>
  <ul><li>Emissions in CO2 equivalent: fuel × the fuel&#39;s CO2 factor, plus methane and nitrous oxide at 28 and 265 times CO2. LNG assumes a dual-fuel medium-speed engine with 3.1 % methane slip.</li>
  <li><b>In scope</b>: 100 % of voyages between EU/EEA ports and of fuel at berth in them; 50 % of voyages between an EU/EEA port and a port outside. Voyages between an outermost region and its own country are left out until 2030.</li>
  <li><b>Today</b>: ships of 5,000 GT and above carrying cargo or passengers (offshore ships from 2027).</li>
  <li><b>Commission proposal</b>: selected cargo and offshore types from 400 GT, from 2031; passenger ships and ro-pax are left out for now.</li>
  <li><b>Parliament committee</b>: motorised private yachts over 24 m, from 2029.</li>
  <li>The proposals are not law. A log shorter than about 11 months is scaled up to a year.</li></ul>
</details>
</div>
</div>
</div>
</div></section>

<section id="change"><div class="wrap">
<div class="split"><h2>Three positions, one final text to come</h2>
<p>The Commission, member states and Parliament each have a view on which vessels should be added. The final scope will be negotiated through 2027. Flag states with big yacht registers, Malta among them, are pressing for a balanced approach.</p></div>
<div class="sectors" style="grid-template-columns:repeat(3,minmax(0,1fr))">
<div class="sector"><div class="fig" style="font-size:56px">5,000&nbsp;GT<small>In force. Cargo and passenger ships since 2024, with methane and nitrous oxide from 2026. Offshore ships from 2027.</small></div></div>
<div class="sector"><div class="fig" style="font-size:56px">400&nbsp;GT<small>Commission proposal, July 2026. Selected cargo and offshore types from 2031. Passenger ships and ro-pax left out for now.</small></div></div>
<div class="sector"><div class="fig" style="font-size:56px">24&nbsp;m<small>Parliament committee, December 2026. Motorised private yachts from 2029. Plenary vote expected early 2027.</small></div></div>
</div>
<p style="margin-top:36px" class="row"><a class="btn line" href="eu-ets-superyachts.html">Yacht guide</a><a class="btn line" href="eu-ets-ships-under-5000-gt.html">Ships under 5,000 GT</a></p>
</div></section>
''' + why_now('sea') + alerts('marine') + faq_html(MA_FAQ, 'Questions owners ask') + BAND
MA_BODY = MA_BODY.replace('{ROUTE}', ROUTE).replace('{LOCK}', LOCK)
add(file='marine.html', prio='0.9',
    title='EU ETS check for yachts and ships under 5,000 GT | Carbon Heading',
    desc='Free EU ETS calculator for yachts over 24 m and ships from 400 GT: emissions in scope, allowance cost and coverage under each proposal. Runs in your browser.',
    og='EU ETS check for yachts and ships under 5,000 GT',
    scripts=['aviation-calc.js', 'marine-calc.js', 'quick.js', 'sample-voyages.js', 'marine-app.js'], faq=MA_FAQ,
    crumbs=[('Home', 'index.html'), ('Marine', 'marine.html')],
    ld=[{"@type": "WebApplication", "name": "EU ETS check for yachts and ships", "url": BASE + "marine.html", "applicationCategory": "BusinessApplication", "operatingSystem": "Any (runs in the browser)", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "provider": {"@id": BASE + "#org"}}],
    body=MA_BODY)

# ---------------------------------------------------------------- guides
article('eu-ets-1000-tonne-threshold.html',
    title='EU ETS 1,000 tonne threshold for aircraft operators: the 2029 change explained',
    h1='The EU ETS 1,000 t threshold: what the 2029 change means for business aviation',
    desc='The EU plans one 1,000 t CO2 threshold for every aircraft operator, ending the 243-flight exemption. Who it catches, how many flying hours that is, and when it starts.',
    crumb=('Aviation', 'aviation.html'),
    lede='Most small commercial operators sit outside the EU Emissions Trading System today. A proposal now moving through Brussels would replace the flight-count exemption with a single emissions threshold, and bring around 400 more operators in.',
    aside=AV_ASIDE,
    related=[('What EU ETS compliance involves', 'eu-ets-business-aviation-compliance.html'), ('Aviation threshold check', 'aviation.html'), ('EU ETS for yachts', 'eu-ets-superyachts.html')],
    sources=[('Commission proposal COM(2026) 616', 'https://www.eerstekamer.nl/bijlage/20260904/com_2026_616_proposal_for_a/document3/f=/vn0ne2c1g9ti.pdf'), ('Council presidency compromise text', 'https://data.consilium.europa.eu/doc/document/ST-16578-2026-INIT/en/pdf'), ('Finnish Government on the 11 December Council', 'https://valtioneuvosto.fi/en/-/1410903/environment-council-did-not-agree-on-general-approach-concerning-emissions-trading-reform'), ('AIN on the operator estimate', 'https://www.ainonline.com/aviation-news/business-aviation/2026-10-06/business-aviation-groups-demand-emissions-policy-changes'), ('Directive 2003/87/EC, Annex I', 'https://eur-lex.europa.eu/eli/dir/2003/87/oj')],
    faq=[('When will the 1,000 t threshold apply?', 'It is expected to apply from the 2029 monitoring year, but the final date depends on the deal between the Council and Parliament, expected in 2027.'),
         ('Does the threshold count all my flights?', 'It counts every flight departing from or arriving at an EEA airport, including arrivals from Switzerland and the UK. Flights by aircraft under 5,700 kg and excluded flights do not count.'),
         ('What happens if I go over 1,000 t?', 'You would need an approved monitoring plan, a Union Registry account and yearly reporting, and you would surrender allowances for flights within the EEA and from the EEA to Switzerland or the UK.')],
    body='''<div class="box"><p><b>In short:</b> today a commercial operator is exempt with fewer than 243 flights in each four-month period or under 10,000 t CO2 a year. The proposal replaces both tests with one line: 1,000 t CO2 a year, for commercial and non-commercial operators alike. EU ministers did not agree their position on 11 December 2026, so Council talks continue in 2027. The expected start is the 2029 monitoring year.</p></div>
<h2>The rules today</h2>
<p>Annex I of the ETS Directive exempts two groups of aircraft operators. A <b>commercial</b> operator is out if it operates fewer than 243 flights in each of three consecutive four-month periods, or if its flights emit less than 10,000 t CO2 a year. A <b>non-commercial</b> operator is out below 1,000 t a year, an exemption that currently runs to 2030.</p>
<p>The flight-count test is what keeps most charter and fractional operators outside. A busy light-jet operator can burn well over 1,000 t a year and still never reach 243 flights in a four-month period.</p>
<h2>What the Commission proposed</h2>
<p>In July 2026 the Commission published its review of the ETS, COM(2026) 616. For aviation it drops the flight-count test and sets one threshold for every operator: <b>1,000 t CO2 a year</b>. Business aviation groups estimate the change would bring in roughly 380 to 400 operators that are exempt today.</p>
<h2>Where it stands</h2>
<table><thead><tr><th>Date</th><th>Step</th></tr></thead><tbody>
<tr><td>17 July 2026</td><td>Commission proposal published</td></tr>
<tr><td>11 December 2026</td><td>EU environment ministers fail to agree a Council position; talks continue</td></tr>
<tr><td>January or February 2027</td><td>European Parliament plenary vote, moved from December 2026</td></tr>
<tr><td>2027</td><td>Negotiations between Council and Parliament on the final text</td></tr>
<tr><td>2029, expected</td><td>First monitoring year for newly covered operators</td></tr></tbody></table>
<h2>What 1,000 t means in the cockpit</h2>
<p>At the standard factor of 3.16 t CO2 per tonne of jet fuel, 1,000 t CO2 is about 316 t of fuel on counted flights. Using typical average burn rates, that is roughly:</p>
<table><thead><tr><th>Type</th><th class="n">Block hours a year</th></tr></thead><tbody>
<tr><td>King Air 350 (turboprop)</td><td class="n">1,050</td></tr>
<tr><td>Citation CJ3</td><td class="n">870</td></tr>
<tr><td>Phenom 300</td><td class="n">700</td></tr>
<tr><td>Citation XLS</td><td class="n">540</td></tr>
<tr><td>Challenger 350</td><td class="n">390</td></tr>
<tr><td>Falcon 7X</td><td class="n">290</td></tr>
<tr><td>Global 7500</td><td class="n">190</td></tr></tbody></table>
<p>The threshold applies to the operator, not the aircraft. Two midsize jets flying 200 hours each on European sectors are over the line.</p>
<h2>Which flights count</h2>
<p>For the threshold, the scheme looks at every flight that departs from or arrives at an airport in the European Economic Area, including arrivals from Switzerland and the UK. Aircraft below 5,700 kg maximum take-off mass are outside the scheme, and some flights are excluded, such as medical, search and rescue, and certain training flights. The operator is the one whose ICAO designator is in item 7 of the flight plan, so flights flown for a client under the client&#39;s callsign count to the client.</p>
<h2>What covered operators have to do</h2>
<p>Coming into the scheme means a monitoring plan approved by your administering member state, an account in the Union Registry, a verified emissions report every year by 31 March and allowances surrendered by 30 September. Small emitters can use EUROCONTROL&#39;s Small Emitters Tool, which keeps the work light. Jet operators also monitor non-CO2 effects. The <a href="eu-ets-business-aviation-compliance.html">compliance guide</a> walks through each step.</p>
<h2>How to get ready</h2>
<ol><li>Run a year of flights through the <a href="aviation.html">threshold check</a>.</li><li>If you are near or over 1,000 t, find out which state will administer you and what it expects.</li><li>Make sure your ops platform records block times, fuel uplift and the callsign used on every flight.</li><li>Put the monitoring plan and registry account in place before the first monitoring year.</li></ol>''')

article('eu-ets-business-aviation-compliance.html',
    title='EU ETS compliance for business aviation: monitoring plan, registry and reporting',
    h1='EU ETS compliance for business aviation, step by step',
    desc='What an aircraft operator must do once in the EU ETS: monitoring plan, Union Registry account, small emitter reporting, non-CO2 monitoring and the yearly deadlines.',
    crumb=('Aviation', 'aviation.html'),
    lede='If the 1,000 t threshold catches your operation, the work is real but manageable. Here is what it involves, in the order you would do it.',
    aside=AV_ASIDE,
    related=[('The 1,000 t threshold explained', 'eu-ets-1000-tonne-threshold.html'), ('Aviation threshold check', 'aviation.html'), ('Ships under 5,000 GT', 'eu-ets-ships-under-5000-gt.html')],
    sources=[('Commission guidance on aviation MRV', 'https://climate.ec.europa.eu/eu-action/carbon-markets/eu-emissions-trading-system-eu-ets/monitoring-reporting-and-verification-eu-ets-emissions_en'), ('EUROCONTROL Small Emitters Tool', 'https://www.eurocontrol.int/tool/small-emitters-tool'), ('Directive 2003/87/EC', 'https://eur-lex.europa.eu/eli/dir/2003/87/oj')],
    faq=[('Who is my administering member state?', 'Usually the state that issued your operating licence. Operators without an EU licence are assigned to the state where most of their attributed emissions occur, published on the Commission&#39;s list of aircraft operators.'),
         ('Do I need a verifier?', 'Not always. A small emitter that reports with the Small Emitters Tool populated with EUROCONTROL data can have its report treated as verified, if it stays under the relevant limits. Others need an accredited verifier.'),
         ('Do turboprops need non-CO2 monitoring?', 'No. Non-CO2 monitoring applies to jet aircraft only.')],
    body='''<div class="box"><p><b>The yearly rhythm:</b> monitor through the calendar year, report by 31 March, surrender allowances by 30 September. Before the first year you need an approved monitoring plan and a registry account.</p></div>
<h2>1. Confirm you are in scope</h2>
<p>Run a full year of flights through the <a href="aviation.html">threshold check</a> and confirm which operator each flight belongs to. Under the proposal the test is 1,000 t CO2 a year on counted flights, for commercial and non-commercial operators alike.</p>
<h2>2. Find your administering member state</h2>
<p>Each operator deals with one national authority. For an EU-licensed operator it is normally the licensing state. That authority approves your monitoring plan, receives your reports and supervises compliance.</p>
<h2>3. Write the monitoring plan</h2>
<p>The monitoring plan uses the Commission&#39;s template and sets out how you measure fuel and emissions: which method, data sources, responsibilities, how gaps are filled and how data is checked. Small emitters, below 25,000 t a year, can choose to estimate fuel with EUROCONTROL&#39;s Small Emitters Tool, which keeps the plan short.</p>
<h2>4. Open a Union Registry account</h2>
<p>Allowances are held and surrendered in an aircraft operator holding account in the Union Registry. Opening one takes identity checks for authorised representatives and can take several weeks, so start early. Keep the credentials in-house: no adviser should hold them.</p>
<h2>5. Monitor and report each year</h2>
<p>Through the year you collect flight data and fuel figures. By 31 March you submit the annual emissions report. A small emitter using the Small Emitters Tool populated with EUROCONTROL data can have its report treated as verified; others need an accredited verifier to sign it off first.</p>
<h2>6. Non-CO2 monitoring for jets</h2>
<p>Since 2025 operators also monitor non-CO2 effects of jet flights, such as contrails, for flights within the EEA. The Commission&#39;s non-CO2 tool does most of the calculation from flight data. Turboprops are not subject to it.</p>
<h2>7. Surrender allowances</h2>
<p>By 30 September you surrender one allowance per tonne of CO2 on flights that carry a surrender duty: within the EEA (with a temporary exemption between outermost regions and their own country) and from the EEA to Switzerland or the UK. Budget for the cost at current prices and decide when to buy.</p>
<h2>What it takes in practice</h2>
<p>For a small operator this is a few days to set up and a few hours a month to run, if the ops platform data is clean. The usual problems are flights flown under someone else&#39;s callsign, missing fuel figures, and no one owning the deadlines. A readiness pack fixes those before the first monitoring year.</p>''')

article('eu-ets-superyachts.html',
    title='EU ETS for superyachts: will yachts over 24 m be covered from 2029?',
    h1='EU ETS for yachts: will yachts over 24 m be covered?',
    desc='Yachts are outside the EU ETS today, but Parliament&#39;s environment committee wants private yachts over 24 m in from 2029. What it means, what it costs, how to prepare.',
    crumb=('Marine', 'marine.html'),
    lede='Yachts have stayed outside the EU carbon market because it only covers large commercial ships. That could change: the European Parliament&#39;s environment committee wants motorised private yachts over 24 m included from 2029.',
    aside=MA_ASIDE,
    related=[('Ships under 5,000 GT', 'eu-ets-ships-under-5000-gt.html'), ('Marine ETS check', 'marine.html'), ('The 1,000 t aviation threshold', 'eu-ets-1000-tonne-threshold.html')],
    sources=[('Ship &amp; Bunker on the ENVI vote', 'https://shipandbunker.com/news/emea/740476-european-parliaments-environment-committee-endorses-eu-ets-revisions'), ('Eunews on the ENVI position', 'https://www.eunews.it/en/2026/12/07/parliament-approves-the-revision-of-the-ets-system-agreement-reached-betwee-epp-sd-greens-and-the-left/'), ('EMSA FAQ on maritime ETS', 'https://www.emsa.europa.eu/reducing-emissions/extension-ets/faq-extension-ets.html'), ('Commission maritime ETS page', 'https://climate.ec.europa.eu/eu-action/transport-decarbonisation/reducing-emissions-shipping-sector_en')],
    faq=[('Are charter yachts treated differently?', 'The committee&#39;s text targets motorised private yachts. How commercial charter yachts would be treated, and how &quot;private&quot; is defined, is part of the negotiation. Check both cases with the marine calculator.'),
         ('Who would be responsible, the owner or the manager?', 'In shipping the ETS duty sits with the shipping company: the owner, or the manager or bareboat charterer that has taken on the ISM responsibilities. Expect the same approach for yachts unless the final text says otherwise.'),
         ('Would sailing yachts be covered?', 'The committee&#39;s wording refers to motorised yachts. Sailing yachts with auxiliary engines are a grey area until the final text is published.')],
    body='''<div class="box"><p><b>In short:</b> not covered today. On 7 December 2026 Parliament&#39;s environment committee voted to bring motorised private yachts over 24 m into the EU ETS from 2029. The Commission&#39;s own proposal did not include yachts, so the final outcome depends on negotiations with member states in 2027.</p></div>
<h2>Why yachts are outside today</h2>
<p>The maritime part of the EU ETS, in force since 2024, covers ships of 5,000 GT and above that carry cargo or passengers for commercial purposes. Almost all yachts are below 5,000 GT, and private yachts do not carry passengers for hire, so they fall outside on both counts.</p>
<h2>What has been proposed</h2>
<p>The Commission&#39;s July 2026 proposal would extend the scheme to selected cargo and offshore ship types from 400 GT from 2031, and left yachts out. Parliament&#39;s environment committee went further: its position, adopted on 7 December 2026 by 54 votes to 31, adds large motorised private yachts over 24 m from 2029. The plenary vote is expected in early 2027, after which Parliament negotiates with the Council.</p>
<p>Several flag states with large yacht registers, Malta, Cyprus, Greece and Italy among them, called for a balanced approach at the transport ministers&#39; meeting on 30 November 2026.</p>
<h2>How the emissions would be counted</h2>
<p>If yachts follow the rules for ships, the scheme would count:</p>
<ul><li>100 % of emissions on voyages between two EU or EEA ports, and at berth in them, including generators running for hotel load;</li><li>50 % of emissions on voyages between an EU or EEA port and a port outside, such as Monaco, Montenegro, Turkey or the UK;</li><li>carbon dioxide plus methane and nitrous oxide, as CO2 equivalent.</li></ul>
<h2>What it could cost</h2>
<p>Marine gas oil produces about 3.26 t CO2e per tonne burnt. A yacht that burns 350,000 litres a year, with 70 % of it burnt on EU voyages or at berth and 20 % on voyages to non-EU ports, would need about 770 allowances a year. At EUR 70 to 90 a tonne that is roughly EUR 54,000 to 69,000 a year, before monitoring, reporting and verification costs. Try your own figures in the <a href="marine.html">marine check</a>.</p>
<h2>What owners and managers can do now</h2>
<ol><li>Start recording fuel per voyage and at berth, port of call by port of call, with UN/LOCODE port codes.</li><li>Work out which company would hold the ETS duty: owner, manager or charterer.</li><li>Estimate the yearly allowance budget, and build it into charter pricing where relevant.</li><li>Watch the 2027 negotiations: the length cut-off, the start year and the treatment of charter yachts may all change.</li></ol>''')

article('eu-ets-ships-under-5000-gt.html',
    title='EU ETS for ships under 5,000 GT: the 400 GT proposal and how to prepare',
    h1='EU ETS for ships under 5,000 GT: the 400 GT proposal',
    desc='The Commission proposes adding selected cargo and offshore ships from 400 GT to the EU ETS from 2031. What is covered, what MRV already requires, how to prepare.',
    crumb=('Marine', 'marine.html'),
    lede='Ships between 400 and 5,000 GT are outside the EU ETS today, but many already report their emissions. The Commission now proposes making selected types pay for them too.',
    aside=MA_ASIDE,
    related=[('EU ETS for yachts', 'eu-ets-superyachts.html'), ('Marine ETS check', 'marine.html'), ('What aviation compliance involves', 'eu-ets-business-aviation-compliance.html')],
    sources=[('EMSA FAQ on maritime ETS', 'https://www.emsa.europa.eu/reducing-emissions/extension-ets/faq-extension-ets.html'), ('Commission maritime ETS FAQ', 'https://climate.ec.europa.eu/eu-action/transport-decarbonisation/reducing-emissions-shipping-sector/faq-maritime-transport-eu-emissions-trading-system-ets_en'), ('Lloyd&#39;s Register on EU MRV and ETS', 'https://www.lr.org/en/services/statutory-compliance/eu-ets-and-eu-mrv/'), ('Kuehne+Nagel on the proposal', 'https://mykn.kuehne-nagel.com/news/article/brussels-proposes-extending-ets-to-smaller')],
    faq=[('Are ferries and passenger ships under 5,000 GT included?', 'Not in the Commission&#39;s proposal: passenger ships and ro-pax are left out for now. Parliament and the Council may change the list.'),
         ('Do I already have to report emissions?', 'If you operate a general cargo or offshore ship of 400 to 5,000 GT calling at EU ports, yes: the EU MRV Regulation has required monitoring and reporting since 2025, without allowances.'),
         ('What about FuelEU Maritime?', 'FuelEU Maritime, which limits the greenhouse gas intensity of the energy used on board, applies to ships of 5,000 GT and above. It is separate from the ETS.')],
    body='''<div class="box"><p><b>In short:</b> today the EU ETS covers ships of 5,000 GT and above. The Commission has proposed adding selected cargo and offshore ship types from 400 GT from 2031. General cargo and offshore ships in that size range already monitor and report emissions under EU MRV, which makes the step to allowances smaller.</p></div>
<h2>Who is covered today</h2>
<p>Since 2024 the EU ETS has covered ships of 5,000 GT and above carrying cargo or passengers for commercial purposes, with offshore ships of that size added from 2027. Methane and nitrous oxide count from 2026, and the phase-in reached 100 % of verified emissions for 2026.</p>
<h2>What the Commission proposed</h2>
<p>The July 2026 proposal extends the scheme to selected ship types between 400 and 5,000 GT from 2031, mainly cargo and offshore vessels. Passenger ships and ro-pax are left out for now. Exemptions for ice-class ships, island services and outermost regions would be extended.</p>
<h2>MRV already applies to many of these ships</h2>
<p>Since 1 January 2025, general cargo ships and offshore ships of 400 to 5,000 GT have had to monitor and report their emissions under the EU MRV Regulation. If you operate one, you already have a monitoring plan and verified data. Moving into the ETS adds a registry account and the yearly surrender of allowances.</p>
<h2>How voyages are counted</h2>
<table><thead><tr><th>Where</th><th class="n">Share in scope</th></tr></thead><tbody>
<tr><td>Voyage between two EU or EEA ports</td><td class="n">100 %</td></tr>
<tr><td>At berth and moving within an EU or EEA port</td><td class="n">100 %</td></tr>
<tr><td>Voyage between an EU or EEA port and a port outside</td><td class="n">50 %</td></tr>
<tr><td>Outermost region to its own country (Canaries, Azores, Madeira, French overseas)</td><td class="n">0 % until 2030</td></tr></tbody></table>
<p>Stops only for bunkering, repairs, crew changes or shelter are not ports of call, so they do not split a voyage.</p>
<h2>How to prepare</h2>
<ol><li>Run a year of voyages through the <a href="marine.html">fleet check</a> to see which vessels are caught and what they would cost.</li><li>If you already report under MRV, check that your data separates voyages and berth time cleanly.</li><li>Decide which company carries the ETS duty: owner, manager or bareboat charterer.</li><li>Plan the Union Registry account and an allowance budget well before 2031.</li></ol>''')

# ---------------------------------------------------------------- guides index, about, contact, privacy, 404
G = [('Aviation', 'eu-ets-1000-tonne-threshold.html', 'The EU ETS 1,000 t threshold', 'What the 2029 change means for business aviation: who it catches, how many flying hours that is, and the timeline.'),
     ('Aviation', 'eu-ets-business-aviation-compliance.html', 'EU ETS compliance, step by step', 'Monitoring plan, registry account, small emitter reporting, non-CO2 and the yearly deadlines.'),
     ('Marine', 'eu-ets-superyachts.html', 'EU ETS for yachts', 'Will yachts over 24 m be covered from 2029, how emissions would be counted and what it could cost.'),
     ('Marine', 'eu-ets-ships-under-5000-gt.html', 'Ships under 5,000 GT', 'The 400 GT proposal, MRV reporting already in force, and how to prepare.'),
     ('Aviation', 'eu-ets-small-emitters-tool.html', 'The Small Emitters Tool', 'Simplified reporting for operators under 25,000 t, and when no verifier is needed.'),
     ('Aviation', 'flight-log-export.html', 'Ops platform guides', 'Leon, FL3XX, ForeFlight, Schedaero, myairops or a spreadsheet: getting a year of flights into the check.'),
     ('Aviation', 'leon-eu-ets-export.html', 'EU ETS data from Leon', 'Set up one report in Leon and run your threshold check from it, quarter by quarter.'),
     ('Both', 'readiness-checklist.html', 'The 2029 readiness checklist', 'Twelve steps from first check to first surrender, in the order they need doing.'),
     ('Both', 'updates.html', 'EU ETS law updates', 'Every vote, position and deadline in the revision, newest first, with sources.'),
     ('Both', 'competent-authorities.html', 'Who regulates you?', 'Find the country and competent authority that administers your aircraft operator or shipping company.'),
     ('Aviation', 'eu-ets-vs-corsia.html', 'EU ETS or CORSIA?', 'Two schemes, two thresholds: which applies to which flights, and why most business aviation sits below CORSIA.'),
     ('Aviation', 'eu-ets-monitoring-plan-aircraft-operators.html', 'Your EU ETS monitoring plan', 'The Commission template, what goes in it, and what triggers an update.'),
     ('Aviation', 'fl3xx-eu-ets-export.html', 'EU ETS data from FL3XX', 'Post-flight fuel, one saved report and a CSV for the check.'),
     ('Aviation', 'foreflight-eu-ets-export.html', 'EU ETS data from ForeFlight', 'Dispatch&#39;s ReFuel dashboard or the logbook export, for the check.'),
     ('Aviation', 'schedaero-eu-ets-export.html', 'EU ETS data from Schedaero', 'A year of completed legs with fuel, from the Avinode Group ops platform.'),
     ('Aviation', 'myairops-eu-ets-export.html', 'EU ETS data from myairops', 'The report, the seven fields and the usual gaps.'),
     ('Aviation', 'spreadsheet-eu-ets-flight-log.html', 'Flight log template', 'No ops platform? A free CSV template for spreadsheets and paper tech logs.'),
     ('Marine', 'superyacht-mrv.html', 'MRV for superyachts', 'What monitoring, reporting and verification would mean for a yacht: methods, THETIS-MRV and the yearly deadlines.'),
     ('Marine', 'fueleu-maritime-yachts.html', 'FuelEU Maritime and yachts', 'Who FuelEU covers today, why most yachts are outside it, and what could change.'),
     ('Both', 'eu-ets-allowance-cost-2029.html', 'What allowances will cost', 'Today&#39;s carbon price, the forecasts, and worked examples for small operators in 2029.'),
     ('Both', 'methodology.html', 'How our calculators work', 'The factors, rules and sources behind every number the checks show.')]
add(file='guides.html', prio='0.6', title='EU ETS guides for aviation and shipping | Carbon Heading',
    desc='Plain-English guides to the EU ETS changes for business aviation, yachts and ships under 5,000 GT, updated as the law moves.',
    crumbs=[('Home', 'index.html'), ('Guides', 'guides.html')],
    body=f'''<div class="hero"><div class="wrap"><p class="kicker">Guides</p><h1>The EU ETS, in plain English</h1><p class="lede">For accountable managers, owners and captains. Updated {UPDATED_TEXT}. Looking for a quick answer? See <a href="questions.html">questions and answers</a>.</p></div></div>
<section><div class="wrap"><div class="sectors">{''.join(f'<a class="sector" href="{h}"><span class="kicker" style="margin:0">{s}</span><h3>{t}</h3><p>{d}</p><span class="go">Read the guide</span></a>' for s, h, t, d in G)}</div></div></section>''' + BAND)

add(file='about.html', prio='0.5', title='About Carbon Heading | EU ETS advisers, Malta',
    desc='Carbon Heading is an independent EU ETS advisory based in Malta, working with aircraft operators and ship owners across Europe. Advisory only, fixed fees.',
    crumbs=[('Home', 'index.html'), ('About', 'about.html')],
    body='''<div class="hero"><div class="wrap"><p class="kicker">About</p><h1>Independent EU ETS advice for business aviation and yachts</h1><p class="lede">Carbon Heading helps business aviation operators, yacht owners and smaller ship operators get ready for the EU ETS without hiring a compliance department.</p></div></div>
<section><div class="wrap duo">
<div><h2 class="statement">Smaller operators may soon face a scheme designed for airlines and shipping lines. It is manageable once it is set up properly.</h2><p class="muted" style="margin-top:18px">We understand both the regulation and how day-to-day operations produce their data, so the set-up fits the way you already work.</p></div>
<div><ul class="creds"><li><b>Sectors</b><span>Business and private aviation, yachts and smaller ships</span></li><li><b>Schemes</b><span>EU ETS, MRV, CORSIA, non-CO2 monitoring, ReFuelEU and FuelEU Maritime</span></li><li><b>Working</b><span>Remotely, with operators across Europe</span></li><li><b>Based in</b><span>Malta</span></li></ul>
<div class="principles" style="grid-template-columns:minmax(0,1fr);gap:20px;margin-top:36px"><div><h3>Advisory only</h3><p>Your company signs and submits everything and keeps its own registry credentials.</p></div><div><h3>Independent</h3><p>No link to verifiers, ops platforms or allowance brokers.</p></div><div><h3>Private by design</h3><p>Our calculators run in your browser. We never see your logs unless you send them.</p></div></div></div>
</div></section>''' + BAND)

# ---------------------------------------------------------------- services
# One catalogue drives the services page, the home page teaser, the chooser and the contact form.
SERVICES = [
  # id, stage, name, price, price note, who it is for, includes, format
  ('check', 'find', 'Threshold check', 'Free', '', 'Any operator who is not sure whether the EU ETS applies now or from 2029.',
   ['A year of flights or voyages run through the check and confirmed by us', 'A one-page note for your accountable manager or owner (<a href="downloads/sample-threshold-note.pdf?v=2">see a sample</a>)', 'A yearly re-check and alerts as the law changes'], 'Remote, within two working days'),
  ('readiness', 'ready', 'Readiness pack', '€2,500', 'from, one-off', 'Aircraft operators coming into scope under the 1,000 t threshold.',
   ['Monitoring plan using the simplest route you qualify for', 'Help opening your Union Registry account', 'Emissions procedure and data checks', 'Half-day team training', 'Yearly allowance budget'], 'Remote, fixed fee'),
  ('marine', 'ready', 'Marine readiness', 'Quoted', 'per fleet', 'Yacht and ship owners and managers coming into the EU ETS or MRV.',
   ['MRV monitoring plan and THETIS-MRV set-up', 'Voyage and fuel data process that counts 100 % and 50 % voyages correctly', 'Help opening your Union Registry account', 'Allowance budget per vessel', 'FuelEU Maritime readiness where it applies'], 'Remote, fixed fee per fleet'),
  ('platform', 'ready', 'Ops platform set-up', 'Fixed fee', 'quoted after the check', 'Operators on Leon, FL3XX, Avinode Schedule, ForeFlight or a spreadsheet.',
   ['An EU ETS export built in your own platform', 'Journey Log fuel, exclusions and callsigns captured at source', 'Tested against a full year of your data', 'A short how-to for whoever runs it each year'], 'Remote, usually one session plus testing'),
  ('simplify', 'ready', 'Simplified reporting review', 'Fixed fee', 'quoted after the check', 'Operators already in the EU ETS who pay for full monitoring and verification.',
   ['Check whether you qualify for EUROCONTROL&#39;s Small Emitters Tool', 'Below 25,000 t, the tool&#39;s report counts as verified: no verifier fee', 'Monitoring plan update for the simpler route', 'A note of what you save each year'], 'Remote, fixed fee'),
  ('schemes', 'ready', 'CORSIA, non-CO2 and ReFuelEU', 'Add-on', 'quoted with any plan', 'Operators with international flying, jets in the EEA, or fuel uplift duties.',
   ['CORSIA monitoring plan set-up above 10,000 t on international flights', 'Non-CO2 monitoring set-up for jet flights inside the EEA', 'ReFuelEU Aviation data set-up where it applies', 'One process for every scheme, not one per regulator'], 'Added to a readiness pack or support plan'),
  ('training', 'ready', 'Team training', 'Included', 'in the readiness pack, or quoted alone', 'Ops, finance and quality teams who will run compliance in-house.',
   ['Half a day, remote, built around your own data', 'Who does what, and when, through the compliance year', 'Data checks that catch errors before your verifier does', 'Slides and a checklist to keep'], 'Remote, half day'),
  ('support', 'stay', 'Ongoing support', '€150', 'a month, from', 'Operators who run compliance themselves and want an expert on call.',
   ['Reminders before every deadline', 'Help with the annual report and verification', 'Plan updates when your fleet or routes change', 'Notes on rule changes that affect you', 'A yearly threshold re-check'], 'Monthly, cancel any time'),
  ('reporting', 'stay', 'Annual report check', '€1,200', 'a year, from', 'Operators who prepare their own report and want it checked before it goes in.',
   ['We check your annual emissions report against your monitoring plan and flight or voyage data', 'Fuel, exclusions and the flights that need allowances reconciled before your verifier or the Small Emitters Tool', 'Your allowance figure confirmed before the 30 September surrender', 'Want filing handled for you? We introduce you to a specialist filing provider and stay on as your adviser'], 'Yearly, fixed fee'),
]
SVC = {s[0]: s for s in SERVICES}
STAGES = [('find', 'Find out where you stand', 'Start here. Free, and no obligation.'),
          ('ready', 'Get ready', 'One-off, fixed-fee work that sets you up to run compliance yourselves.'),
          ('stay', 'Stay compliant', 'Every year, after you are set up. Pick the level of help you want.')]

def svc_card(s, pick=False):
    sid, stage, name, price, pnote, who, inc, fmt = s
    lis = ''.join(f'<li>{i}</li>' for i in inc)
    cta = 'Book your free check' if sid == 'check' else 'Ask about this'
    cls = 'btn' if sid in ('check', 'readiness', 'reporting') else 'btn line'
    return (f'<article class="svc{" pick" if pick else ""}" id="{sid}"><h3>{name}</h3>'
            f'<div class="price">{price}{f" <small>{pnote}</small>" if pnote else ""}</div>'
            f'<p class="who">{who}</p><ul>{lis}</ul><p class="meta">{fmt}</p>'
            f'<a class="{cls}" href="contact.html?service={sid}">{cta}</a></article>')

SVC_FAQ = [
  ('Why do most prices say &ldquo;from&rdquo;?', 'The work depends on your fleet, the number of aircraft or vessel types, your ops platform and the monitoring route you qualify for. After the free check we send a fixed quote, in writing, before any work starts. It does not change unless you change the scope.'),
  ('Do you file reports or log in to the registry for us?', 'No. Your company signs and submits every plan and report and keeps its own registry credentials. We prepare, check and train. If you would rather hand the yearly filing over completely, we introduce you to a specialist filing provider and stay on as your adviser.'),
  ('What if the 2029 start date moves?', 'Your plan is built around the year your obligation begins. If the final law changes the date or the threshold, we move the timeline with you and tell you what, if anything, changes in your plan.'),
  ('We are already in the EU ETS. Can you still help?', 'Yes. Many small operators pay for full monitoring and verification when EUROCONTROL&#39;s Small Emitters Tool would do. The simplified reporting review checks that first. We can also check your yearly report before it goes in, or support your team.'),
  ('Do you sell allowances or verification?', 'No. We are independent of verifiers, ops platforms and allowance brokers, and we never verify work we prepared. If you need a verifier, we help you choose one.'),
  ('How does the work happen?', 'Remotely: video calls, shared documents and your own exports. We are based in Malta and work with operators across Europe.'),
]

COMPARE = [
  ('Monitoring plan ready to submit', 'y', 'y', 'y'),
  ('Union Registry account, in your name', 'y', 'y', 'y'),
  ('Team trained on your own data', 'y', 'y', 'y'),
  ('Reminders before every deadline', '', 'y', 'y'),
  ('Plan updates when the fleet changes', '', 'y', 'y'),
  ('Annual emissions report', 'You', 'You, with our help', 'You, checked by us'),
  ('Verification', 'You arrange it', 'We help', 'We help you prepare for it'),
  ('Allowance figure before surrender', '', 'y', 'y'),
  ('Who signs and submits', 'You', 'You', 'You'),
]
def compare_html():
    head = '<tr><th scope="col">What you get</th><th scope="col">Readiness pack</th><th scope="col">Pack and ongoing support</th><th scope="col">Pack and annual report check</th></tr>'
    def cell(v, label):
        if v == 'y': return f'<td data-l="{label}"><span class="yes">{TICK}<span class="vh">Included</span></span></td>'
        if v == '': return f'<td data-l="{label}"><span class="no">Not included</span></td>'
        return f'<td data-l="{label}">{v}</td>'
    rows = ''.join(f'<tr><th scope="row">{r}</th>{cell(a,"Readiness pack")}{cell(b,"With support")}{cell(c,"With report check")}</tr>' for r, a, b, c in COMPARE)
    foot = '<tr class="tot"><th scope="row">Price</th><td data-l="Readiness pack">From €2,500 once</td><td data-l="With support">Plus from €150 a month</td><td data-l="With report check">Plus from €1,200 a year</td></tr>'
    return f'<div class="scroll"><table class="compare stack"><thead>{head}</thead><tbody>{rows}{foot}</tbody></table></div>'

CHOOSER = """<div class="chooser" id="chooser" aria-labelledby="ch-h">
<h2 id="ch-h">Which service do you need?</h2><p class="sub">Three questions. We suggest where to start.</p>
<fieldset><legend>What do you operate?</legend><div class="opts"><label><input type="radio" name="q1" value="aviation" checked><span>Aircraft</span></label><label><input type="radio" name="q1" value="marine"><span>Yachts or ships</span></label></div></fieldset>
<fieldset><legend>Are you in the EU ETS today?</legend><div class="opts"><label><input type="radio" name="q2" value="no"><span>No</span></label><label><input type="radio" name="q2" value="yes"><span>Yes</span></label><label><input type="radio" name="q2" value="unsure" checked><span>Not sure</span></label></div></fieldset>
<fieldset><legend>How much do you want to do yourselves?</legend><div class="opts"><label><input type="radio" name="q3" value="self" checked><span>Run it ourselves, with help</span></label><label><input type="radio" name="q3" value="hand"><span>As little as possible</span></label></div></fieldset>
<div class="rec" aria-live="polite"><p class="small">We suggest</p><ol id="rec"></ol><a class="btn go" id="recgo" href="contact.html">Ask about these</a><p class="small" style="margin-top:12px">Free reply within two working days, with a fixed quote if you need one.</p></div>
</div>"""

SVC_JSON = json.dumps({s[0]: {'name': html.unescape(s[2]), 'price': (s[3] + (' ' + s[4] if s[4] else '')), 'who': html.unescape(s[5])} for s in SERVICES})

STAGE_HTML = ''.join(
    f'<section class="stage" id="stage-{k}"><div class="wrap"><div class="split"><div><h2>{t}</h2></div><p>{d}</p></div>'
    f'<div class="svcs n{sum(1 for s in SERVICES if s[1]==k)}">{"".join(svc_card(s, s[0]=="readiness") for s in SERVICES if s[1]==k)}</div></div></section>'
    for k, t, d in STAGES)


add(file='contact.html', prio='0.6', title='Contact Carbon Heading | EU ETS threshold check and readiness',
    desc='Ask for a free EU ETS threshold check or a fixed quote for your aircraft or vessels. We reply within two working days.',
    scripts=['contact.js'], crumbs=[('Home', 'index.html'), ('Contact', 'contact.html')],
    body='''<section style="padding-top:64px"><div class="wrap contact">
<div><p class="kicker">Free threshold check</p><h1 style="font-size:clamp(40px,5vw,64px)">Tell us about your operation</h1>
<p class="lede" style="margin-top:20px">We reply within two working days. The check is free, there is no obligation, and any quote is fixed and in writing.</p>
<ol class="next"><li>You send a few details, or your check result.</li><li>We ask for a year of flights or voyages and confirm where you stand.</li><li>You get a one-page note, and a fixed quote if you are coming into scope (<a href="downloads/sample-threshold-note.pdf?v=2">see a sample</a>).</li></ol>
<div class="assure"><p><b>You stay in control.</b> Your company signs and submits everything and keeps its own registry credentials.</p><p><b>Independent.</b> No link to verifiers, ops platforms or allowance brokers.</p></div>
<p class="small after" style="margin-top:22px">Prefer email? <a href="mailto:''' + EMAIL + '''">''' + EMAIL + '''</a>. Not sure what you need? <a href="services.html#chooser">Answer three questions</a>.</p></div>
<div><form class="cf panel" id="cform" novalidate>
<fieldset class="full chips"><legend>What can we help with? <span>Choose any</span></legend>''' + ''.join(f'<label class="chip"><input type="checkbox" name="svc" value="{s[0]}"><span>{s[2]}</span></label>' for s in SERVICES) + '''</fieldset>
<label>Email<input id="c_email" name="email" type="email" autocomplete="email" required></label>
<label>Name<input id="c_name" name="name" autocomplete="name" required></label>
<label>Company<input id="c_company" name="organization" autocomplete="organization" required></label>
<label>Phone (optional)<input id="c_phone" name="tel" type="tel" autocomplete="tel"></label>
<label>Sector<select id="c_sector"><option value="">Choose</option><option value="aviation">Aviation</option><option value="marine">Marine</option><option value="both">Both</option></select></label>
<label>Fleet size<select id="c_fleet"><option value="">Choose</option><option>1</option><option>2 to 5</option><option>6 to 10</option><option>More than 10</option></select></label>
<label class="full">Country of registration or AOC (optional)<input id="c_country" placeholder="e.g. Malta"></label>
<label class="full">Anything else? (optional)<textarea id="c_msg" rows="3" placeholder="Ops platform, aircraft or vessel types, deadlines"></textarea></label>
<div class="full" id="c_resultwrap" hidden><label class="chk"><input type="checkbox" id="c_attach" checked> Add my check result (totals only, never the log)</label><p class="small" id="c_result" style="margin:6px 0 0 28px"></p></div>
<label class="hp" aria-hidden="true">Leave this empty<input id="c_web" name="ch_botcheck" type="text" tabindex="-1" autocomplete="off" data-lpignore="true" data-1p-ignore></label>
<label class="chk full"><input type="checkbox" id="c_ok" required><span>I agree that Carbon Heading may use these details to reply to me, as set out in the <a href="privacy.html">privacy notice</a>.</span></label>
<div class="full row"><button type="submit" id="c_submit">Request my free check</button><a class="btn line" id="bookbtn" href="#" hidden>Book a 20-minute call</a><span id="cerr" role="status"></span></div>
<p class="full small" style="margin:0">Free and no obligation. A reply within two working days.</p>
</form>
<div id="done" hidden tabindex="-1"><span class="okmark" aria-hidden="true"><svg viewBox="0 0 24 24" width="22" height="22"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
<h2>Thank you. Your enquiry is on its way.</h2>
<p>We reply within two working days from hello@carbonheading.com. If you sent a check result, we start from that.</p>
<h3>While you wait</h3>
<ul class="wait"><li><a href="aviation.html#check">Run the full aviation check with your flight log</a></li><li><a href="marine.html#check">Run the marine check with your voyage log</a></li><li><a href="eu-ets-1000-tonne-threshold.html">Read the guide to the 1,000 t threshold</a></li></ul></div>
<div id="sent" class="panel" hidden><p style="margin-top:0;color:var(--ink)"><b>Almost done.</b> Your message is ready. Send it to ''' + EMAIL + ''' from your own email.</p>
<div class="row"><a class="btn" id="mailbtn" href="#">Open in my email app</a><button type="button" class="line" id="copymsg">Copy message</button><span class="small" id="copied4"></span></div><pre id="msgtext"></pre></div>
</div></div></section>''')

add(file='privacy.html', prio='0.3', title='Privacy notice and disclaimer | Carbon Heading',
    desc='How Carbon Heading handles your data: the calculators run in your browser and never upload your logs. Contact details are used only to reply.',
    crumbs=[('Home', 'index.html'), ('Privacy', 'privacy.html')],
    body=f'''<div class="wrap"><div class="article"><article class="prose"><h1>Privacy notice and disclaimer</h1><p class="meta">Updated {UPDATED_TEXT}</p>
<h2>Your flight and voyage data</h2><p>The aviation and marine checks run entirely in your browser. Your logs are not uploaded, stored or sent to Carbon Heading or anyone else, and are gone when you close the page. We count how often each calculator is used, with a rough result band such as &ldquo;1,000 to 2,500 t&rdquo; and whether the 2029 proposal would cover it. That count carries no figures from your log, no aircraft or vessel details and nothing that identifies you. If you use the contact form after running a check, your browser remembers a one-line summary of the result for that tab only, so you can choose to include it in your message.</p>
<h2>Result emails and rule-change alerts</h2><p>If you ask us to email you a check result, we send it to the address you give, with only the totals and positions, never your log. If you sign up for alerts, we keep your email address with our email provider, Resend, and use it only to tell you when the rules change. Every alert explains how to stop them, and you can unsubscribe at any time.</p>
<h2>If you contact us</h2><p>We receive only what you send: your name, company, contact details, message and, if you choose, your check&#39;s totals. We use them only to reply and to discuss our services, keep them no longer than 24 months without further contact, and never sell or share them. Messages sent through the contact form are delivered to us by Resend, an email service. A copy of each enquiry, result request and sign-up is kept in our private database with Upstash, a data storage provider, so we can follow up. You can ask to see, correct or delete them at <a href="mailto:{EMAIL}">{EMAIL}</a>. Carbon Heading, based in Malta, is the controller of your personal data.</p>
<h2>Cookies and visitor statistics</h2><p>This site sets no cookies for visitors and loads nothing from other websites. The only cookie is a sign-in cookie for our own private dashboard. Fonts are served from this site. We count page visits with Vercel Web Analytics, our hosting provider&#39;s built-in statistics. It uses no cookies, does not identify you and does not follow you to other sites. We also keep our own daily totals of page visits and the website that sent each visit, such as a search engine, without IP addresses, cookies or any ID. We see totals only, such as which pages are read most.</p>
<h2>Disclaimer</h2><p>The checks give screening estimates from block times, fuel figures and average factors. They are not verified emissions figures and not legal advice. Official reporting uses an approved monitoring plan or EUROCONTROL&#39;s Small Emitters Tool. The 1,000 t aviation threshold and the maritime extensions are proposals and may change before they become law.</p>
</article><aside class="aside"></aside></div></div>''')

add(file='404.html', noindex=True, title='Page not found | Carbon Heading', desc='This page does not exist.',
    body='''<div class="hero">'''+GRAT+'''<div class="wrap"><p class="kicker">Squawk 7600</p><h1>We have lost contact with this page. <span class="thin">Going around.</span></h1><p class="lede">The link may be old, or the page has moved. Pick up the approach from here.</p><div class="row"><a class="btn go" href="index.html">Home</a><a class="btn line" href="aviation.html">Aviation check</a><a class="btn line" href="marine.html">Marine check</a></div></div></div>''')

# ---------------------------------------------------------------- Leon guide
article('leon-eu-ets-export.html',
    title='How to export EU ETS data from Leon for a threshold check | Carbon Heading',
    h1='EU ETS data from Leon: set up one report, check your threshold',
    desc='Leon already records the fuel data the EU ETS needs. How to build a Leon report for your threshold check, work around the 92-day limit and avoid the usual data gaps.',
    crumb=('Ops platform guides', 'flight-log-export.html'),
    lede='If you fly with Leon, most of the work is already done. The Journey Log holds the fuel figures, and Leon works out CO2 per flight. What it does not tell you is whether your operation is in the EU ETS. This is how to find out.',
    aside=AV_ASIDE,
    related=[('The 1,000 t threshold explained', 'eu-ets-1000-tonne-threshold.html'), ('What EU ETS compliance involves', 'eu-ets-business-aviation-compliance.html'), ('The 2029 readiness checklist', 'readiness-checklist.html')],
    sources=[('Leon Software', 'https://leon.aero'), ('Directive 2003/87/EC, Annex I', 'https://eur-lex.europa.eu/eli/dir/2003/87/oj')],
    faq=[('Is Carbon Heading part of Leon?', 'No. We are independent. Leon is a flight operations platform; we use the data it already holds to answer the EU ETS questions it does not.'),
         ('Why does Leon only show 92 days at a time?', 'Leon limits on-screen reports to 92 days. For a full year, export each quarter and load all four files into the check together, or order the full year in the background from the report page.'),
         ('Which CO2 figure should I trust?', 'For reporting, the method in your approved monitoring plan. For the threshold check, Fuel used from the Journey Log times 3.16, which is what Leon&#39;s &quot;CO2 emission (ETS)&quot; column shows.')],
    body='''<div class="box"><p><b>In short:</b> create one flight report with eight fields, export it each quarter as CSV, and load the four files into the <a href="aviation.html#check">aviation check</a> together. The check reads Leon&#39;s column names as they are.</p></div>
<h2>What Leon already gives you</h2>
<p>Leon&#39;s report builder has CO2 columns for each way of measuring fuel: fuel used from the Journey Log, block-off to block-on, fuel before uplift plus uplift, and an estimate from block time. It also flags flights that the EU ETS leaves out, such as aircraft under 5,700 kg and flights that return to the airport they left.</p>
<p>What it does not do is apply the thresholds: the 243-flight test in each four-month period, the 10,000 t and 1,000 t lines, which flights count towards the threshold and which need allowances, or whether you qualify for simplified reporting. That is what the check adds.</p>
<h2>Build the report</h2>
<ol><li>Go to <b>Reports</b>, then <b>Add report</b>, and choose the <b>Flight</b> scope.</li>
<li>Add these fields: <b>Date ADEP [JL][UTC]</b>, <b>Registration</b>, <b>ICAO aircraft type</b>, <b>ADEP ICAO [JL]</b>, <b>ADES ICAO [JL]</b>, <b>Block time [JL][DEC]</b>, <b>Fuel used [JL][kg]</b> and <b>EU ETS Annex I exceptions [CO2 report]</b>.</li>
<li>Filter to confirmed, non-cancelled flights with a completed Journey Log.</li>
<li>Save it as <i>EU ETS threshold export</i>.</li></ol>
<h2>Export a full year</h2>
<p>Leon shows at most 92 days on screen. Set the range to each quarter in turn and export CSV, or use <b>Generate in background</b> to order the full year as one file. Then load the files into the check: it combines several files into one log.</p>
<h2>Fix the usual gaps first</h2>
<ul><li><b>Missing fuel used.</b> The check falls back to block time and an average burn rate, which is fine for screening but not for reporting. Make Fuel used a mandatory Journey Log field.</li>
<li><b>Planned instead of actual airports.</b> Diversions change the scope of a flight. Always export the [JL] airport fields, not [Plan].</li>
<li><b>Exceptions not recorded.</b> Medical, state and training flights are only left out if the Journey Log says so.</li>
<li><b>Flights under someone else&#39;s callsign.</b> For ETS purposes a flight belongs to the operator whose designator is in the flight plan. ACMI and subcharter flights need checking by hand.</li></ul>''')

# ---------------------------------------------------------------- readiness checklist (lead magnet)
CHECK = [
 ('Run the threshold check', 'A full year of flights or voyages through the check, with exceptions marked.'),
 ('Confirm who the operator is', 'For aircraft, the designator in the flight plan; for ships, the company holding the ISM responsibilities.'),
 ('Name an owner for compliance', 'One person accountable for deadlines, with a deputy.'),
 ('Find your administering authority', 'Usually your licensing or flag state. Note its contact and portal.'),
 ('Fix the data at source', 'Fuel used, actual airports or ports, and exceptions recorded on every leg.'),
 ('Choose the monitoring route', 'Small Emitters Tool for aircraft under 25,000 t; fuel method and data flows for ships.'),
 ('Draft the monitoring plan', 'On the Commission template, with procedures for data gaps and checks.'),
 ('Submit the plan for approval', 'Allow several months before the first monitoring year starts.'),
 ('Open the Union Registry account', 'Identity checks for authorised representatives take weeks.'),
 ('Set the allowance budget', 'Estimate a year of allowances and decide when and how to buy.'),
 ('Train the team', 'Ops, crew or masters, and finance each know their part.'),
 ('Put the calendar in place', 'Report by 31 March, surrender by 30 September, every year.'),
]
add(file='readiness-checklist.html', prio='0.6',
    title='EU ETS readiness checklist for 2029: 12 steps | Carbon Heading',
    desc='A printable 12-step checklist for aircraft operators and ship owners coming into the EU ETS: from the first threshold check to the first surrender of allowances.',
    crumbs=[('Home', 'index.html'), ('Readiness checklist', 'readiness-checklist.html')],
    ld=[{"@type": "HowTo", "name": "Get ready for the EU ETS", "step": [{"@type": "HowToStep", "position": i + 1, "name": t, "text": d} for i, (t, d) in enumerate(CHECK)]}],
    body=f"""<div class="hero"><div class="wrap"><p class="kicker">Readiness checklist</p><h1>Twelve steps to your first EU ETS year</h1><p class="lede">In the order they need doing. Tick them off here, or print the page for your next management meeting.</p><div class="noprint" style="max-width:640px;margin-top:26px"><p style="margin:0 0 14px"><a class="btn go" href="readiness-planner.html">Build a dated plan for your operation</a></p><p style="margin:0 0 10px;font-weight:600">Or get the designed two-page PDF, with timings, deadlines and an allowance budget, by email:</p>{checklist_form()}<p class="small" style="margin-top:10px"><button type="button" class="linkish" onclick="window.print()">Or print this page</button> · <a href="contact.html">Get help with any step</a></p></div></div></div>
<section><div class="wrap" style="max-width:860px"><ol class="check">{''.join(f'<li><input type="checkbox" aria-label="{t}"><div><b>{i + 1}. {t}</b><span>{d}</span></div></li>' for i, (t, d) in enumerate(CHECK))}</ol>
<p class="small" style="margin-top:24px">Your ticks stay on this page only. Carbon Heading, carbonheading.com. General information, not legal advice. Updated {UPDATED_TEXT}.</p></div></section>""" + BAND)

article('eu-ets-small-emitters-tool.html',
    title='EU ETS Small Emitters Tool: simplified reporting for small aircraft operators',
    h1='The Small Emitters Tool: the light way to report under the EU ETS',
    desc='Most operators brought in by the 1,000 t threshold will qualify as small emitters. How EUROCONTROL&#39;s Small Emitters Tool works, who can use it, and when no verifier is needed.',
    crumb=('Aviation', 'aviation.html'),
    lede='Most operators that the 1,000 t threshold brings in will be small emitters. That matters, because small emitters can report with a EUROCONTROL tool instead of building a full fuel-monitoring system.',
    aside=AV_ASIDE,
    related=[('The 1,000 t threshold explained', 'eu-ets-1000-tonne-threshold.html'), ('What EU ETS compliance involves', 'eu-ets-business-aviation-compliance.html'), ('EU ETS data from Leon', 'leon-eu-ets-export.html')],
    sources=[('EUROCONTROL Small Emitters Tool', 'https://www.eurocontrol.int/tool/small-emitters-tool'), ('Directive 2003/87/EC, Article 28a', 'https://eur-lex.europa.eu/eli/dir/2003/87/oj'), ('Commission guidance on aviation MRV', 'https://climate.ec.europa.eu/eu-action/carbon-markets/eu-emissions-trading-system-eu-ets/monitoring-reporting-and-verification-eu-ets-emissions_en')],
    faq=[('Do I still need a monitoring plan?', 'Yes. The plan is shorter, because it states that you use the Small Emitters Tool, but it must still be approved by your administering authority.'),
         ('Can I use my own fuel figures instead?', 'Yes. Small emitters may choose the tool, but they can also monitor actual fuel. The tool is usually simpler; your own figures can be lower if your fleet flies efficiently.'),
         ('Does the tool cover non-CO2 monitoring?', 'No. Non-CO2 effects of jet flights are handled through the Commission&#39;s separate non-CO2 tool.')],
    body='''<div class="box"><p><b>In short:</b> an aircraft operator under 25,000 t CO2 a year counts as a small emitter. It can estimate fuel with EUROCONTROL&#39;s Small Emitters Tool. When the tool is filled with EUROCONTROL&#39;s own flight data, the report counts as verified, so no paid verifier is needed, as long as you stay under the limits.</p></div>
<h2>Who counts as a small emitter</h2>
<p>An aircraft operator emitting less than 25,000 t CO2 a year on its full-scope flights is a small emitter. For context, that is roughly 7,900 t of jet fuel, or about 9,700 block hours in a Challenger 350. Almost every operator caught by the proposed 1,000 t threshold sits far below it.</p>
<h2>What the tool does</h2>
<p>The Small Emitters Tool estimates fuel burn for each flight from the aircraft type and the distance flown, using a model maintained by EUROCONTROL. Instead of recording fuel on every leg for the scheme, you report your flights and the tool produces the emissions figure.</p>
<h2>When no verifier is needed</h2>
<p>Under Article 28a(4) of the ETS Directive, a small emitter that uses the tool populated with EUROCONTROL data can have its emissions report treated as verified. The usual reference points are under 25,000 t on the full scope, or under 3,000 t on the flights that carry a surrender duty. Above those, an accredited verifier signs off the report.</p>
<h2>What still has to be done</h2>
<ul><li>An approved monitoring plan that names the tool as your method.</li>
<li>A complete list of flights, with the operator correctly identified on each.</li>
<li>An annual emissions report by 31 March and allowances surrendered by 30 September.</li>
<li>For jet aircraft, non-CO2 monitoring of flights within the EEA.</li></ul>
<h2>When your own fuel data is better</h2>
<p>The tool uses averages. A fleet that flies efficiently, or a type the model treats conservatively, can report less with actual fuel figures from the Journey Log. Run both before you choose: the <a href="aviation.html#check">threshold check</a> uses your actual fuel where your log has it.</p>''')


article('flight-log-export.html',
    title='Export your flight log for an EU ETS threshold check: Leon, FL3XX, ForeFlight, Schedaero, myairops | Carbon Heading',
    h1='Ops platform guides: getting a year of flights into the check',
    desc='How to export a flight log from FL3XX, Avianis, myairops, Leon, Jeppesen or a spreadsheet for an EU ETS threshold check, and what to do if the columns are named differently.',
    crumb=('Aviation', 'aviation.html'),
    lede='The threshold check needs one thing: a year of flights as a CSV file. Every ops platform can produce one. The column names vary, and the check copes with that by asking you to match them.',
    aside=AV_ASIDE,
    related=[('EU ETS data from Leon', 'leon-eu-ets-export.html'), ('The Small Emitters Tool', 'eu-ets-small-emitters-tool.html'), ('The 1,000 t threshold explained', 'eu-ets-1000-tonne-threshold.html')],
    sources=[('FL3XX and Azzera CELESTE', 'https://www.fl3xx.com/kb/azzera-celeste'), ('FL3XX and 4AIR', 'https://www.fl3xx.com/kb/4air-sustainability-and-compliance-platform'), ('EUROCONTROL ETS support', 'https://www.eurocontrol.int/product/european-union-emissions-trading-system-support'), ('Jeppesen Emissions Insights', 'https://ww2.jeppesen.com/emissions-insights/')],
    faq=[('My platform exports Excel, not CSV. What do I do?', 'Open the file in Excel or Numbers and save it as CSV. Comma, semicolon and tab separated files all work.'),
         ('Does the check need passenger data?', 'No. Dates, registrations, aircraft types, airports and fuel or block time are enough. Leave passenger names out of the export.'),
         ('My platform already sends data to an emissions provider. Do I still need this?', 'The provider handles reporting once you are in the scheme. The check answers the earlier question: are you in, and under which route? It takes the same flight data.')],
    body="""<div class="box"><p><b>In short:</b> export date, registration, aircraft type, departure and arrival airports (ICAO), block time and, ideally, fuel used in kg, for one calendar year. Load the file into the <a href="aviation.html#check">aviation check</a>. If it doesn&#39;t recognise a column, it asks you to match it. Nothing is uploaded.</p></div>
<h2>Pick your platform</h2>
<div class="pgrid"><a class="pcard" href="leon-eu-ets-export.html"><b>Leon</b><span>Tested end to end. One saved report, run quarter by quarter.</span></a><a class="pcard" href="fl3xx-eu-ets-export.html"><b>FL3XX</b><span>Post-flight fuel, one report, one CSV.</span></a><a class="pcard" href="foreflight-eu-ets-export.html"><b>ForeFlight</b><span>Dispatch&#39;s ReFuel dashboard or the logbook export.</span></a><a class="pcard" href="schedaero-eu-ets-export.html"><b>Schedaero</b><span>Completed legs with fuel, from the Avinode Group platform.</span></a><a class="pcard" href="myairops-eu-ets-export.html"><b>myairops</b><span>The report, the seven fields and the usual gaps.</span></a><a class="pcard" href="spreadsheet-eu-ets-flight-log.html"><b>Spreadsheet or paper</b><span>A free CSV template, one row per flight.</span></a></div>
<h2>The fields the check needs</h2>
<table><thead><tr><th>Field</th><th>Needed?</th><th>Notes</th></tr></thead><tbody>
<tr><td>Date of flight</td><td>Yes</td><td>YYYY-MM-DD, DD/MM/YYYY or 16 Dec 2026</td></tr>
<tr><td>Departure and arrival airport</td><td>Yes</td><td>ICAO codes, actual rather than planned where you have both</td></tr>
<tr><td>Fuel used, kg</td><td>Best</td><td>Actual fuel from the journey log or tech log</td></tr>
<tr><td>Block time</td><td>If no fuel</td><td>Decimal hours or h:mm; used with an average burn rate</td></tr>
<tr><td>Registration and ICAO type</td><td>Recommended</td><td>Needed to leave out aircraft under 5,700 kg and to apply burn rates</td></tr>
<tr><td>ETS exception</td><td>Optional</td><td>Marks medical, state or training flights the scheme leaves out</td></tr></tbody></table>
<h2>Other platforms and sources</h2>
<h3>Avianis and other scheduling platforms</h3>
<p>Use the flight or trip log report, filtered to completed flights for one calendar year, with actual times and fuel where the platform records them. Export as CSV or Excel, then save as CSV.</p>
<h3>Jeppesen and other flight-planning tools</h3>
<p>Flight plans hold planned fuel, not fuel used. Use them only if your ops platform has nothing better, and prefer the tech log for fuel. Jeppesen also sells its own emissions reporting service for operators already in the scheme.</p>
<h3>EUROCONTROL data</h3>
<p>Operators who use EUROCONTROL&#39;s ETS support service receive a CSV with the details of each relevant flight. It is a good cross-check of what your own system holds: load it into the check and compare the totals.</p>

<h2>Before you trust the result</h2>
<ul><li>Use actual airports: a diversion changes which scheme a flight falls under.</li>
<li>Include every flight under your designator, including those flown for others, and leave out flights another operator flew under its own callsign.</li>
<li>Cover a full calendar year. Shorter logs are scaled up and are less reliable.</li></ul>""")


add(file='services.html', prio='0.9',
    title='EU ETS services and prices for aircraft and ship operators | Carbon Heading',
    desc='Every Carbon Heading service with fixed fees: free threshold check, readiness pack from €2,500, annual report check, simplified reporting review, CORSIA and marine readiness.',
    og='EU ETS services and prices', scripts=['services.js'], faq=SVC_FAQ,
    crumbs=[('Home', 'index.html'), ('Services', 'services.html')],
    ld=[{"@type": "OfferCatalog", "name": "Carbon Heading services", "url": BASE + "services.html",
         "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": html.unescape(s[2]), "description": html.unescape(s[5]), "provider": {"@id": BASE + "#org"}},
                              **({"price": "0", "priceCurrency": "EUR"} if s[0] == 'check' else {"priceSpecification": {"@type": "PriceSpecification", "minPrice": s[3].replace('€','').replace(',',''), "priceCurrency": "EUR"}} if s[3].startswith('€') else {})}
                             for s in SERVICES]}],
    body=f"""<div class="hero svchero"><div class="wrap"><div class="g">
<div><p class="kicker">Services and prices</p>
<h1>Fixed fees. You stay in control.</h1>
<p class="lede">Start with a free check. If you are coming into scope, we set you up once, then help as much or as little as you want each year. Your company signs and submits everything.</p>
<div class="row"><a class="btn go" href="contact.html?service=check">Book your free check</a><a class="btn line" href="#compare">Compare support levels</a></div>
{PROOF_SVC}</div>
{CHOOSER}
</div></div></div>
<script>window.CH_SERVICES={SVC_JSON};</script>
{STAGE_HTML}
<section id="compare"><div class="wrap"><div class="split"><h2>How much help do you want each year?</h2><p>Every level starts with the readiness pack. The difference is how much help you get with the yearly work. You always sign and submit.</p></div>
{compare_html()}
<p class="small" style="margin-top:18px">Prices exclude VAT. Marine work and add-ons are quoted after the free check.</p></div></section>
<section id="how"><div class="wrap"><div class="split"><h2>How an engagement runs</h2><p>What happens after your first message. Nothing is billed until you accept a fixed quote.</p></div>
<div class="route">
<div class="wp"><div class="when">Day 1</div><h3>Free check</h3><p>Send a year of flights or voyages, or just your check result.</p></div>
<div class="wp"><div class="when">Within two working days</div><h3>Result and fixed quote</h3><p>A one-page note on where you stand, and a written quote if you need us (<a href="downloads/sample-threshold-note.pdf?v=2">see a sample</a>).</p></div>
<div class="wp"><div class="when">Kick-off</div><h3>Set-up</h3><p>Plan, registry account, data process and training, built around your own platform.</p></div>
<div class="wp"><div class="when">Every year</div><h3>Run it</h3><p>Yourselves, with support, or with your report checked before it goes in.</p></div>
</div></div></section>
""" + faq_html(SVC_FAQ, 'Questions about working with us') + BAND)


# ---------------------------------------------------------------- methodology, terms, updates
import re as _re, os as _os
_calc = open(_os.path.join(_os.path.dirname(__file__), '..', 'site', 'assets', 'aviation-calc.js')).read()
AC_TYPES = sorted(((m[1], m[2], int(m[3]), int(m[4]), m[5] == 'true') for m in _re.finditer(r"(\w+): \{ name: '([^']+)', kgh: (\d+), mtow: (\d+), jet: (true|false) \}", _calc)), key=lambda r: r[2])
_type_rows = ''.join(f'<tr><td>{t[1]}</td><td>{t[0]}</td><td class="n">{t[2]:,}</td><td class="n">{t[3]:,}</td><td>{"Jet" if t[4] else "Turboprop"}</td></tr>' for t in AC_TYPES)

add(file='methodology.html', prio='0.5',
    title='How the EU ETS calculators work: factors, rules and sources | Carbon Heading',
    desc='The emission factors, fuel-burn rates, scope rules and thresholds behind the Carbon Heading aviation and marine EU ETS calculators, with sources.',
    crumbs=[('Home', 'index.html'), ('How the calculators work', 'methodology.html')],
    body=f"""<div class="wrap"><div class="article"><article class="prose">
<p class="crumbs"><a href="index.html">Home</a> / How the calculators work</p>
<h1>How our calculators work</h1>
<p class="lede">Every number our checks show comes from the rules and factors on this page. If your own data is better, such as measured fuel per flight, the calculators use it instead.</p>
<p class="meta">Carbon Heading. Updated {UPDATED_TEXT}.</p>
<h2>Aviation</h2>
<h3>Emissions per flight</h3>
<p>CO2 is fuel burnt multiplied by 3.16 t of CO2 per tonne of jet fuel, the standard factor for Jet A and Jet A-1 in EU ETS monitoring. When your flight log has a fuel column, we use it. When it does not, we estimate fuel from block time and a typical burn rate for the aircraft type, listed below. The quick check works the same way, from yearly block hours.</p>
<h3>What counts</h3>
<ul>
<li><b>Toward the thresholds:</b> every flight departing from or arriving at an EEA airport. This is the full scope the threshold tests use.</li>
<li><b>Surrender duty today:</b> flights within the EEA, and departures from the EEA to Switzerland and the UK. Flights between the EEA and other countries count toward the thresholds but carry no surrender duty today.</li>
<li><b>Left out:</b> aircraft under 5,700 kg maximum take-off mass, and any flight your log marks as excluded under Annex I of the Directive, such as state, military, search and rescue or training flights. Flights between an outermost region and its own Member State are shown separately.</li>
</ul>
<h3>Thresholds</h3>
<ul>
<li><b>Commercial operators today:</b> exempt with fewer than 243 flights in each four-month period, or under 10,000 t CO2 a year.</li>
<li><b>Non-commercial operators today:</b> exempt under 1,000 t CO2 a year, until 2030.</li>
<li><b>Proposal:</b> one threshold of 1,000 t CO2 a year for every operator, expected from the 2029 monitoring year.</li>
<li><b>Simplified reporting:</b> operators under 25,000 t a year, or under 3,000 t of flights with a surrender duty, can use EUROCONTROL&#39;s Small Emitters Tool, whose report counts as verified when filled with EUROCONTROL data.</li>
<li><b>CORSIA:</b> flagged above 10,000 t a year on international flights.</li>
</ul>
<h3>Part-year logs</h3>
<p>The thresholds are tested per calendar year, and each year in a log gets its own result. A year with less than about eleven months of data is scaled up to twelve months. Under a month of data is not scaled at all, because that would overstate the result.</p>
<h3>Typical burn rates</h3>
<p>Average block fuel per hour, used only when a log has no fuel column. They are planning values for screening. Your own fuel records always give a better answer.</p>
<div class="scroll"><table class="stack"><thead><tr><th>Aircraft</th><th>ICAO type</th><th class="n">kg per block hour</th><th class="n">MTOW, kg</th><th>Engine</th></tr></thead><tbody>{_type_rows}</tbody></table></div>
<h2>Marine</h2>
<h3>Emissions per voyage</h3>
<p>Emissions are fuel burnt multiplied by a factor for each fuel. CO2 factors follow the EU MRV Regulation. Methane and nitrous oxide, part of the EU ETS for shipping from 2026, use FuelEU Maritime default values and 100-year warming potentials of 28 and 265. LNG assumes a dual-fuel medium-speed engine with 3.1 % methane slip.</p>
<div class="scroll"><table class="stack"><thead><tr><th>Fuel</th><th class="n">t CO2 per t fuel</th><th class="n">t CO2e per t fuel</th></tr></thead><tbody>
<tr><td>Heavy fuel oil</td><td class="n">3.114</td><td class="n">3.163</td></tr>
<tr><td>Very low sulphur and light fuel oil</td><td class="n">3.151</td><td class="n">3.200</td></tr>
<tr><td>Marine gas oil and diesel</td><td class="n">3.206</td><td class="n">3.255</td></tr>
<tr><td>LNG, dual-fuel medium speed</td><td class="n">2.750</td><td class="n">3.561</td></tr>
<tr><td>Methanol, fossil</td><td class="n">1.375</td><td class="n">1.424</td></tr>
</tbody></table></div>
<h3>What counts</h3>
<ul>
<li><b>100 %:</b> voyages between two EU or EEA ports, and fuel used at berth in an EU or EEA port.</li>
<li><b>50 %:</b> voyages between an EU or EEA port and a port outside.</li>
<li><b>Quick estimate:</b> when you enter yearly fuel instead of a log, you set the share burnt on each kind of voyage and at berth. Fuel given in litres is converted with a typical density for that fuel.</li>
</ul>
<h3>Who is in scope</h3>
<ul>
<li><b>Today:</b> cargo and passenger ships of 5,000 GT and above, and offshore ships of 5,000 GT and above from 2027.</li>
<li><b>Commission proposal:</b> selected cargo and offshore ship types from 400 GT, from 2031.</li>
<li><b>Parliament environment committee:</b> motorised private yachts over 24 m, from 2029.</li>
</ul>
<h2>Allowance costs</h2>
<p>Costs use the allowance price you enter, or €85 a tonne by default, close to the market price in December 2026. Because prices move, we also show a range at €70 and €100 a tonne. Figures are rounded to the nearest thousand euros.</p>
<h2>Your data</h2>
<p>Both calculators run entirely in your browser. Your flight or voyage log is never uploaded or stored. If you choose to email yourself a result, only the totals and positions are sent.</p>
<p class="src">Sources: <a href="https://eur-lex.europa.eu/eli/dir/2003/87/oj" rel="noopener">Directive 2003/87/EC</a> · <a href="https://climate.ec.europa.eu/eu-action/carbon-markets/eu-emissions-trading-system-eu-ets/monitoring-reporting-and-verification-eu-ets-emissions_en" rel="noopener">Commission guidance on EU ETS monitoring and reporting</a> · <a href="https://www.eurocontrol.int/tool/small-emitters-tool" rel="noopener">EUROCONTROL Small Emitters Tool</a> · <a href="https://www.emsa.europa.eu/reducing-emissions/extension-ets/faq-extension-ets.html" rel="noopener">EMSA FAQ on maritime ETS</a>. Estimates for planning, not legal advice.</p>
</article>
<aside class="aside">{AV_ASIDE}{MA_ASIDE}</aside></div></div>""" + BAND)

add(file='terms.html', prio='0.2', title='Terms of use and disclaimer | Carbon Heading',
    desc='Terms of use for carbonheading.com, its calculators and guides, and the limits of the information they give.',
    crumbs=[('Home', 'index.html'), ('Terms of use', 'terms.html')],
    body=f"""<div class="wrap"><article class="prose" style="padding:64px 0 96px">
<h1>Terms of use and disclaimer</h1>
<p class="meta">Updated {UPDATED_TEXT}.</p>
<h2>Who we are</h2>
<p>&ldquo;We&rdquo; and &ldquo;us&rdquo; on this site mean Carbon Heading, based in Malta. You can reach us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Information, not advice</h2>
<p>The guides, calculators and updates on this site are general information about the EU Emissions Trading System and related schemes. They are not legal, tax or financial advice, and they do not replace advice on your own situation. The rules described here are partly proposals that may change before they become law.</p>
<h2>Calculator results</h2>
<p>Calculator results are estimates based on what you enter and on the factors described in <a href="methodology.html">how our calculators work</a>. They can differ from the figures in an approved monitoring plan, a verified emissions report or a competent authority&#39;s decision. Check any result before relying on it for compliance, budgeting or contracts.</p>
<h2>Accuracy</h2>
<p>We take care to keep the site accurate and to link to our sources, but we cannot promise that every page is complete or up to date at every moment. If you spot an error, please tell us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Liability</h2>
<p>To the extent the law allows, we are not liable for any loss arising from use of the site, its calculators or its content. Nothing here limits liability that cannot be limited by law. Work we do for clients is covered by the written terms agreed for that work.</p>
<h2>Using the site</h2>
<p>You may use the calculators and read the guides freely, and share links to them. Please do not copy the guides in full or present them as your own. Do not misuse the site&#39;s forms, for example by sending automated or abusive messages.</p>
<h2>Privacy</h2>
<p>How we handle personal data is set out in our <a href="privacy.html">privacy notice</a>.</p>
<h2>Law</h2>
<p>These terms are governed by the laws of Malta.</p>
</article></div>""")

UPDATES = [
  ('11 December 2026', 'EU ministers fail to agree their position', 'At the Environment Council, ministers did not reach a general approach on the EU ETS revision. Talks between Member States continue in 2027, so the Council has no agreed view yet on the 1,000 t aviation threshold or the maritime scope.',
   [('Finnish Government', 'https://valtioneuvosto.fi/en/-/1410903/environment-council-did-not-agree-on-general-approach-concerning-emissions-trading-reform')], 'both'),
  ('8 December 2026', 'Council presidency proposes dropping the longer-haul aviation extension', 'Ireland&#39;s presidency circulated a compromise that removes the Commission&#39;s plan to cover departures to destinations within 5,000 km of Frankfurt. Ministers then failed to agree on 11 December, so it is not yet the Council&#39;s position.',
   [('Reuters, via Yahoo News', 'https://www.yahoo.com/news/science/articles/eu-draft-compromise-carbon-market-114458212.html')], 'aviation'),
  ('7 December 2026', 'Parliament&#39;s environment committee adds private yachts', 'The committee voted 54 to 31 for its position on the revision, bringing motorised private yachts over 24 m into the EU ETS from 2029. The full Parliament votes in plenary, expected in January or February 2027.',
   [('Ship &amp; Bunker', 'https://shipandbunker.com/news/emea/740476-european-parliaments-environment-committee-endorses-eu-ets-revisions'), ('Eunews', 'https://www.eunews.it/en/2026/12/07/parliament-approves-the-revision-of-the-ets-system-agreement-reached-betwee-epp-sd-greens-and-the-left/')], 'marine'),
  ('30 November 2026', 'Flag states ask for a balanced approach on yachts', 'At the transport ministers&#39; meeting, several flag states with large yacht registers, Malta, Cyprus, Greece and Italy among them, called for a balanced approach to bringing yachts into the scheme.',
   [], 'marine'),
  ('17 July 2026', 'Commission proposes the revision', 'The proposal, COM(2026) 616, replaces today&#39;s aviation exemptions with one threshold of 1,000 t CO2 a year for every operator and adds selected cargo and offshore ship types from 400 GT, from 2031.',
   [('Commission proposal COM(2026) 616', 'https://www.eerstekamer.nl/bijlage/20260904/com_2026_616_proposal_for_a/document3/f=/vn0ne2c1g9ti.pdf')], 'both'),
]
_tag = {'aviation': 'Aviation', 'marine': 'Marine', 'both': 'Aviation and marine'}
_upd = ''.join(f"""<li class="upd"><p class="when">{d} · {_tag[s]}</p><h2>{h}</h2><p>{t}</p>{('<p class="src">Source: ' + ' · '.join(f'<a href="{u}" rel="noopener">{n}</a>' for n, u in src) + '</p>') if src else ''}</li>""" for d, h, t, src, s in UPDATES)
add(file='updates.html', prio='0.8',
    title='EU ETS law updates for aviation and shipping | Carbon Heading',
    desc='Dated updates on the EU ETS revision for small aircraft operators, yachts and ships: votes, positions and deadlines, with sources.',
    crumbs=[('Home', 'index.html'), ('Law updates', 'updates.html')],
    body=f"""<div class="hero"><div class="wrap"><p class="kicker">Law updates</p><h1>Where the EU ETS revision stands</h1>
<p class="lede">Every step that matters for small aircraft operators, yachts and smaller ships, newest first. Last updated {UPDATED_TEXT}.</p><p class="small" style="margin-top:14px">In short: <a href="is-the-eu-ets-extension-law-yet.html">is it law yet?</a> · Dates to plan around: <a href="eu-ets-deadlines.html">deadlines each year</a> and the <a href="readiness-planner.html">readiness planner</a>.</p></div></div>
<section style="padding-top:24px"><div class="wrap"><div class="article"><ol class="updates">{_upd}</ol>
<aside class="aside">{alerts(compact=True)}{AV_ASIDE}</aside></div></div></section>
""" + BAND)


# ---------------------------------------------------------------- competent authority finder
CA_LIST = 'https://climate.ec.europa.eu/system/files/2018-03/ca_contacts_en.pdf'
CA_PAGE = 'https://climate.ec.europa.eu/eu-action/eu-emissions-trading-system-eu-ets/monitoring-reporting-and-verification-eu-ets-emissions/aircraft-operators-and-their-administering-countries_en'
# (country, authority, link or '', checked this month, also handles shipping where checked)
AUTHORITIES = [
  ('Austria', 'Federal Ministry of Agriculture and Forestry, Climate and Environmental Protection, Regions and Water Management (BMLUK)', 'https://www.bmluk.gv.at/themen/klima-und-umwelt/klima/eu_emissionshandel/flugverkehr/basisinfo.html', True, False),
  ('Belgium', 'Flemish Department of Environment (Flanders) or Walloon Air and Climate Agency (Wallonia), depending on the region', '', False, False),
  ('Bulgaria', 'Ministry of Environment and Water', '', False, False),
  ('Croatia', 'Ministry responsible for environment, with the Croatian environment agency', '', False, False),
  ('Cyprus', 'Department of Environment, Ministry of Agriculture, Rural Development and Environment', '', False, False),
  ('Czechia', 'Ministry of the Environment', '', False, False),
  ('Denmark', 'Danish Energy Agency (Energistyrelsen)', '', False, False),
  ('Estonia', 'Ministry responsible for environment and climate', '', False, False),
  ('Finland', 'Finnish Transport and Communications Agency (Traficom)', 'https://traficom.fi/en/transport/aviation/eu-emissions-trading-system-aviation-eu-ets', True, True),
  ('France', 'Directorate General for Civil Aviation (DGAC)', '', False, False),
  ('Germany', 'German Emissions Trading Authority (DEHSt)', '', False, False),
  ('Greece', 'Hellenic Civil Aviation Authority, EU ETS Monitoring Office', '', False, False),
  ('Hungary', 'National climate protection authority, under the responsible ministry', '', False, False),
  ('Iceland', 'Environment Agency of Iceland', '', False, False),
  ('Ireland', 'Environmental Protection Agency (EPA)', '', False, False),
  ('Italy', 'National ETS Committee (Comitato ETS), at the environment ministry', '', False, False),
  ('Latvia', 'Civil Aviation Agency', '', False, False),
  ('Liechtenstein', 'Office of Environment', '', False, False),
  ('Lithuania', 'Ministry of Environment', '', False, False),
  ('Luxembourg', 'Environment Administration (Administration de l&#39;environnement)', '', False, False),
  ('Malta', 'Climate Action Authority', 'https://climateaction.gov.mt', True, True),
  ('Netherlands', 'Dutch Emissions Authority (NEa)', '', False, False),
  ('Norway', 'Norwegian Environment Agency', '', False, False),
  ('Poland', 'National Centre for Emissions Management (KOBiZE), National Administration of the Emissions Trading Scheme', '', False, False),
  ('Portugal', 'Portuguese Environment Agency (APA), Climate Change Department', '', False, False),
  ('Romania', 'Ministry of Environment, with the National Environmental Protection Agency', '', False, False),
  ('Slovakia', 'Ministry of Environment', '', False, False),
  ('Slovenia', 'Ministry responsible for environment, with the Slovenian Environment Agency', '', False, False),
  ('Spain', 'Spanish Climate Change Office (OECC)', '', False, False),
  ('Sweden', 'Swedish Environmental Protection Agency', '', False, False),
]
_ca_json = json.dumps({a[0]: {'n': html.unescape(a[1]), 'u': a[2], 'c': a[3], 's': a[4]} for a in AUTHORITIES})
_ca_rows = ''.join(f'<tr><td>{a[0]}</td><td>{f"<a href=\"{a[2]}\" rel=\"noopener\">{a[1]}</a>" if a[2] else a[1]}</td><td>{"Checked December 2026" if a[3] else "Commission list, 2018"}</td></tr>' for a in AUTHORITIES)
_ca_opts = ''.join(f'<option>{a[0]}</option>' for a in AUTHORITIES)
CA_FAQ = [
  ('Which country regulates my aircraft operator?', 'If you hold an operating licence from an EU or EEA country, that country administers you. If you do not, you are administered by the country where most of your flights&#39; emissions are attributed. The European Commission publishes the official list of aircraft operators and their administering countries every year.'),
  ('Which country regulates my shipping company?', 'If your shipping company is registered in an EU or EEA country, that country is your administering authority. If it is not, the rules look at where your ships call most often. The country&#39;s maritime authority may differ from its aviation authority.'),
  ('What does the competent authority do?', 'It approves your monitoring plan, receives your verified emissions report by 31 March each year, and checks that you surrender allowances by 30 September. Registry accounts are opened with the national registry administrator, which can be a different body.'),
  ('What about the UK and Switzerland?', 'Neither is part of the EU ETS. Both run their own linked or similar schemes: the UK ETS and the Swiss ETS. Flights from the EEA to the UK or Switzerland still count under the EU ETS.'),
]
add(file='competent-authorities.html', prio='0.8',
    title='EU ETS competent authorities: who regulates your aircraft or ships? | Carbon Heading',
    desc='Find which country administers your aircraft operator or shipping company under the EU ETS, and its competent authority, for all 30 EEA countries.',
    crumbs=[('Home', 'index.html'), ('Guides', 'guides.html'), ('Competent authority finder', 'competent-authorities.html')], faq=CA_FAQ,
    scripts=['authorities.js'],
    body=f"""<div class="hero"><div class="wrap"><div class="g">
<div><p class="kicker">Competent authority finder</p><h1>Who regulates you under the EU ETS?</h1>
<p class="lede">Every operator in the EU ETS answers to one country. That country&#39;s competent authority approves your monitoring plan and receives your reports. Find yours in two questions.</p></div>
<div class="inst finder" id="finder"><h2>Find your authority</h2>
<fieldset><legend>What do you operate?</legend><div class="opts"><label><input type="radio" name="fs" value="air" checked><span>Aircraft</span></label><label><input type="radio" name="fs" value="sea"><span>Yachts or ships</span></label></div></fieldset>
<fieldset><legend class="q2">Where is your operating licence (AOC) issued?</legend><div class="opts"><label><input type="radio" name="fl" value="yes" checked><span class="l1">In an EU or EEA country</span></label><label><input type="radio" name="fl" value="no"><span class="l2">Elsewhere, or none</span></label></div></fieldset>
<label class="csel">Country<select id="fc"><option value="">Choose a country</option>{_ca_opts}</select></label>
<div class="fout" aria-live="polite"></div>
</div></div></div></div>
<script>window.CH_CA={_ca_json};</script>
<section><div class="wrap"><div class="split"><h2>All 30 EEA countries</h2><p>Names marked &ldquo;Commission list, 2018&rdquo; come from the European Commission&#39;s published contact list. Some ministries have since been renamed, so confirm current contact details there before you write.</p></div>
<div class="scroll" style="margin-top:28px"><table class="stack"><thead><tr><th>Country</th><th>Competent authority for aviation</th><th>Status</th></tr></thead><tbody>{_ca_rows}</tbody></table></div>
<p class="src" style="margin-top:18px">Sources: <a href="{CA_LIST}" rel="noopener">European Commission, competent authority contacts</a> · <a href="{CA_PAGE}" rel="noopener">Aircraft operators and their administering countries</a> · <a href="https://climateaction.gov.mt" rel="noopener">Climate Action Authority, Malta</a> · <a href="https://traficom.fi/en/transport/aviation/eu-emissions-trading-system-aviation-eu-ets" rel="noopener">Traficom</a>. General information, not legal advice.</p>
</div></section>
""" + faq_html(CA_FAQ, 'Common questions') + BAND)

# ---------------------------------------------------------------- new guides (December 2026)
CMP_TABLE = """<div class="scroll"><table class="stack"><thead><tr><th></th><th>EU ETS</th><th>CORSIA</th></tr></thead><tbody>
<tr><th scope="row">Run by</th><td>The EU</td><td>ICAO, through national law; in the EEA, through the EU ETS Directive</td></tr>
<tr><th scope="row">Flights</th><td>Within the EEA, and departures to Switzerland and the UK</td><td>International flights between participating states</td></tr>
<tr><th scope="row">Who is in</th><td>Today: commercial operators over 243 flights per four-month period and 10,000 t; non-commercial over 1,000 t. Proposed: everyone over 1,000 t</td><td>Operators emitting more than 10,000 t a year on international flights with aeroplanes over 5,700 kg</td></tr>
<tr><th scope="row">What you hand in</th><td>One allowance for every tonne of CO2 on covered flights</td><td>Eligible emissions units to offset growth above the baseline</td></tr>
<tr><th scope="row">Deadlines</th><td>Report by 31 March, surrender by 30 September</td><td>Reporting yearly; offsetting at the end of each compliance period</td></tr>
</tbody></table></div>"""
article('eu-ets-vs-corsia.html', 'EU ETS or CORSIA? Which applies to business aviation | Carbon Heading',
  'EU ETS or CORSIA: which applies to your flights?',
  'How the EU ETS and CORSIA differ for business aviation: thresholds, flights covered, what you hand in, and why most small operators are below CORSIA.',
  ('Guides', 'guides.html'),
  'They are often mentioned together, but they work differently and catch different operators. For most small operators, the EU ETS is the one that matters.',
  f"""<div class="box"><p><b>In short:</b> CORSIA applies only above 10,000 t a year of international flying, so most business aviation is outside it. The EU ETS covers flights within Europe, and the proposed 1,000 t threshold would bring far more small operators in from 2029.</p></div>
<h2>Two schemes, side by side</h2>
{CMP_TABLE}
<h2>CORSIA: high threshold, international flights</h2>
<p>CORSIA, set up by the International Civil Aviation Organization, applies to aircraft operators whose international flights with aeroplanes over 5,700 kg emit more than 10,000 t of CO2 a year. Instead of buying allowances for every tonne, operators offset growth above a baseline with eligible emissions units. Its first phase runs from 2024 to 2026, and the second from 2027 to 2035.</p>
<p>Most business jet operators never reach 10,000 t of international emissions a year. That is one of the reasons the European Commission gave for its proposal: business aviation has been largely outside both schemes.</p>
<h2>EU ETS: lower threshold, flights within Europe</h2>
<p>The EU ETS covers flights within the European Economic Area, and departures from it to Switzerland and the UK. Covered operators hand in one allowance for every tonne of CO2. Today, most small commercial operators are exempt because they fly fewer than 243 flights in each four-month period. The Commission has proposed replacing that test with a single threshold of 1,000 t a year for every operator, expected from 2029.</p>
<h2>How the two fit together</h2>
<ul>
<li><b>No double charging inside Europe.</b> Operators based in the EEA do not cancel CORSIA units for flights within the EEA, because those flights are already in the EU ETS.</li>
<li><b>Flights leaving Europe.</b> For now, flights between the EEA and most other countries are left to CORSIA. The Commission&#39;s proposal would keep CORSIA in EU law until 2035 and let operators deduct CORSIA costs on those routes from their EU ETS bill.</li>
<li><b>One authority, one set of forms.</b> In the EEA, the same competent authority runs both schemes, and the monitoring plan and annual report use joint templates.</li>
</ul>
<h2>What to do</h2>
<p>Check your EU ETS position first, because that is where the 2029 change bites. Our aviation check also flags whether your international flying is near the CORSIA line.</p>""",
  AV_ASIDE,
  [('DEHSt on EU ETS and CORSIA participants', 'https://www.dehst.de/EN/Topics/EU-ETS-1/Aviation/Participants/participants_artikel.html'),
   ('Dutch Emissions Authority on EU ETS and CORSIA inclusion', 'https://www.emissionsauthority.nl/topics/ets-aviation/determining-inclusion-in-eu-ets-ch-ets-and-corsia'),
   ('Norton Rose Fulbright on the proposal and CORSIA', 'https://www.nortonrosefulbright.com/en/knowledge/publications/043fcad6/the-eus-latest-proposals-for-the-eu-ets-its-interaction-with-corsia'),
   ('Commission guidance document No. 2 for aircraft operators', 'https://climate.ec.europa.eu/system/files/2023-05/gd2_guidance_aircraft_en.pdf'),
   ('Jeppesen on CORSIA phases', 'https://ww2.jeppesen.com/emissions-insights/')],
  faq=[('Is my business jet operation subject to CORSIA?', 'Only if its international flights with aeroplanes over 5,700 kg emit more than 10,000 t of CO2 a year. Most business aviation operators are below that.'),
       ('Can I be in the EU ETS but not CORSIA?', 'Yes. The EU ETS threshold is much lower, especially under the proposed 1,000 t rule, so many operators will be in the EU ETS without reaching CORSIA.')],
  related=[('The EU ETS 1,000 t threshold', 'eu-ets-1000-tonne-threshold.html'), ('The Small Emitters Tool', 'eu-ets-small-emitters-tool.html'), ('Who regulates you?', 'competent-authorities.html')])

article('eu-ets-monitoring-plan-aircraft-operators.html', 'EU ETS monitoring plan for aircraft operators: template and contents | Carbon Heading',
  'Your EU ETS monitoring plan, explained',
  'What an EU ETS monitoring plan for aircraft operators contains, which Commission template to use, how small emitters simplify it, and when it needs updating.',
  ('Guides', 'guides.html'),
  'The monitoring plan is the first document a newly covered operator needs, and it has to be approved before the first monitoring year. Here is what goes in it.',
  """<div class="box"><p><b>In short:</b> use the Commission&#39;s Template No. 2, submit it to your competent authority, and get it approved before monitoring starts. Operators under 25,000 t can use the simpler Small Emitters Tool route.</p></div>
<h2>Which template</h2>
<p>The European Commission publishes Excel templates that competent authorities expect operators to use. For aircraft operators, the monitoring plan is <b>Template No. 2: Monitoring plan for the emissions of aircraft operators for EU ETS and CORSIA and for non-CO2 effects</b>. Some authorities, such as Iceland&#39;s, publish their own versions based on the Commission&#39;s. Check your <a href="competent-authorities.html">competent authority&#39;s</a> website for the version it wants.</p>
<p>The annual report that follows uses Template No. 5, the annual emissions report for EU ETS, Swiss ETS and CORSIA.</p>
<h2>What goes in it</h2>
<ul>
<li><b>Who you are:</b> company details, the call sign or other designator you use for air traffic control, a responsible person and an address for service.</li>
<li><b>Who regulates you:</b> your administering Member State and its competent authority.</li>
<li><b>Your fleet:</b> the aircraft you operate, and how you will handle new types you expect to add.</li>
<li><b>How you measure fuel:</b> the method for each aircraft, and the data sources it relies on, such as the journey log or tech log.</li>
<li><b>How data flows:</b> who records what, where it is kept, and the checks that catch errors before the report is verified.</li>
<li><b>Non-CO2 effects:</b> since 2025, plans also cover monitoring of non-CO2 effects for jet flights within the EEA.</li>
<li><b>Version control:</b> a version number, so changes can be tracked and approved.</li>
</ul>
<h2>The simpler route for small emitters</h2>
<p>Operators emitting under 25,000 t of CO2 a year count as small emitters. They can estimate fuel with EUROCONTROL&#39;s Small Emitters Tool instead of a full measurement method, which shortens the monitoring plan considerably. Below 25,000 t, a report from the tool filled with EUROCONTROL data counts as verified. Read <a href="eu-ets-small-emitters-tool.html">our guide to the tool</a>.</p>
<h2>When it needs updating</h2>
<p>A plan is not a one-off. Significant changes need a new version and fresh approval. Examples include no longer qualifying as a small emitter, or a significant change in the type of fuel you use. Smaller changes, like a new aircraft of a type already in the plan, are usually notified rather than reapproved. Your authority will say which is which.</p>
<h2>Timing for 2029</h2>
<p>If the 1,000 t threshold applies from 2029, newly covered operators need an approved plan before 1 January 2029. Authorities will be handling many new plans at once, so submitting during 2028 is sensible. <a href="services.html#readiness">Our readiness pack</a> includes the plan, written around your own platform and data.</p>""",
  AV_ASIDE,
  [('European Commission, MRV templates and guidance', 'https://climate.ec.europa.eu/eu-action/carbon-markets/eu-emissions-trading-system-eu-ets/monitoring-reporting-and-verification_en'),
   ('Monitoring and Reporting Regulation, Annex I contents', 'https://legislation.gov.uk/eur/2012/601/annex/I/division/2/data.pdf'),
   ('Environment Agency of Iceland on monitoring plans', 'https://ust.is/english/air-climate/eu-ets/aviation/monitoring-and-reporting'),
   ('Climate Action Authority, Malta, aviation factsheet', 'https://climateaction.gov.mt/wp-content/uploads/2025/05/ETS-AVIATION.pdf')],
  faq=[('Can I write my own monitoring plan format?', 'Competent authorities expect the Commission template or their own version of it. Using it also makes approval faster.'),
       ('Who approves the plan?', 'The competent authority of your administering Member State. Use our competent authority finder to see which one that is.')],
  related=[('The Small Emitters Tool', 'eu-ets-small-emitters-tool.html'), ('EU ETS compliance, step by step', 'eu-ets-business-aviation-compliance.html'), ('Who regulates you?', 'competent-authorities.html')])

# ---------------------------------------------------------------- ops platform guides (one page per platform)
PLAT_NOTE = '<p class="small" style="margin-top:28px">Carbon Heading is independent and has no commercial link to any ops platform. Menu and field names change between versions; if yours differ, the check lets you match columns once. Platform names are trademarks of their owners.</p>'
PLAT_CHECKS = """<h2>Before you trust the result</h2>
<ul><li><b>Use actual fuel.</b> Planned or flight-plan fuel is not what the EU ETS counts. Use the journey log or tech log figure.</li>
<li><b>Use actual airports.</b> A diversion can change which scheme a flight falls under.</li>
<li><b>Cover a full calendar year.</b> The thresholds are tested per calendar year. Shorter logs are scaled up and are less reliable.</li>
<li><b>Include every flight under your designator,</b> including flights flown for others, and leave out flights another operator flew under its own callsign.</li></ul>"""
PLAT_REL = [('All ops platform guides', 'flight-log-export.html'), ('The 1,000 t threshold explained', 'eu-ets-1000-tonne-threshold.html'), ('How our calculators work', 'methodology.html')]
PLAT_FAQ = lambda name: [(f'Is Carbon Heading part of {name}?', f'No. We are independent. {name} holds the flight data; the check uses it to answer whether, and how, the EU ETS applies to you.'),
                         ('Is my data uploaded anywhere?', 'No. The check reads the file in your browser. Nothing leaves your computer unless you choose to send us your totals.'),
                         ('Can you confirm the result for us?', 'Yes. Our free threshold check confirms your number from a full year of flights and gives you a one-page note for your accountable manager or owner.')]

article('fl3xx-eu-ets-export.html',
  title='How to export EU ETS data from FL3XX for a threshold check | Carbon Heading',
  h1='EU ETS data from FL3XX: post-flights, one report, one check',
  desc='FL3XX already records the fuel the EU ETS needs. How to build a FL3XX report for an EU ETS threshold check, export a year as CSV and avoid the usual data gaps.',
  crumb=('Ops platform guides', 'flight-log-export.html'),
  lede='If you fly with FL3XX, the fuel figures are already in your post-flights. The work is getting one clean calendar year out, with actual fuel rather than planned.',
  aside=AV_ASIDE, related=PLAT_REL, faq=PLAT_FAQ('FL3XX'),
  sources=[('FL3XX Post Flight', 'https://www.fl3xx.com/kb/flight-items-post-flight-techlog-and-de-icing'), ('FL3XX Reports module', 'https://fl3xx.com/kb/reports-module'), ('FL3XX ReFuelEU indicators', 'https://www.fl3xx.com/kb/refueleu'), ('FL3XX and Azzera CELESTE', 'https://www.fl3xx.com/kb/azzera-celeste')],
  body="""<div class="box"><p><b>In short:</b> close the year&#39;s post-flights, build one flight report with seven fields, export it as CSV and load it into the <a href="aviation.html#check">aviation check</a>. Nothing is uploaded.</p></div>
<h2>1. Make sure fuel is in the post-flights</h2>
<p>FL3XX records flight fuel in each flight&#39;s Post Flight panel, alongside block times. A threshold check is only as good as those entries, so first make sure post-flights for the year are complete and closed. If you use FL3XX&#39;s ReFuelEU indicators, the extra post-flight fuel fields are already switched on.</p>
<h2>2. Build the report</h2>
<p>In the Reports module, build a flight report filtered to completed flights for one calendar year, with these fields:</p>
<ol><li>Date of flight (UTC)</li><li>Registration</li><li>ICAO aircraft type</li><li>Actual departure airport (ICAO)</li><li>Actual arrival airport (ICAO)</li><li>Block time</li><li>Fuel used, in kg</li></ol>
<p>Save it, so next year takes a minute.</p>
<h2>3. Export and load</h2>
<p>Export the report as CSV and load it into the check. If a column name is not recognised, the check asks you to match it once.</p>
<h2>Already sending data to an emissions provider?</h2>
<p>FL3XX can pass post-flight data straight to providers such as Azzera CELESTE and 4AIR through its API. That suits operators already in the scheme. For the threshold question, a simple CSV is enough.</p>
""" + PLAT_CHECKS + PLAT_NOTE)

article('foreflight-eu-ets-export.html',
  title='How to export EU ETS data from ForeFlight for a threshold check | Carbon Heading',
  h1='EU ETS data from ForeFlight: Dispatch and the logbook',
  desc='Getting a year of flights and fuel out of ForeFlight Dispatch or the ForeFlight logbook for an EU ETS threshold check, and what to check before you trust the numbers.',
  crumb=('Ops platform guides', 'flight-log-export.html'),
  lede='ForeFlight holds flights in two places: Dispatch for operators, and the logbook for owner-pilots. Either can give you a year of flights for the check.',
  aside=AV_ASIDE, related=PLAT_REL, faq=PLAT_FAQ('ForeFlight'),
  sources=[('ForeFlight ReFuel Reporting Dashboard', 'https://ba.foreflight.com/releases/refuel-reporting-dashboard'), ('ForeFlight logbook export', 'https://support.foreflight.com/hc/en-us/articles/215600817-Is-it-possible-to-export-ForeFlight-Logbook-data')],
  body="""<div class="box"><p><b>In short:</b> operators export flights with fuel from the ReFuel Reporting Dashboard in ForeFlight Dispatch; owner-pilots export the logbook. Both give a CSV for the <a href="aviation.html#check">aviation check</a>.</p></div>
<h2>ForeFlight Dispatch</h2>
<p>The ReFuel Reporting Dashboard lets you filter flights, review fuel burn and export the records as CSV. Filter to one calendar year of completed flights and export.</p>
<p>Check whether the figures are fuel burnt or fuel planned. Flight plans hold planned fuel, and the EU ETS counts fuel actually used. If the dashboard only has planned fuel, use the tech log figure or let the check estimate from block time.</p>
<h2>Logbook export for owner-pilots</h2>
<p>If you fly your own aircraft and log in ForeFlight, export your logbook as CSV from ForeFlight on the web: open Logbook, then the Export tab. It gives dates, routes, aircraft and times. Fuel is often missing, in which case the check estimates it from block time and a typical burn rate for the type.</p>
<h2>Load it into the check</h2>
<p>Load the CSV. If a column name is not recognised, the check asks you to match it once. Several files, such as one per aircraft, are combined.</p>
""" + PLAT_CHECKS + PLAT_NOTE)

article('schedaero-eu-ets-export.html',
  title='How to export EU ETS data from Schedaero (Avinode Group) | Carbon Heading',
  h1='EU ETS data from Schedaero: one report for the threshold check',
  desc='How to get a year of completed legs with fuel out of Schedaero, the Avinode Group ops platform, for an EU ETS threshold check.',
  crumb=('Ops platform guides', 'flight-log-export.html'),
  lede='Schedaero, the flight operations system from Avinode Group, can export its reporting data as CSV or Excel. That is all the check needs.',
  aside=AV_ASIDE, related=PLAT_REL, faq=PLAT_FAQ('Schedaero'),
  sources=[('Avinode Group developer docs: Schedaero reporting', 'https://developer.avinodegroup.com/docs/schedaero-use-cases-overview')],
  body="""<div class="box"><p><b>In short:</b> report on completed legs for one calendar year, with actual airports, block time and fuel, export to CSV or Excel, and load it into the <a href="aviation.html#check">aviation check</a>.</p></div>
<h2>1. Close out the year&#39;s legs</h2>
<p>The check is only as good as the post-flight data. Make sure each completed leg has actual block times and fuel used recorded, not just the planned trip.</p>
<h2>2. Run a leg or trip report</h2>
<p>Use a report of completed legs for one calendar year with these fields: date (UTC), registration, aircraft type, actual departure and arrival airports (ICAO), block time and fuel used in kg. Schedaero can export reporting data as CSV or Excel. If you have an Excel file, save it as CSV.</p>
<h2>3. Load it into the check</h2>
<p>Load the file. If a column name is not recognised, the check asks you to match it once. If you are not sure which report holds post-flight fuel in your set-up, Schedaero support can point you to it.</p>
""" + PLAT_CHECKS + PLAT_NOTE)

article('myairops-eu-ets-export.html',
  title='How to export EU ETS data from myairops | Carbon Heading',
  h1='EU ETS data from myairops: getting a year of flights out',
  desc='How to get a year of flights with fuel out of myairops flight for an EU ETS threshold check: the report, the fields and the usual gaps.',
  crumb=('Ops platform guides', 'flight-log-export.html'),
  lede='myairops flight holds schedules, crew and fuel in one system, and its reports and data feed can give you a year of flights for the check.',
  aside=AV_ASIDE, related=PLAT_REL, faq=PLAT_FAQ('myairops'),
  sources=[('myairops flight', 'https://myairops.com/?p=859'), ('4AIR integrations with ops platforms', 'https://bbga.aero/?p=33703')],
  body="""<div class="box"><p><b>In short:</b> pull completed flights for one calendar year with actual airports, block time and fuel used, save as CSV, and load it into the <a href="aviation.html#check">aviation check</a>.</p></div>
<h2>1. Pick the report</h2>
<p>Use a flight or sector report filtered to completed flights for one calendar year. You need: date (UTC), registration, aircraft type, actual departure and arrival airports (ICAO), block time and fuel used in kg.</p>
<h2>2. If the field you need is missing</h2>
<p>myairops can extend reports through its reporting team, and offers an OData API for operators who already pull data into BI tools. Either route can give you the same seven fields.</p>
<h2>3. Load it into the check</h2>
<p>Save the export as CSV and load it. If a column name is not recognised, the check asks you to match it once.</p>
""" + PLAT_CHECKS + PLAT_NOTE)

article('spreadsheet-eu-ets-flight-log.html',
  title='EU ETS flight log template for spreadsheets | Carbon Heading',
  h1='No ops platform? Use our flight log template',
  desc='A free CSV template for owner-pilots and small flight departments who keep flights in Excel or a paper tech log: fill it in and run an EU ETS threshold check.',
  crumb=('Ops platform guides', 'flight-log-export.html'),
  lede='Plenty of owner-operated aircraft and small flight departments keep flights in a spreadsheet or a paper tech log. One row per flight is all the check needs.',
  aside=AV_ASIDE, related=PLAT_REL,
  faq=[('Can I leave fuel blank?', 'Yes. Give block time instead and the check estimates fuel from a typical burn rate for the type. Fuel used gives the real answer.'),
       ('Excel or Numbers?', 'Either. Save the sheet as CSV before loading it. Comma, semicolon and tab separated files all work.'),
       ('Is my data uploaded anywhere?', 'No. The check reads the file in your browser.')],
  sources=[('Directive 2003/87/EC, Annex I', 'https://eur-lex.europa.eu/eli/dir/2003/87/oj')],
  body="""<div class="box"><p><b>In short:</b> download the template, add one row per flight for a calendar year, save as CSV and load it into the <a href="aviation.html#check">aviation check</a>.</p><p style="margin-top:14px"><a class="btn go" href="downloads/eu-ets-flight-log-template.csv" download>Download the template (CSV)</a></p></div>
<h2>The columns</h2>
<table><thead><tr><th>Column</th><th>Example</th><th>Notes</th></tr></thead><tbody>
<tr><td>Date</td><td>2026-03-14</td><td>Date of departure, UTC</td></tr>
<tr><td>Registration</td><td>9H-XAB</td><td>Needed to leave out aircraft under 5,700 kg</td></tr>
<tr><td>Aircraft type</td><td>CL35</td><td>ICAO type designator</td></tr>
<tr><td>Departure</td><td>LMML</td><td>Actual departure airport, ICAO</td></tr>
<tr><td>Arrival</td><td>LFPB</td><td>Actual arrival airport, ICAO</td></tr>
<tr><td>Block hours</td><td>2.6</td><td>Decimal hours or h:mm</td></tr>
<tr><td>Fuel used kg</td><td>2,850</td><td>From the tech log; leave blank if unknown</td></tr>
<tr><td>ETS exception</td><td>training</td><td>Optional: medical, state, training or similar</td></tr></tbody></table>
<h2>From a paper tech log</h2>
<p>Copy a quarter at a time. Block hours alone give a fair first estimate; add fuel when you have it, because fuel used is what the EU ETS counts.</p>
""" + PLAT_CHECKS + PLAT_NOTE)

article('superyacht-mrv.html', 'MRV for superyachts: monitoring, reporting and verification | Carbon Heading',
  'MRV for superyachts: what it would involve',
  'What EU MRV monitoring, reporting and verification would mean for a yacht if the EU ETS is extended to yachts over 24 m: methods, THETIS-MRV and deadlines.',
  ('Guides', 'guides.html'),
  'If yachts over 24 m join the EU ETS, they will need the same monitoring, reporting and verification that large ships do today. It is manageable, but it needs setting up before the first year.',
  """<div class="box"><p><b>In short:</b> each yacht would need a monitoring plan, a fuel-measurement method, a yearly verified emissions report in THETIS-MRV and allowances surrendered by 30 September. Parliament&#39;s environment committee wants this from 2029. It is not law yet.</p></div>
<h2>Where yachts stand</h2>
<p>The EU MRV Regulation covers ships of 5,000 GT and above, and since 2025 also general cargo ships between 400 and 5,000 GT and offshore ships of 400 GT and above. Private yachts are not in it today. In December 2026, the European Parliament&#39;s environment committee voted to bring motorised private yachts over 24 m into the EU ETS from 2029. The final scope depends on the deal between Parliament and the Council in 2027.</p>
<h2>The four steps</h2>
<h3>1. A monitoring plan for each yacht</h3>
<p>The monitoring plan is an electronic document describing how the yacht will measure fuel and record voyages, including quality checks on measuring equipment. It is drafted in THETIS-MRV, the European Maritime Safety Agency&#39;s system, and assessed by an accredited verifier.</p>
<h3>2. Choosing a fuel method</h3>
<ul>
<li><b>Method A:</b> bunker delivery notes plus periodic stock-takes of fuel tanks.</li>
<li><b>Method B:</b> monitoring bunker fuel tanks on board.</li>
<li><b>Method C:</b> flow meters on the engines and generators.</li>
<li><b>Method D:</b> direct measurement of emissions.</li>
</ul>
<p>Methods can be combined. Many yachts already keep bunker notes and tank soundings, which makes Method A or B a natural fit.</p>
<h3>3. Monitoring and reporting</h3>
<p>Through the year, the yacht records fuel by voyage and at berth. Voyages between EU or EEA ports and fuel burnt at berth in those ports count in full. Voyages in or out of the EU count at 50 %. Methane and nitrous oxide are included alongside CO2 from 2026. The verified report goes to the administering authority through THETIS-MRV by 31 March.</p>
<h3>4. Allowances</h3>
<p>Allowances for the year are surrendered by 30 September from a Maritime Operator Holding Account in the Union Registry. For ships already in the scheme, the surrender duty phased in at 40 % of 2024 emissions and 70 % of 2025, and is 100 % from 2026.</p>
<h2>Getting ready</h2>
<p>The most useful step now is a year of fuel and voyage data in one place. Our <a href="marine.html#check">marine check</a> turns a voyage log into an estimate under each proposal. <a href="services.html#marine">Marine readiness</a> sets up the plan, data process and registry account per vessel.</p>""",
  MA_ASIDE,
  [('Lloyd&#39;s Register on the EU MRV Regulation', 'https://www.lr.org/en/services/statutory-compliance/eu-ets-and-eu-mrv/eu-mrv-regulation/'),
   ('EMSA on THETIS-MRV', 'https://emsa.europa.eu/operational-scenarios/download/5715/3602/23.html'),
   ('Council analysis of MRV and FuelEU scope', 'https://data.consilium.europa.eu/doc/document/ST-12280-2026-INIT/en/pdf'),
   ('Traficom on maritime EU ETS', 'https://traficom.fi/en/marine-environment/emissions-trading-maritime-transport-eu-region'),
   ('Ship &amp; Bunker on the ENVI vote', 'https://shipandbunker.com/news/emea/740476-european-parliaments-environment-committee-endorses-eu-ets-revisions')],
  faq=[('Does MRV apply to my yacht today?', 'Not if it is a private yacht. MRV currently covers ships of 5,000 GT and above, plus general cargo and offshore ships from 400 GT.'),
       ('Who submits the report for a yacht?', 'The shipping company responsible for the vessel, usually the owner or the ISM company the owner has authorised.')],
  related=[('EU ETS for yachts', 'eu-ets-superyachts.html'), ('FuelEU Maritime and yachts', 'fueleu-maritime-yachts.html'), ('Who regulates you?', 'competent-authorities.html')])

article('fueleu-maritime-yachts.html', 'FuelEU Maritime and yachts: does it apply? | Carbon Heading',
  'FuelEU Maritime and yachts: does it apply?',
  'Who FuelEU Maritime covers, why private yachts and most charter yachts are outside it, the GHG intensity targets and penalties, and the 2027 review.',
  ('Guides', 'guides.html'),
  'FuelEU Maritime often comes up alongside the EU ETS. For almost every yacht it does not apply today, but it is worth knowing how it works.',
  """<div class="box"><p><b>In short:</b> FuelEU covers commercial ships above 5,000 GT that carry passengers or cargo. Private yachts are outside it, and so are almost all charter yachts, which are under 5,000 GT. The scope is due for review by the end of 2027.</p></div>
<h2>What FuelEU Maritime does</h2>
<p>FuelEU Maritime sets a limit on the greenhouse gas intensity of the energy a ship uses on board, measured from well to wake. The limit tightens every five years compared with the 2020 average:</p>
<div class="scroll"><table><thead><tr><th>From</th><th class="n">Reduction</th></tr></thead><tbody>
<tr><td>2025</td><td class="n">2 %</td></tr><tr><td>2030</td><td class="n">6 %</td></tr><tr><td>2035</td><td class="n">14.5 %</td></tr><tr><td>2040</td><td class="n">31 %</td></tr><tr><td>2045</td><td class="n">62 %</td></tr><tr><td>2050</td><td class="n">80 %</td></tr>
</tbody></table></div>
<p>It counts all energy used on voyages and port calls within the EU and EEA, and half the energy on voyages in or out. Ships above the limit pay a penalty of €2,400 per tonne of very low sulphur fuel oil energy equivalent, or can use flexibility such as pooling with other ships.</p>
<h2>Who it covers</h2>
<p>FuelEU applies to all commercial ships above 5,000 GT that transport passengers or cargo, whatever their flag. That rules out:</p>
<ul>
<li><b>Private yachts,</b> which do not carry passengers or cargo for commercial purposes.</li>
<li><b>Almost all charter yachts,</b> which are under 5,000 GT. The very largest charter yachts should check with their verifier whether they count as passenger transport.</li>
<li><b>Offshore ships,</b> which are outside FuelEU for now.</li>
</ul>
<h2>FuelEU and the EU ETS are different</h2>
<p>The EU ETS puts a price on each tonne of emissions. FuelEU limits how carbon-intensive the fuel is. A yacht could come into the EU ETS from 2029 under Parliament&#39;s position without being in FuelEU at all. For yacht owners, the EU ETS is the nearer question. <a href="eu-ets-superyachts.html">Read our yacht guide</a>.</p>
<h2>What could change</h2>
<p>The regulation is due for review by the end of 2027, and the scope could change then. If smaller ships or yachts were brought in, they would need the same fuel and voyage data that MRV and the EU ETS already require. Setting that up once covers both.</p>""",
  MA_ASIDE,
  [('European Commission, FuelEU Maritime Q&amp;A', 'https://transport.ec.europa.eu/transport-modes/maritime/decarbonising-maritime-transport-fueleu-maritime/questions-and-answers-regulation-eu-20231805-use-renewable-and-low-carbon-fuels-maritime-transport_en'),
   ('DNV on FuelEU compliance', 'https://www.dnv.com/news/fueleu-maritime-how-to-prepare-for-compliance/'),
   ('Clean Hydrogen Observatory on FuelEU targets', 'https://observatory.clean-hydrogen.europa.eu/eu-policy/fueleu-maritime'),
   ('ABS FuelEU FAQ', 'https://ww2.eagle.org/en/rules-and-resources/regulatory-updates/fueleu-maritime/fuel-eu-faqs.html')],
  related=[('EU ETS for yachts', 'eu-ets-superyachts.html'), ('MRV for superyachts', 'superyacht-mrv.html'), ('Ships under 5,000 GT', 'eu-ets-ships-under-5000-gt.html')])

def _cost_rows():
    rows = [('One light jet, 650 hours', 1000), ('Two midsize jets', 1500), ('A super-midsize fleet of three', 3000), ('A 45 m motor yacht', 600), ('A 60 m motor yacht', 1200)]
    k = lambda n: f'€{round(n / 1000) * 1000:,}'
    return ''.join(f'<tr><td>{d}</td><td class="n">{t:,} t</td><td class="n">{k(t * 70)}</td><td class="n">{k(t * 85)}</td><td class="n">{k(t * 100)}</td></tr>' for d, t in rows)
article('eu-ets-allowance-cost-2029.html', 'What EU ETS allowances will cost small operators in 2029 | Carbon Heading',
  'What allowances will cost in 2029',
  'Today&#39;s EU carbon price, the forecasts, and worked examples of yearly allowance costs for small aircraft operators and yachts under the 2029 proposals.',
  ('Guides', 'guides.html'),
  'Once you are in the EU ETS, every tonne of CO2 needs one allowance. The price moves, so plan with a range rather than a single number.',
  f"""<div class="box"><p><b>In short:</b> allowances traded at around €80 to €86 a tonne in December 2026. At €85, an operator emitting 1,000 t a year would pay about €85,000 a year. The first payment for 2029 emissions would be due by 30 September 2030.</p></div>
<h2>Where the price is now</h2>
<p>EU allowances are traded daily. On 18 December 2026, Platts assessed the nearest December contract at €86.22 a tonne, its highest since August 2023. A few days earlier, the failure of EU ministers to agree their position had pushed the price below €80. Analysts expect the supply of allowances to keep shrinking: ING forecasts an average of €88 a tonne in 2027.</p>
<p>Nobody can forecast the price in 2029 with confidence. The reform still being negotiated, the market stability reserve and a possible link with the UK market will all affect it.</p>
<h2>Worked examples</h2>
<p>Illustrative emissions only. Your own figure comes from your flight or voyage log.</p>
<div class="scroll"><table class="stack"><thead><tr><th>Example</th><th class="n">t CO2 a year</th><th class="n">At €70</th><th class="n">At €85</th><th class="n">At €100</th></tr></thead><tbody>{_cost_rows()}</tbody></table></div>
<h2>When you pay</h2>
<p>Emissions in one calendar year are reported by 31 March of the next, and the matching allowances surrendered by 30 September. So the first bill for a 2029 monitoring year falls in September 2030. Allowances can be bought at any time before then, which lets you spread the purchase.</p>
<h2>Is anything free?</h2>
<p>Free allocation of allowances to aviation has ended. Aircraft operators can still apply for allowances linked to their use of eligible sustainable aviation fuels, through 2030. Your competent authority runs the application.</p>
<h2>Plan for it now</h2>
<p>Put a range in the 2029 budget rather than one figure. Our calculators show your cost at today&#39;s price and at €70 and €100 a tonne: <a href="aviation.html#check">aviation</a> or <a href="marine.html#check">marine</a>.</p>""",
  AV_ASIDE,
  [('S&amp;P Global on EU carbon prices, 19 December 2026', 'https://www.spglobal.com/energy/en/news-research/latest-news/energy-transition/121925-eu-carbon-prices-hit-new-highs-after-contract-rollover-ukas-rally-on-political-commitments'),
   ('S&amp;P Global on the Council deadlock', 'https://www.spglobal.com/energy/en/news-research/latest-news/energy-transition/121426-politics-clouds-eu-ets-reform-as-council-fails-to-strike-a-deal'),
   ('GMK Center on ING&#39;s 2027 forecast', 'https://gmk.center/en/news/european-carbon-prices-stand-at-e84-85-t-in-mid-december/amp/'),
   ('ING on falling allowance supply', 'https://think.ing.com/downloads/pdf/article/falling-allowance-supply-to-tighten-eu-carbon-market'),
   ('Climate Action Authority, Malta, aviation factsheet', 'https://climateaction.gov.mt/wp-content/uploads/2025/05/ETS-AVIATION.pdf')],
  faq=[('Do I have to buy allowances at auction?', 'No. Allowances can be bought through brokers, banks or exchanges. Hold them in your Union Registry account and surrender them by 30 September.'),
       ('Will the price be €85 in 2029?', 'Nobody knows. It has ranged roughly from €70 to €90 during 2026. Plan with a range.')],
  related=[('The EU ETS 1,000 t threshold', 'eu-ets-1000-tonne-threshold.html'), ('EU ETS for yachts', 'eu-ets-superyachts.html'), ('How our calculators work', 'methodology.html')])

# ---------------------------------------------------------------- answers hub: one search question per page
# (slug, group, question, short answer shown first, body html, sources, related, extra faq)
S_PROP = ('European Commission proposal, 17 July 2026', 'https://climate.ec.europa.eu/eu-action/transport-decarbonisation/reducing-emissions-aviation_en')
S_ANNEX = ('ETS Directive, Annex I (aviation activities and exclusions)', 'https://www.legislation.gov.uk/eudr/2009/29/annex/I/data.pdf')
S_MRV = ('European Commission, monitoring, reporting and verification', 'https://climate.ec.europa.eu/eu-action/carbon-markets/eu-emissions-trading-system-eu-ets/monitoring-reporting-and-verification_en')
S_LIST = ('European Commission, aircraft operators and their administering countries', 'https://climate.ec.europa.eu/eu-action/eu-emissions-trading-system-eu-ets/monitoring-reporting-and-verification/aircraft-operators-and-their-administering-countries_en')
S_ENVI = ('Ship &amp; Bunker on the Parliament committee vote', 'https://shipandbunker.com/news/emea/740476-european-parliaments-environment-committee-endorses-eu-ets-revisions')
S_COUNCIL = ('Finnish Government on the 11 December Council', 'https://valtioneuvosto.fi/en/-/1410903/environment-ministers-discussed-emissions-trading-and-climate-target-in-brussels')
S_SHIPCO = ('Norwegian Environment Agency, determining the shipping company', 'https://www.environmentagency.no/areas-of-activity/eu-emissions-trading-system/guide-to-maritime-transport-in-mrv-and-the-eu-ets/determination-of-the-shipping-company/')
S_PEN = ('Irish EPA on excess emissions penalties', 'https://www.epa.ie/our-services/compliance--enforcement/whats-happening/prosecutions-and-penalties/prosecutions-2021/norwegian-air-international-limited-eu-ets-excess-emissions-penalty-2021.php')
S_REG = ('Swedish Energy Agency, opening an aircraft operator holding account', 'https://www.energimyndigheten.se/en/climate/the-eu-emissions-trading-system-eu-ets/guidance-for-operators-and-other-actors-in-emissions-trading/applications/open-an-aircraft-operator-holding-account/')
S_ICE = ('Environment Agency of Iceland, Union Registry accounts', 'https://ust.is/english/air-climate/eu-ets/registry/account-for-aircraft-operators')
S_PRICE = ('S&amp;P Global on EU carbon prices, 19 December 2026', 'https://www.spglobal.com/energy/en/news-research/latest-news/energy-transition/121925-eu-carbon-prices-hit-new-highs-after-contract-rollover-ukas-rally-on-political-commitments')
S_SAF = ('European Commission, reducing emissions from aviation', 'https://climate.ec.europa.eu/areas-action/transport-decarbonisation/reducing-emissions-aviation_en')
S_EMSA = ('EMSA, maritime EU ETS FAQ', 'https://www.emsa.europa.eu/reducing-emissions/extension-ets/faq-extension-ets.html')
S_LR = ('Lloyd&#39;s Register on EU ETS and MRV', 'https://www.lr.org/en/services/classification-certification/fit-for-55/eu-ets-and-eu-mrv')

AIR, SEA, ALL = 'Aviation', 'Marine', 'Allowances and registry'
ANSWERS = [
 ('does-eu-ets-apply-to-private-jets', AIR, 'Does the EU ETS apply to private jets?',
  'Yes, if the aircraft weighs 5,700 kg or more at take-off and the operator emits enough. Today non-commercial operators are covered above 1,000 t of CO2 a year on flights within Europe. Commercial operators are mostly exempt until they pass 243 flights in each four-month period. The Commission has proposed one 1,000 t threshold for every operator from 2029.',
  """<h2>The rules today</h2><p>The EU ETS covers flights between airports in the European Economic Area, and departures from it to Switzerland and the UK. It does not distinguish between private and commercial aircraft, but its exemptions do:</p>
<ul><li><b>Small aircraft:</b> flights by aircraft with a certified maximum take-off mass under 5,700 kg are excluded, so most piston and light turboprop aircraft are out.</li>
<li><b>Commercial operators:</b> exempt if they operate fewer than 243 flights in each of three consecutive four-month periods, or emit under 10,000 t a year.</li>
<li><b>Non-commercial operators</b> (private owners and corporate flight departments): exempt below 1,000 t a year, a rule in place until 2030.</li></ul>
<h2>What is changing</h2><p>The Commission&#39;s July 2026 proposal would replace those tests with one threshold of 1,000 t a year for every aircraft operator, commercial or not, expected from 2029. That brings in many charter operators that are exempt today. It still has to be agreed by the Parliament and the Council.</p>
<h2>What 1,000 t means</h2><p>1,000 t of CO2 is about 316 t of jet fuel. That is roughly 650 to 700 hours a year in a light jet, or fewer in a larger one. <a href="aviation.html#check">Our aviation check</a> tells you where you stand from your own log.</p>""",
  [S_ANNEX, S_PROP, S_LIST], [('The EU ETS 1,000 t threshold', 'eu-ets-1000-tonne-threshold.html'), ('How many flight hours is 1,000 t?', 'how-many-flight-hours-is-1000-tonnes-co2.html')],
  [('Who is the aircraft operator for a private jet?', 'The person or company operating the aircraft when the flight takes place, normally identified by the ICAO designator in the flight plan. Without a designator, it is the aircraft&#39;s owner.')]),

 ('what-is-the-eu-ets-1000-tonne-threshold', AIR, 'What is the EU ETS 1,000 tonne threshold?',
  'It is the European Commission&#39;s proposal, from July 2026, that every aircraft operator emitting 1,000 t of CO2 or more a year on covered flights must take part in the EU ETS. It would replace the 243-flight test that exempts most small commercial operators today, with the first monitoring year expected to be 2029.',
  """<h2>Why it matters</h2><p>Today, a business jet charter operator can emit thousands of tonnes and still be exempt, because it flies fewer than 243 flights in each four-month period. Under the proposal, the number of flights no longer matters. Only emissions do.</p>
<h2>Where it stands</h2><p>The Parliament&#39;s environment committee backed the proposal in December 2026 and wants private yachts added too. EU ministers did not agree their position on 11 December 2026, so negotiations continue into 2027. See <a href="updates.html">our law updates</a>.</p>
<h2>What to do now</h2><p>Work out your number. A year of flights is enough. <a href="aviation.html#check">Run the aviation check</a>, which runs in your browser.</p>""",
  [S_PROP, S_COUNCIL, S_ENVI], [('The full threshold guide', 'eu-ets-1000-tonne-threshold.html'), ('When will business aviation join?', 'when-does-eu-ets-apply-to-business-aviation.html')], []),

 ('how-many-flight-hours-is-1000-tonnes-co2', AIR, 'How many flight hours is 1,000 tonnes of CO2?',
  'Roughly 650 to 700 hours a year in a light jet, about 450 in a midsize jet and about 250 to 300 in a large-cabin jet. The rule of thumb: 1,000 t of CO2 comes from about 316 t of jet fuel, because every tonne of fuel burnt produces 3.16 t of CO2.',
  """<h2>The arithmetic</h2><p>The EU ETS uses an emission factor of 3.16 t of CO2 per tonne of jet fuel. So 1,000 t of CO2 equals 1,000 &divide; 3.16 &asymp; 316 t of fuel. Divide that by the aircraft&#39;s average hourly burn in kilograms to get hours:</p>
<div class="scroll"><table><thead><tr><th>Typical aircraft</th><th class="n">Burn per hour</th><th class="n">Hours to 1,000 t</th></tr></thead><tbody>
<tr><td>Light jet</td><td class="n">about 470 kg</td><td class="n">about 670</td></tr>
<tr><td>Midsize jet</td><td class="n">about 700 kg</td><td class="n">about 450</td></tr>
<tr><td>Super-midsize jet</td><td class="n">about 900 kg</td><td class="n">about 350</td></tr>
<tr><td>Large-cabin jet</td><td class="n">about 1,200 kg</td><td class="n">about 260</td></tr>
</tbody></table></div>
<p>These are block-hour averages. Only flights covered by the scheme count, so time flown outside Europe may not.</p>
<h2>Get your own number</h2><p>The <a href="index.html#quick">quick check</a> works from aircraft types and hours. The <a href="aviation.html#check">full check</a> reads your flight log. See <a href="methodology.html">how the calculators work</a>.</p>""",
  [S_MRV, ('Carbon Heading methodology', 'https://carbonheading.com/methodology')], [('How our calculators work', 'methodology.html'), ('Does the EU ETS apply to private jets?', 'does-eu-ets-apply-to-private-jets.html')], []),

 ('when-does-eu-ets-apply-to-business-aviation', AIR, 'When will the EU ETS apply to business aviation?',
  'Under the Commission&#39;s proposal, from the 2029 monitoring year: operators over 1,000 t would monitor emissions from 1 January 2029, report by 31 March 2030 and surrender allowances by 30 September 2030. The date is not final until the Parliament and the Council agree the law, expected during 2027.',
  """<h2>The expected timeline</h2><ul>
<li><b>2027:</b> Parliament plenary vote, a Council position, then negotiations on the final text.</li>
<li><b>2028:</b> newly covered operators submit monitoring plans and open registry accounts.</li>
<li><b>1 January 2029:</b> first monitoring year.</li>
<li><b>31 March 2030:</b> first annual emissions report.</li>
<li><b>30 September 2030:</b> first allowances surrendered.</li></ul>
<h2>Why start before the law is final</h2><p>A monitoring plan has to be approved before the first monitoring year starts, and every newly covered operator will be applying at the same time. <a href="index.html#why-now">Why to start planning now</a>.</p>""",
  [S_PROP, S_MRV, S_COUNCIL], [('The 2029 readiness checklist', 'readiness-checklist.html'), ('Law updates', 'updates.html')], []),

 ('what-is-the-243-flights-rule', AIR, 'What is the EU ETS 243 flights rule?',
  'Commercial aircraft operators are exempt from the EU ETS if they operate fewer than 243 flights in each of three consecutive four-month periods (January to April, May to August, September to December). The Commission has proposed scrapping this test and using a single 1,000 t a year emissions threshold instead.',
  """<h2>How the test works</h2><p>The exemption is in Annex I of the ETS Directive. It applies to commercial air transport operators only, and to covered flights only. An operator that goes over 243 flights in any one of the three periods loses the exemption for that year.</p>
<p>Commercial operators are also exempt if their total emissions are under 10,000 t a year. Non-commercial operators have a separate 1,000 t exemption.</p>
<h2>Why it is going</h2><p>Business aviation operators can emit a lot from relatively few flights. The Commission&#39;s 2026 proposal replaces the flight count with emissions alone. <a href="eu-ets-1000-tonne-threshold.html">Read about the new threshold</a>.</p>""",
  [S_ANNEX, S_PROP], [('The 1,000 t threshold', 'what-is-the-eu-ets-1000-tonne-threshold.html'), ('Does the EU ETS apply to private jets?', 'does-eu-ets-apply-to-private-jets.html')], []),

 ('which-flights-are-excluded-from-eu-ets', AIR, 'Which flights are excluded from the EU ETS?',
  'Excluded flights include those by aircraft under 5,700 kg maximum take-off mass, flights flown only under visual flight rules, flights returning to the departure airport with no landing in between, licence and rating training flights, search and rescue, firefighting, humanitarian and emergency medical flights, military, customs and police flights, and some state and public service flights.',
  """<h2>The main exclusions</h2><ul>
<li>Aircraft with a certified maximum take-off mass under 5,700 kg.</li>
<li>Flights performed exclusively under visual flight rules.</li>
<li>Flights that end at the airport they took off from without landing anywhere in between.</li>
<li>Training flights flown only to obtain a licence or rating, marked as such in the flight plan.</li>
<li>Search and rescue, firefighting, humanitarian and emergency medical service flights authorised by the competent authority.</li>
<li>Military flights by military aircraft, and customs and police flights.</li>
<li>Flights carrying heads of state or government on official missions, and certain public service obligation routes.</li></ul>
<p>Most exclusions are evidenced by the flight plan or the exemption code used for route charges, so record them carefully. Positioning and empty-leg flights are <b>not</b> excluded.</p>
<p>Our aviation check lets you mark excluded flights so they are left out of the total.</p>""",
  [S_ANNEX, ('Commission guidelines on interpreting Annex I', 'https://eur-lex.europa.eu/eli/dec/2009/450/oj')], [('Exporting from any ops platform', 'flight-log-export.html'), ('How our calculators work', 'methodology.html')],
  [('Do empty legs count for the EU ETS?', 'Yes. Positioning and empty-leg flights are covered like any other flight unless one of the exclusions applies.')]),

 ('who-is-my-administering-member-state', AIR, 'Who is my EU ETS administering member state?',
  'For an operator with an operating licence from an EEA country, it is that country. For others, it is the country where the operator&#39;s emissions from covered flights were highest in the base year. The Commission publishes the list of aircraft operators and their administering countries every year, but you are covered whether or not you are on it.',
  """<h2>Why it matters</h2><p>Your administering country&#39;s competent authority approves your monitoring plan, receives your annual report and runs your registry account. All your paperwork goes there, wherever you fly.</p>
<h2>Find it</h2><p>Use our <a href="competent-authorities.html">competent authority finder</a> to see the country and the authority, with a link to its EU ETS pages.</p>""",
  [S_LIST], [('Who regulates you?', 'competent-authorities.html'), ('Your monitoring plan', 'eu-ets-monitoring-plan-aircraft-operators.html')], []),

 ('do-i-need-a-verifier-for-eu-ets', AIR, 'Do I need a verifier for the EU ETS?',
  'Usually yes: each year&#39;s emissions report must be checked by an accredited verifier before it is submitted. Small aircraft operators are the exception. If you emit under 25,000 t a year and report with EUROCONTROL&#39;s Small Emitters Tool filled with EUROCONTROL data, the report counts as verified without a separate verifier.',
  """<h2>When you need one</h2><p>Operators who measure their own fuel, or who are above 25,000 t, need an accredited verifier. The verifier checks your data against your approved monitoring plan and issues a verification report with your annual emissions report.</p>
<h2>The small emitter route</h2><p>Most business aviation operators will qualify for the Small Emitters Tool. It estimates fuel from the flights you report and needs no verifier when its EUROCONTROL data is used. Read <a href="eu-ets-small-emitters-tool.html">our guide to the tool</a>.</p>""",
  [S_MRV], [('The Small Emitters Tool', 'eu-ets-small-emitters-tool.html'), ('EU ETS compliance, step by step', 'eu-ets-business-aviation-compliance.html')], []),

 ('what-is-non-co2-monitoring', AIR, 'What is EU ETS non-CO2 monitoring for aircraft operators?',
  'Since 1 January 2025, aircraft operators in the EU ETS have had to monitor and report the non-CO2 climate effects of their jet flights within the EEA, such as contrails and nitrogen oxides, each year. It is reporting only for now: no allowances are surrendered for non-CO2 effects.',
  """<h2>What it involves</h2><p>For each covered flight, operators report data such as the aircraft, fuel and route, and the climate effect is estimated with a Commission tool. The yearly non-CO2 report uses its own template, Template No. 9, alongside the annual emissions report.</p>
<h2>What comes next</h2><p>The Commission will review the results and may propose extending the scheme to non-CO2 effects. For a new operator joining in 2029, the monitoring plan should cover non-CO2 from day one.</p>""",
  [S_MRV, ('EU climate action progress report 2025', 'https://climate.ec.europa.eu/areas-action/climate-strategies-targets/progress-climate-action/eu-climate-action-progress-report-2025/chapter-2-eu-emission-trading-system_en')], [('Your monitoring plan', 'eu-ets-monitoring-plan-aircraft-operators.html'), ('EU ETS compliance, step by step', 'eu-ets-business-aviation-compliance.html')], []),

 ('do-flights-to-uk-and-switzerland-count', AIR, 'Do flights to the UK and Switzerland count for the EU ETS?',
  'Flights departing the EEA for Switzerland or the UK are covered by the EU ETS. Flights in the other direction fall under the Swiss ETS or the UK ETS instead. Flights from the EEA to most other countries are currently left to CORSIA.',
  """<h2>How it splits</h2><ul>
<li><b>EEA to EEA:</b> EU ETS, in full.</li>
<li><b>EEA to Switzerland:</b> EU ETS. <b>Switzerland to EEA:</b> Swiss ETS, which is linked to the EU ETS.</li>
<li><b>EEA to the UK:</b> EU ETS. <b>UK to EEA:</b> UK ETS.</li>
<li><b>EEA to and from other countries:</b> counted, but no surrender for now.</li></ul>
<p>Our aviation check applies these rules flight by flight. See <a href="methodology.html">how the calculators work</a>.</p>""",
  [S_SAF, ('DEHSt on EU ETS and CORSIA participants', 'https://www.dehst.de/EN/Topics/EU-ETS-1/Aviation/Participants/participants_artikel.html')], [('EU ETS or CORSIA?', 'eu-ets-vs-corsia.html'), ('How our calculators work', 'methodology.html')], []),

 ('does-saf-reduce-eu-ets-costs', AIR, 'Does sustainable aviation fuel reduce EU ETS costs?',
  'Yes, in two ways. Eligible sustainable aviation fuel counts as zero emissions for the share that meets the sustainability criteria, so you need fewer allowances. And until 2030, operators can apply for free allowances that cover part of the price gap between SAF and fossil jet fuel.',
  """<h2>Zero-rating</h2><p>Sustainable aviation fuel that meets the EU&#39;s sustainability criteria can be reported with an emission factor of zero. You need evidence of purchase and sustainability, set out in your monitoring plan.</p>
<h2>SAF allowances</h2><p>The scheme sets aside 20 million allowances to cover part of the extra cost of eligible fuels uplifted from 2024 to 2030. Up to the full price difference can be covered at small islands, small airports and outermost regions. In 2025, the Commission shared about €100 million between 53 EU and two Norwegian operators. Your competent authority handles applications.</p>""",
  [S_SAF, ('Commission Guidance document No. 3 on biomass and zero-rating', 'https://climate.ec.europa.eu/eu-action/carbon-markets/eu-emissions-trading-system-eu-ets/monitoring-reporting-and-verification_en')], [('What allowances will cost', 'eu-ets-allowance-cost-2029.html'), ('Your monitoring plan', 'eu-ets-monitoring-plan-aircraft-operators.html')], []),

 ('how-much-does-eu-ets-compliance-cost', ALL, 'How much does EU ETS compliance cost a small operator?',
  'Two costs: allowances, at around €85 a tonne in December 2026, so about €85,000 a year for 1,000 t; and administration, which for a small aircraft operator using the Small Emitters Tool is mostly internal time plus a few thousand euros for set-up and support. Larger operators also pay a verifier each year.',
  """<h2>Allowances</h2><p>This is the big number. At €70 to €100 a tonne, 1,000 t a year costs €70,000 to €100,000. See <a href="eu-ets-allowance-cost-2029.html">worked examples</a>.</p>
<h2>Administration</h2><ul><li><b>Set-up:</b> a monitoring plan, a Union Registry account and a data process. Our <a href="services.html#readiness">readiness pack</a> is from €2,500.</li>
<li><b>Yearly:</b> the annual report, the non-CO2 report and buying and surrendering allowances. Some authorities also charge fees.</li>
<li><b>Verification:</b> not needed for small emitters using EUROCONTROL data, otherwise an annual verifier fee.</li></ul>""",
  [S_PRICE, S_MRV], [('What allowances will cost', 'eu-ets-allowance-cost-2029.html'), ('Services and prices', 'services.html')], []),

 ('what-happens-if-you-do-not-surrender-allowances', ALL, 'What happens if you don&#39;t surrender EU ETS allowances?',
  'An excess emissions penalty applies automatically: €100 for every tonne not covered, increased in line with EU inflation since 2012, and you still have to surrender the missing allowances. The operator&#39;s name is published. For aircraft operators, persistent failure can lead to an operating ban in the EU.',
  """<h2>The penalty</h2><p>The penalty is set in the ETS Directive at €100 per tonne of CO2, indexed to the EU&#39;s Harmonised Index of Consumer Prices, so the amount per tonne is now well above €100. Paying it does not cancel the obligation: the allowances must still be surrendered the following year.</p>
<h2>Other consequences</h2><p>Authorities publish the names of operators that fail to comply. Member States also set national penalties for failures such as not submitting a monitoring plan or report. As a last resort, the Commission can impose an operating ban on an aircraft operator.</p>
<p>The surrender deadline is 30 September for the previous year&#39;s emissions.</p>""",
  [S_PEN, S_MRV], [('EU ETS compliance, step by step', 'eu-ets-business-aviation-compliance.html'), ('What allowances will cost', 'eu-ets-allowance-cost-2029.html')], []),

 ('what-is-an-eu-allowance', ALL, 'What is an EU allowance (EUA)?',
  'An EU allowance is a permit to emit one tonne of CO2, or the equivalent in other greenhouse gases. Covered operators surrender one allowance for every tonne they emit each year. Allowances are bought at auction or from other holders, held in the Union Registry, and their price is set by the market.',
  """<h2>Where they come from</h2><p>The EU sets a cap on the total number of allowances, which falls every year. Most are auctioned. Free allocation to aviation ended in 2026, so aircraft operators buy what they need, apart from the allowances set aside for sustainable fuels.</p>
<h2>How small operators buy them</h2><p>Through a bank, broker or exchange member, into their own Union Registry account. They can be bought at any time before the 30 September surrender deadline.</p>""",
  [S_MRV, S_PRICE], [('What allowances will cost', 'eu-ets-allowance-cost-2029.html'), ('How to open a Union Registry account', 'how-to-open-a-union-registry-account.html')], []),

 ('how-to-open-a-union-registry-account', ALL, 'How do you open a Union Registry account?',
  'First, each person who will act for the company registers in the Union Registry and gets a user ID. Then the company applies for an aircraft operator or maritime operator holding account through its national administrator, with company documents and at least two authorised representatives. Allow two months or more.',
  """<h2>The steps</h2><ul>
<li><b>Register people:</b> each authorised representative creates an EU Login and enrols in the Union Registry for your administering country.</li>
<li><b>Apply:</b> request the account in the registry and send the national administrator the supporting documents, usually company registration, proof of identity and address for each representative, and sometimes criminal record extracts.</li>
<li><b>Representatives:</b> at least two authorised representatives, because some transactions need two people to approve them.</li>
<li><b>Trusted accounts:</b> add the accounts you will buy from or transfer to.</li></ul>
<p>Aircraft operators must request their account within 20 working days of their monitoring plan being approved. Your company holds its own credentials. As advisers, we never hold them.</p>""",
  [S_REG, S_ICE, ('UK government on Union Registry timings', 'https://www.gov.uk/eu-ets-open-etswap-and-registry-accounts-and-make-applications')], [('Who regulates you?', 'competent-authorities.html'), ('The 2029 readiness checklist', 'readiness-checklist.html')], []),

 ('what-is-the-eu-carbon-price-today', ALL, 'What is the EU carbon price today?',
  'EU allowances traded between about €80 and €86 a tonne in mid-December 2026. Platts assessed the benchmark December contract at €86.22 on 18 December, its highest since August 2023. Analysts at ING expect an average of about €88 in 2027.',
  """<h2>Why it moves</h2><p>The price depends on how many allowances are auctioned, demand from industry and energy, the market stability reserve and politics. The Council&#39;s failure to agree its position on 11 December briefly pushed the price under €80.</p>
<h2>What we use</h2><p>Our calculators default to €85 a tonne, with a range of €70 to €100. You can enter your own price in the full checks. We update this page as the market moves.</p>""",
  [S_PRICE, ('S&amp;P Global on the Council deadlock', 'https://www.spglobal.com/energy/en/news-research/latest-news/energy-transition/121426-politics-clouds-eu-ets-reform-as-council-fails-to-strike-a-deal')], [('What allowances will cost', 'eu-ets-allowance-cost-2029.html'), ('What is an EU allowance?', 'what-is-an-eu-allowance.html')], []),

 ('do-yachts-pay-eu-ets', SEA, 'Do yachts have to pay the EU ETS?',
  'Not today. The EU ETS covers ships of 5,000 GT and above carrying passengers or cargo commercially, which leaves out almost every yacht. That could change: in December 2026 the Parliament&#39;s environment committee voted to include motorised private yachts over 24 m from 2029. The Council has not agreed yet.',
  """<h2>The proposals</h2><ul>
<li><b>Commission, July 2026:</b> selected ship types from 400 GT from 2031. Yachts are not named.</li>
<li><b>Parliament environment committee, 7 December 2026:</b> add motorised private yachts over 24 m from 2029.</li>
<li><b>Council:</b> no position yet after 11 December.</li></ul>
<h2>What it would cost</h2><p>A large motor yacht burning 400 t of fuel a year would emit roughly 1,250 t of CO2. Depending on how much of that falls inside the EU, the bill could be tens of thousands of euros a year. <a href="marine.html#check">Run the marine check</a> for your own vessel.</p>""",
  [S_ENVI, S_PROP, S_EMSA], [('EU ETS for yachts', 'eu-ets-superyachts.html'), ('MRV for superyachts', 'superyacht-mrv.html')],
  [('Are sailing yachts covered?', 'The Parliament committee&#39;s amendment refers to motorised yachts. A sailing yacht&#39;s engines and generators still burn fuel, so how they would be treated depends on the final text.')]),

 ('does-eu-ets-apply-to-charter-yachts', SEA, 'Does the EU ETS apply to charter yachts?',
  'Only charter yachts of 5,000 GT or more, which is a handful of the largest vessels, are covered today as passenger ships. Most charter yachts are far smaller. The Parliament committee&#39;s proposal to include yachts over 24 m from 2029 would bring many in, and charter contracts would need to decide who pays.',
  """<h2>Who would pay</h2><p>The responsible entity is the shipping company: the registered owner, or the ISM company if the owner has mandated it. The law lets the shipping company recover the cost from whoever controls the fuel or the voyage under contract, so charter agreements will need an emissions clause.</p>
<p>See <a href="who-pays-eu-ets-for-a-yacht.html">who pays the EU ETS for a yacht</a>.</p>""",
  [S_EMSA, S_ENVI, S_SHIPCO], [('Do yachts have to pay the EU ETS?', 'do-yachts-pay-eu-ets.html'), ('EU ETS for yachts', 'eu-ets-superyachts.html')], []),

 ('who-pays-eu-ets-for-a-yacht', SEA, 'Who pays the EU ETS for a yacht or ship: the owner or the manager?',
  'The shipping company is responsible: by default the registered owner, or the ISM company (the Document of Compliance holder, such as a manager or bareboat charterer) if the owner mandates it in writing. The responsible company can recover the cost from a charterer or anyone else who controls the fuel or voyages under contract.',
  """<h2>Making the ISM company responsible</h2><p>The registered owner and the ISM company sign a mandate and send it to the administering authority. The ISM company then does the monitoring, reporting and surrender, and opens the Maritime Operator Holding Account. One company has one holding account, however many ships it is responsible for.</p>
<h2>Passing on the cost</h2><p>The law gives the shipping company a right to be reimbursed by the entity that buys the fuel or decides the voyages. In commercial shipping this is usually done through a charter party clause. Yacht charter agreements are likely to follow.</p>""",
  [S_SHIPCO, S_LR, ('EMSA webinar on the shipping company', 'https://emsa.europa.eu/tags/download/7694/5100/23.html')], [('MRV for superyachts', 'superyacht-mrv.html'), ('Who regulates you?', 'competent-authorities.html')], []),

 ('how-are-ship-emissions-calculated-eu-ets', SEA, 'How are ship and yacht emissions calculated for the EU ETS?',
  'Fuel burnt is multiplied by an emission factor for each fuel type, for example 3.206 t of CO2 per tonne of marine gas oil. Voyages between EU or EEA ports and time at berth in them count in full, voyages into or out of the EU count at 50%, and from 2026 methane and nitrous oxide are added.',
  """<h2>Fuel</h2><p>Fuel is measured with one of four methods: bunker delivery notes and tank stock-takes, onboard tank monitoring, flow meters, or direct emissions measurement. The method is set in the ship&#39;s monitoring plan.</p>
<h2>Which emissions count</h2><ul><li>100% of voyages between two EU or EEA ports.</li><li>100% of emissions at berth in EU or EEA ports.</li><li>50% of voyages between an EU or EEA port and a port outside.</li></ul>
<p>Our <a href="marine.html#check">marine check</a> applies these rules to your voyage log.</p>""",
  [S_EMSA, ('Lloyd&#39;s Register on the EU MRV Regulation', 'https://www.lr.org/en/services/statutory-compliance/eu-ets-and-eu-mrv/eu-mrv-regulation/')], [('MRV for superyachts', 'superyacht-mrv.html'), ('How our calculators work', 'methodology.html')], []),

 ('what-is-the-400-gt-proposal', SEA, 'What is the EU ETS 400 GT proposal for ships?',
  'The Commission proposed in July 2026 to extend the EU ETS from ships of 5,000 GT and above to selected ship types of 400 GT and above, from 2031. These are mainly general cargo and offshore ships, which already report under the EU MRV Regulation since 2025. Yachts are not in the Commission&#39;s list.',
  """<h2>Why 400 GT</h2><p>General cargo ships and offshore ships between 400 and 5,000 GT have reported emissions under MRV since 2025. The Commission wants to put a price on those emissions next. Parliament&#39;s committee wants yachts over 24 m added separately, from 2029.</p>
<p>Read <a href="eu-ets-ships-under-5000-gt.html">our guide to ships under 5,000 GT</a>.</p>""",
  [S_PROP, S_EMSA, ('Council analysis of MRV and FuelEU scope', 'https://data.consilium.europa.eu/doc/document/ST-12280-2026-INIT/en/pdf')], [('Ships under 5,000 GT', 'eu-ets-ships-under-5000-gt.html'), ('Do yachts have to pay the EU ETS?', 'do-yachts-pay-eu-ets.html')], []),

 ('what-is-a-monitoring-plan', ALL, 'What is an EU ETS monitoring plan?',
  'A monitoring plan is the document, approved by your competent authority before the first monitoring year, that sets out exactly how you will measure fuel, calculate emissions, keep data and check it. Aircraft operators use the Commission&#39;s Template No. 2. Ships draft theirs in THETIS-MRV.',
  """<p>Everything you report later is checked against the plan, so it needs to match how your operation really produces data: your ops platform, tech log and fuel records. Significant changes need reapproval.</p>
<p>Read the <a href="eu-ets-monitoring-plan-aircraft-operators.html">aviation monitoring plan guide</a> or <a href="superyacht-mrv.html">MRV for yachts</a>.</p>""",
  [S_MRV], [('Your monitoring plan', 'eu-ets-monitoring-plan-aircraft-operators.html'), ('MRV for superyachts', 'superyacht-mrv.html')], []),

 ('eu-ets-deadlines', ALL, 'What are the EU ETS deadlines each year?',
  'For each calendar year of emissions: submit the verified annual emissions report by 31 March of the next year, and surrender allowances by 30 September. Ships also need a Document of Compliance by 30 June. The monitoring plan must be approved before the first monitoring year starts.',
  """<div class="scroll"><table><thead><tr><th>When</th><th>What</th></tr></thead><tbody>
<tr><td>Before 1 January of the first year</td><td>Monitoring plan approved</td></tr>
<tr><td>1 January to 31 December</td><td>Monitor emissions</td></tr>
<tr><td>31 March</td><td>Annual emissions report for the previous year (and non-CO2 report for aircraft)</td></tr>
<tr><td>30 June</td><td>Ships: Document of Compliance issued</td></tr>
<tr><td>30 September</td><td>Surrender allowances for the previous year</td></tr>
</tbody></table></div>
<p>Get an email when a deadline or the rules change: sign up for alerts on the right.</p>""",
  [S_MRV, S_EMSA], [('The 2029 readiness checklist', 'readiness-checklist.html'), ('What happens if you miss the surrender?', 'what-happens-if-you-do-not-surrender-allowances.html')], []),

 ('is-the-eu-ets-extension-law-yet', ALL, 'Is the EU ETS extension to small operators and yachts law yet?',
  'No. As of December 2026 it is a proposal. The Commission proposed it in July 2026, the Parliament&#39;s environment committee voted its position on 7 December, and EU ministers failed to agree theirs on 11 December. A plenary vote, a Council position and negotiations on the final text are expected in 2027.',
  """<p>We track every step with sources on <a href="updates.html">our law updates page</a>, and email subscribers when something changes.</p>""",
  [S_PROP, S_ENVI, S_COUNCIL], [('Law updates', 'updates.html'), ('When will business aviation join?', 'when-does-eu-ets-apply-to-business-aviation.html')], []),
]

QFILE = lambda s: f'{s}.html'
def answer(slug, group, q, short, body, sources, related, extra):
    aside = MA_ASIDE if group == SEA else AV_ASIDE
    article(QFILE(slug), f'{q} | Carbon Heading', q,
      re.sub('<[^>]+>', '', short)[:155].rsplit(' ', 1)[0].rstrip(',.:;') + '.',
      ('Questions', 'questions.html'),
      '', f'<div class="box answer"><p>{short}</p></div>\n' + body, aside, sources,
      faq=[(q, short)] + extra, related=related + _more(slug, group) + [('All questions', 'questions.html')])
def _more(slug, group, n=3):
    # three neighbouring questions from the same group, so no answer is a dead end
    same = [a for a in ANSWERS if a[1] == group]
    i = next(k for k, a in enumerate(same) if a[0] == slug)
    rel = {h for _, h in next(a for a in ANSWERS if a[0] == slug)[6]}
    out = []
    for k in range(1, len(same)):
        a = same[(i + k) % len(same)]
        if QFILE(a[0]) not in rel: out.append((a[2], QFILE(a[0])))
        if len(out) == n: break
    return out
import re
for a in ANSWERS: answer(*a)

_groups = [AIR, SEA, ALL]
add(file='questions.html', prio='0.7', title='EU ETS questions and answers for aircraft and ship operators | Carbon Heading',
    desc='Short, sourced answers to the questions small aircraft operators, yacht owners and ship managers ask about the EU ETS, updated as the law changes.',
    crumbs=[('Home', 'index.html'), ('Questions', 'questions.html')],
    body=f'''<div class="hero"><div class="wrap"><p class="kicker">Questions</p><h1>EU ETS questions, answered</h1><p class="lede">Short answers with sources, for accountable managers, owners and captains. Updated {UPDATED_TEXT}.</p></div></div>
<section><div class="wrap qhub">{''.join(f'<div class="qgroup"><h2>{g}</h2><ul>' + ''.join(f'<li><a href="{QFILE(s)}">{q}</a></li>' for s, gg, q, *_ in ANSWERS if gg == g) + '</ul></div>' for g in _groups)}
<p class="muted">Not here? <a href="contact.html">Ask us</a>, and we will answer it on this page.</p></div></section>''' + BAND)


# ---------------------------------------------------------------- embeddable calculator and partner resources
add(file='embed.html', bare=True, noindex=True, title='EU ETS quick check | Carbon Heading',
    desc='Free EU ETS threshold check for aircraft operators and yacht or ship owners, by Carbon Heading.',
    scripts=['aviation-calc.js', 'marine-calc.js', 'quick.js'],
    body=f"""<div class="embedwrap">{quick(today=True, lead=False)}
<p class="poweredby">Free EU ETS check by <a href="https://carbonheading.com/?utm_source=embed" target="_blank" rel="noopener">Carbon Heading</a>. Runs in your browser; nothing is uploaded.</p></div>""")

EMBED_CODE = '&lt;iframe src="https://carbonheading.com/embed" title="EU ETS quick check by Carbon Heading" width="100%" height="900" style="border:0;max-width:560px" loading="lazy"&gt;&lt;/iframe&gt;\n&lt;p style="font-size:13px"&gt;EU ETS threshold check by &lt;a href="https://carbonheading.com"&gt;Carbon Heading&lt;/a&gt;&lt;/p&gt;'
add(file='partners.html', prio='0.5', title='For ops platforms, consultants and publishers: embed the EU ETS check | Carbon Heading',
    desc='Embed our free EU ETS quick check on your site, link to our ops platform export guides, or refer operators to us. Free, no tracking, no sign-up.',
    crumbs=[('Home', 'index.html'), ('Partners', 'partners.html')],
    body=f"""<div class="hero"><div class="wrap"><p class="kicker">Partners and publishers</p><h1>Help your operators get ready for 2029</h1><p class="lede">For ops platforms, flight schools, consultants, management companies and aviation or maritime publications. Use our check and guides for free, with a link back.</p></div></div>
<section><div class="wrap duo partners">
<div><h2>Embed the quick check</h2><p class="muted" style="margin-top:12px">The same quick check as on our home page, for aircraft and for yachts or ships. Copy the code into any page. It runs in your visitor&#39;s browser: nothing they enter is uploaded, and it sets no cookies.</p>
<pre class="code" id="embedcode">{EMBED_CODE}</pre>
<p><button type="button" class="btn go" id="copyembed">Copy the code</button> <span class="small" id="copiedembed" role="status"></span></p>
<ul class="small muted"><li>Keep the credit line below the frame.</li><li>Change the height if your column is narrow; 900 px fits most layouts.</li><li>Want it in your colours or with your logo? <a href="contact.html?service=check">Ask us</a>.</li></ul></div>
<div><iframe src="embed.html" title="EU ETS quick check by Carbon Heading, preview" class="embedprev" loading="lazy"></iframe></div>
</div></section>
<section><div class="wrap"><h2>Guides you can link to</h2><p class="muted" style="margin:12px 0 24px;max-width:720px">Step-by-step guides your users can follow to get a year of flights out of their ops platform for the check. Free to link to, quote briefly or include in your help centre with a link back.</p>
<div class="sectors">
<a class="sector" href="leon-eu-ets-export.html"><span class="kicker" style="margin:0">Leon</span><h3>EU ETS data from Leon</h3><p>One saved report, run quarter by quarter.</p><span class="go">Open the guide</span></a>
<a class="sector" href="fl3xx-eu-ets-export.html"><span class="kicker" style="margin:0">FL3XX</span><h3>EU ETS data from FL3XX</h3><p>Post-flight fuel, one report, one CSV.</p><span class="go">Open the guide</span></a>
<a class="sector" href="foreflight-eu-ets-export.html"><span class="kicker" style="margin:0">ForeFlight</span><h3>EU ETS data from ForeFlight</h3><p>Dispatch or the logbook export.</p><span class="go">Open the guide</span></a>
<a class="sector" href="schedaero-eu-ets-export.html"><span class="kicker" style="margin:0">Schedaero</span><h3>EU ETS data from Schedaero</h3><p>Completed legs with fuel, as CSV.</p><span class="go">Open the guide</span></a>
<a class="sector" href="myairops-eu-ets-export.html"><span class="kicker" style="margin:0">myairops</span><h3>EU ETS data from myairops</h3><p>The report and the seven fields.</p><span class="go">Open the guide</span></a>
<a class="sector" href="flight-log-export.html"><span class="kicker" style="margin:0">Any platform</span><h3>Exporting from any ops platform</h3><p>Avianis, Jeppesen, EUROCONTROL data or a spreadsheet.</p><span class="go">Open the guide</span></a>
<a class="sector" href="methodology.html"><span class="kicker" style="margin:0">Methodology</span><h3>How the calculators work</h3><p>Factors, rules and sources, for anyone checking our numbers.</p><span class="go">Open the page</span></a>
</div></div></section>
<section><div class="wrap duo"><div><h2>Refer an operator</h2><p class="muted" style="margin-top:12px">If an operator you work with is coming into the EU ETS and needs a monitoring plan, data set-up or training, introduce us. We are advisers only: the operator stays your client for everything else, and we never file or hold registry logins.</p></div>
<div style="align-self:center"><a class="btn go" href="contact.html?service=check">Introduce an operator</a> <a class="btn line" href="mailto:{EMAIL}">Email us</a></div></div></section>
<script>document.getElementById('copyembed').addEventListener('click',()=>window.CH.copy(document.getElementById('embedcode').textContent,'copiedembed'))</script>""" + BAND)

# ---------------------------------------------------------------- readiness planner
def _radios(name, opts, first):
    return ''.join(f'<label><input type="radio" name="p_{name}" value="{v}"{" checked" if v == first else ""}><span>{t}</span></label>' for v, t in opts)
PLAN_FAQ = [
  ('Where do the dates come from?', 'They are counted back from your first monitoring year. The monitoring plan must be approved before 1 January of that year, the first report is due by 31 March of the next and the first surrender by 30 September. The steps before that are spaced so each has time, with a trial year to find data gaps.'),
  ('What if the start year changes?', 'Change the year in the planner and every date moves. The 2029 date for aircraft operators and yachts, and 2031 for ships, are the proposals as they stand; the final law, expected during 2027, can change them.'),
  ('Is anything I enter sent to you?', 'No. The planner runs in your browser. Your answers are kept in the page address so you can bookmark or share it, and your ticks are saved in this browser only. Only if you ask us to email you the plan do we receive your email address and your answers.'),
  ('Can you do some of these steps for us?', 'Yes, as advisers. Our readiness pack covers the route, the monitoring plan, the registry account, procedures and training. Your company always signs and submits, and keeps its own registry logins.'),
]
add(file='readiness-planner.html', prio='0.8',
    title='EU ETS readiness planner: your dated plan for 2029 | Carbon Heading',
    desc='Answer five questions and get a dated EU ETS readiness plan for your aircraft, yacht or ships: monitoring plan, authority, registry, budget and deadlines. Free, runs in your browser.',
    crumbs=[('Home', 'index.html'), ('Readiness planner', 'readiness-planner.html')], faq=PLAN_FAQ,
    scripts=['planner.js'],
    ld=[{"@type": "WebApplication", "name": "EU ETS readiness planner", "applicationCategory": "BusinessApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "url": BASE + "readiness-planner.html"}],
    body=f"""<div class="hero noprint"><div class="wrap"><p class="kicker">Readiness planner</p><h1>Your EU ETS plan, with dates</h1><p class="lede">Answer five questions. Get every step from today to your first surrender of allowances, dated for your start year, with your competent authority and the guide for each step. Free, and nothing you enter leaves your browser.</p></div></div>
<section class="planner-sec"><div class="wrap planner" id="planner">
<form class="pform inst noprint" onsubmit="return false"><h2>Your answers</h2>
<fieldset><legend>What do you operate?</legend><div class="pills">{_radios('s', [('air', 'Aircraft'), ('yacht', 'Yachts'), ('ship', 'Ships')], 'air')}</div></fieldset>
<fieldset class="aironly"><legend>How do you fly?</legend><div class="pills">{_radios('op', [('com', 'Commercially (AOC)'), ('pvt', 'Privately')], 'com')}</div></fieldset>
<fieldset><legend>Where do you stand today?</legend><div class="pills col">{_radios('st', [('unknown', 'Not sure yet'), ('over', 'Probably over 1,000 t'), ('under', 'Probably under 1,000 t'), ('in', 'Already in the EU ETS')], 'unknown')}</div></fieldset>
<label class="fld">First monitoring year<select id="p_y"><option>2029</option><option>2030</option><option>2031</option></select><span class="small yhint"></span></label>
<label class="fld">Country that licenses or registers you<select id="p_c"><option value="">Not sure</option>{_ca_opts}</select></label>
<fieldset class="aironly"><legend>Ops platform</legend><div class="pills">{_radios('p', [('leon', 'Leon'), ('fl3xx', 'FL3XX'), ('foreflight', 'ForeFlight'), ('other', 'Other'), ('sheet', 'Spreadsheet')], 'other')}</div></fieldset>
<label class="fld">Estimated tonnes of CO2 a year <span class="opt">optional</span><input id="p_t" inputmode="numeric" placeholder="e.g. 1,400" autocomplete="off"></label>
<p class="small" style="margin:4px 0 0">Not sure of your tonnes? <a href="index.html#quick">Quick check</a> takes twenty seconds.</p>
</form>
<div class="pout">
<div class="phead"><div class="brand printonly">{'Carbon Heading'}: EU ETS readiness plan</div><div class="psum"></div><div class="pnext"></div></div>
<div class="pnote box" hidden></div>
<ol class="psteps"></ol>
<p class="small pupdated"></p>
<div class="pactions noprint">
<div class="row"><button type="button" class="btn line" id="p_print">Print or save as PDF</button><button type="button" class="btn line" id="p_ics">Add the dates to my calendar</button><button type="button" class="btn line" id="p_copy">Copy a link to this plan</button><span class="small" id="p_copied" role="status"></span></div>
<form class="planmail" novalidate><h3>Email me my plan</h3><p class="small" style="margin:0 0 10px">We send you the dates and a link back to this plan. Nothing else unless you tick the box.</p>
<div class="arow"><input type="email" name="email" autocomplete="email" placeholder="you@company.com" aria-label="Your email address" required><button type="submit">Email my plan</button></div>
<label class="chk"><input type="checkbox" name="alerts"><span>Also email me when the EU ETS rules change. Unsubscribe any time.</span></label>
<input class="hpf" name="ch_botcheck" type="text" tabindex="-1" autocomplete="off" aria-hidden="true" data-lpignore="true" data-1p-ignore>
<p class="erst" role="status"></p></form>
<div class="phelp"><p><b>Want help with any step?</b> Our readiness pack covers the route, monitoring plan, registry account, procedures and training. Your company signs and submits.</p><a class="btn go" href="contact.html?service=readiness">Get a fixed quote</a></div>
</div></div>
</div></section>
<script>window.CH_CA={_ca_json};</script>
<p class="printonly small" style="padding:0 0 0">General information, not legal advice. Carbon Heading · carbonheading.com</p>
<div class="noprint">""" + faq_html(PLAN_FAQ, 'About the planner') + BAND + "</div>")
