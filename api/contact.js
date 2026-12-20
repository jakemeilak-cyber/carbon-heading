// Contact form endpoint: emails each enquiry to Carbon Heading through Resend.
// Needs RESEND_API_KEY in the Vercel project's environment variables.
const TO = process.env.CONTACT_TO || 'hello@carbonheading.com';
const FROM = process.env.CONTACT_FROM || 'Carbon Heading website <hello@carbonheading.com>';
const ALLOWED = /^https:\/\/([a-z0-9-]+\.)*(carbonheading\.com|vercel\.app)$/i;

const clean = (v, max) => String(v == null ? '' : v).replace(/\r/g, '').slice(0, max).trim();
const esc = s => s.replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

module.exports = async (req, res) => {
  if (req.method !== 'POST') { res.setHeader('Allow', 'POST'); return res.status(405).json({ ok: false }); }
  const origin = req.headers.origin;
  if (origin && !ALLOWED.test(origin)) return res.status(403).json({ ok: false });

  let b = req.body;
  if (typeof b === 'string') { try { b = JSON.parse(b); } catch (e) { b = {}; } }
  b = b || {};
  if (clean(b.botcheck, 200)) return res.status(200).json({ ok: true });   // honeypot: bots fill it, people never see it

  const email = clean(b.email, 254), name = clean(b.name, 120), company = clean(b.company, 160);
  const message = clean(b.message, 8000);
  const subject = clean(b.subject, 200).replace(/\n/g, ' ') || `EU ETS enquiry: ${company}`;
  if (!name || !company || !message || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return res.status(400).json({ ok: false });
  if (!process.env.RESEND_API_KEY) return res.status(503).json({ ok: false });

  try {
    const r = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: { Authorization: `Bearer ${process.env.RESEND_API_KEY}`, 'Content-Type': 'application/json' },
      body: JSON.stringify({
        from: FROM, to: [TO], reply_to: email, subject,
        text: message + '\n\nSent from the contact form on carbonheading.com',
        html: `<div style="font:15px/1.6 -apple-system,Segoe UI,Arial,sans-serif;color:#021932;white-space:pre-wrap">${esc(message)}</div><p style="font:13px Arial,sans-serif;color:#5B6676">Sent from the contact form on carbonheading.com. Reply to this email to answer ${esc(name)} directly.</p>`
      })
    });
    if (!r.ok) return res.status(502).json({ ok: false });
    return res.status(200).json({ ok: true });
  } catch (e) {
    return res.status(502).json({ ok: false });
  }
};
