// Dashboard sign-in with GitHub: a signed, HttpOnly session cookie for the site owner only. Visitors never get a cookie.
const crypto = require('crypto');
const COOKIE = 'ch_admin', STATE = 'ch_oauth_state', DAYS = 7;
const env = k => String(process.env[k] || '').trim();
const secret = () => env('SESSION_SECRET') || env('GITHUB_CLIENT_SECRET');
const allowed = () => String(process.env.DASHBOARD_GITHUB_USERS || '').toLowerCase().split(/[\s,]+/).filter(Boolean);
const ready = () => !!(env('GITHUB_CLIENT_ID') && env('GITHUB_CLIENT_SECRET') && allowed().length);
const sign = v => crypto.createHmac('sha256', secret()).update(v).digest('base64url');
const same = (a, b) => { const x = Buffer.from(String(a)), y = Buffer.from(String(b)); return x.length === y.length && crypto.timingSafeEqual(x, y); };

function cookies(req) {
  const o = {};
  for (const part of String(req.headers.cookie || '').split(';')) { const i = part.indexOf('='); if (i > 0) o[part.slice(0, i).trim()] = decodeURIComponent(part.slice(i + 1).trim()); }
  return o;
}
const set = (name, value, maxAge) => `${name}=${encodeURIComponent(value)}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${maxAge}`;

function issue(login) {
  const exp = Math.floor(Date.now() / 1000) + DAYS * 86400, body = `${login}.${exp}`;
  return set(COOKIE, `${body}.${sign(body)}`, DAYS * 86400);
}
// Returns the signed-in GitHub login, or null
function user(req) {
  if (!secret()) return null;
  const v = cookies(req)[COOKIE]; if (!v) return null;
  const [login, exp, mac] = v.split('.');
  if (!login || !exp || !mac || !same(mac, sign(`${login}.${exp}`))) return null;
  if (Number(exp) < Date.now() / 1000) return null;
  return allowed().includes(login.toLowerCase()) ? login : null;
}
const clear = () => [set(COOKIE, '', 0), set(STATE, '', 0)];

module.exports = { env, COOKIE, STATE, ready, allowed, cookies, set, issue, user, clear, same };
