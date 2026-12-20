// Private numbers for the dashboard at /admin. Needs the DASHBOARD_TOKEN set in Vercel.
const crypto = require('crypto');
const { ready, pipe, day } = require('./_store');
const session = require('./_session');

const same = (a, b) => { const x = Buffer.from(String(a)), y = Buffer.from(String(b)); return x.length === y.length && crypto.timingSafeEqual(x, y); };
const obj = arr => { const o = {}; if (Array.isArray(arr)) for (let i = 0; i < arr.length; i += 2) o[arr[i]] = Number(arr[i + 1]) || 0; return o; };

async function audience() {
  const id = process.env.RESEND_AUDIENCE_ID, key = process.env.RESEND_API_KEY;
  if (!id || !key) return null;
  try {
    const r = await fetch(`https://api.resend.com/audiences/${encodeURIComponent(id)}/contacts`, { headers: { Authorization: `Bearer ${key}` } });
    if (!r.ok) return null;
    const list = (await r.json()).data || [];
    return { total: list.length, active: list.filter(c => !c.unsubscribed).length };
  } catch (e) { return null; }
}

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('X-Robots-Tag', 'noindex');
  if (req.method !== 'GET') return res.status(405).end();
  const who = session.user(req);
  const want = process.env.DASHBOARD_TOKEN;
  if (!who && !session.ready() && (!want || want.length < 12)) return res.status(503).json({ ok: false, error: 'Set up GitHub sign-in or DASHBOARD_TOKEN in Vercel, then redeploy.' });
  if (!ready()) return res.status(503).json({ ok: false, error: 'Connect Upstash Redis to the project in Vercel, then redeploy.' });
  // Slow down password guessing: 20 wrong tries per 15 minutes per address. The address is held only for that window.
  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
  const rl = `rl:${crypto.createHash('sha256').update(ip).digest('hex').slice(0, 16)}`;
  const auth = String(req.headers.authorization || '').replace(/^Bearer\s+/i, '');
  if (!who && !(want && want.length >= 12 && same(auth, want))) {
    const r = auth ? await pipe([['INCR', rl], ['EXPIRE', rl, 900]]) : null;
    return res.status(r && r[0] > 20 ? 429 : 401).json({ ok: false, github: session.ready() });
  }
  const n = Math.min(Math.max(parseInt(req.query.days, 10) || 90, 7), 400);
  const days = []; const now = Date.now();
  for (let i = n - 1; i >= 0; i--) days.push(day(new Date(now - i * 86400000)));
  const cmds = [];
  for (const d of days) cmds.push(['HGETALL', `d:${d}`], ['HGETALL', `p:${d}`], ['HGETALL', `r:${d}`], ['HGETALL', `c:${d}`]);
  cmds.push(['LRANGE', 'leads', 0, 999]);
  const [out, subs] = await Promise.all([pipe(cmds), audience()]);
  if (!out) return res.status(502).json({ ok: false, error: 'Could not reach the store.' });
  const series = days.map((d, i) => ({ day: d, ...obj(out[i * 4]), pages: obj(out[i * 4 + 1]), refs: obj(out[i * 4 + 2]), calc: obj(out[i * 4 + 3]) }));
  const leads = (out[out.length - 1] || []).map(s => { try { return JSON.parse(s); } catch (e) { return null; } }).filter(Boolean);
  return res.status(200).json({ ok: true, generated: new Date().toISOString(), user: who, days: series, leads, audience: subs });
};
