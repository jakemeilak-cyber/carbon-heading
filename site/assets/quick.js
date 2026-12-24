/* Hero quick check: a 20-second estimate before the full calculators */
(function () {
'use strict';
const root = document.getElementById('quick'); if (!root) return;
const A = window.ETSCalc, M = window.MarineCalc;
const $ = s => root.querySelector(s);
const fmt = n => Math.round(n).toLocaleString('en-GB');
// Every type the full check knows, grouped by class and sorted by size
const GROUPS = [['Turboprops', t => !t.jet], ['Light jets', t => t.jet && t.mtow < 10000], ['Midsize and super-midsize', t => t.jet && t.mtow >= 10000 && t.mtow < 25000], ['Large and long-range', t => t.jet && t.mtow >= 25000 && t.mtow < 60000], ['Bizliners and airliners', t => t.jet && t.mtow >= 60000]];
const opts = sel => GROUPS.map(([g, f]) => {
  const ks = Object.keys(A.TYPES).filter(k => f(A.TYPES[k])).sort((x, y) => A.TYPES[x].mtow - A.TYPES[y].mtow || A.TYPES[x].name.localeCompare(A.TYPES[y].name));
  return ks.length ? `<optgroup label="${g}">${ks.map(k => `<option value="${k}"${k === sel ? ' selected' : ''}>${A.TYPES[k].name}</option>`).join('')}</optgroup>` : '';
}).join('');
let mode = root.dataset.mode || 'air';
const showToday = !root.classList.contains('no-today');
let firstShow = !matchMedia('(prefers-reduced-motion: reduce)').matches;
function showNum(el, t) {
  if (!firstShow) { el.textContent = fmt(t); return; }
  firstShow = false; const t0 = performance.now(), dur = 1100;
  const step = now => { const k = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - k, 3); el.textContent = fmt(t * e); if (k < 1) requestAnimationFrame(step); };
  el.textContent = '0'; requestAnimationFrame(step);
}

function row(type, hrs) {
  const d = document.createElement('div'); d.className = 'fleetrow';
  d.innerHTML = `<select class="qt" aria-label="Aircraft type">${opts(type)}</select><span class="hrs"><input class="qh" type="number" min="0" step="10" value="${hrs}" inputmode="numeric" aria-label="Block hours a year"><span aria-hidden="true">h</span></span><button type="button" class="x" aria-label="Remove this aircraft">✕</button>`;
  d.querySelector('.x').addEventListener('click', () => { if ($('.fleet').children.length > 1) { d.remove(); calc(); } });
  return d;
}
function tape(t) {
  const pos = v => Math.min(100, Math.max(0, (Math.log10(Math.max(v, 100)) - 2) / 3 * 100));
  $('.ptr').style.left = pos(t) + '%';
  const bar = $('.bar'); if (bar) bar.style.setProperty('--p', pos(t) + '%');
  // The heading line in the hero art turns to the result: 100 t points north-west, 100,000 t north-east
  const hdg = document.querySelector('.hhome .hero-art .hdg');
  if (hdg) hdg.style.transform = `rotate(${(pos(t) / 100) * 90 - 90}deg)`;
}
function cost(t, covered) {
  const el = root.querySelector('.costline'); if (!el) return;
  const k = n => fmt(Math.round(n / 1000) * 1000);
  el.innerHTML = !covered || t <= 0 ? '' : `<span class="cl-k">Allowance cost</span><span class="cl-v"><b>About €${k(t * 85)} a year</b><span class="cl-r">at €85 a tonne, today's price. €${k(t * 70)} to €${k(t * 100)} at €70 to €100.</span></span>`;
}
function stand(a, b) {
  const pill = ([k, label, txt]) => `<b class="${k}">${label}</b><span>${txt}</span>`;
  $('.s1').innerHTML = pill(a); $('.s2').innerHTML = pill(b);
}
function calc() {
  const egg = $('.egg'); egg.textContent = '';
  if (mode === 'air') {
    let t = 0, light = 0;
    root.querySelectorAll('.fleetrow').forEach(r => {
      const k = r.querySelector('.qt').value, h = Number(r.querySelector('.qh').value) || 0, info = A.TYPES[k];
      if (h === 243) egg.textContent = '243: the flight count behind today\'s commercial exemption. You found the magic number.';
      if (info.mtow < 5700) { light += h; return; }
      t += h * info.kgh * 3.16 / 1000;
    });
    showNum($('.num'), t);
    tape(t);
    cost(t, t >= 1000);
    { const pvt0 = (root.querySelector('input[name=qop]:checked') || {}).value === 'pvt';
      window.CH.setResult({ kind: 'air-quick', src: 'air-quick', t, proposed: t >= 1000 ? 'covered' : 'exempt', today: showToday ? ((pvt0 ? t >= 1000 : t >= 10000) ? 'covered' : 'exempt') : undefined }); }
    const pvt = (root.querySelector('input[name=qop]:checked') || {}).value === 'pvt';
    stand(
      pvt ? (t < 1000 ? ['ex', 'Exempt', 'Private operators under 1,000 t are exempt until 2030.'] : ['cov', 'Covered', 'Private operators over 1,000 t are already in the EU ETS.'])
          : (t < 10000 ? ['ex', 'Exempt', 'Commercial operators under 10,000 t a year are exempt.'] : ['cov', 'Likely covered', 'Over 10,000 t, unless every four-month period has fewer than 243 flights.']),
      t >= 1000 ? ['cov', 'Covered', 'Over the proposed 1,000 t line, which applies to every operator.']
        : t >= 700 ? ['ex', 'Exempt', 'But within 30 % of the 1,000 t line. Growth would tip you over.'] : ['ex', 'Exempt', 'Under the proposed 1,000 t line.']);
    $('.fine').textContent = 'How we estimate: typical fuel burn for each type, times block hours, times 3.16 t of CO2 per tonne of fuel. Assumes every flight starts or ends in the EEA.' + (light ? ' Aircraft under 5,700 kg are outside the scheme and not counted.' : '');
  } else {
    const e = M.estimate({ type: $('.mt').value, gt: $('.mg').value, length: $('.ml').value, fuelL: $('.mf').value, fuelType: 'MGO', intraPct: 60, extraPct: 20, berthPct: 15 });
    showNum($('.num'), e.ets);
    tape(e.ets);
    const T = e.tests;
    cost(e.ets, T.today || T.parl || T.comm);
    window.CH.setResult({ kind: 'sea', src: 'sea-quick', t: e.ets, today: T.today ? 'covered' : 'not covered', proposed: (T.today || T.parl || T.comm) ? 'covered' : 'not covered' });
    stand(T.today ? ['cov', 'Covered', 'Ships of 5,000 GT and above are already in the EU ETS.'] : ['ex', 'Not covered', 'Today the EU ETS starts at 5,000 GT.'],
      T.today ? ['cov', 'Covered', 'Stays in scope under every proposal.']
        : T.parl ? ['cov', 'Covered', 'Parliament&#39;s position adds private yachts over 24 m from 2029.']
        : T.comm ? ['cov', 'Covered', 'The Commission adds this ship type from 400 GT, from 2031.']
        : ['ex', 'Not covered', 'Not caught by current proposals. The scope is still being negotiated.']);
    if (Number($('.ml').value) === 24) $('.egg').textContent = 'Exactly 24 m: the line is "over 24 m", so you\'re clear by a whisker. Measure twice.';
    $('.fine').textContent = 'How we estimate: litres of marine gas oil converted to CO2, with 75 % burnt on EU voyages or at berth. The full check uses your own split.';
  }
}
function setMode(m) {
  mode = m;
  root.querySelectorAll('.seg2 button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.m === m)));
  $('.air').hidden = m !== 'air'; $('.sea').hidden = m !== 'sea';
  $('.full').href = m === 'air' ? '/aviation#check' : '/marine#check';
  $('.full').textContent = m === 'air' ? 'Check with your flight log' : 'Check your vessel in detail';
  $('.u').textContent = m === 'air' ? 't CO2 a year, estimated' : 't CO2e a year in scope, estimated';
  root.querySelector('.sub').textContent = m === 'air' ? `Enter your fleet and yearly block hours. We estimate your CO2 and show where you stand ${showToday ? 'today and ' : ''}from 2029.` : `Enter your vessel and yearly fuel. We estimate your in-scope CO2 and show where you stand ${showToday ? 'today and ' : ''}under the proposals.`;
  $('.r2').textContent = m === 'air' ? 'From 2029, as proposed' : 'Under the proposals';
  $('.tk1 span').textContent = '1,000 t';
  calc();
}
$('.fleet').append(row('CL35', 250), row('C25B', 400));
$('.add').addEventListener('click', () => { $('.fleet').append(row('C56X', 300)); calc(); });
root.addEventListener('input', calc); root.addEventListener('change', calc);
root.querySelectorAll('.seg2 button').forEach(b => b.addEventListener('click', () => setMode(b.dataset.m)));
setMode(mode);
})();
