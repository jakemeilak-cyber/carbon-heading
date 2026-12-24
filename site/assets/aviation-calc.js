// EU ETS threshold check: calculation core.
// Screening estimate only. Official figures come from EUROCONTROL's Small Emitters Tool or the operator's monitoring plan.
(function (root) {
  'use strict';

  const EF_JET = 3.16; // t CO2 per t fuel (Jet A-1 / Jet A)

  // ICAO two-letter prefixes for EEA states (EU27 + Iceland, Norway; Liechtenstein has no airport)
  const EEA_PREFIX = {
    LO: 'Austria', EB: 'Belgium', LB: 'Bulgaria', LD: 'Croatia', LC: 'Cyprus', LK: 'Czechia',
    EK: 'Denmark', EE: 'Estonia', EF: 'Finland', LF: 'France', ED: 'Germany', ET: 'Germany',
    LG: 'Greece', LH: 'Hungary', EI: 'Ireland', LI: 'Italy', EV: 'Latvia', EY: 'Lithuania',
    EL: 'Luxembourg', LM: 'Malta', EH: 'Netherlands', EP: 'Poland', LP: 'Portugal',
    LR: 'Romania', LZ: 'Slovakia', LJ: 'Slovenia', LE: 'Spain', GC: 'Spain', GE: 'Spain',
    ES: 'Sweden', BI: 'Iceland', EN: 'Norway'
  };
  // Airports with an EEA prefix that are outside the EEA
  const NOT_EEA = {
    EKVG: 'Faroe Islands', ENSB: 'Svalbard', ENAS: 'Svalbard',
    LFVP: 'Saint Pierre and Miquelon', LFVM: 'Saint Pierre and Miquelon'
  };
  // French overseas airports inside the EU (outermost regions)
  const FR_OUTERMOST = new Set(['FMEE', 'FMEP', 'FMCZ', 'TFFR', 'TFFF', 'TFFG', 'TFFM', 'TFFS', 'TFFC', 'TFFA']);
  // Portuguese outermost regions (Azores, Madeira)
  const PT_OUTERMOST = {
    LPLA: 'Azores', LPPD: 'Azores', LPHR: 'Azores', LPFL: 'Azores', LPCR: 'Azores',
    LPGR: 'Azores', LPPI: 'Azores', LPSJ: 'Azores', LPAZ: 'Azores',
    LPMA: 'Madeira', LPPS: 'Madeira'
  };

  function airport(code) {
    const c = String(code || '').trim().toUpperCase();
    if (!/^[A-Z0-9]{4}$/.test(c)) return { code: c, valid: false, zone: 'unknown', country: '', region: '' };
    if (NOT_EEA[c]) return { code: c, valid: true, zone: 'other', country: NOT_EEA[c], region: '' };
    if (FR_OUTERMOST.has(c)) {
      const region = c.startsWith('FM') ? (c === 'FMCZ' ? 'Mayotte' : 'Reunion') : (c === 'TFFG' ? 'Saint Martin' : c === 'TFFF' ? 'Martinique' : 'Guadeloupe');
      return { code: c, valid: true, zone: 'eea', country: 'France', region };
    }
    if (c.startsWith('SO')) return { code: c, valid: true, zone: 'eea', country: 'France', region: 'French Guiana' };
    if (PT_OUTERMOST[c]) return { code: c, valid: true, zone: 'eea', country: 'Portugal', region: PT_OUTERMOST[c] };
    if (c.startsWith('GC')) return { code: c, valid: true, zone: 'eea', country: 'Spain', region: 'Canary Islands' };
    const p = c.slice(0, 2);
    if (EEA_PREFIX[p]) return { code: c, valid: true, zone: 'eea', country: EEA_PREFIX[p], region: '' };
    if (p === 'LS') return { code: c, valid: true, zone: 'ch', country: 'Switzerland', region: '' };
    if (p === 'EG') {
      if (/^EGJ/.test(c) || c === 'EGNS') return { code: c, valid: true, zone: 'other', country: 'Crown Dependency', region: '' };
      return { code: c, valid: true, zone: 'uk', country: 'United Kingdom', region: '' };
    }
    if (c === 'LXGB') return { code: c, valid: true, zone: 'other', country: 'Gibraltar', region: '' };
    return { code: c, valid: true, zone: 'other', country: '', region: '' };
  }

  // Scope of one flight.
  // fullScope: counts towards de minimis / small-emitter thresholds (all flights departing or arriving in the EEA,
  //            including arrivals from Switzerland and the UK).
  // covered: flights with a surrender obligation under current rules (intra-EEA, EEA to Switzerland, EEA to UK),
  //          excluding flights between an outermost region and its own Member State (exempt until 2030).
  function classify(from, to) {
    const a = airport(from), b = airport(to);
    const r = { from: a, to: b, fullScope: false, covered: false, intraEEA: false, international: false, label: '' };
    if (!a.valid || !b.valid) { r.label = 'Check airport codes'; return r; }
    r.international = a.country !== b.country || (a.country === '' && a.code.slice(0, 2) !== b.code.slice(0, 2));
    const aE = a.zone === 'eea', bE = b.zone === 'eea';
    if (aE && bE) {
      r.fullScope = true; r.intraEEA = true;
      const orToOwnState = a.country === b.country && a.region !== b.region && (a.region || b.region);
      if (orToOwnState) { r.covered = false; r.label = 'Outermost region to own state (exempt to 2030)'; }
      else { r.covered = true; r.label = 'Intra-EEA'; }
    } else if (aE && (b.zone === 'ch' || b.zone === 'uk')) {
      r.fullScope = true; r.covered = true; r.label = 'EEA to ' + (b.zone === 'ch' ? 'Switzerland' : 'UK');
    } else if ((a.zone === 'ch' || a.zone === 'uk') && bE) {
      r.fullScope = true; r.covered = false; r.label = (a.zone === 'ch' ? 'Switzerland' : 'UK') + ' to EEA (not EU ETS)';
    } else if (aE || bE) {
      r.fullScope = true; r.covered = false; r.label = aE ? 'EEA to non-EEA (counts, no surrender today)' : 'Non-EEA to EEA (counts, no surrender today)';
    } else {
      r.label = 'Outside EEA';
    }
    return r;
  }

  // Approximate average block fuel burn, kg per block hour. Planning values for screening; replace with the operator's own.
  // mtow in kg; jet = turbofan (subject to non-CO2 monitoring).
  const TYPES = {
    C510: { name: 'Citation Mustang', kgh: 230, mtow: 3930, jet: true },
    C525: { name: 'Citation CJ1/M2', kgh: 290, mtow: 4853, jet: true },
    C25A: { name: 'Citation CJ2', kgh: 330, mtow: 6291, jet: true },
    C25B: { name: 'Citation CJ3/CJ3+', kgh: 365, mtow: 6291, jet: true },
    C25C: { name: 'Citation CJ4', kgh: 410, mtow: 7761, jet: true },
    C560: { name: 'Citation V/Ultra/Encore', kgh: 450, mtow: 7394, jet: true },
    C56X: { name: 'Citation Excel/XLS', kgh: 590, mtow: 9163, jet: true },
    C680: { name: 'Citation Sovereign', kgh: 680, mtow: 13744, jet: true },
    C68A: { name: 'Citation Latitude', kgh: 650, mtow: 13971, jet: true },
    C700: { name: 'Citation Longitude', kgh: 800, mtow: 17962, jet: true },
    C750: { name: 'Citation X', kgh: 1100, mtow: 16602, jet: true },
    E50P: { name: 'Phenom 100', kgh: 280, mtow: 4800, jet: true },
    E55P: { name: 'Phenom 300', kgh: 450, mtow: 8150, jet: true },
    E545: { name: 'Legacy 450/Praetor 500', kgh: 650, mtow: 16250, jet: true },
    E550: { name: 'Legacy 500/Praetor 600', kgh: 700, mtow: 19440, jet: true },
    E35L: { name: 'Legacy 600/650', kgh: 1100, mtow: 24300, jet: true },
    HDJT: { name: 'HondaJet', kgh: 230, mtow: 4853, jet: true },
    PC24: { name: 'Pilatus PC-24', kgh: 400, mtow: 8300, jet: true },
    LJ45: { name: 'Learjet 45', kgh: 600, mtow: 9752, jet: true },
    LJ60: { name: 'Learjet 60', kgh: 700, mtow: 10659, jet: true },
    LJ75: { name: 'Learjet 75', kgh: 600, mtow: 9752, jet: true },
    CL30: { name: 'Challenger 300', kgh: 750, mtow: 17622, jet: true },
    CL35: { name: 'Challenger 350', kgh: 815, mtow: 18416, jet: true },
    CL60: { name: 'Challenger 604/605/650', kgh: 1000, mtow: 21863, jet: true },
    G280: { name: 'Gulfstream G280', kgh: 800, mtow: 17962, jet: true },
    GLF4: { name: 'Gulfstream G450/IV', kgh: 1250, mtow: 33838, jet: true },
    GLF5: { name: 'Gulfstream G550/V', kgh: 1350, mtow: 41277, jet: true },
    GLF6: { name: 'Gulfstream G650', kgh: 1450, mtow: 45178, jet: true },
    GA5C: { name: 'Gulfstream G500', kgh: 1250, mtow: 36106, jet: true },
    GA6C: { name: 'Gulfstream G600', kgh: 1350, mtow: 42184, jet: true },
    GLEX: { name: 'Global Express/6000', kgh: 1500, mtow: 45132, jet: true },
    GL5T: { name: 'Global 5000/5500', kgh: 1450, mtow: 41957, jet: true },
    GL7T: { name: 'Global 7500', kgh: 1700, mtow: 52096, jet: true },
    F2TH: { name: 'Falcon 2000', kgh: 900, mtow: 19414, jet: true },
    F900: { name: 'Falcon 900', kgh: 1050, mtow: 22226, jet: true },
    FA7X: { name: 'Falcon 7X', kgh: 1100, mtow: 31751, jet: true },
    FA8X: { name: 'Falcon 8X', kgh: 1150, mtow: 33113, jet: true },
    FA6X: { name: 'Falcon 6X', kgh: 1250, mtow: 35135, jet: true },
    C208: { name: 'Cessna Caravan 208B', kgh: 170, mtow: 3995, jet: false },
    TBM9: { name: 'Daher TBM 940/960', kgh: 160, mtow: 3354, jet: false },
    P180: { name: 'Piaggio Avanti P180', kgh: 300, mtow: 5489, jet: false },
    GA7C: { name: 'Gulfstream G700', kgh: 1550, mtow: 48200, jet: true },
    E190: { name: 'Embraer Lineage 1000', kgh: 2100, mtow: 54500, jet: true },
    BCS1: { name: 'Airbus ACJ TwoTwenty (A220-100)', kgh: 1700, mtow: 63100, jet: true },
    B737: { name: 'Boeing BBJ (737-700)', kgh: 2400, mtow: 77565, jet: true },
    PC12: { name: 'Pilatus PC-12', kgh: 230, mtow: 4740, jet: false },
    BE20: { name: 'King Air 200/250', kgh: 270, mtow: 5670, jet: false },
    B350: { name: 'King Air 350/350i', kgh: 300, mtow: 6804, jet: false },
    DH8D: { name: 'Dash 8-400', kgh: 900, mtow: 29574, jet: false },
    AT76: { name: 'ATR 72-600', kgh: 700, mtow: 23000, jet: false },
    A319: { name: 'Airbus A319/ACJ319', kgh: 2400, mtow: 75500, jet: true },
    A320: { name: 'Airbus A320', kgh: 2500, mtow: 78000, jet: true },
    A20N: { name: 'Airbus A320neo', kgh: 2200, mtow: 79000, jet: true },
    A321: { name: 'Airbus A321', kgh: 2900, mtow: 93500, jet: true },
    B738: { name: 'Boeing 737-800', kgh: 2600, mtow: 79016, jet: true },
    B38M: { name: 'Boeing 737 MAX 8', kgh: 2300, mtow: 82191, jet: true },
    A332: { name: 'Airbus A330-200', kgh: 5800, mtow: 242000, jet: true },
    A343: { name: 'Airbus A340-300', kgh: 6800, mtow: 276500, jet: true },
    B744: { name: 'Boeing 747-400', kgh: 11000, mtow: 396890, jet: true }
  };

  function parseHours(v) {
    if (v === undefined || v === null) return NaN;
    const s = String(v).trim();
    if (!s) return NaN;
    const m = s.match(/^(\d+):(\d{1,2})$/);
    if (m) return Number(m[1]) + Number(m[2]) / 60;
    const n = Number(s.replace(',', '.'));
    return Number.isFinite(n) ? n : NaN;
  }
  function parseNum(v) {
    if (v === undefined || v === null) return NaN;
    const s = String(v).trim().replace(/\s/g, '');
    if (!s) return NaN;
    const n = Number(s.replace(',', '.'));
    return Number.isFinite(n) ? n : NaN;
  }
  function parseDate(v) {
    const s = String(v || '').trim();
    let m = s.match(/^(\d{4})-(\d{2})-(\d{2})/);
    if (m) return { y: +m[1], mo: +m[2], d: +m[3], iso: `${m[1]}-${m[2]}-${m[3]}` };
    m = s.match(/^(\d{1,2})[\/.-](\d{1,2})[\/.-](\d{4})/); // day/month/year (European order)
    if (m) { const dd = m[1].padStart(2, '0'), mm = m[2].padStart(2, '0'); return { y: +m[3], mo: +mm, d: +dd, iso: `${m[3]}-${mm}-${dd}` }; }
    m = s.match(/^(\d{1,2})[ -]([A-Za-z]{3})[a-z]*[ -](\d{4})/); // 16 Dec 2026 (Leon)
    const MON = { jan: 1, feb: 2, mar: 3, apr: 4, may: 5, jun: 6, jul: 7, aug: 8, sep: 9, oct: 10, nov: 11, dec: 12 };
    if (m && MON[m[2].toLowerCase()]) { const dd = m[1].padStart(2, '0'), mo = MON[m[2].toLowerCase()], mm = String(mo).padStart(2, '0'); return { y: +m[3], mo, d: +dd, iso: `${m[3]}-${mm}-${dd}` }; }
    return null;
  }

  // Minimal CSV parser (quoted fields, comma or semicolon separator)
  // Column names seen in ops-platform exports, most specific first, so actual
  // (Journey Log) columns win over planned ones. Names are compared lower-case, letters and digits only.
  const ALIASES = {
    date: ['date', 'flightdate', 'departuredate', 'dateadepjlutc', 'datestdlogutc', 'dateadepplanutc', 'dateutc', 'dateadeputc', 'offblockdate', 'blockoffdate', 'atddate', 'atd', 'stddate', 'legdate', 'datelt', 'dateofflight', 'departuredateutc', 'datedeparture'],
    reg: ['registration', 'reg', 'tail', 'tailnumber', 'tailno', 'acreg', 'aircraftregistration', 'aircraftreg', 'registrationmark', 'aircraft'],
    type: ['type', 'actype', 'icaoaircrafttype', 'icaoacfttype', 'icaotype', 'aircrafttype', 'aircrafttypeicao', 'typedesignator', 'icaotypedesignator', 'model'],
    from: ['from', 'origin', 'adep', 'adepicaojl', 'adepicaolog', 'adepicaoactual', 'adepicaoplan', 'adepicao', 'departure', 'departureairport', 'departureicao', 'depicao', 'dep', 'depairport', 'fromicao', 'originicao', 'airportfrom'],
    to: ['to', 'destination', 'ades', 'adesicaojl', 'adesicaolog', 'adesicaoactual', 'adesicaoplan', 'adesicao', 'arrival', 'arrivalairport', 'arrivalicao', 'arricao', 'arrairport', 'toicao', 'destinationicao', 'airportto', 'arr'],
    block: ['blockhours', 'block', 'blocktime', 'blocktimejldec', 'blocktimejourneylogdecimal', 'blocktimeactual', 'actualblocktime', 'blocktimejl', 'blocktimeplandec', 'blockhrs', 'blocktimehours', 'blocktimedecimal', 'hours'],
    fuel: ['fuelkg', 'fuelusedkg', 'fuelusedjlkg', 'usedfuelkg', 'fuelburnkg', 'actualfuelburnkg', 'tripfuelkg', 'fuelconsumedkg', 'blockfuelusedkg', 'fuelburn', 'fuelused', 'burnkg', 'fuel'],
    excluded: ['excluded', 'exclude', 'exempt', 'euetsannexiexceptionsco2report', 'euetsexceptionsco2', 'euetsannexiexceptions', 'etsexception', 'etsexemption', 'flighttype']
  };
  const FIELD_LABELS = { date: 'Date', reg: 'Registration', type: 'Aircraft type (ICAO)', from: 'Departure airport (ICAO)', to: 'Arrival airport (ICAO)', block: 'Block hours', fuel: 'Fuel used, kg', excluded: 'ETS exception' };
  const norm = h => String(h).toLowerCase().replace(/[^a-z0-9]/g, '');

  function splitter(firstLine) {
    const sep = (firstLine.split(';').length > firstLine.split(',').length) ? ';' : (firstLine.split('\t').length > firstLine.split(',').length ? '\t' : ',');
    return line => {
      const out = []; let cur = '', q = false;
      for (let i = 0; i < line.length; i++) {
        const ch = line[i];
        if (q) { if (ch === '"' && line[i + 1] === '"') { cur += '"'; i++; } else if (ch === '"') q = false; else cur += ch; }
        else if (ch === '"') q = true;
        else if (ch === sep) { out.push(cur); cur = ''; }
        else cur += ch;
      }
      out.push(cur); return out.map(s => s.trim());
    };
  }
  function lines(text) { return String(text || '').replace(/^\uFEFF/, '').replace(/\r/g, '').split('\n').filter(l => l.trim() !== ''); }

  // Which columns of a file match which fields. mapping (optional) = {field: header text} chosen by the user.
  function detect(text, mapping) {
    const L = lines(text); if (!L.length) return { headers: [], col: {}, missing: ['date', 'from', 'to'] };
    const headers = splitter(L[0])(L[0]);
    const head = headers.map(norm);
    const used = new Set(), col = {};
    for (const f of ['from', 'to', 'date', 'reg', 'type', 'fuel', 'block', 'excluded']) {
      if (mapping && mapping[f] !== undefined) { col[f] = mapping[f] === '' ? -1 : headers.indexOf(mapping[f]); continue; }
      col[f] = -1;
      for (const n of ALIASES[f]) { const i = head.indexOf(n); if (i >= 0 && !used.has(i)) { col[f] = i; break; } }
      if (col[f] >= 0) used.add(col[f]);
    }
    const missing = ['date', 'from', 'to'].filter(f => col[f] < 0);
    if (col.fuel < 0 && col.block < 0) missing.push('fuel');
    return { headers, col, missing };
  }

  function parseCSV(text, mapping) {
    const L = lines(text); if (!L.length) return [];
    const split = splitter(L[0]), { col } = detect(text, mapping);
    return L.slice(1).map((line, i) => {
      const c = split(line);
      const g = k => (col[k] >= 0 ? (c[col[k]] || '') : '');
      return { row: i + 2, date: g('date'), reg: g('reg'), type: g('type'), from: g('from'), to: g('to'), block: g('block'), fuel: g('fuel'), excluded: g('excluded') };
    });
  }

  // Main calculation.
  // flights: array of {date, reg, type, from, to, block, fuel, excluded}
  // opts: { rates: {TYPE: kgh}, commercial: true|false }
  function calculate(flights, opts) {
    opts = opts || {};
    const rates = Object.assign({}, ...Object.keys(TYPES).map(k => ({ [k]: TYPES[k].kgh })), opts.rates || {});
    const detail = [], warnings = [];
    const years = {};
    const missingTypes = new Set();
    for (const f of flights) {
      const d = parseDate(f.date);
      const type = String(f.type || '').trim().toUpperCase();
      const info = TYPES[type];
      const sc = classify(f.from, f.to);
      const fuelKg = parseNum(f.fuel);
      const hours = parseHours(f.block);
      let fuel = NaN, method = '';
      if (Number.isFinite(fuelKg) && fuelKg > 0) { fuel = fuelKg; method = 'Actual fuel'; }
      else if (Number.isFinite(hours) && hours > 0 && Number.isFinite(rates[type])) { fuel = hours * rates[type]; method = 'Block time x rate'; }
      else if (!Number.isFinite(rates[type])) { missingTypes.add(type || '(blank)'); }
      const co2 = Number.isFinite(fuel) ? fuel / 1000 * EF_JET : NaN;
      const exText = String(f.excluded || '').trim();
      // Blank, 'no' or 'none' means a normal flight. Leon also flags flights outside the EEA, which the scope rules below already handle.
      const excludedFlag = exText !== '' && !/^(no|n|none|false|0|-|–|n\/a|na)$/i.test(exText) && !/outside|non-?eu|eea|efta/i.test(exText);
      const light = info ? info.mtow < 5700 : false;
      let status = 'ok';
      if (!d) status = 'bad date';
      else if (!sc.from.valid || !sc.to.valid) status = 'bad airport';
      else if (!Number.isFinite(co2)) status = 'no fuel';
      const counts = status === 'ok' && !excludedFlag && !light;
      const row = {
        row: f.row, date: d ? d.iso : String(f.date || ''), reg: f.reg, type, from: sc.from.code, to: sc.to.code,
        scope: sc.label, fullScope: sc.fullScope && counts, covered: sc.covered && counts,
        intraEEA: sc.intraEEA && counts, international: sc.international && counts,
        jet: info ? info.jet : null, fuelKg: fuel, co2, method,
        note: excludedFlag ? 'Excluded: ' + f.excluded : light ? 'Under 5,700 kg MTOW (outside ETS)' : status !== 'ok' ? status : ''
      };
      detail.push(row);
      if (!counts) continue;
      const Y = years[d.y] || (years[d.y] = {
        year: d.y, periods: [0, 0, 0], fullCO2: 0, coveredCO2: 0, intraCO2: 0, intlCO2: 0,
        fullFlights: 0, coveredFlights: 0, nonCO2Flights: 0, firstDate: d.iso, lastDate: d.iso, byAircraft: {}
      });
      if (d.iso < Y.firstDate) Y.firstDate = d.iso;
      if (d.iso > Y.lastDate) Y.lastDate = d.iso;
      if (row.fullScope) { Y.periods[Math.floor((d.mo - 1) / 4)]++; Y.fullCO2 += co2; Y.fullFlights++; }
      if (row.covered) { Y.coveredCO2 += co2; Y.coveredFlights++; }
      if (row.intraEEA) { Y.intraCO2 += co2; if (info && info.jet) Y.nonCO2Flights++; }
      if (row.international) Y.intlCO2 += co2;
      const ac = row.reg || '(no reg)';
      const A = Y.byAircraft[ac] || (Y.byAircraft[ac] = { reg: ac, type, flights: 0, fullCO2: 0 });
      if (row.fullScope) { A.flights++; A.fullCO2 += co2; }
    }
    if (missingTypes.size) warnings.push('No burn rate for type(s): ' + [...missingTypes].join(', ') + '. Add a rate or a fuel column for these flights.');
    const bad = detail.filter(r => r.note && !r.note.startsWith('Excluded') && !r.note.startsWith('Under')).length;
    if (bad) warnings.push(bad + ' flight(s) could not be used (check date, airport codes or fuel).');

    const results = Object.values(years).sort((a, b) => a.year - b.year).map(Y => assess(Y, opts.commercial !== false));
    return { detail, years: results, warnings };
  }

  function daysBetween(a, b) { return Math.round((Date.parse(b) - Date.parse(a)) / 864e5) + 1; }

  function assess(Y, commercial) {
    const span = daysBetween(Y.firstDate, Y.lastDate);
    const partial = span < 330;
    const short = span < 30;
    const factor = partial && !short ? 365 / span : 1;
    const full = Y.fullCO2 * factor, reduced = Y.coveredCO2 * factor, intl = Y.intlCO2 * factor;
    const m1 = Number(Y.firstDate.slice(5, 7)), m2 = Number(Y.lastDate.slice(5, 7));
    const observed = [0, 1, 2].filter(p => p >= Math.floor((m1 - 1) / 4) && p <= Math.floor((m2 - 1) / 4));
    const under243 = observed.every(p => Y.periods[p] < 243);
    const t = {};
    // Current rules (Annex I to Directive 2003/87/EC)
    if (commercial) {
      t.currentExempt = under243 || full < 10000;
      t.currentReason = under243 && full < 10000 ? 'fewer than 243 flights in every four-month period and under 10,000 t'
        : under243 ? 'fewer than 243 flights in every four-month period'
        : full < 10000 ? 'under 10,000 t CO2 a year' : '';
    } else {
      t.currentExempt = full < 1000;
      t.currentReason = full < 1000 ? 'non-commercial and under 1,000 t CO2 a year' : '';
    }
    // Commission proposal COM(2026) 616: one threshold of 1,000 t for all operators, no flight test
    t.proposedExempt = full < 1000;
    // Small emitter: under 243 flights per period for three consecutive periods, or under 25,000 t full scope
    t.smallEmitter = under243 || full < 25000;
    // Article 28a(4): report from the Small Emitters Tool populated by EUROCONTROL counts as verified
    t.simplified28a4 = full < 25000 || reduced < 3000;
    // CORSIA: over 10,000 t a year on international flights with aeroplanes over 5,700 kg
    t.corsia = intl > 10000;
    return Object.assign({}, Y, { span, partial, short, factor, fullAnnual: full, reducedAnnual: reduced, intlAnnual: intl, under243, observedPeriods: observed.length, tests: t, commercial });
  }

  const api = { airport, classify, calculate, parseCSV, detect, parseHours, TYPES, EF_JET, FIELD_LABELS };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.ETSCalc = api;
})(typeof window !== 'undefined' ? window : this);
