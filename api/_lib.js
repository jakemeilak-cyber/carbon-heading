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

const shell = inner => `<div style="font:15px/1.6 -apple-system,Segoe UI,Arial,sans-serif;color:#021932;max-width:560px">${inner}<p style="font-size:13px;color:#5B6676;border-top:1px solid #DFE2E6;padding-top:12px;margin-top:24px">Carbon Heading · EU ETS readiness for aircraft and ship operators · <a href="https://carbonheading.com" style="color:#021932">carbonheading.com</a></p></div>`;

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

module.exports = { TO, EMAIL, clean, esc, num, fmt, k, guard, shell, send, addContact };
