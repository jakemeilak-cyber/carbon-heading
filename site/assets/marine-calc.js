/* Carbon Heading — marine EU ETS screening core. Runs in node and the browser. */
(function (root) {
  'use strict';

  // EEA countries in UN/LOCODE (EU27 + Norway + Iceland). Liechtenstein has no ports.
  const EEA = new Set('AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE NO IS'.split(' '));
  // French outermost regions have their own LOCODE country codes.
  const FR_OMR = { RE: 'Reunion', GP: 'Guadeloupe', MQ: 'Martinique', GF: 'French Guiana', YT: 'Mayotte', MF: 'Saint-Martin' };
  // Main ports in the Spanish and Portuguese outermost regions.
  const IB_OMR = {
    ESLPA: 'Canary Islands', ESSCT: 'Canary Islands', ESACE: 'Canary Islands', ESPRS: 'Canary Islands',
    ESSPC: 'Canary Islands', ESLCR: 'Canary Islands', ESSSG: 'Canary Islands', ESVDE: 'Canary Islands',
    PTPDL: 'Azores', PTHOR: 'Azores', PTPRY: 'Azores', PTFNC: 'Madeira', PTCNL: 'Madeira', PTPXO: 'Madeira'
  };

  // Tank-to-wake factors, t per t of fuel: CO2 (MRV Annex I) plus CH4 and N2O (FuelEU defaults),
  // CO2e with GWP100 of 28 (CH4) and 265 (N2O). LNG assumes a dual-fuel medium-speed engine (3.1 % slip).
  const FUELS = {
    HFO:      { name: 'Heavy fuel oil (HFO)',       co2: 3.114, ch4: 0.00005, n2o: 0.00018, density: 0.98 },
    VLSFO:    { name: 'Very low sulphur fuel oil',   co2: 3.151, ch4: 0.00005, n2o: 0.00018, density: 0.93 },
    LFO:      { name: 'Light fuel oil (LFO)',        co2: 3.151, ch4: 0.00005, n2o: 0.00018, density: 0.93 },
    MGO:      { name: 'Marine gas oil / diesel (MGO/MDO)', co2: 3.206, ch4: 0.00005, n2o: 0.00018, density: 0.845 },
    LNG:      { name: 'LNG (dual-fuel, medium speed)', co2: 2.750, ch4: 0, n2o: 0.00011, slip: 0.031, density: 0.45 },
    METHANOL: { name: 'Methanol (fossil)',           co2: 1.375, ch4: 0.00005, n2o: 0.00018, density: 0.79 }
  };
  const FUEL_ALIAS = { MDO: 'MGO', DIESEL: 'MGO', GASOIL: 'MGO', IFO: 'HFO', IFO380: 'HFO', IFO180: 'HFO', ULSFO: 'VLSFO', LSFO: 'VLSFO', MEOH: 'METHANOL' };
  const GWP = { ch4: 28, n2o: 265 };

  function fuelKey(v) {
    const k = String(v || '').toUpperCase().replace(/[^A-Z0-9]/g, '');
    if (!k) return 'MGO';
    if (FUELS[k]) return k;
    if (FUEL_ALIAS[k]) return FUEL_ALIAS[k];
    return null;
  }
  // t CO2e per t of fuel, and t CO2 only
  function factors(key) {
    const f = FUELS[key];
    const slip = f.slip || 0;
    const burnt = f.co2 + f.ch4 * GWP.ch4 + f.n2o * GWP.n2o;
    return { co2: (1 - slip) * f.co2, co2e: (1 - slip) * burnt + slip * GWP.ch4 };
  }

  const TYPES = {
    container: 'Container ship', bulk: 'Bulk carrier', tanker: 'Tanker', general: 'General cargo',
    roro: 'Ro-ro cargo', ropax: 'Ro-pax', passenger: 'Passenger ship', cruise: 'Cruise ship',
    offshore: 'Offshore ship', yacht_private: 'Yacht (private)', yacht_commercial: 'Yacht (commercial charter)', other: 'Other'
  };
  function typeKey(v) {
    const s = String(v || '').toLowerCase();
    if (!s) return 'other';
    if (TYPES[s]) return s;
    if (/yacht|superyacht|motor ?yacht/.test(s)) return /charter|commercial/.test(s) ? 'yacht_commercial' : 'yacht_private';
    if (/ro.?pax|ferry/.test(s)) return 'ropax';
    if (/cruise/.test(s)) return 'cruise';
    if (/passenger/.test(s)) return 'passenger';
    if (/container/.test(s)) return 'container';
    if (/bulk/.test(s)) return 'bulk';
    if (/tank|chemical|lpg|lng carrier/.test(s)) return 'tanker';
    if (/ro.?ro|vehicle|car carrier/.test(s)) return 'roro';
    if (/offshore|supply|psv|ahts|crew transfer|ctv|survey/.test(s)) return 'offshore';
    if (/cargo|reefer|multi/.test(s)) return 'general';
    return 'other';
  }

  function port(code) {
    const c = String(code || '').toUpperCase().replace(/[^A-Z0-9]/g, '');
    if (c.length !== 5) return { code: c, valid: false, zone: 'unknown', country: '' };
    const cc = c.slice(0, 2);
    if (FR_OMR[cc]) return { code: c, valid: true, zone: 'eea', country: 'FR', region: FR_OMR[cc] };
    if (IB_OMR[c]) return { code: c, valid: true, zone: 'eea', country: cc, region: IB_OMR[c] };
    if (EEA.has(cc)) return { code: c, valid: true, zone: 'eea', country: cc };
    if (cc === 'GB') return { code: c, valid: true, zone: 'uk', country: cc };
    return { code: c, valid: true, zone: 'other', country: cc };
  }

  // Share of a voyage's emissions in each scheme. `mrv` = reported under EU MRV (100 % of any voyage
  // touching an EEA port), `ets` = share that needs EU allowances.
  function classify(from, to) {
    const a = port(from), b = port(to);
    const r = { from: a, to: b, mrv: 0, ets: 0, label: '' };
    if (!a.valid || !b.valid) { r.label = 'Unknown port code'; return r; }
    const aE = a.zone === 'eea', bE = b.zone === 'eea';
    if (aE && bE) {
      r.mrv = 1;
      const omrOwn = a.country === b.country && (a.region || b.region) && a.region !== b.region;
      const omrBoth = a.region && b.region;
      if (omrOwn || (omrBoth && a.country === b.country)) { r.ets = 0; r.label = 'Outermost region, own state (exempt to 2030)'; }
      else { r.ets = 1; r.label = 'Within the EEA (100 %)'; }
    } else if (aE || bE) {
      r.mrv = 1; r.ets = 0.5; r.label = (aE ? 'EEA to non-EEA' : 'Non-EEA to EEA') + ' (50 %)';
    } else {
      r.label = b.zone === 'uk' && a.zone === 'uk' ? 'UK domestic (UK ETS, not EU ETS)' : 'Outside the EEA';
    }
    return r;
  }

  function num(v) {
    if (v === undefined || v === null) return NaN;
    const s = String(v).trim().replace(/\s/g, '');
    if (s === '') return NaN;
    return Number(s.replace(',', '.'));
  }
  function parseDate(v) {
    const s = String(v || '').trim();
    let m = s.match(/^(\d{4})-(\d{1,2})-(\d{1,2})/);
    if (m) return { y: +m[1], iso: `${m[1]}-${m[2].padStart(2, '0')}-${m[3].padStart(2, '0')}` };
    m = s.match(/^(\d{1,2})[\/.](\d{1,2})[\/.](\d{4})/);
    if (m) return { y: +m[3], iso: `${m[3]}-${m[2].padStart(2, '0')}-${m[1].padStart(2, '0')}` };
    return null;
  }

  function parseCSV(text) {
    const lines = String(text || '').replace(/\r/g, '').split('\n').filter(l => l.trim() !== '');
    if (!lines.length) return [];
    const sep = (lines[0].split(';').length > lines[0].split(',').length) ? ';' : ',';
    const split = line => {
      const out = []; let cur = '', q = false;
      for (let i = 0; i < line.length; i++) {
        const ch = line[i];
        if (q) { if (ch === '"' && line[i + 1] === '"') { cur += '"'; i++; } else if (ch === '"') q = false; else cur += ch; }
        else if (ch === '"') q = true; else if (ch === sep) { out.push(cur); cur = ''; } else cur += ch;
      }
      out.push(cur); return out.map(s => s.trim());
    };
    const head = split(lines[0]).map(h => h.toLowerCase().replace(/[^a-z0-9]/g, ''));
    const find = names => head.findIndex(h => names.includes(h));
    const col = {
      date: find(['date', 'departure', 'departuredate', 'etd', 'atd']),
      ship: find(['ship', 'vessel', 'shipname', 'vesselname', 'imo', 'name']),
      gt: find(['gt', 'grosstonnage', 'gross']),
      type: find(['shiptype', 'type', 'vesseltype']),
      length: find(['lengthm', 'length', 'loa', 'loam']),
      from: find(['from', 'departureport', 'origin', 'portfrom', 'pol']),
      to: find(['to', 'arrivalport', 'destination', 'portto', 'pod']),
      fuel: find(['fuelt', 'fuel', 'seafuelt', 'fuelsea', 'fuelatsea', 'fuelconsumedt', 'consumptiont']),
      berth: find(['berthfuelt', 'fuelberth', 'berthfuel', 'fuelatberth', 'portfuelt']),
      fueltype: find(['fueltype', 'fuelgrade', 'grade']),
      hours: find(['seahours', 'hours', 'steaminghours', 'hoursatsea'])
    };
    return lines.slice(1).map(line => {
      const c = split(line);
      const g = k => (col[k] >= 0 ? c[col[k]] : '');
      return { date: g('date'), ship: g('ship'), gt: g('gt'), type: g('type'), length: g('length'), from: g('from'), to: g('to'), fuel: g('fuel'), berth: g('berth'), fuelType: g('fueltype'), hours: g('hours') };
    });
  }

  // Which proposals catch this ship. Thresholds as known in December 2026.
  function tests(ship) {
    const gt = ship.gt, type = ship.type, len = ship.length;
    const yacht = type === 'yacht_private' || type === 'yacht_commercial';
    const cargoOrPax = !yacht && type !== 'offshore' && type !== 'other';
    const today = Number.isFinite(gt) && gt >= 5000 && (cargoOrPax || type === 'offshore');
    const offshoreFrom2027 = type === 'offshore' && gt >= 5000;
    // Commission proposal: selected cargo and offshore types from 400 GT, from 2031; passenger and ro-pax left out.
    const comm = !today && Number.isFinite(gt) && gt >= 400 && gt < 5000 && ['general', 'bulk', 'tanker', 'container', 'roro', 'offshore'].includes(type);
    // Parliament environment committee: motorised private yachts over 24 m from 2029.
    const parl = type === 'yacht_private' && Number.isFinite(len) && len > 24;
    return { today, offshoreFrom2027, comm, parl, gtKnown: Number.isFinite(gt), lenKnown: Number.isFinite(len) };
  }

  function calculate(rows, opts) {
    opts = opts || {};
    const rates = opts.rates || {}; // t fuel per sea hour, by ship
    const detail = [], warnings = [], ships = {}, years = {};
    const unknownFuels = new Set();
    for (const r of rows) {
      const d = parseDate(r.date);
      const name = String(r.ship || '').trim() || '(no name)';
      const S = ships[name] || (ships[name] = { name, gt: NaN, type: 'other', typeLabel: '', length: NaN });
      if (!Number.isFinite(S.gt) && Number.isFinite(num(r.gt))) S.gt = num(r.gt);
      if (!Number.isFinite(S.length) && Number.isFinite(num(r.length))) S.length = num(r.length);
      if (S.type === 'other' && r.type) { S.type = typeKey(r.type); }
      const fk = fuelKey(r.fuelType);
      if (!fk) unknownFuels.add(String(r.fuelType));
      const sc = classify(r.from, r.to);
      let sea = num(r.fuel), method = 'Fuel reported';
      const hrs = num(r.hours);
      if (!Number.isFinite(sea) && Number.isFinite(hrs) && rates[name] > 0) { sea = hrs * rates[name]; method = 'Hours × rate'; }
      const berth = num(r.berth);
      const row = { date: d ? d.iso : String(r.date || ''), ship: name, from: sc.from.code, to: sc.to.code, scope: sc.label, mrv: sc.mrv, ets: sc.ets, fuel: fk || '', seaT: sea, berthT: Number.isFinite(berth) ? berth : 0, method, note: '' };
      if (!d) row.note = 'Bad date';
      else if (!fk) row.note = 'Unknown fuel type';
      else if (!sc.from.valid || !sc.to.valid) row.note = 'Port codes need 5-letter UN/LOCODE (e.g. MTMAR)';
      else if (!Number.isFinite(sea)) row.note = 'No fuel figure';
      detail.push(row);
      if (row.note) continue;
      const f = factors(fk);
      // Berth fuel is burnt at the arrival port: counts 100 % if that port is in the EEA (OMR ports to 2030 excluded from allowances).
      const arrE = sc.to.zone === 'eea';
      const berthEts = arrE ? (sc.to.region ? 0 : 1) : 0;
      row.co2e = sea * f.co2e + row.berthT * f.co2e;
      row.mrvCO2e = sea * f.co2e * sc.mrv + (arrE ? row.berthT * f.co2e : 0);
      row.etsCO2e = sea * f.co2e * sc.ets + row.berthT * f.co2e * berthEts;
      const Y = years[d.y] || (years[d.y] = { year: d.y, byShip: {}, firstDate: row.date, lastDate: row.date });
      if (row.date < Y.firstDate) Y.firstDate = row.date;
      if (row.date > Y.lastDate) Y.lastDate = row.date;
      const B = Y.byShip[name] || (Y.byShip[name] = { name, voyages: 0, co2e: 0, mrv: 0, ets: 0, fuelT: 0 });
      B.voyages++; B.co2e += row.co2e; B.mrv += row.mrvCO2e; B.ets += row.etsCO2e; B.fuelT += sea + row.berthT;
    }
    const bad = detail.filter(r => r.note).length;
    if (bad) warnings.push(`${bad} ${bad === 1 ? 'voyage was' : 'voyages were'} skipped: see the notes in the voyage list.`);
    if (unknownFuels.size) warnings.push(`Unknown fuel types: ${[...unknownFuels].join(', ')}. Use HFO, VLSFO, LFO, MGO, LNG or methanol.`);
    for (const S of Object.values(ships)) { S.typeLabel = TYPES[S.type]; S.tests = tests(S); }
    const results = Object.values(years).sort((a, b) => a.year - b.year).map(Y => {
      const span = Math.round((Date.parse(Y.lastDate) - Date.parse(Y.firstDate)) / 864e5) + 1;
      const partial = span < 330, short = span < 30;
      const factor = partial && !short ? 365 / span : 1;
      const list = Object.values(Y.byShip).map(b => Object.assign({}, b, { ship: ships[b.name], mrvA: b.mrv * factor, etsA: b.ets * factor }));
      const sum = pick => list.filter(pick).reduce((s, b) => s + b.etsA, 0);
      return {
        year: Y.year, span, partial, short, factor, ships: list,
        etsToday: sum(b => b.ship.tests.today),
        etsComm: sum(b => b.ship.tests.today || b.ship.tests.comm),
        etsParl: sum(b => b.ship.tests.today || b.ship.tests.parl),
        etsAll: sum(() => true),
        mrvAll: list.reduce((s, b) => s + b.mrvA, 0)
      };
    });
    return { detail, warnings, ships, years: results };
  }

  // Quick estimate for a single ship from yearly fuel and a split of where it was burnt.
  function estimate(o) {
    const fk = fuelKey(o.fuelType) || 'MGO';
    let t = num(o.fuelT);
    if (!Number.isFinite(t) && Number.isFinite(num(o.fuelL))) t = num(o.fuelL) / 1000 * FUELS[fk].density;
    if (!Number.isFinite(t)) t = 0;
    const f = factors(fk);
    const p = k => Math.max(0, Math.min(100, Number.isFinite(num(o[k])) ? num(o[k]) : 0)) / 100;
    const intra = p('intraPct'), extra = p('extraPct'), berth = p('berthPct');
    const total = t * f.co2e;
    const ets = total * (intra + berth + extra * 0.5);
    const mrv = total * (intra + berth + extra);
    const ship = { gt: num(o.gt), length: num(o.length), type: typeKey(o.type) };
    return { fuelKey: fk, fuelT: t, factor: f.co2e, total, ets, mrv, outside: Math.max(0, 1 - intra - extra - berth), tests: tests(ship), ship };
  }

  const api = { port, classify, calculate, estimate, parseCSV, factors, fuelKey, typeKey, tests, FUELS, TYPES };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.MarineCalc = api;
})(typeof window !== 'undefined' ? window : this);
