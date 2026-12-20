const assert = require('node:assert/strict');
const C = require('../site/assets/aviation-calc.js');
let n = 0;
const t = (name, fn) => { fn(); n++; console.log('ok', name); };

// ---- Scope rules (expected values written by hand from the rules) ----
const cases = [
  ['LMML', 'LIRF', 'Intra-EEA', true, true],
  ['LMML', 'EGLL', 'EEA to UK', true, true],
  ['EGLL', 'LMML', 'UK to EEA (not EU ETS)', true, false],
  ['LFMN', 'LSGG', 'EEA to Switzerland', true, true],
  ['LSGG', 'LFMN', 'Switzerland to EEA (not EU ETS)', true, false],
  ['LMML', 'HECA', 'EEA to non-EEA (counts, no surrender today)', true, false],
  ['OMDB', 'LMML', 'Non-EEA to EEA (counts, no surrender today)', true, false],
  ['EGLL', 'LSGG', 'Outside EEA', false, false],
  ['GCLP', 'LEMD', 'Outermost region to own state (exempt to 2030)', true, false],
  ['GCLP', 'LPPT', 'Intra-EEA', true, true],
  ['GCLP', 'GCTS', 'Intra-EEA', true, true],
  ['LPMA', 'LPPT', 'Outermost region to own state (exempt to 2030)', true, false],
  ['EKCH', 'EKVG', 'EEA to non-EEA (counts, no surrender today)', true, false],
  ['ENGM', 'ENSB', 'EEA to non-EEA (counts, no surrender today)', true, false],
  ['BIKF', 'ENGM', 'Intra-EEA', true, true],
  ['LMML', 'EGJJ', 'EEA to non-EEA (counts, no surrender today)', true, false],
  ['LMML', 'LXGB', 'EEA to non-EEA (counts, no surrender today)', true, false],
  ['EDDF', 'ETNL', 'Intra-EEA', true, true],
];
t('scope rules', () => {
  for (const [a, b, label, full, cov] of cases) {
    const r = C.classify(a, b);
    assert.equal(r.label, label, `${a}-${b}`);
    assert.equal(r.fullScope, full, `${a}-${b} full`);
    assert.equal(r.covered, cov, `${a}-${b} covered`);
  }
});
t('bad airport code', () => assert.equal(C.classify('LMM', 'LIRF').label, 'Check airport codes'));
t('international flag', () => {
  assert.equal(C.classify('LIRF', 'LIMC').international, false);
  assert.equal(C.classify('LMML', 'LIRF').international, true);
});
t('time parsing', () => {
  assert.equal(C.parseHours('1:30'), 1.5);
  assert.equal(C.parseHours('2,25'), 2.25);
  assert.ok(Number.isNaN(C.parseHours('')));
});

// ---- Fuel and CO2 ----
t('fuel from block time and actual fuel', () => {
  const r = C.calculate([
    { date: '2026-03-01', reg: '9H-A', type: 'CL35', from: 'LMML', to: 'LIRF', block: '2:00', fuel: '' },
    { date: '2026-03-02', reg: '9H-A', type: 'CL35', from: 'LIRF', to: 'LMML', block: '2:00', fuel: '1500' },
  ], { commercial: true });
  assert.equal(r.detail[0].fuelKg, 1630);
  assert.equal(r.detail[1].fuelKg, 1500);
  assert.ok(Math.abs(r.years[0].fullCO2 - (3130 / 1000 * 3.16)) < 1e-9);
});
t('light aircraft and excluded flights do not count', () => {
  const r = C.calculate([
    { date: '2026-03-01', reg: '9H-P', type: 'PC12', from: 'LMML', to: 'LIRF', block: '2' },
    { date: '2026-03-01', reg: '9H-A', type: 'CL35', from: 'LMML', to: 'LIRF', block: '2', excluded: 'medical' },
    { date: '2026-03-01', reg: '9H-A', type: 'CL35', from: 'LMML', to: 'LIRF', block: '2', excluded: 'no' },
  ], {});
  assert.equal(r.years[0].fullFlights, 1);
});
t('unknown type warns, custom rate fixes it', () => {
  const f = [{ date: '2026-03-01', reg: 'X', type: 'ZZZZ', from: 'LMML', to: 'LIRF', block: '1' }];
  assert.match(C.calculate(f, {}).warnings[0], /ZZZZ/);
  assert.equal(C.calculate(f, { rates: { ZZZZ: 500 } }).detail[0].fuelKg, 500);
});

// ---- Thresholds ----
// Build a full year: n flights per four-month period, each of fixed fuel (kg), intra-EEA
function year(perPeriod, fuelKg) {
  const out = [];
  const months = [[1, 4], [5, 8], [9, 12]];
  months.forEach(([m1, m2], p) => {
    for (let i = 0; i < perPeriod[p]; i++) {
      const m = m1 + (i % (m2 - m1 + 1));
      const day = 1 + (i % 28);
      out.push({ date: `2026-${String(m).padStart(2, '0')}-${String(day).padStart(2, '0')}`, reg: 'R', type: 'CL35', from: 'LMML', to: 'LIRF', fuel: String(fuelKg) });
    }
  });
  // make sure the year spans Jan 1 to Dec 31
  out.push({ date: '2026-01-01', reg: 'R', type: 'CL35', from: 'LMML', to: 'LIRF', fuel: String(fuelKg) });
  out.push({ date: '2026-12-31', reg: 'R', type: 'CL35', from: 'LMML', to: 'LIRF', fuel: String(fuelKg) });
  return out;
}
t('commercial: few flights, low CO2 -> exempt now, covered under proposal above 1,000 t', () => {
  const y = C.calculate(year([200, 200, 196], 1000), { commercial: true }).years[0];
  // 598 flights x 1 t fuel x 3.16 = 1,889.68 t
  assert.equal(y.fullFlights, 598);
  assert.ok(Math.abs(y.fullAnnual - 1889.68) < 1e-6);
  assert.equal(y.tests.currentExempt, true);
  assert.equal(y.tests.proposedExempt, false);
  assert.equal(y.tests.smallEmitter, true);
});
t('commercial: many flights but under 10,000 t -> still exempt (either test is enough)', () => {
  const y = C.calculate(year([300, 300, 298], 1000), { commercial: true }).years[0];
  assert.equal(y.under243, false);
  assert.ok(y.fullAnnual < 10000);
  assert.equal(y.tests.currentExempt, true);
  assert.match(y.tests.currentReason, /10,000/);
});
t('commercial: many flights and over 10,000 t -> covered', () => {
  const y = C.calculate(year([300, 300, 298], 4000), { commercial: true }).years[0];
  assert.ok(y.fullAnnual > 10000);
  assert.equal(y.tests.currentExempt, false);
});
t('commercial: one busy period only -> exempt only through the CO2 test', () => {
  const y = C.calculate(year([100, 250, 100], 30000 / 452 / 3.16 * 1000 / 1000 * 1000), { commercial: true }).years[0];
  assert.equal(y.under243, false);
  assert.ok(y.fullAnnual > 10000);
  assert.equal(y.tests.currentExempt, false);
});
t('non-commercial: 1,500 t -> covered now and under the proposal', () => {
  const y = C.calculate(year([100, 100, 100], 1500 / 302 / 3.16 * 1000), { commercial: false }).years[0];
  assert.ok(Math.abs(y.fullAnnual - 1500) < 1e-6);
  assert.equal(y.tests.currentExempt, false);
  assert.equal(y.tests.proposedExempt, false);
});
t('arrivals from the UK count toward thresholds but not toward allowances', () => {
  const r = C.calculate([
    { date: '2026-01-01', reg: 'R', type: 'CL35', from: 'EGLL', to: 'LMML', fuel: '1000' },
    { date: '2026-12-31', reg: 'R', type: 'CL35', from: 'LMML', to: 'EGLL', fuel: '1000' },
  ], {});
  const y = r.years[0];
  assert.equal(y.fullFlights, 2);
  assert.equal(y.coveredFlights, 1);
});
t('partial year is annualised and flagged', () => {
  const r = C.calculate([
    { date: '2026-01-01', reg: 'R', type: 'CL35', from: 'LMML', to: 'LIRF', fuel: '1000' },
    { date: '2026-03-31', reg: 'R', type: 'CL35', from: 'LMML', to: 'LIRF', fuel: '1000' },
  ], {});
  const y = r.years[0];
  assert.equal(y.partial, true);
  assert.equal(y.span, 90);
  assert.ok(Math.abs(y.fullAnnual - 6.32 * 365 / 90) < 1e-9);
  const s = C.calculate([{ date: '2026-01-01', reg: 'R', type: 'CL35', from: 'LMML', to: 'LIRF', fuel: '1000' }], {}).years[0];
  assert.equal(s.short, true); assert.equal(s.factor, 1);
  assert.equal(y.observedPeriods, 1);
});
t('CSV parsing with semicolons, quotes and hh:mm', () => {
  const rows = C.parseCSV('Date;Registration;Type;From;To;Block time;Fuel kg\n01/03/2026;9H-JMB;CL35;LMML;"LIRF";2:15;\n');
  assert.equal(rows.length, 1);
  assert.equal(rows[0].to, 'LIRF');
  const r = C.calculate(rows, {});
  assert.equal(r.detail[0].date, '2026-03-01');
  assert.equal(r.detail[0].fuelKg, 2.25 * 815);
});
console.log(`\n${n} tests passed`);
// Leon report export headers and values
{
  const C2 = require('../site/assets/aviation-calc.js');
  const csv = '"Date ADEP [Plan][UTC]","Registration","ICAO aircraft type","ADEP ICAO [Plan]","ADEP ICAO [JL]","ADES ICAO [JL]","Block time [JL][DEC]","Fuel used [JL][kg]","EU ETS Annex I exceptions [CO2 report]"\n16 Dec 2026,9H-ABC,CL35,LMMX,LMML,LIRF,1.5,1200,None\n17-12-2026,9H-ABC,CL35,LIRF,LIRF,DTTA,1.2,,Airport outside EU/EEA/EFTA\n18/12/2026,9H-ABC,CL35,DTTA,DTTA,LMML,1.1,,Training flight';
  const r = C2.calculate(C2.parseCSV(csv), {});
  const a = require('assert');
  a.equal(r.detail[0].from, 'LMML'); a.equal(r.detail[0].fuelKg, 1200); a.equal(r.detail[0].note, '');
  a.equal(r.detail[1].date, '2026-12-17'); a.equal(r.detail[1].note, '');
  a.ok(r.detail[2].note.startsWith('Excluded'));
  console.log('ok Leon export format');
}
