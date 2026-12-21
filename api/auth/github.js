// Step 1: send the owner to GitHub to sign in.
const crypto = require('crypto');
const { env, STATE, ready, set } = require('../_session');
module.exports = (req, res) => {
  if (!ready()) { res.statusCode = 302; res.setHeader('Location', '/admin?signin=setup'); return res.end(); }
  const state = crypto.randomBytes(24).toString('base64url');
  const u = new URL('https://github.com/login/oauth/authorize');
  u.searchParams.set('client_id', env('GITHUB_CLIENT_ID'));
  u.searchParams.set('redirect_uri', `https://${req.headers.host}/api/auth/callback`);
  u.searchParams.set('state', state);
  u.searchParams.set('allow_signup', 'false');
  res.setHeader('Set-Cookie', set(STATE, state, 600));
  res.setHeader('Cache-Control', 'no-store');
  res.statusCode = 302; res.setHeader('Location', u.toString()); res.end();
};
