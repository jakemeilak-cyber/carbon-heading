(function () {
'use strict';
const $ = id => document.getElementById(id);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const fmt = (n, d = 0) => Number.isFinite(n) ? n.toLocaleString('en-GB', { maximumFractionDigits: d, minimumFractionDigits: d }) : '–';
const M = window.MarineCalc;

/* ---------- tabs ---------- */
function tab(which) {
  for (const t of ['quick', 'log']) {
    $('tab-' + t).setAttribute('aria-selected', String(t === which));
    $('pane-' + t).hidden = t !== which;
  }
}
$('tab-quick').addEventListener('click', () => tab('quick'));
$('tab-log').addEventListener('click', () => tab('log'));

/* ---------- quick estimate ---------- */
let touched = false;
function setV(id, state, word) { const el = $(id); el.className = 'v ' + state; el.querySelector('b').textContent = word; }
function quick() {
  const unit = $('q_unit').value;
  const o = {
    type: $('q_type').value, gt: $('q_gt').value, length: $('q_len').value, fuelType: $('q_fuel').value,
    fuelT: unit === 't' ? $('q_amount').value : '', fuelL: unit === 'l' ? $('q_amount').value : '',
    intraPct: $('q_intra').value, extraPct: $('q_extra').value, berthPct: $('q_berth').value
  };
  const e = M.estimate(o), t = e.tests, price = Number($('q_price').value);
  const pctSum = ['q_intra', 'q_extra', 'q_berth'].reduce((s, id) => s + (Number($(id).value) || 0), 0);
  $('q_sum').textContent = pctSum > 100 ? `These add up to ${fmt(pctSum)} %. Bring them to 100 % or less.` : `${fmt(Math.max(0, 100 - pctSum))} % burnt outside EU/EEA waters (not counted).`;
  $('q_sum').parentElement.className = 'sum full' + (pctSum > 100 ? ' bad' : '');
  $('q_big').textContent = pctSum > 100 ? '–' : fmt(e.ets);
  $('q_sub').textContent = e.fuelT > 0 ? `From ${fmt(e.fuelT, 1)} t of ${M.FUELS[e.fuelKey].name} a year, at ${fmt(e.factor, 3)} t CO2e per tonne of fuel.` : 'Enter the vessel\'s yearly fuel use.';
  const yacht = e.ship.type.startsWith('yacht');
  setV('q_now', t.today ? 'alarm' : 'clear', t.today ? 'Covered' : 'Not covered');
  setV('q_comm', t.today ? 'alarm' : t.comm ? 'alarm' : 'clear', t.today ? 'Already covered' : t.comm ? 'Covered' : 'Not covered');
  setV('q_parl', t.today ? 'alarm' : t.parl ? 'alarm' : yacht && !t.lenKnown ? 'na' : 'clear', t.today ? 'Already covered' : t.parl ? 'Covered' : yacht && !t.lenKnown ? 'Add length' : 'Not covered');
  $('q_mrv').textContent = `${fmt(e.mrv)} t CO2e`;
  $('q_cost').textContent = price > 0 ? `€${fmt(Math.round(e.ets * price / 1000) * 1000)} a year` : 'Enter a price';
  const covered = t.today || t.comm || t.parl;
  $('q_costsub').textContent = covered ? 'Allowances for 100 % of these emissions once the vessel is in scope.' : 'Only payable if the vessel comes into scope.';
  $('q_cta').textContent = t.today ? 'Already in the EU ETS? We can check your monitoring plan, MRV reporting and surrender process.'
    : covered ? 'On current proposals this vessel would come into the EU ETS. A readiness review sets up monitoring, a Union Registry account and an allowance budget before the first year.'
    : 'Not caught by current proposals. The scope is still being negotiated, so a yearly re-check keeps you ahead.';
  const qs = t.today ? ['support,reporting', 'Ask about support'] : covered ? ['check,marine', 'Get a fixed quote'] : ['check', 'Book my free re-check'];
  $('q_ctabtn').href = `/contact?topic=marine&service=${qs[0]}`; $('q_ctabtn').textContent = qs[1];
  const summary = `Marine quick estimate: ${M.TYPES[e.ship.type]}, ${o.gt || '?'} GT, ${o.length || '?'} m; about ${fmt(e.ets)} t CO2e a year in EU ETS scope. Today: ${t.today ? 'covered' : 'not covered'}. Commission proposal: ${t.today || t.comm ? 'covered' : 'not covered'}. Parliament committee (yachts over 24 m): ${t.today || t.parl ? 'covered' : 'not covered'}.`;
  $('q_note').textContent = summary;
  window.CH.setResult({ kind: 'sea', src: 'sea-quick', t: e.ets, today: t.today ? 'covered' : 'not covered', proposed: covered ? 'covered' : 'not covered', price: price || 85 });
  if (touched && $('q_amount').value) window.CH.saveResult(summary);
}
for (const id of ['q_type', 'q_gt', 'q_len', 'q_fuel', 'q_amount', 'q_unit', 'q_intra', 'q_extra', 'q_berth', 'q_price']) {
  $(id).addEventListener('input', () => { touched = true; quick(); });
  $(id).addEventListener('change', () => { touched = true; quick(); });
}
$('q_copy').addEventListener('click', () => window.CH.copy($('q_note').textContent, 'q_copied'));

/* ---------- voyage log ---------- */
let rows = [], isSample = false, result = null, showAll = false, rates = {};
function load(r, label, sample) { rows = r; isSample = !!sample; showAll = false; $('l_source').textContent = label; run(); }
function run() {
  result = M.calculate(rows, { rates });
  const ys = result.years.map(y => y.year), sel = $('l_year'), prev = sel.value;
  sel.innerHTML = ys.map(y => `<option>${y}</option>`).join('');
  $('l_yearwrap').hidden = ys.length < 2;
  sel.value = ys.includes(Number(prev)) ? prev : String(ys.at(-1) ?? '');
  const w = $('l_warn');
  w.style.display = result.warnings.length || !ys.length ? 'block' : 'none';
  w.textContent = !rows.length ? 'No voyages loaded.' : !ys.length ? 'No usable voyages found. Check the column names against the format below.' : result.warnings.join(' ');
  render();
}
function render() {
  const y = result.years.find(r => String(r.year) === $('l_year').value) || result.years.at(-1);
  $('l_sample').hidden = !isSample;
  renderRates();
  if (!y) { for (const id of ['l_all', 'l_today', 'l_comm', 'l_parl']) $(id).textContent = '–'; $('l_ships').tBodies[0].innerHTML = ''; renderVoyages(); return; }
  const price = Number($('l_price').value);
  $('l_all').textContent = fmt(y.etsAll);
  $('l_today').textContent = fmt(y.etsToday);
  $('l_comm').textContent = fmt(y.etsComm);
  $('l_parl').textContent = fmt(y.etsParl);
  $('l_period').textContent = `${y.year}` + (y.short ? `: only ${y.span} days of data, not scaled up` : y.partial ? `: scaled up from ${y.span} days of data` : '') + '. t CO2e a year needing allowances.';
  $('l_costline').textContent = price > 0 ? `At €${fmt(price)} a tonne: about €${fmt(Math.round(y.etsToday * price / 1000) * 1000)} a year today, €${fmt(Math.round(y.etsComm * price / 1000) * 1000)} under the Commission proposal and €${fmt(Math.round(y.etsParl * price / 1000) * 1000)} under the Parliament committee position.` : 'Enter an allowance price to see the yearly cost.';
  const yn = (b, already) => already ? '<b class="pill na">Already in</b>' : b ? '<b class="pill alarm">Covered</b>' : '<b class="pill clear">No</b>';
  $('l_ships').tBodies[0].innerHTML = y.ships.sort((a, b) => b.etsA - a.etsA).map(s => {
    const S = s.ship, T = S.tests;
    return `<tr><td>${esc(s.name)}</td><td>${esc(S.typeLabel)}</td><td class="n">${Number.isFinite(S.gt) ? fmt(S.gt) : '?'}</td><td class="n">${Number.isFinite(S.length) ? fmt(S.length, 0) : '?'}</td><td class="n">${fmt(s.voyages)}</td><td class="n">${fmt(s.etsA)}</td><td>${yn(T.today)}</td><td>${yn(T.comm, T.today)}</td><td>${yn(T.parl, T.today)}</td></tr>`;
  }).join('');
  const covered = y.etsComm > y.etsToday || y.etsParl > y.etsToday;
  $('l_cta').textContent = covered ? 'Some of these vessels would come into the EU ETS under current proposals. A readiness review sets up monitoring, registry accounts and allowance budgets in time.' : 'No vessel here is caught by the current proposals beyond today\'s rules. A yearly re-check keeps you ahead as the scope is negotiated.';
  $('l_ctabtn').href = `/contact?topic=marine&service=${covered ? 'check,marine' : 'check'}`; $('l_ctabtn').textContent = covered ? 'Get a fixed quote' : 'Book my free re-check';
  window.CH.setResult({ kind: 'sea', src: 'sea-log', t: y.etsAll, tc: Math.max(y.etsToday, y.etsComm, y.etsParl), today: y.etsToday > 0 ? 'covered' : 'not covered', proposed: covered || y.etsToday > 0 ? 'covered' : 'not covered', price: price || 85 });
  if (!isSample) window.CH.saveResult(`Marine voyage log (${y.year}, ${y.ships.length} vessels): ${fmt(y.etsAll)} t CO2e a year in EU ETS scope; ${fmt(y.etsToday)} t covered today, ${fmt(y.etsComm)} t under the Commission proposal, ${fmt(y.etsParl)} t under the Parliament committee position.`);
  renderVoyages();
}
function renderRates() {
  const names = Object.keys(result ? result.ships : {});
  const needs = new Set(result ? result.detail.filter(d => d.note === 'No fuel figure' || d.method === 'Hours × rate').map(d => d.ship) : []);
  $('l_rateswrap').hidden = !needs.size;
  $('l_rates').tBodies[0].innerHTML = names.filter(n => needs.has(n)).map(n => `<tr><td>${esc(n)}</td><td class="n"><input class="ratein" type="number" min="0" step="0.01" data-ship="${esc(n)}" value="${esc(rates[n] ?? '')}" aria-label="Fuel per sea hour for ${esc(n)}"></td></tr>`).join('');
}
function renderVoyages() {
  const d = result ? result.detail : [], lim = showAll ? d.length : 100;
  $('l_voyages').tBodies[0].innerHTML = d.slice(0, lim).map(r => `<tr><td>${esc(r.date)}</td><td>${esc(r.ship)}</td><td>${esc(r.from)}</td><td>${esc(r.to)}</td><td class="${r.ets ? '' : 'out'}">${esc(r.scope)}</td><td>${esc(r.fuel)}</td><td class="n">${fmt(r.seaT, 1)}</td><td class="n">${fmt(r.berthT, 1)}</td><td class="n">${fmt(r.etsCO2e, 1)}</td><td>${esc(r.note)}</td></tr>`).join('');
  $('l_more').hidden = d.length <= 100 || showAll;
  $('l_more').textContent = `Show all ${fmt(d.length)} voyages`;
}
$('l_year').addEventListener('change', render);
$('l_price').addEventListener('input', () => result && render());
$('l_rates').addEventListener('change', e => {
  const k = e.target.dataset.ship; if (!k) return;
  const v = Number(e.target.value);
  if (v > 0) rates[k] = v; else delete rates[k];
  run();
});
$('l_file').addEventListener('change', e => {
  const f = e.target.files[0]; if (!f) return;
  f.text().then(text => load(M.parseCSV(text), `Checking ${f.name}.`, false));
  e.target.value = '';
});
$('l_pastebtn').addEventListener('click', () => { $('l_pastebox').hidden = !$('l_pastebox').hidden; if (!$('l_pastebox').hidden) $('l_paste').focus(); });
$('l_pastego').addEventListener('click', () => { load(M.parseCSV($('l_paste').value), 'Checking pasted log.', false); $('l_pastebox').hidden = true; });
$('l_samplebtn').addEventListener('click', () => load(M.parseCSV(SAMPLE_VOYAGES), 'Showing the example.', true));
$('l_more').addEventListener('click', () => { showAll = true; renderVoyages(); });
$('l_copytpl').addEventListener('click', () => window.CH.copy($('l_template').textContent, 'l_copied'));

quick();
load(M.parseCSV(SAMPLE_VOYAGES), 'Showing the example until you load your own log.', true);
})();
