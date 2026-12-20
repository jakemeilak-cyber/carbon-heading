// Step 2: GitHub sends the owner back here. Check who they are and, if they are on the list, sign them in.
const { STATE, ready, allowed, cookies, issue, set, same } = require('../_session');
const back = (res, q, cookie) => {
  res.setHeader('Set-Cookie', [set(STATE, '', 0), ...(cookie ? [cookie] : [])]);
  res.setHeader('Cache-Control', 'no-store');
  res.statusCode = 302; res.setHeader('Location', `/admin${q ? '?signin=' + q : ''}`); res.end();
};
module.exports = async (req, res) => {
  if (!ready()) return back(res, 'setup');
  const q = new URL(req.url, 'https://x').searchParams;
  const code = q.get('code'), state = q.get('state'), want = cookies(req)[STATE];
  if (!code || !state || !want || !same(state, want)) return back(res, 'failed');
  try {
    const t = await fetch('https://github.com/login/oauth/access_token', {
      method: 'POST', headers: { Accept: 'application/json', 'Content-Type': 'application/json' },
      body: JSON.stringify({ client_id: process.env.GITHUB_CLIENT_ID, client_secret: process.env.GITHUB_CLIENT_SECRET, code, redirect_uri: `https://${req.headers.host}/api/auth/callback` })
    }).then(r => r.json());
    if (!t.access_token) return back(res, 'failed');
    const u = await fetch('https://api.github.com/user', { headers: { Authorization: `Bearer ${t.access_token}`, Accept: 'application/vnd.github+json', 'User-Agent': 'carbonheading-dashboard' } }).then(r => r.json());
    // The GitHub token is used once to read the username and then thrown away.
    const login = String(u.login || '');
    if (!login || !allowed().includes(login.toLowerCase())) return back(res, 'denied');
    return back(res, '', issue(login));
  } catch (e) { return back(res, 'failed'); }
};
