// Readiness checklist: emails the PDF link to the visitor, optionally signs them up for rule-change alerts, and tells Carbon Heading.
const { TO, EMAIL, clean, guard, shell, send, addContact } = require('./_lib');
const { lead } = require('./_store');
const SECTORS = { aviation: 'aviation', marine: 'marine', both: 'aviation and marine' };
const PDF = 'https://carbonheading.com/downloads/eu-ets-2029-readiness-checklist.pdf';

module.exports = async (req, res) => {
  const b = guard(req, res); if (!b) return;
  const email = clean(b.email, 254), sector = SECTORS[b.sector] ? b.sector : 'both', alerts = b.alerts === true;
  if (!EMAIL.test(email)) return res.status(400).json({ ok: false });
  try {
    const ok = await send({ to: [email], reply_to: TO, subject: 'Your EU ETS 2029 readiness checklist',
      text: `Here is your checklist: ${PDF}\n\nTwelve steps from your first threshold check to your first surrender of allowances, in the order they need doing.\n\nNot sure whether you are over 1,000 t? Our free threshold check confirms it from a year of flights or voyages: https://carbonheading.com/contact?service=check\n\n${alerts ? 'We will also email you when the EU ETS rules change. Reply "unsubscribe" to stop at any time.\n\n' : ''}Carbon Heading · carbonheading.com`,
      html: shell(`<h2 style="font-size:22px;margin:0 0 12px">Your EU ETS 2029 readiness checklist</h2>
<p>Twelve steps from your first threshold check to your first surrender of allowances, in the order they need doing.</p>
<p style="margin:22px 0"><a href="${PDF}" style="background:#021932;color:#fff;padding:12px 18px;border-radius:6px;text-decoration:none;font-weight:600">Download the checklist (PDF)</a></p>
<p>Not sure whether you are over 1,000 t? Our <a href="https://carbonheading.com/contact?service=check" style="color:#021932">free threshold check</a> confirms it from a year of flights or voyages.</p>
${alerts ? '<p style="color:#5B6676">We will also email you when the EU ETS rules change. Reply &ldquo;unsubscribe&rdquo; to stop at any time.</p>' : ''}`) });
    if (!ok) return res.status(502).json({ ok: false });
    if (alerts) await addContact(email);
    await send({ to: [TO], reply_to: email, subject: `Checklist downloaded: ${email} (${sector})`,
      text: `${email} asked for the readiness checklist (${SECTORS[sector]}). Rule-change alerts: ${alerts ? 'yes' : 'no'}.` }).catch(() => {});
    await lead({ type: 'checklist', email, sector, alerts });
    return res.status(200).json({ ok: true });
  } catch (e) { return res.status(502).json({ ok: false }); }
};
