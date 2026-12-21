(function () {
'use strict';
const $ = id => document.getElementById(id);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fmt = (n, d = 0) => Number.isFinite(n) ? n.toLocaleString('en-GB', {maximumFractionDigits: d, minimumFractionDigits: d}) : '–';
const C = window.ETSCalc;
let flights = [], isSample = false, result = null, showAll = false, customRates = {}, current = null;

function load(rows, label, sample) { flights = rows; isSample = !!sample; showAll = false; $('source').textContent = label; run(); }
function run() {
  result = C.calculate(flights, {commercial: $('opcom').checked, rates: customRates});
  const ys = result.years.map(y => y.year), sel = $('year'), prev = sel.value;
  sel.innerHTML = ys.map(y => `<option>${y}</option>`).join('');
  $('yearwrap').hidden = ys.length < 2;
  sel.value = ys.includes(Number(prev)) ? prev : String(ys.at(-1) ?? '');
  const w = $('warn');
  w.style.display = result.warnings.length || !ys.length ? 'block' : 'none';
  w.textContent = !flights.length ? 'No flights loaded.' : !ys.length ? 'No usable flights found. Check the column names against the format below.' : result.warnings.join(' ');
  render();
}
function render() {
  const y = result.years.find(r => String(r.year) === $('year').value) || result.years.at(-1);
  current = y || null;
  $('sampleflag').hidden = !isSample;
  renderRates();
  if (!y) { $('bigco2').textContent = '–'; return; }
  const t = y.tests, price = Number($('price').value);
  $('bigco2').textContent = fmt(y.fullAnnual);
  $('dialsub').textContent = `${y.year}: ${fmt(y.fullFlights)} ${y.fullFlights === 1 ? 'flight' : 'flights'} counted` + (y.short ? `, only ${y.span} days of data, not scaled up: load a longer log` : y.partial ? `, scaled up from ${y.span} days of data` : '') + '.';
  setV('vnow', t.currentExempt, t.currentExempt ? 'Exempt' : 'Covered');
  setV('vprop', t.proposedExempt, t.proposedExempt ? 'Exempt' : 'Covered');
  const pos = v => Math.min(100, Math.max(0, (Math.log10(Math.max(v, 100)) - 2) / 3 * 100));
  const ticks = [[1000,'1,000'],[3000,'3,000'],[10000,'10,000'],[25000,'25,000']];
  $('scale').innerHTML = '<div class="track"></div>' + ticks.map(([v, l]) => `<div class="tick" style="left:${pos(v)}%"><span>${l}</span></div>`).join('') + `<div class="mark" style="left:${pos(y.fullAnnual)}%"></div>`;
  const names = ['Jan–Apr', 'May–Aug', 'Sep–Dec'], maxP = Math.max(300, ...y.periods);
  $('periods').innerHTML = y.periods.map((n, i) => `<div class="bar"><span>${names[i]}</span><span class="b"><i class="${n >= 243 ? 'over' : ''}" style="width:${n / maxP * 100}%"></i><s style="left:${243 / maxP * 100}%"></s></span><span class="n">${n}</span></div>`).join('');
  const due = !t.currentExempt || !t.proposedExempt, k = n => fmt(Math.round(n / 1000) * 1000);
  $('allow').textContent = !due ? '€0' : price > 0 ? `€${k(y.reducedAnnual * price)}` : `${fmt(y.reducedAnnual)} t`;
  $('allowsub').textContent = (!t.currentExempt ? 'Due under today\'s rules' : t.proposedExempt ? 'Not due: exempt today and under the proposal' : 'Not due today; would be due under the proposal')
    + (due && price > 0 ? `, for about ${fmt(y.reducedAnnual)} t at €${fmt(price)} a tonne (€${k(y.reducedAnnual * 70)} to €${k(y.reducedAnnual * 100)} at €70 to €100).` : due ? '. Enter a price to estimate the cost.' : '.');
  $('simple').textContent = t.simplified28a4 ? 'Eligible' : t.smallEmitter ? 'Small emitter tool only' : 'Not eligible';
  $('simplesub').textContent = t.simplified28a4 ? 'Under 25,000 t: the report from the tool, using EUROCONTROL data, counts as verified.' : t.smallEmitter ? 'Can estimate fuel with the tool, but needs a verifier.' : 'Needs a full monitoring method.';
  $('nonco2').textContent = `${fmt(y.nonCO2Flights)} flights`;
  $('corsia').textContent = t.corsia ? 'Applies' : 'Does not apply';
  $('corsiasub').textContent = `${fmt(y.intlAnnual)} t on international flights.`;
  const cta = !t.currentExempt
    ? [t.simplified28a4 ? 'Covered today and under 25,000 t: you may not need a paid verifier. A simplified reporting review checks that, and we can check your annual report before it goes in.' : 'Covered today? We can review your monitoring plan and check your annual report before it goes in.', 'simplify,reporting', 'Review my reporting']
    : !t.proposedExempt ? ['Exempt today, but covered under the proposal. A readiness pack gets your monitoring plan, registry account and reporting in place before the first monitoring year.', 'check,readiness', 'Get a fixed quote']
    : ['Exempt both today and under the proposal. Growth or a new aircraft can change that: a free yearly re-check keeps you ahead.', 'check', 'Book my free re-check'];
  $('ctatext').textContent = cta[0];
  $('ctabtn').href = `/contact?topic=aviation&service=${cta[1]}`; $('ctabtn').textContent = cta[2];
  $('aircraft').tBodies[0].innerHTML = Object.values(y.byAircraft).sort((a, b) => b.fullCO2 - a.fullCO2).map(a => `<tr><td>${esc(a.reg)}</td><td>${esc(a.type)}</td><td class="n">${fmt(a.flights)}</td><td class="n">${fmt(a.fullCO2 * y.factor)}</td></tr>`).join('');
  $('note').textContent = note(y);
  window.CH.setResult({ kind: 'air', src: 'air-log', t: y.fullAnnual, tc: y.reducedAnnual, year: y.year, flights: y.fullFlights, today: t.currentExempt ? 'exempt' : 'covered', proposed: t.proposedExempt ? 'exempt' : 'covered', price: price || 85 });
  if (!isSample) window.CH.saveResult(`Aviation check (${y.year}, ${y.commercial ? 'commercial' : 'non-commercial'}): about ${fmt(y.fullAnnual)} t CO2 a year, flights per period ${y.periods.join('/')}. Today: ${t.currentExempt ? 'exempt' : 'covered'}. Under the 1,000 t proposal: ${t.proposedExempt ? 'exempt' : 'covered'}.`);
  renderFlights();
}
function setV(id, ok, word) { const el = $(id); el.className = 'v ' + (ok ? 'clear' : 'alarm'); el.querySelector('b').textContent = word; }
function opName() { return $('opname').value.trim() || (isSample ? 'The example operator' : 'Your operation'); }
function note(y) {
  const t = y.tests, op = opName(), kind = y.commercial ? 'commercial' : 'non-commercial', L = [];
  L.push(`EU ETS threshold check, ${y.year}${y.short ? ' (only ' + y.span + ' days of data, not scaled up)' : y.partial ? ' (scaled up from ' + y.span + ' days of data)' : ''}`, '');
  L.push(`${op} emits an estimated ${fmt(y.fullAnnual)} t CO2 a year on the ${fmt(y.fullFlights)} flights that count toward the EU ETS thresholds. Flights per four-month period: ${y.periods.join(', ')}.`, '');
  L.push(t.currentExempt ? `Today: as a ${kind} operator, it is exempt (${t.currentReason}).` : `Today: as a ${kind} operator, it is covered by the EU ETS, with about ${fmt(y.reducedAnnual)} t a year needing allowances.`);
  L.push(t.proposedExempt ? 'Under the proposed 1,000 t threshold, it would stay exempt.' : 'Under the proposed 1,000 t threshold, expected from 2029, it would be covered and would need an approved monitoring plan, a Union Registry account and, for jet aircraft, non-CO2 monitoring before its first monitoring year.');
  if (!t.proposedExempt) L.push(t.simplified28a4 ? 'It would qualify for simplified reporting with EUROCONTROL\'s Small Emitters Tool.' : 'It would not qualify for the simplest reporting route.');
  L.push('', 'Screening estimate from block times and average burn rates; not a verified figure.');
  return L.join('\n');
}
function renderRates() {
  const types = [...new Set(flights.map(f => String(f.type || '').trim().toUpperCase()).filter(Boolean))].sort();
  $('rates').tBodies[0].innerHTML = types.map(k => {
    const info = C.TYPES[k], v = customRates[k] ?? info?.kgh ?? '';
    return `<tr><td>${esc(k)}</td><td>${esc(info ? info.name + (info.mtow < 5700 ? ' (under 5,700 kg, not counted)' : '') : 'Unknown type: enter a rate')}</td><td class="n"><input type="number" min="0" step="5" data-type="${esc(k)}" value="${esc(v)}" aria-label="Burn rate for ${esc(k)}"></td></tr>`;
  }).join('');
}
function renderFlights() {
  const rows = result.detail, lim = showAll ? rows.length : 100;
  $('flights').tBodies[0].innerHTML = rows.slice(0, lim).map(r => `<tr><td>${esc(r.date)}</td><td>${esc(r.reg)}</td><td>${esc(r.type)}</td><td>${esc(r.from)}</td><td>${esc(r.to)}</td><td class="${r.fullScope ? '' : 'out'}">${esc(r.scope)}${r.covered ? '' : r.fullScope ? ' · no allowances' : ''}</td><td class="n">${fmt(r.fuelKg)}</td><td class="n">${fmt(r.co2, 2)}</td><td>${esc(r.note)}</td></tr>`).join('');
  $('more').hidden = rows.length <= 100 || showAll;
  $('more').textContent = `Show all ${fmt(rows.length)} flights`;
}
function csvOut() {
  const q = v => /[",\n]/.test(String(v)) ? `"${String(v).replace(/"/g, '""')}"` : String(v ?? '');
  const head = ['Date','Registration','Type','From','To','Scope','Counts for thresholds','Allowances due today','Fuel kg','t CO2','Method','Note'];
  return [head.join(',')].concat(result.detail.map(r => [r.date, r.reg, r.type, r.from, r.to, r.scope, r.fullScope ? 'yes' : 'no', r.covered ? 'yes' : 'no', Number.isFinite(r.fuelKg) ? r.fuelKg.toFixed(0) : '', Number.isFinite(r.co2) ? r.co2.toFixed(3) : '', r.method, r.note].map(q).join(','))).join('\n');
}
const copy = (t, o) => window.CH.copy(t, o);
$('opcom').addEventListener('change', run);
$('opnon').addEventListener('change', run);
$('year').addEventListener('change', render);
$('price').addEventListener('input', render);
$('opname').addEventListener('input', () => result && render());
$('rates').addEventListener('change', e => {
  const k = e.target.dataset.type; if (!k) return;
  const v = Number(e.target.value);
  if (v > 0) customRates[k] = v; else delete customRates[k];
  run();
});
// Files whose columns we can't recognise get a short "match your columns" step
let pending = null;
function ingest(texts, label) {
  const d = C.detect(texts[0]);
  if (!d.missing.length) { load(texts.flatMap(t => C.parseCSV(t)), label, false); return; }
  pending = { texts, label };
  const opts = ['<option value="">Not in my file</option>'].concat(d.headers.map(h => `<option>${esc(h)}</option>`)).join('');
  $('mapgrid').innerHTML = Object.keys(C.FIELD_LABELS).map(f => {
    const need = ['date', 'from', 'to'].includes(f);
    return `<label><span>${C.FIELD_LABELS[f]}${need ? "" : ' <span class="hint">(optional)</span>'}</span><select data-f="${f}">${opts}</select></label>`;
  }).join('');
  for (const sel of $('mapgrid').querySelectorAll('select')) { const i = d.col[sel.dataset.f]; if (i >= 0) sel.value = d.headers[i]; }
  $('mapbox').hidden = false; $('maperr').textContent = '';
  $('mapbox').scrollIntoView({ block: 'nearest' });
}
$('mapgo').addEventListener('click', () => {
  const m = {}; for (const sel of $('mapgrid').querySelectorAll('select')) m[sel.dataset.f] = sel.value;
  if (!m.date || !m.from || !m.to) { $('maperr').textContent = 'Choose the date, departure and arrival columns.'; return; }
  if (!m.fuel && !m.block) { $('maperr').textContent = 'Choose a fuel or a block time column, so the check can work out emissions.'; return; }
  $('mapbox').hidden = true;
  load(pending.texts.flatMap(t => C.parseCSV(t, m)), pending.label, false);
});
$('mapcancel').addEventListener('click', () => { $('mapbox').hidden = true; pending = null; });
$('file').addEventListener('change', async e => {
  const files = [...e.target.files]; if (!files.length) return;
  // Several files (e.g. four quarterly exports) are combined into one log
  const texts = await Promise.all(files.map(f => f.text()));
  ingest(texts, files.length === 1 ? `Checking ${files[0].name}.` : `Checking ${files.length} files combined.`);
  e.target.value = '';
});
$('pastebtn').addEventListener('click', () => { $('pastebox').hidden = !$('pastebox').hidden; if (!$('pastebox').hidden) $('paste').focus(); });
$('pastego').addEventListener('click', () => { $('pastebox').hidden = true; ingest([$('paste').value], 'Checking pasted log.'); });
$('samplebtn').addEventListener('click', () => load(C.parseCSV(SAMPLE_CSV), 'Showing the example.', true));
$('more').addEventListener('click', () => { showAll = true; renderFlights(); });
$('copynote').addEventListener('click', () => copy($('note').textContent, 'copied'));
$('copycsv').addEventListener('click', () => copy(csvOut(), 'copied2'));
$('copytpl').addEventListener('click', () => copy($('template').textContent, 'copied3'));
load(C.parseCSV(SAMPLE_CSV), 'Showing the example until you load your own log.', true);
})();
