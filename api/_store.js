// Small Upstash Redis client over its REST API. Every call is best effort: if the store is not set up
// or is down, the forms and the site carry on as normal and nothing is recorded.
const URL_ = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL;
const TOKEN = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;
const KEEP_DAYS = 400;

const ready = () => !!(URL_ && TOKEN);

async function pipe(cmds) {
  if (!ready() || !cmds.length) return null;
  try {
    const r = await fetch(`${URL_}/pipeline`, { method: 'POST', headers: { Authorization: `Bearer ${TOKEN}`, 'Content-Type': 'application/json' }, body: JSON.stringify(cmds) });
    if (!r.ok) return null;
    return (await r.json()).map(x => x.result);
  } catch (e) { return null; }
}

// Days are counted in Malta time
const day = (d = new Date()) => new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Malta', year: 'numeric', month: '2-digit', day: '2-digit' }).format(d);

// Add 1 to one or more counters in today's hashes. counts: [[hashPrefix, field], ...]
function bump(counts) {
  const d = day(), cmds = [], keys = new Set();
  for (const [h, f] of counts) { const key = `${h}:${d}`; cmds.push(['HINCRBY', key, f, 1]); keys.add(key); }
  for (const key of keys) cmds.push(['EXPIRE', key, KEEP_DAYS * 86400]);
  return pipe(cmds);
}

// Keep a record of each enquiry, result email and sign-up for the dashboard (latest 1,000).
function lead(rec) {
  const type = rec.type;
  return pipe([
    ['LPUSH', 'leads', JSON.stringify({ ...rec, at: new Date().toISOString() })],
    ['LTRIM', 'leads', 0, 999],
    ['HINCRBY', `d:${day()}`, `lead:${type}`, 1],
    ['EXPIRE', `d:${day()}`, KEEP_DAYS * 86400]
  ]);
}

module.exports = { ready, pipe, day, bump, lead };
