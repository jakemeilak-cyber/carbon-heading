/* Hero quick check: a 20-second estimate before the full calculators */
(function () {
'use strict';
const root = document.getElementById('quick'); if (!root) return;
const A = window.ETSCalc, M = window.MarineCalc;
const $ = s => root.querySelector(s);
const fmt = n => Math.round(n).toLocaleString('en-GB');
const COMMON = ['PC12', 'B350', 'C25A', 'C25B', 'C25C', 'E55P', 'C56X', 'C68A', 'C700', 'LJ75', 'CL35', 'F2TH', 'FA7X', 'FA8X', 'GLF5', 'GLF6', 'GLEX', 'GL7T', 'E135', 'A319'];
const types = COMMON.filter(k => A.TYPES[k]);
const opts = sel => types.map(k => `<option value="${k}"${k === sel ? ' selected' : ''}>${A.TYPES[k].name}</option>`).join('');
let mode = root.dataset.mode || 'air';

function row(type, hrs) {
  const d = document.createElement('div'); d.className = 'fleetrow';
  d.innerHTML = `<label>Aircraft type<select class="qt">${opts(type)}</select></label><label>Hours a year<input class="qh" type="number" min="0" step="10" value="${hrs}" inputmode="numeric"></label><button type="button" class="x" aria-label="Remove this aircraft">✕</button>`;
  d.querySelector('.x').addEventListener('click', () => { if ($('.fleet').children.length > 1) { d.remove(); calc(); } });
  return d;
}
function tape(t) {
  const pos = v => Math.min(100, Math.max(0, (Math.log10(Math.max(v, 100)) - 2) / 3 * 100));
  $('.ptr').style.left = pos(t) + '%';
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
    $('.num').textContent = fmt(t);
    tape(t);
    const v = $('.verdict-line');
    v.innerHTML = t >= 1000 ? '<b class="cov">Covered</b>Over the proposed 1,000 t line from 2029.' : t >= 700 ? '<b class="ex">Exempt</b>But within 30 % of the line. Growth would tip you over.' : '<b class="ex">Exempt</b>Under the proposed 1,000 t threshold.';
    $('.fine').textContent = (light ? 'Aircraft under 5,700 kg are outside the scheme and not counted. ' : '') + 'Assumes all hours are on flights to, from or within Europe. Your flight log gives the real figure.';
  } else {
    const e = M.estimate({ type: $('.mt').value, gt: $('.mg').value, length: $('.ml').value, fuelL: $('.mf').value, fuelType: 'MGO', intraPct: 60, extraPct: 20, berthPct: 15 });
    $('.num').textContent = fmt(e.ets);
    tape(e.ets);
    const T = e.tests, v = $('.verdict-line');
    v.innerHTML = T.today ? '<b class="cov">Covered</b>Already in the EU ETS today.' : T.parl ? '<b class="cov">Covered</b>Under Parliament\'s proposal for yachts over 24 m, from 2029.' : T.comm ? '<b class="cov">Covered</b>Under the Commission\'s 400 GT proposal, from 2031.' : '<b class="ex">Not covered</b>On current proposals. The scope is still being negotiated.';
    if (Number($('.ml').value) === 24) $('.egg').textContent = 'Exactly 24 m: the line is "over 24 m", so you\'re clear by a whisker. Measure twice.';
    $('.fine').textContent = 'Assumes marine gas oil, with 75 % of fuel burnt in EU waters or at berth. The full check uses your own split.';
  }
}
function setMode(m) {
  mode = m;
  root.querySelectorAll('.seg2 button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.m === m)));
  $('.air').hidden = m !== 'air'; $('.sea').hidden = m !== 'sea';
  $('.full').href = m === 'air' ? 'aviation.html#check' : 'marine.html#check';
  $('.full').textContent = m === 'air' ? 'Check with your flight log' : 'Check your vessel in detail';
  $('.u').textContent = m === 'air' ? 't CO2 a year' : 't CO2e a year in scope';
  $('.tk1 span').textContent = '1,000 t';
  calc();
}
$('.fleet').append(row('CL35', 250), row('C25B', 400));
$('.add').addEventListener('click', () => { $('.fleet').append(row('C56X', 300)); calc(); });
root.addEventListener('input', calc); root.addEventListener('change', calc);
root.querySelectorAll('.seg2 button').forEach(b => b.addEventListener('click', () => setMode(b.dataset.m)));
setMode(mode);
})();
