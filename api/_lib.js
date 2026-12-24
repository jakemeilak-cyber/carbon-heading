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

// Branded email layout, December 2026 brand: emerald header, paper card, Sora headings, lime accents.
// Table-based and inline-styled so it renders the same in Gmail, Outlook and Apple Mail. Web fonts load where supported, with safe fallbacks.
const C = { ink: '#0B2B26', ink2: '#26413A', moss: '#123B34', hair: '#2E5A50', lime: '#DBE64C', fern: '#1F6B55', paper: '#F2F3EC', shoal: '#E6EADF',
            sage: '#9DB5AC', light: '#C9D6CF', slate: '#55675F', line: '#D8DED3', ok: '#1F6B55', bad: '#A3302A' };
const FONT = "Inter,-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif";
const HEAD = "Sora,'Helvetica Neue',Helvetica,Arial,sans-serif";
const SITE = 'https://carbonheading.com';
const btn = (href, label, ghost) => `<table role="presentation" cellpadding="0" cellspacing="0" style="display:inline-table;margin:0 8px 10px 0"><tr><td style="border-radius:3px;background:${ghost ? 'transparent' : C.ink};border:1px solid ${C.ink}"><a href="${href}" style="display:inline-block;padding:14px 24px;font:600 15px/1 ${FONT};color:${ghost ? C.ink : C.paper};text-decoration:none">${label}</a></td></tr></table>`;
const pill = (txt) => {
  const col = txt === 'covered' ? C.bad : txt === 'exempt' || txt === 'not covered' ? C.ok : C.slate;
  return `<span style="display:inline-block;padding:4px 10px;border-radius:3px;background:${col};color:#FFFFFF;font:600 13px/1.2 ${FONT};text-transform:capitalize">${txt}</span>`;
};
const rows = list => `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-collapse:collapse;margin:4px 0 6px;border-bottom:1px solid ${C.line}">${list.map(([a, b]) => `<tr><td style="padding:14px 16px 14px 0;border-top:1px solid ${C.line};font:500 13px/1.45 ${FONT};color:${C.slate};vertical-align:top;width:36%">${a}</td><td style="padding:14px 0;border-top:1px solid ${C.line};font:15px/1.5 ${FONT};color:${C.ink};vertical-align:top">${b}</td></tr>`).join('')}</table>`;
const p = (html, extra) => `<p style="margin:0 0 16px;font:15px/1.65 ${FONT};color:${C.ink2};${extra || ''}">${html}</p>`;
const h2 = html => `<h2 style="margin:28px 0 12px;font:400 19px/1.3 ${HEAD};color:${C.ink};letter-spacing:-0.2px">${html}</h2>`;
const small = html => `<p style="margin:14px 0 0;font:13px/1.6 ${FONT};color:${C.slate}">${html}</p>`;
const link = (href, label) => `<a href="${href}" style="color:${C.fern};text-decoration:underline">${label}</a>`;
// A dark callout block inside the card, for the one thing to do next.
const callout = (title, text, href, label) => `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:26px 0 6px;background:${C.ink};border-radius:3px"><tr><td style="padding:24px 26px">
<div style="font:300 21px/1.3 ${HEAD};color:${C.paper};letter-spacing:-0.3px">${title}</div>
<div style="margin:8px 0 18px;font:14px/1.6 ${FONT};color:${C.light}">${text}</div>
<table role="presentation" cellpadding="0" cellspacing="0"><tr><td style="border-radius:3px;background:${C.lime}"><a href="${href}" style="display:inline-block;padding:13px 22px;font:600 15px/1 ${FONT};color:${C.ink};text-decoration:none">${label}</a></td></tr></table>
</td></tr></table>`;
const FONTS = ['sora-latin-300-normal', 'sora-latin-400-normal', 'inter-latin-400-normal', 'inter-latin-500-normal', 'inter-latin-600-normal'].map(f => {
  const [fam, , w] = f.split('-'); return `@font-face{font-family:${fam === 'sora' ? 'Sora' : 'Inter'};font-weight:${w};font-style:normal;src:url(${SITE}/assets/fonts/${f}.woff2) format('woff2')}`;
}).join('');
// kicker: small lime label; title: Sora Light headline; hero: optional extra block on emerald (a big figure); body: the paper card.
function layout({ preheader = '', kicker = '', title, hero = '', body, internal = false }) {
  return `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light only"><meta name="supported-color-schemes" content="light"><title>${title || 'Carbon Heading'}</title>
<style>${FONTS}@media (max-width:620px){.px{padding-left:24px!important;padding-right:24px!important}.ttl{font-size:28px!important}.fig{font-size:52px!important}}</style></head>
<body style="margin:0;padding:0;background:${C.shoal};-webkit-text-size-adjust:100%">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;color:${C.shoal}">${preheader}&#8203;&#8199;&#8203;&#8199;&#8203;&#8199;&#8203;&#8199;&#8203;&#8199;&#8203;&#8199;</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:${C.shoal}"><tr><td align="center" style="padding:32px 12px 36px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px">
<tr><td style="background:${C.ink};border-radius:4px 4px 0 0">
 <table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
  <td class="px" style="padding:26px 40px 0"><a href="${SITE}" style="text-decoration:none"><img src="${SITE}/assets/email/logo-dark.png" width="166" height="30" alt="carbon heading" style="display:block;border:0;width:166px;height:30px"></a></td>
  <td width="40" valign="top" align="right" style="padding:0;width:40px"><img src="${SITE}/assets/email/corner.png" width="40" height="40" alt="" style="display:block;border:0;border-top-right-radius:4px"></td>
 </tr></table>
 <table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td class="px" style="padding:${title ? '34px 40px ' + (hero ? '10px' : '40px') : '20px 40px 26px'}">
  ${kicker ? `<div style="font:500 13px/1 ${FONT};color:${C.lime};margin:0 0 14px"><span style="display:inline-block;width:24px;height:1px;background:${C.lime};vertical-align:middle;margin-right:10px"></span>${kicker}</div>` : ''}
  ${title ? `<h1 class="ttl" style="margin:0;font:300 34px/1.12 ${HEAD};color:${C.paper};letter-spacing:-0.8px">${title}</h1>` : ''}
 </td></tr>${hero ? `<tr><td class="px" style="padding:0 40px 38px">${hero}</td></tr>` : ''}</table>
</td></tr>
<tr><td class="px" style="background:${C.paper};padding:36px 40px 34px;border-radius:0 0 4px 4px">
${body}
</td></tr>
<tr><td style="padding:26px 6px 0">
 <table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
  <td style="font:12px/1.7 ${FONT};color:${C.slate}">${internal ? 'Internal notification from carbonheading.com' : 'Carbon Heading · Independent EU ETS readiness for business aviation, yachts and smaller ships. Advisory only: you sign and submit everything.'}<br><a href="${SITE}" style="color:${C.slate};text-decoration:none">carbonheading.com</a> &nbsp;·&nbsp; <a href="mailto:hello@carbonheading.com" style="color:${C.slate};text-decoration:none">hello@carbonheading.com</a> &nbsp;·&nbsp; <a href="${SITE}/privacy" style="color:${C.slate};text-decoration:none">Privacy</a> &nbsp;·&nbsp; <a href="https://www.linkedin.com/company/carbon-heading" style="color:${C.slate};text-decoration:none">LinkedIn</a></td>
 </tr></table>
</td></tr>
</table></td></tr></table></body></html>`;
}
// Internal notifications: same frame, details first.
const shell = inner => layout({ title: '', internal: true, body: `<div style="font:15px/1.6 ${FONT};color:${C.ink}">${inner}</div>` });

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

module.exports = { TO, EMAIL, SITE, C, FONT, HEAD, clean, esc, num, fmt, k, guard, shell, layout, btn, pill, rows, p, h2, small, link, callout, send, addContact };
