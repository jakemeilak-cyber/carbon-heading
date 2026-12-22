// Carbon Heading dashboard. Reads /api/stats with the password kept in this tab's sessionStorage.
(function () {
  const $ = id => document.getElementById(id);
  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const nf = new Intl.NumberFormat('en-GB');
  const live = /(^|\.)carbonheading\.com$|\.vercel\.app$/.test(location.hostname) && !/[?&]demo/.test(location.search);
  const CALC = { 'air-quick': 'Aviation quick check', 'air-log': 'Aviation flight log', 'sea-quick': 'Marine quick check', 'sea-log': 'Marine voyage log', planner: 'Readiness planner' };
  const BANDS = [['under-500', 'Under 500 t'], ['500-1000', '500 to 1,000 t'], ['1000-2500', '1,000 to 2,500 t'], ['2500-10000', '2,500 to 10,000 t'], ['over-10000', 'Over 10,000 t']];
  const TYPES = { contact: 'Enquiry', result: 'Result email', alerts: 'Alert sign-up', checklist: 'Checklist', plan: 'Plan emailed' };
  let range = 30, data = null, ltype = '', lmax = 25;

  const key = () => { try { return sessionStorage.getItem('ch_dash') || ''; } catch (e) { return ''; } };
  const setKey = v => { try { v ? sessionStorage.setItem('ch_dash', v) : sessionStorage.removeItem('ch_dash'); } catch (e) {} };

  async function load() {
    if (!live) { data = sample(); return show(); }
    const r = await fetch(`/api/stats?days=${Math.min(range * 2, 400)}`, { headers: key() ? { Authorization: `Bearer ${key()}` } : {}, credentials: 'same-origin', cache: 'no-store' }).catch(() => null);
    if (!r || r.status === 401 || r.status === 429) {
      const tried = !!key(); setKey(''); $('dash').hidden = true; $('ctrl').hidden = true; $('login').hidden = false;
      $('loginmsg').textContent = !r ? 'Could not reach the server. Try again.' : r.status === 429 ? 'Too many wrong tries. Wait 15 minutes.' : tried ? 'That password is not right.' : firstMsg;
      return;
    }
    const j = await r.json().catch(() => ({}));
    if (!j.ok) { $('login').hidden = false; $('loginmsg').textContent = j.error || 'The dashboard could not load.'; return; }
    data = j; show();
  }

  // ---------- numbers
  const sum = (days, f) => days.reduce((a, d) => a + (typeof f === 'function' ? f(d) : d[f] || 0), 0);
  const merge = (days, k) => { const o = {}; for (const d of days) for (const [a, b] of Object.entries(d[k] || {})) o[a] = (o[a] || 0) + b; return o; };
  const leadsIn = (days) => { const from = days[0] && days[0].day; return (data.leads || []).filter(l => (l.at || '').slice(0, 10) >= from); };

  function show() {
    $('login').hidden = true; $('dash').hidden = false; $('ctrl').hidden = false; $('sample').hidden = live; $('who').textContent = data.user ? `Signed in as ${data.user}` : '';
    const all = data.days, cur = all.slice(-range), prev = all.length >= range * 2 ? all.slice(-range * 2, -range) : null;
    const v = sum(cur, 'views'), r = sum(cur, 'runs');
    const leads = leadsIn(cur);
    const pv = prev && sum(prev, 'views'), pr = prev && sum(prev, 'runs');
    const pl = prev && sum(prev, d => (d['lead:contact'] || 0) + (d['lead:result'] || 0) + (d['lead:alerts'] || 0) + (d['lead:checklist'] || 0) + (d['lead:plan'] || 0));
    const subs = data.audience ? data.audience.active : null;
    const kpi = (l, n, p, note) => {
      let d = note || '';
      if (p != null && !note) { if (!p) d = n ? 'New this period' : 'No change'; else { const c = Math.round((n - p) / p * 100); d = `<span class="${c >= 0 ? 'up' : 'down'}">${c >= 0 ? '+' : ''}${c}%</span> on the previous ${range} days`; } }
      return `<div class="kpi"><span class="l">${l}</span><b>${n == null ? '–' : nf.format(n)}</b><span class="d">${d}</span></div>`;
    };
    $('kpis').innerHTML = kpi('Page visits', v, pv) + kpi('Calculator runs', r, pr) +
      kpi('Runs per 100 visits', v ? Math.round(r / v * 100) : 0, null, 'How many visitors try a check') +
      kpi('Leads', leads.length, pl, null) +
      kpi('Alert subscribers', subs, null, subs == null ? 'Set RESEND_AUDIENCE_ID to show' : 'Active in your Resend audience');

    line($('c_views'), cur.map(d => [d.day, d.views || 0]), 'visits');
    line($('c_runs'), cur.map(d => [d.day, d.runs || 0]), 'runs');
    $('v_sub').textContent = `${nf.format(v)} in the last ${range} days, ${nf.format(Math.round(v / range))} a day on average`;
    $('r_sub').textContent = `${nf.format(r)} in the last ${range} days`;

    const c = merge(cur, 'calc');
    bars($('b_calc'), Object.keys(CALC).map(k => [CALC[k], cur.reduce((a, d) => a + (d['calc:' + k] || 0), 0)]), 'runs');
    bars($('b_band'), BANDS.map(([k, l]) => [l, Object.keys(CALC).reduce((a, x) => a + (c[`band:${x}:${k}`] || 0), 0)]), 'runs');
    bars($('b_prop'), Object.keys(CALC).map(k => {
      const yes = c[`proposed:${k}:covered`] || 0, no = (c[`proposed:${k}:exempt`] || 0) + (c[`proposed:${k}:not covered`] || 0);
      return [CALC[k], yes + no ? Math.round(yes / (yes + no) * 100) : 0, `${yes} of ${yes + no} runs`];
    }), '%', 100);

    table($('t_pages'), Object.entries(merge(cur, 'pages')).sort((a, b) => b[1] - a[1]).slice(0, 15), 'Page', v, p => `<a href="${esc(p)}">${esc(p)}</a>`);
    table($('t_refs'), Object.entries(merge(cur, 'refs')).sort((a, b) => b[1] - a[1]).slice(0, 15), 'Source', v, s => s === '(direct)' ? 'Direct or unknown' : esc(s));
    leadsTable(leads);
    $('gen').textContent = `Updated ${new Date(data.generated).toLocaleString('en-GB', { timeZone: 'Europe/Malta', dateStyle: 'medium', timeStyle: 'short' })} Malta time. Calculator counts carry no figures or visitor details.`;
  }

  // ---------- line chart: one series, crosshair and tooltip
  function line(el, pts, unit) {
    const W = el.clientWidth || 560, H = el.clientHeight || 220, L = 36, R = 8, T = 10, B = 24;
    const max = Math.max(4, ...pts.map(p => p[1])), step = niceStep(max), top = Math.ceil(max / step) * step;
    const x = i => L + (pts.length < 2 ? 0 : i * (W - L - R) / (pts.length - 1)), y = v => T + (H - T - B) * (1 - v / top);
    let g = '';
    for (let v = 0; v <= top; v += step) g += `<line x1="${L}" x2="${W - R}" y1="${y(v)}" y2="${y(v)}" stroke="${v ? '#E7EAE2' : '#D9DED4'}"/><text x="${L - 8}" y="${y(v) + 4}" text-anchor="end">${nf.format(v)}</text>`;
    const every = Math.ceil(pts.length / Math.max(2, Math.min(6, Math.floor((W - L) / 80))));
    pts.forEach((p, i) => { if (i % every === 0 && (pts.length - 1 - i >= every / 2 || i === 0) || i === pts.length - 1) g += `<text x="${x(i)}" y="${H - 6}" text-anchor="${i === 0 ? 'start' : i === pts.length - 1 ? 'end' : 'middle'}">${short(p[0])}</text>`; });
    const d = pts.map((p, i) => `${i ? 'L' : 'M'}${x(i).toFixed(1)},${y(p[1]).toFixed(1)}`).join('');
    el.innerHTML = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${unit} per day"><g>${g}</g><path d="${d}" fill="none" stroke="#0B2B26" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><line class="xh" y1="${T}" y2="${H - B}" stroke="#84948C" stroke-dasharray="3 3" visibility="hidden"/><circle class="dot" r="4.5" fill="#0B2B26" stroke="#fff" stroke-width="2" visibility="hidden"/><rect x="${L}" y="0" width="${W - L - R}" height="${H}" fill="transparent"/></svg>`;
    const svg = el.firstChild, xh = svg.querySelector('.xh'), dot = svg.querySelector('.dot');
    const move = e => {
      const b = svg.getBoundingClientRect(), px = (e.clientX - b.left) * W / b.width;
      const i = Math.max(0, Math.min(pts.length - 1, Math.round((px - L) / ((W - L - R) / Math.max(1, pts.length - 1)))));
      xh.setAttribute('x1', x(i)); xh.setAttribute('x2', x(i)); xh.setAttribute('visibility', 'visible');
      dot.setAttribute('cx', x(i)); dot.setAttribute('cy', y(pts[i][1])); dot.setAttribute('visibility', 'visible');
      tip(e, `${long(pts[i][0])}<br><b>${nf.format(pts[i][1])}</b> ${unit}`);
    };
    svg.addEventListener('pointermove', move);
    svg.addEventListener('pointerleave', () => { xh.setAttribute('visibility', 'hidden'); dot.setAttribute('visibility', 'hidden'); untip(); });
  }
  const niceStep = m => { const raw = m / 4, p = Math.pow(10, Math.floor(Math.log10(raw))), n = raw / p; return (n <= 1 ? 1 : n <= 2 ? 2 : n <= 5 ? 5 : 10) * p; };
  const short = d => new Date(d + 'T12:00:00').toLocaleDateString('en-GB', { day: 'numeric', month: 'short' });
  const long = d => new Date(d + 'T12:00:00').toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'long', year: 'numeric' });

  // ---------- bars: one hue, value labels at the end
  function bars(el, rows, unit, fixedMax) {
    const max = fixedMax || Math.max(1, ...rows.map(r => r[1]));
    if (!rows.some(r => r[1])) { el.innerHTML = '<p class="empty">No calculator runs in this period yet.</p>'; return; }
    el.innerHTML = `<div class="bars">${rows.map(r => `<div class="bar" data-tip="${esc(r[0])}<br><b>${nf.format(r[1])}${unit === '%' ? '%' : ' ' + unit}</b>${r[2] ? '<br>' + esc(r[2]) : ''}"><span>${esc(r[0])}</span><span class="tr"><span class="fill" style="width:${r[1] ? Math.max(1, r[1] / max * 100) : 0}%"></span></span><span class="n">${nf.format(r[1])}${unit === '%' ? '%' : ''}</span></div>`).join('')}</div>`;
    for (const b of el.querySelectorAll('.bar')) { b.addEventListener('pointermove', e => tip(e, b.dataset.tip)); b.addEventListener('pointerleave', untip); }
  }

  function table(el, rows, head, total, fmt) {
    if (!rows.length) { el.innerHTML = '<p class="empty">No visits in this period yet.</p>'; return; }
    el.innerHTML = `<div class="scroll"><table><thead><tr><th>${head}</th><th class="n">Visits</th><th class="n">Share</th></tr></thead><tbody>${rows.map(([k, n]) => `<tr><td>${fmt(k)}</td><td class="n">${nf.format(n)}</td><td class="n">${total ? Math.round(n / total * 100) : 0}%</td></tr>`).join('')}</tbody></table></div>`;
  }

  // One-click follow-ups: opens the mail app with a draft. Only where the person asked for something or agreed to be contacted.
  const SIG = '\n\nKind regards,\nJake\nCarbon Heading\nhello@carbonheading.com | carbonheading.com';
  function followup(l) {
    const t = l.t == null ? '' : nf.format(l.t);
    if (l.type === 'alerts') return null;
    if (l.type === 'result' && !l.follow) return null;
    let subj, body;
    if (l.type === 'result') {
      const over = l.proposed === 'covered';
      subj = 'Your EU ETS check: next step';
      body = `Hello,\n\nThank you for running the EU ETS check on our site. Your estimate was about ${t} t of CO2 a year, which would be ${over ? 'over' : 'under'} the proposed 1,000 t line from 2029.\n\n` +
        (over ? 'Monitoring plans need approval before the first monitoring year, so the work starts well before 2029. ' : 'The margin moves with your fleet and flying, so it is worth confirming once with a full year of data. ') +
        'We can confirm your number for free from a year of flights, with a one-page note for your accountable manager or owner.\n\nWould a 15-minute call next week be useful?';
    } else if (l.type === 'plan') {
      subj = 'Your EU ETS readiness plan';
      body = `Hello,\n\nThank you for building your EU ETS readiness plan${l.start ? ' for ' + l.start : ''}. The first two steps are confirming your number with a full year of data and naming an owner for compliance.\n\nWe do the first one for free, and we can help with any step after that. Would a short call be useful?`;
    } else if (l.type === 'checklist') {
      subj = 'Your EU ETS readiness checklist';
      body = 'Hello,\n\nThank you for downloading the EU ETS readiness checklist. Most operators start with step 1, the threshold check, and we do that one for free from a year of flights or voyages.\n\nWould it help to go through where you stand in a short call?';
    } else {
      subj = 'Re: ' + (l.subject || 'your EU ETS enquiry');
      body = `Hello ${(l.name || '').split(' ')[0] || ''},\n\nThank you for getting in touch about the EU ETS.\n\n`;
    }
    return `mailto:${encodeURIComponent(l.email)}?subject=${encodeURIComponent(subj)}&body=${encodeURIComponent(body + SIG)}`;
  }
  function leadsTable(all) {
    const every = all.filter(l => !ltype || l.type === ltype), rows = every.slice(0, lmax);
    if (!rows.length) { $('t_leads').innerHTML = '<p class="empty">No leads of this kind in this period yet.</p>'; return; }
    const what = l => l.type === 'contact' ? esc(l.subject || '') + (l.company ? `<br><span style="color:#55675F">${esc(l.name || '')}, ${esc(l.company)}</span>` : '')
      : l.type === 'result' ? `${esc(CALC[l.kind] || l.kind || 'Check')}: ${l.t == null ? '' : nf.format(l.t) + ' t, '}${esc(l.proposed || '')} from 2029${l.follow ? '<br><b>Happy to be contacted</b>' : ''}${l.alerts ? ' · alerts' : ''}`
      : l.type === 'plan' ? `Plan: ${esc(l.sector || '')}, ${esc(l.stand || '')}, from ${esc(l.start || '')}${l.country ? ', ' + esc(l.country) : ''}${l.t ? ', ' + nf.format(l.t) + ' t' : ''}${l.alerts ? ' · alerts' : ''}`
      : l.type === 'checklist' ? `Readiness checklist, ${esc(l.sector || 'both')}${l.alerts ? ' · alerts' : ''}` : `Alerts: ${esc(l.sector || 'both')}`;
    $('t_leads').innerHTML = `<div class="scroll"><table class="leads"><thead><tr><th>When</th><th>Type</th><th>Email</th><th>Details</th><th>Follow up</th></tr></thead><tbody>${rows.map(l => `<tr><td style="white-space:nowrap">${new Date(l.at).toLocaleString('en-GB', { timeZone: 'Europe/Malta', day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' })}</td><td><span class="pill ${esc(l.type)}">${TYPES[l.type] || esc(l.type)}</span></td><td><a href="mailto:${esc(l.email)}">${esc(l.email)}</a></td><td>${what(l)}</td><td>${(u => u ? `<a class="fu" href="${u}">Write follow-up</a>` : `<span class="fu-no" title="Did not agree to be contacted">No follow-up</span>`)(followup(l))}</td></tr>`).join('')}</tbody></table></div>${every.length > lmax ? `<p style="margin:14px 0 0"><button type="button" class="ghost" id="more">Show ${Math.min(25, every.length - lmax)} more of ${every.length - lmax}</button></p>` : ''}`;
    const m = $('more'); if (m) m.addEventListener('click', () => { lmax += 25; leadsTable(all); });
  }

  function csv() {
    const cols = ['at', 'type', 'email', 'name', 'company', 'subject', 'kind', 't', 'today', 'proposed', 'sector', 'stand', 'start', 'country', 'alerts', 'follow'];
    const q = v => { const s = v == null ? '' : String(v); return /[",\n]/.test(s) || /^[=+\-@]/.test(s) ? `"${s.replace(/^([=+\-@])/, "'$1").replace(/"/g, '""')}"` : s; };
    const rows = (data.leads || []).filter(l => !ltype || l.type === ltype);
    const blob = new Blob([[cols.join(','), ...rows.map(l => cols.map(c => q(l[c])).join(','))].join('\n')], { type: 'text/csv' });
    const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = `carbon-heading-leads-${new Date().toISOString().slice(0, 10)}.csv`; a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  }

  // ---------- tooltip
  const tp = $('tip');
  function tip(e, html) { tp.innerHTML = html; tp.hidden = false; const w = tp.offsetWidth, h = tp.offsetHeight; let x = e.clientX + 14, y = e.clientY - h - 12; if (x + w > innerWidth - 8) x = e.clientX - w - 14; if (y < 8) y = e.clientY + 16; tp.style.left = x + 'px'; tp.style.top = y + 'px'; }
  function untip() { tp.hidden = true; }

  // ---------- sample data, for previews away from the live site
  function sample() {
    let s = 7; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
    const days = [], now = Date.now(), pages = ['/', '/aviation', '/marine', '/services', '/eu-ets-1000-tonne-threshold', '/eu-ets-superyachts', '/questions', '/contact', '/eu-ets-vs-corsia'];
    const refs = ['(direct)', 'google.com', 'linkedin.com', 'bing.com', 'chatgpt.com', 'duckduckgo.com'];
    for (let i = 399; i >= 0; i--) {
      const day = new Date(now - i * 86400000).toISOString().slice(0, 10), growth = 1 + (399 - i) / 120, wk = [0.6, 1, 1.1, 1.1, 1, 0.9, 0.55][new Date(day).getDay()];
      const views = Math.round((18 + rnd() * 14) * growth * wk), runs = Math.round(views * (0.12 + rnd() * 0.08));
      const d = { day, views, runs, pages: {}, refs: {}, calc: {} };
      pages.forEach((p, j) => { const n = Math.round(views * [0.34, 0.2, 0.1, 0.08, 0.09, 0.06, 0.05, 0.04, 0.04][j]); if (n) d.pages[p] = n; });
      refs.forEach((r, j) => { const n = Math.round(views * [0.42, 0.33, 0.12, 0.05, 0.05, 0.03][j]); if (n) d.refs[r] = n; });
      const split = { 'air-quick': 0.55, 'air-log': 0.15, 'sea-quick': 0.24, 'sea-log': 0.06 };
      for (const [k, f] of Object.entries(split)) {
        const n = Math.round(runs * f); d['calc:' + k] = n;
        const bw = [0.28, 0.24, 0.27, 0.16, 0.05]; BANDS.forEach(([b], j) => { const m = Math.round(n * bw[j]); if (m) d.calc[`band:${k}:${b}`] = m; });
        const yes = Math.ceil(n * 0.48); d.calc[`proposed:${k}:covered`] = yes; d.calc[`proposed:${k}:${k.startsWith('sea') ? 'not covered' : 'exempt'}`] = n - yes;
      }
      d['lead:contact'] = rnd() < 0.12 * growth ? 1 : 0; d['lead:result'] = rnd() < 0.2 * growth ? 1 : 0; d['lead:alerts'] = rnd() < 0.15 * growth ? 1 : 0;
      days.push(d);
    }
    const leads = [];
    const names = [['Sample Aviation Ltd', 'A. Operator'], ['Example Jets', 'B. Manager'], ['Demo Yachting', 'C. Captain']];
    days.slice().reverse().forEach(d => {
      const at = d.day + 'T10:24:00.000Z';
      if (d['lead:contact']) { const [co, n] = names[leads.length % 3]; leads.push({ at, type: 'contact', email: 'name@example.com', name: n, company: co, subject: `EU ETS enquiry: ${co} (Readiness pack)` }); }
      if (d['lead:result']) leads.push({ at, type: 'result', email: 'ops@example.com', kind: 'air-quick', t: 1240, proposed: 'covered', follow: leads.length % 2 === 0, alerts: true });
      if (d['lead:alerts']) leads.push({ at, type: 'alerts', email: 'crew@example.com', sector: 'marine' });
    });
    return { generated: new Date().toISOString(), days, leads, audience: { total: 46, active: 44 } };
  }

  // ---------- controls
  function signinMsg() {
    const s = new URLSearchParams(location.search).get('signin');
    return s === 'denied' ? 'That GitHub account is not on the list for this dashboard.' : s === 'failed' ? 'GitHub sign-in did not complete. Try again.' : s === 'setup' ? 'GitHub sign-in is not set up yet: add the GitHub settings in Vercel and redeploy.' : '';
  }
  const firstMsg = signinMsg(); if (/[?&]signin=/.test(location.search)) history.replaceState(null, '', location.pathname);
  $('pwform').addEventListener('submit', e => { e.preventDefault(); setKey($('pw').value.trim()); $('pw').value = ''; $('loginmsg').textContent = ''; load(); });
  for (const b of document.querySelectorAll('[data-days]')) b.addEventListener('click', () => {
    range = +b.dataset.days; document.querySelectorAll('[data-days]').forEach(x => x.setAttribute('aria-checked', x === b)); live ? load() : show();
  });
  for (const b of document.querySelectorAll('#ltype button')) b.addEventListener('click', () => {
    ltype = b.dataset.t; lmax = 25; document.querySelectorAll('#ltype button').forEach(x => x.setAttribute('aria-checked', x === b)); leadsTable(leadsIn(data.days.slice(-range)));
  });
  $('refresh').addEventListener('click', load);
  $('signout').addEventListener('click', () => { setKey(''); if (live) location.href = '/api/auth/logout'; else location.reload(); });
  $('csv').addEventListener('click', csv);
  let rt; addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(() => data && show(), 150); });

  load();
})();
