const M = require('../site/assets/marine-calc.js');
const assert = require('assert');
let n = 0;
const t = (name, fn) => { fn(); n++; console.log('ok', name); };
const near = (a, b, e = 1e-6) => assert.ok(Math.abs(a - b) < e, `${a} != ${b}`);

t('ports', () => {
  assert.equal(M.port('MTMAR').zone, 'eea');
  assert.equal(M.port('mt mar').code, 'MTMAR');
  assert.equal(M.port('NOOSL').zone, 'eea');
  assert.equal(M.port('GBSOU').zone, 'uk');
  assert.equal(M.port('TRIST').zone, 'other');
  assert.equal(M.port('ESLPA').region, 'Canary Islands');
  assert.equal(M.port('RERUN').country, 'FR');
  assert.equal(M.port('XX').valid, false);
});
t('scope', () => {
  assert.equal(M.classify('MTMAR', 'ITGOA').ets, 1);
  assert.equal(M.classify('MTMAR', 'TNTUN').ets, 0.5);
  assert.equal(M.classify('GBSOU', 'FRLEH').ets, 0.5);
  assert.equal(M.classify('TRIST', 'GBSOU').ets, 0);
  assert.equal(M.classify('ESLPA', 'ESALG').ets, 0);   // Canaries to mainland Spain
  assert.equal(M.classify('ESLPA', 'ESSCT').ets, 0);   // within the Canaries
  assert.equal(M.classify('ESLPA', 'ITGOA').ets, 1);   // Canaries to Italy
  assert.equal(M.classify('RERUN', 'FRMRS').ets, 0);
  assert.equal(M.classify('ESLPA', 'ESALG').mrv, 1);
});
t('factors', () => {
  near(M.factors('MGO').co2e, 3.206 + 0.00005 * 28 + 0.00018 * 265);
  near(M.factors('MGO').co2, 3.206);
  near(M.factors('LNG').co2e, 0.969 * (2.75 + 0.00011 * 265) + 0.031 * 28);
  assert.equal(M.fuelKey('mdo'), 'MGO'); assert.equal(M.fuelKey(''), 'MGO'); assert.equal(M.fuelKey('xyz'), null);
});
t('types and tests', () => {
  assert.equal(M.typeKey('Motor yacht'), 'yacht_private');
  assert.equal(M.typeKey('Charter yacht'), 'yacht_commercial');
  assert.equal(M.typeKey('PSV'), 'offshore');
  assert.equal(M.typeKey('Ro-Pax ferry'), 'ropax');
  let s = M.tests({ gt: 6000, type: 'container', length: 200 }); assert.ok(s.today && !s.comm);
  s = M.tests({ gt: 2500, type: 'general', length: 90 }); assert.ok(!s.today && s.comm && !s.parl);
  s = M.tests({ gt: 2500, type: 'ropax', length: 90 }); assert.ok(!s.today && !s.comm);
  s = M.tests({ gt: 499, type: 'yacht_private', length: 45 }); assert.ok(!s.today && !s.comm && s.parl);
  s = M.tests({ gt: 150, type: 'yacht_private', length: 22 }); assert.ok(!s.parl);
  s = M.tests({ gt: 499, type: 'yacht_commercial', length: 45 }); assert.ok(!s.parl && !s.comm);
});
t('calculate', () => {
  const rows = M.parseCSV(`Date;Ship;GT;Ship type;Length m;From;To;Fuel type;Fuel t;Berth fuel t
2026-01-10;MV Alpha;2800;General cargo;88;MTMAR;ITCTA;MGO;10;1
2026-01-20;MV Alpha;;;;ITCTA;TNTUN;MGO;8;0,5
2026-02-01;MY Bravo;480;Motor yacht;50;MTMAR;FRNCE;MGO;20;2
2026-02-05;MY Bravo;;;;FRNCE;NICE;MGO;5;
2026-12-20;MY Bravo;;;;FRNCE;MTMAR;MGO;20;`);
  const r = M.calculate(rows, {});
  const f = M.factors('MGO').co2e;
  assert.equal(r.detail.filter(d => d.note).length, 1);
  const a = r.detail[0]; near(a.etsCO2e, 11 * f);
  const b = r.detail[1]; near(b.etsCO2e, 8 * f * 0.5);              // berth in Tunis: not EEA
  near(b.mrvCO2e, 8 * f);
  assert.equal(r.ships['MV Alpha'].gt, 2800);
  assert.equal(r.ships['MY Bravo'].type, 'yacht_private');
  const y = r.years[0];
  assert.equal(y.partial, false);                                 // 10 Jan to 20 Dec
  near(y.etsToday, 0);
  near(y.etsComm, (11 + 4) * f);
  near(y.etsParl, (22 + 20) * f);
});
t('hours fallback and scale-up', () => {
  const rows = M.parseCSV(`Date,Vessel,GT,Type,From,To,Fuel type,Sea hours
2026-03-01,Seaway,1200,PSV,MTMAR,MTMAR,MGO,10
2026-05-30,Seaway,,,MTMAR,ITAUG,MGO,10`);
  const r = M.calculate(rows, { rates: { Seaway: 0.3 } });
  assert.equal(r.detail[0].method, 'Hours × rate');
  near(r.detail[0].seaT, 3);
  const y = r.years[0]; assert.ok(y.partial); near(y.factor, 365 / 91);
});
t('estimate', () => {
  const e = M.estimate({ fuelL: 100000, fuelType: 'MGO', intraPct: 60, extraPct: 20, berthPct: 10, gt: 450, length: 48, type: 'Motor yacht' });
  near(e.fuelT, 84.5);
  near(e.ets, 84.5 * e.factor * 0.8);
  near(e.outside, 0.1);
  assert.ok(e.tests.parl);
});
console.log(n, 'tests passed');
