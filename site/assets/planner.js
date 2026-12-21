// EU ETS readiness planner. Builds a dated plan from a few answers, entirely in the browser.
// Answers live in the page address (#s=air&...), ticks in this browser's storage. Nothing is sent unless the visitor asks for an email.
(function () {
'use strict';
const root = document.getElementById('planner'); if (!root) return;
const $ = s => root.querySelector(s), $$ = s => [...root.querySelectorAll(s)];
const CA = window.CH_CA || {};
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const nf = new Intl.NumberFormat('en-GB');
const TODAY = new Date(); TODAY.setHours(0, 0, 0, 0);
const DEF = { s: 'air', op: 'com', st: 'unknown', y: '2029', c: '', p: 'other', t: '' };
const OK = { s: ['air', 'yacht', 'ship'], op: ['com', 'pvt'], st: ['unknown', 'under', 'over', 'in'], y: ['2029', '2030', '2031'], p: ['leon', 'fl3xx', 'foreflight', 'other', 'sheet'] };

// ---------- state in the address, so a plan can be bookmarked, shared or emailed
function read() {
  const q = new URLSearchParams(location.hash.slice(1)), a = { ...DEF };
  for (const k in DEF) { const v = q.get(k); if (v == null) continue;
    if (OK[k] ? OK[k].includes(v) : k === 'c' ? Object.prototype.hasOwnProperty.call(CA, v) : k === 't' ? /^\d{1,7}$/.test(v) : false) a[k] = v; }
  return a;
}
function write(a) { const q = new URLSearchParams(); for (const k in a) if (a[k] !== '' && a[k] !== DEF[k]) q.set(k, a[k]); history.replaceState(null, '', '#' + q.toString()); }
const link = a => { const q = new URLSearchParams(); for (const k in a) if (a[k] !== '') q.set(k, a[k]); return `https://carbonheading.com/readiness-planner#${q}`; };

let ticks = {}; try { ticks = JSON.parse(localStorage.getItem('ch_plan_ticks') || '{}'); } catch (e) {}
const saveTicks = () => { try { localStorage.setItem('ch_plan_ticks', JSON.stringify(ticks)); } catch (e) {} };

// ---------- dates
const D = (y, m, d = 1) => new Date(y, m, d);
const addM = (dt, n) => D(dt.getFullYear(), dt.getMonth() + n, Math.min(dt.getDate(), 28));
const addD = (dt, n) => new Date(dt.getTime() + n * 86400000);
const fmtM = dt => dt.toLocaleDateString('en-GB', { month: 'long', year: 'numeric' });
const fmtD = dt => dt.toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
const nextDate = (m, d) => { const x = D(TODAY.getFullYear(), m, d); return x < TODAY ? D(TODAY.getFullYear() + 1, m, d) : x; };

// ---------- the plan
function plan(a) {
  const air = a.s === 'air', sea = !air, y = +a.y, start = D(y, 0, 1);
  const jet = air, t = a.t ? +a.t : null;
  const ca = a.c && CA[a.c] ? CA[a.c] : null;
  const calc = air ? '/aviation#check' : '/marine#check';
  const S = [];
  const add = (id, title, due, body, more = {}) => S.push({ id: `${a.s}-${id}`, title, due, body, ...more });
  const later = due => (due < TODAY ? addD(TODAY, 30) : due);   // a past target date becomes "as soon as possible"

  if (a.st === 'in') {
    // Already in the scheme: the yearly cycle and the savings to look for
    add('review', air ? 'Check whether the Small Emitters Tool would do' : 'Review your fuel monitoring method', addD(TODAY, 30),
      air ? '<p>Under 25,000 t a year, EUROCONTROL&#39;s Small Emitters Tool can replace full fuel monitoring, and with EUROCONTROL data its report counts as verified, so no verifier fee.</p>'
          : '<p>Check that your method (bunker delivery notes, tank monitoring, flow meters or direct measurement) still fits how each vessel is run, and that data gaps have a written procedure.</p>',
      { link: air ? ['The Small Emitters Tool', '/eu-ets-small-emitters-tool'] : ['MRV for superyachts', '/superyacht-mrv'] });
    add('planupd', 'Update the monitoring plan for fleet or route changes', addD(TODAY, 60), '<p>New types, new aircraft or vessels, a new ops platform or a change of method each need a plan update, some with fresh approval.</p>',
      { link: ['Your monitoring plan', '/eu-ets-monitoring-plan-aircraft-operators'] });
    add('ars', 'Check your Union Registry representatives', addD(TODAY, 45), '<p>Make sure at least two authorised representatives can still log in and approve transactions before the surrender deadline.</p>',
      { link: ['How to open a Union Registry account', '/how-to-open-a-union-registry-account'] });
    const rep = nextDate(2, 31);
    add('report', `Submit the ${rep.getFullYear() - 1} emissions report`, rep, `<p>Verified annual emissions report${air ? ', and the non-CO2 report for jet flights within the EEA,' : ' in THETIS-MRV'} to your authority.</p>`, { fixed: true });
    if (sea) add('doc', 'Document of Compliance issued', nextDate(5, 30), '<p>Your verifier issues the Document of Compliance once the report is verified. It must be on board.</p>', { fixed: true });
    add('surrender', `Surrender allowances for ${nextDate(8, 30).getFullYear() - 1}`, nextDate(8, 30), '<p>One allowance per tonne with a surrender duty, from your registry account.</p>', { fixed: true });
    add('budget', 'Budget next year&#39;s allowances', addD(TODAY, 90), budgetText(t), { link: ['What allowances will cost', '/eu-ets-allowance-cost-2029'] });
    return finish(S);
  }

  add('check', a.st === 'over' ? 'Confirm your number with a full year of data' : 'Run the threshold check', addD(TODAY, 14),
    `<p>Load a full calendar year of ${air ? 'flights' : 'voyages'}, with exempt ${air ? 'flights' : 'voyages'} marked. The result tells you whether you are in, out or close, and how much margin you have.</p>`,
    { link: [air ? 'Aviation threshold check' : 'Marine check', calc] });
  add('operator', air ? 'Confirm who the aircraft operator is' : 'Confirm who the shipping company is', addD(TODAY, 30),
    air ? '<p>The operator is the company in the ICAO designator on each flight plan, or the aircraft&#39;s owner where there is no designator. Every flight under your designator counts, including flights you fly for others.</p>'
        : '<p>By default the registered owner is responsible. If the ISM company (the Document of Compliance holder) is to take it on, owner and ISM company sign a mandate and send it to the authority.</p>',
    { link: air ? ['Who regulates you?', '/competent-authorities'] : ['Who pays: owner or manager?', '/who-pays-eu-ets-for-a-yacht'] });
  add('owner', 'Name an owner for compliance', addD(TODAY, 30), air ? '<p>One person accountable for every deadline, with a deputy, usually in the accountable manager&#39;s or compliance team.</p>' : '<p>One person accountable for every deadline, with a deputy, usually the DPA or fleet manager.</p>');
  add('authority', ca ? `Get in touch with ${a.c}&#39;s competent authority` : 'Find your administering authority', addD(TODAY, 60),
    ca ? `<p><b>${esc(ca.n)}</b>${ca.c ? '' : ' (from the Commission&#39;s 2018 list: confirm the current name)'}. Ask how they want monitoring plans submitted and what their timelines are for newly covered ${air ? 'aircraft operators' : 'shipping companies'}.${ca.u ? ` <a href="${esc(ca.u)}" rel="noopener">Their EU ETS page</a>.` : ''}</p>`
       : '<p>Usually the country that issued your operating licence, or where your shipping company is registered.</p>',
    { link: ['Competent authority finder', '/competent-authorities'] });

  const pf = { leon: ['EU ETS data from Leon', '/leon-eu-ets-export', 'Set up one saved report in Leon with Journey Log fuel, actual airports and exemption remarks.'],
    fl3xx: ['FL3XX and ForeFlight exports', 'fl3xx-foreflight-eu-ets-export.html', 'Make post-flight fuel mandatory in FL3XX and build one saved flight report.'],
    foreflight: ['FL3XX and ForeFlight exports', 'fl3xx-foreflight-eu-ets-export.html', 'Use actual fuel, not planned fuel: check what your ForeFlight export holds.'],
    other: ['Exporting from any ops platform', '/flight-log-export', 'Make sure your platform records fuel used, actual airports and exemptions on every leg, and can export a year as CSV.'],
    sheet: ['Exporting from any ops platform', '/flight-log-export', 'A spreadsheet works if every leg has date, registration, type, actual airports, block time and fuel used. Lock the columns.'] }[a.p];
  add('data', 'Fix the data at source', later(addM(start, -18)),
    air ? `<p>${pf[2]} Fuel used from the Journey Log is what the scheme counts.</p>` : '<p>Fuel per voyage and at berth: bunker delivery notes, tank soundings or flow meter readings, plus every port call with times. EU and non-EU ports must be clear, because they decide whether a voyage counts at 100 % or 50 %.</p>',
    { link: air ? [pf[0], pf[1]] : ['How emissions are calculated', '/how-are-ship-emissions-calculated-eu-ets'] });
  add('route', air ? 'Choose your monitoring route' : 'Choose your fuel monitoring method', later(addM(start, -15)),
    air ? '<p>Under 25,000 t a year you can use EUROCONTROL&#39;s Small Emitters Tool, and with EUROCONTROL data its report counts as verified. Above that, or if your own fuel figures are lower, plan a fuel-based method and a verifier.</p>'
        : '<p>Method A (bunker notes and stock-takes), B (tank monitoring), C (flow meters) or D (direct measurement). Most yachts already have what Method A or B needs.</p>',
    { link: air ? ['The Small Emitters Tool', '/eu-ets-small-emitters-tool'] : ['MRV for superyachts', '/superyacht-mrv'] });
  add('trial', `Run a trial year in ${y - 1}`, later(addM(start, -12)),
    `<p>Record everything during ${y - 1} as if you were already in the scheme, then run the check again in January ${y}. It finds gaps while they cost nothing.</p>`);
  add('draft', 'Draft the monitoring plan', later(addM(start, -10)),
    air ? `<p>On the Commission&#39;s Template No. 2, covering CO2${jet ? ' and non-CO2 effects of jet flights within the EEA' : ''}, with procedures for data gaps and checks.</p>`
        : '<p>In THETIS-MRV, per vessel: method, data flows, port call records and quality checks. An accredited verifier assesses it.</p>',
    { link: air ? ['Your monitoring plan', '/eu-ets-monitoring-plan-aircraft-operators'] : ['MRV for superyachts', '/superyacht-mrv'] });
  add('submit', 'Submit the plan for approval', later(addM(start, -6)),
    `<p>Every newly covered operator applies at the same time, so submit early. The plan must be approved before 1 January ${y}.</p>`);
  add('registry', 'Open your Union Registry account', later(addM(start, -2)),
    `<p>${air ? 'Aircraft operators must request the account within 20 working days of plan approval.' : 'One Maritime Operator Holding Account per shipping company.'} Each authorised representative needs identity checks, which take weeks. At least two people.</p>`,
    { link: ['How to open a Union Registry account', '/how-to-open-a-union-registry-account'] });
  add('budget', `Put allowances in the ${y + 1} budget`, later(addM(start, -6)), budgetText(t), { link: ['What allowances will cost', '/eu-ets-allowance-cost-2029'] });
  add('train', 'Train the team', later(addM(start, -2)),
    `<p>${air ? 'Ops, crew and finance' : 'Masters, engineers, the office and finance'} each know what they record, check and sign, and when.</p>`);
  add('start', `First monitoring year begins`, start, `<p>From 1 January ${y}, every ${air ? 'flight' : 'voyage'} counts.</p>`, { fixed: true });
  add('report', `First annual emissions report`, D(y + 1, 2, 31), `<p>For ${y}, by 31 March ${y + 1}${air ? ', with the non-CO2 report' : ', in THETIS-MRV'}.</p>`, { fixed: true });
  if (sea) add('doc', 'Document of Compliance', D(y + 1, 5, 30), '<p>Issued by your verifier once the report is verified, and carried on board.</p>', { fixed: true });
  add('surrender', 'First surrender of allowances', D(y + 1, 8, 30), `<p>By 30 September ${y + 1}, for ${y}. Every year after that, the same two deadlines.</p>`, { fixed: true });
  return finish(S);
}
function budgetText(t) {
  if (!t) return '<p>Tonnes with a surrender duty times the allowance price: at around €85 a tonne, 1,000 t is about €85,000 a year. Enter your estimate above to see yours.</p>';
  const k = n => '€' + nf.format(Math.round(n / 1000) * 1000);
  return `<p>For about ${nf.format(t)} t a year: <b>${k(t * 85)}</b> at €85 a tonne, ${k(t * 70)} to ${k(t * 100)} at €70 to €100. Allowances can be bought at any time before the surrender date.</p>`;
}
function finish(S) { return S.sort((x, y) => x.due - y.due); }

// ---------- render
const status = s => ticks[s.id] ? 'done' : s.fixed ? (s.due < TODAY ? 'past' : 'fixed') : s.due < TODAY ? 'late' : (s.due - TODAY) / 86400000 <= 60 ? 'soon' : 'later';
const LABEL = { done: 'Done', late: 'Overdue', soon: 'Due soon', later: '', fixed: 'Deadline', past: '' };
function render() {
  const a = read(); fill(a);
  const S = plan(a), todo = S.filter(s => !s.fixed), done = todo.filter(s => ticks[s.id]).length;
  const ca = a.c && CA[a.c];
  $('.psum').innerHTML = `<div><span class="k">${a.s === 'air' ? 'Aircraft operator' : a.s === 'yacht' ? 'Yacht owner or manager' : 'Shipping company'}</span><b>${a.st === 'in' ? 'Already in the EU ETS' : 'First monitoring year ' + a.y}</b>${ca ? `<span class="k">${esc(a.c)}: ${esc(ca.n)}</span>` : ''}</div>
    <div class="prog"><div class="bar"><i style="width:${todo.length ? Math.round(done / todo.length * 100) : 0}%"></i></div><span>${done} of ${todo.length} steps done</span></div>`;
  const under = a.st === 'under';
  $('.pnote').innerHTML = under ? '<p><b>You think you are under 1,000 t.</b> Then only the first steps matter now: confirm it, keep the data clean, and re-check every January. The rest of the plan is here in case you grow or the threshold changes.</p>'
    : a.st === 'in' ? '<p><b>You are already in the scheme.</b> This plan covers your next deadlines and the savings worth checking.</p>' : '';
  $('.pnote').hidden = !$('.pnote').innerHTML;
  const nxt = S.find(s => !ticks[s.id] && !s.fixed);
  $('.pnext').innerHTML = nxt ? `<span class="k">Next step</span><b>${nxt.title}</b><span>${nxt.due <= addD(TODAY, 14) ? 'Now' : 'By ' + fmtM(nxt.due)}</span>` : '<b>Every step is done.</b><span>Keep the yearly deadlines below in your calendar.</span>';
  let lastY = null, html = '';
  S.forEach((s, i) => {
    const yr = s.due.getFullYear(); if (yr !== lastY) { html += `<li class="yr">${yr}</li>`; lastY = yr; }
    const st = status(s), when = s.fixed ? fmtD(s.due) : s.due <= addD(TODAY, 14) ? 'Now' : 'By ' + fmtM(s.due);
    html += `<li class="step ${st}${under && i > 4 && !s.fixed ? ' dim' : ''}">
      ${s.fixed ? '<span class="dl" aria-hidden="true"></span>' : `<input type="checkbox" data-id="${s.id}" ${ticks[s.id] ? 'checked' : ''} aria-label="Done: ${esc(s.title.replace(/&#39;/g, "'"))}">`}
      <details${i === 0 || (nxt && s.id === nxt.id) ? ' open' : ''}><summary><span class="t">${s.title}</span><span class="w">${when}${LABEL[st] && when !== 'Now' ? ` <em>${LABEL[st]}</em>` : ''}</span></summary>
      <div class="b">${s.body}${s.link ? `<p><a href="${s.link[1]}">${s.link[0]}</a></p>` : ''}</div></details></li>`;
  });
  $('.psteps').innerHTML = html;
  $('.pupdated').textContent = `Plan made on ${fmtD(TODAY)}. Dates are targets counted back from your first monitoring year, which depends on the final law.`;
  window.CH && CH.setResult && CH.setResult({ kind: 'plan', src: 'planner', t: a.t ? +a.t : 0, proposed: a.st === 'under' ? 'exempt' : 'covered' });
  root.dataset.ready = '1';
}

function fill(a) {
  for (const k of ['s', 'op', 'st', 'p']) { const r = $(`input[name=p_${k}][value="${a[k]}"]`); if (r) r.checked = true; }
  $('#p_y').value = a.y; $('#p_c').value = a.c; if (document.activeElement !== $('#p_t')) $('#p_t').value = a.t;
  root.classList.toggle('sea', a.s !== 'air');
  $('.yhint').textContent = a.s === 'air' ? 'The Commission proposes 2029 for aircraft operators.' : a.s === 'yacht' ? 'Parliament&#39;s committee wants yachts over 24 m from 2029.'.replace('&#39;', "'") : 'The Commission proposes 2031 for ships from 400 GT; Parliament wants yachts from 2029.';
}
function collect() {
  const a = {}; for (const k of ['s', 'op', 'st', 'p']) a[k] = ($(`input[name=p_${k}]:checked`) || {}).value || DEF[k];
  a.y = $('#p_y').value; a.c = $('#p_c').value; a.t = ($('#p_t').value.match(/\d+/g) || []).join('').slice(0, 7); return a;
}

root.addEventListener('change', e => {
  if (e.target.matches('input[type=checkbox][data-id]')) { const id = e.target.dataset.id; if (e.target.checked) ticks[id] = 1; else delete ticks[id]; saveTicks(); render(); return; }
  if (e.target.closest('.pform')) {
    const a = collect();
    if (e.target.name === 'p_s') a.y = a.s === 'ship' ? '2031' : '2029';
    write(a); render();
  }
});
$('#p_t').addEventListener('input', () => { clearTimeout(window._pt); window._pt = setTimeout(() => { write(collect()); render(); }, 400); });
addEventListener('hashchange', render);

// ---------- take it with you
$('#p_print').addEventListener('click', () => { $$('.psteps details').forEach(d => d.open = true); print(); });
$('#p_copy').addEventListener('click', () => CH.copy(link(read()), 'p_copied'));
$('#p_ics').addEventListener('click', () => {
  const S = plan(read()), pad = n => String(n).padStart(2, '0'), ymd = d => `${d.getFullYear()}${pad(d.getMonth() + 1)}${pad(d.getDate())}`;
  const strip = h => h.replace(/<[^>]+>/g, '').replace(/&#39;/g, "'").replace(/&amp;/g, '&').replace(/[,;\\]/g, m => '\\' + m);
  const ev = S.map(s => ['BEGIN:VEVENT', `UID:${s.id}-${ymd(s.due)}@carbonheading.com`, `DTSTAMP:${ymd(TODAY)}T000000Z`, `DTSTART;VALUE=DATE:${ymd(s.due)}`, `DTEND;VALUE=DATE:${ymd(addD(s.due, 1))}`,
    `SUMMARY:EU ETS: ${strip(s.title)}`, `DESCRIPTION:${strip(s.body).slice(0, 400)} Plan: ${link(read())}`, 'END:VEVENT'].join('\r\n'));
  const ics = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Carbon Heading//Readiness planner//EN', 'CALSCALE:GREGORIAN', ...ev, 'END:VCALENDAR'].join('\r\n');
  const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([ics], { type: 'text/calendar' })); a.download = 'eu-ets-readiness-plan.ics'; a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
});
const f = $('form.planmail');
f.addEventListener('submit', async e => {
  e.preventDefault(); e.stopPropagation();
  const st = f.querySelector('.erst'), email = f.email.value.trim();
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) { st.textContent = 'Please check your email address.'; return; }
  const a = read(); st.textContent = 'Sending…'; f.querySelector('button').disabled = true;
  const ok = await fetch('/api/plan', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ email, alerts: f.alerts.checked, q: a, botcheck: f.ch_botcheck.value }) }).then(r => r.ok).catch(() => false);
  f.querySelector('button').disabled = false;
  st.innerHTML = ok ? 'Sent. Your plan is on its way, with a link back to it here.' : 'That did not go through. Please try again, or email <a href="mailto:hello@carbonheading.com">hello@carbonheading.com</a>.';
  if (ok) f.email.value = '';
}, true);

render();
})();
