// Anonymous usage counts from the site: page views (path and referring site) and calculator runs
// (which calculator and a coarse result band). No IP address, cookie, ID or calculator figures are stored.
const { bump } = require('./_store');
const ALLOWED = /^https:\/\/([a-z0-9-]+\.)*carbonheading\.com$/i;
const CALCS = new Set(['air-log', 'air-quick', 'sea-quick', 'sea-log', 'planner']);
const BANDS = new Set(['under-500', '500-1000', '1000-2500', '2500-10000', 'over-10000']);
const STATUS = new Set(['covered', 'exempt', 'not covered']);
const BOT = /bot|crawl|spider|slurp|preview|headless|lighthouse|facebookexternalhit|monitor/i;
const PATH = /^\/[a-z0-9\-\/]{0,90}$/;
const HOST = /^[a-z0-9.-]{3,80}$/;

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') return res.status(405).end();
  const origin = req.headers.origin;
  if (origin && !ALLOWED.test(origin)) return res.status(403).end();
  if (BOT.test(req.headers['user-agent'] || '')) return res.status(204).end();
  let b = req.body;
  if (typeof b === 'string') { try { b = JSON.parse(b); } catch (e) { b = {}; } }
  b = b || {};
  const page = PATH.test(b.page || '') ? b.page.replace(/\/$/, '') || '/' : null;
  if (!page || page.startsWith('/admin') || page.startsWith('/api')) return res.status(204).end();
  if (b.e === 'view') {
    const c = [['d', 'views'], ['p', page]];
    const ref = String(b.ref || '').toLowerCase().replace(/^www\./, '');
    c.push(['r', HOST.test(ref) ? ref : '(direct)']);
    await bump(c);
  } else if (b.e === 'calc' && CALCS.has(b.calc)) {
    const c = [['d', 'runs'], ['d', `calc:${b.calc}`], ['c', `page:${b.calc}:${page}`]];
    if (BANDS.has(b.band)) c.push(['c', `band:${b.calc}:${b.band}`]);
    if (STATUS.has(b.proposed)) c.push(['c', `proposed:${b.calc}:${b.proposed}`]);
    await bump(c);
  }
  return res.status(204).end();
};
