const { clear } = require('../_session');
module.exports = (req, res) => { res.setHeader('Set-Cookie', clear()); res.setHeader('Cache-Control', 'no-store'); res.statusCode = 302; res.setHeader('Location', '/admin'); res.end(); };
