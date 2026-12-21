// Shared helpers for the form endpoints. Files starting with _ are not routes on Vercel.
const TO = process.env.CONTACT_TO || 'hello@carbonheading.com';
const FROM = process.env.CONTACT_FROM || 'Carbon Heading <hello@carbonheading.com>';
const ALLOWED = /^https:\/\/([a-z0-9-]+\.)*(carbonheading\.com|vercel\.app)$/i;
const EMAIL = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;

const clean = (v, max) => String(v == null ? '' : v).replace(/\r/g, '').slice(0, max).trim();
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const num = (v, max) => { const n = Number(v); return Number.isFinite(n) && n >= 0 && n <= max ? n : null; };
const fmt = n => Math.round(n).toLocaleString('en-GB');
const k = n => fmt(Math.round(n / 1000) * 1000);

function body(req) {
  let b = req.body;
  if (typeof b === 'string') { try { b = JSON.parse(b); } catch (e) { b = {}; } }
  return b || {};
}

// Common checks: POST only, our own pages only, bots dropped quietly. Returns the body, or null when a reply was sent.
function guard(req, res) {
  if (req.method !== 'POST') { res.setHeader('Allow', 'POST'); res.status(405).json({ ok: false }); return null; }
  const origin = req.headers.origin;
  if (origin && !ALLOWED.test(origin)) { res.status(403).json({ ok: false }); return null; }
  const b = body(req);
  if (clean(b.botcheck, 200)) { res.status(200).json({ ok: true }); return null; }
  if (!process.env.RESEND_API_KEY) { res.status(503).json({ ok: false }); return null; }
  return b;
}

// Branded email layout: table-based and inline-styled so it renders the same in Gmail, Outlook and Apple Mail.
const C = { ink: '#021932', slate: '#5B6676', line: '#DFE2E6', paper: '#F6F6F7', mist: '#E9EDF1', ok: '#157347', bad: '#B42318' };
const FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Helvetica,Arial,sans-serif";
const SITE = 'https://carbonheading.com';
const btn = (href, label, ghost) => `<table role="presentation" cellpadding="0" cellspacing="0" style="display:inline-table;margin:0 8px 8px 0"><tr><td style="border-radius:4px;background:${ghost ? '#FFFFFF' : C.ink};border:1px solid ${C.ink}"><a href="${href}" style="display:inline-block;padding:13px 22px;font:600 15px ${FONT};color:${ghost ? C.ink : '#FFFFFF'};text-decoration:none">${label}</a></td></tr></table>`;
const pill = (txt) => {
  const col = txt === 'covered' ? C.bad : txt === 'exempt' || txt === 'not covered' ? C.ok : C.slate;
  return `<span style="display:inline-block;padding:3px 10px;border-radius:999px;background:${col};color:#FFFFFF;font:600 13px ${FONT};text-transform:capitalize">${txt}</span>`;
};
const rows = list => `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-collapse:collapse;margin:8px 0 4px">${list.map(([a, b]) => `<tr><td style="padding:12px 16px 12px 0;border-top:1px solid ${C.line};font:600 14px ${FONT};color:${C.slate};vertical-align:top;width:38%">${a}</td><td style="padding:12px 0;border-top:1px solid ${C.line};font:15px/1.5 ${FONT};color:${C.ink};vertical-align:top">${b}</td></tr>`).join('')}</table>`;
const p = (html, extra) => `<p style="margin:0 0 14px;font:15px/1.6 ${FONT};color:${C.ink};${extra || ''}">${html}</p>`;
const small = html => `<p style="margin:18px 0 0;font:13px/1.55 ${FONT};color:${C.slate}">${html}</p>`;
const link = (href, label) => `<a href="${href}" style="color:${C.ink};text-decoration:underline">${label}</a>`;
function layout({ preheader = '', title, body }) {
  return `<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><title>${title}</title></head>
<body style="margin:0;padding:0;background:${C.paper}">
<div style="display:none;max-height:0;overflow:hidden;opacity:0">${preheader}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:${C.paper}"><tr><td align="center" style="padding:28px 14px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px">
<tr><td style="padding:0 4px 18px"><a href="${SITE}" style="text-decoration:none;color:${C.ink}"><img src="${SITE}/assets/icon-96.png" width="32" height="32" alt="" style="vertical-align:middle;border:0;border-radius:6px"> <span style="font:700 18px ${FONT};color:${C.ink};letter-spacing:-0.3px;vertical-align:middle;margin-left:8px">Carbon Heading</span></a></td></tr>
<tr><td style="background:#FFFFFF;border:1px solid ${C.line};border-top:4px solid ${C.ink};border-radius:6px;padding:34px 32px 30px">
<h1 style="margin:0 0 16px;font:700 26px/1.2 ${FONT};color:${C.ink};letter-spacing:-0.4px">${title}</h1>
${body}
</td></tr>
<tr><td style="padding:20px 4px 0;font:12px/1.6 ${FONT};color:${C.slate}">Carbon Heading: independent EU ETS readiness for business aviation, yachts and smaller ships. Advisory only: you sign and submit everything.<br><a href="${SITE}" style="color:${C.slate}">carbonheading.com</a> &nbsp;|&nbsp; <a href="mailto:hello@carbonheading.com" style="color:${C.slate}">hello@carbonheading.com</a> &nbsp;|&nbsp; <a href="${SITE}/privacy" style="color:${C.slate}">Privacy</a></td></tr>
</table></td></tr></table></body></html>`;
}
// Older plain wrapper, kept for internal notifications.
const shell = inner => layout({ title: '', body: `<div style="font:15px/1.6 ${FONT};color:${C.ink}">${inner}</div>` });

async function send(msg) {
  const r = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { Authorization: `Bearer ${process.env.RESEND_API_KEY}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ from: FROM, ...msg })
  });
  return r.ok;
}

// Add a subscriber to a Resend audience when RESEND_AUDIENCE_ID is set. Never throws.
async function addContact(email) {
  const id = process.env.RESEND_AUDIENCE_ID;
  if (!id) return false;
  try {
    const r = await fetch(`https://api.resend.com/audiences/${encodeURIComponent(id)}/contacts`, {
      method: 'POST',
      headers: { Authorization: `Bearer ${process.env.RESEND_API_KEY}`, 'Content-Type': 'application/json' },
      body: JSON.stringify({ email, unsubscribed: false })
    });
    return r.ok;
  } catch (e) { return false; }
}

module.exports = { TO, EMAIL, SITE, clean, esc, num, fmt, k, guard, shell, layout, btn, pill, rows, p, small, link, send, addContact };
