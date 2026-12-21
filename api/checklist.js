// Readiness checklist: emails the PDF link to the visitor, optionally signs them up for rule-change alerts, and tells Carbon Heading.
const { TO, EMAIL, SITE, clean, guard, layout, btn, p, small, link, send, addContact } = require('./_lib');
const { lead } = require('./_store');
const SECTORS = { aviation: 'aviation', marine: 'marine', both: 'aviation and marine' };
const PDF = 'https://carbonheading.com/downloads/eu-ets-2029-readiness-checklist.pdf';

function html(alerts) {
  return layout({ preheader: 'Twelve steps from your first threshold check to your first surrender of allowances.', title: 'Your 2029 readiness checklist',
    body: p('Twelve steps from your first threshold check to your first surrender of allowances, in the order they need doing. Two pages, ready to print for the board.')
      + `<div style="margin:18px 0 10px">${btn(PDF, 'Download the checklist (PDF)')}</div>`
      + p(`Prefer it dated for your own start year? The ${link(`${SITE}/readiness-planner`, 'readiness planner')} builds the same steps with your dates and your competent authority, and adds them to your calendar.`, 'margin-top:14px')
      + p(`Not sure whether you are over 1,000 t? Our ${link(`${SITE}/contact?service=check`, 'free threshold check')} confirms it from a year of flights or voyages.`)
      + (alerts ? small('We will also email you when the EU ETS rules change. Reply &ldquo;unsubscribe&rdquo; to stop at any time.') : '')
      + small('General information, not legal advice. Reply to this email with any question.') });
}

module.exports = async (req, res) => {
  const b = guard(req, res); if (!b) return;
  const email = clean(b.email, 254), sector = SECTORS[b.sector] ? b.sector : 'both', alerts = b.alerts === true;
  if (!EMAIL.test(email)) return res.status(400).json({ ok: false });
  try {
    const ok = await send({ to: [email], reply_to: TO, subject: 'Your EU ETS 2029 readiness checklist',
      text: `Here is your checklist: ${PDF}\n\nTwelve steps from your first threshold check to your first surrender of allowances, in the order they need doing.\n\nNot sure whether you are over 1,000 t? Our free threshold check confirms it from a year of flights or voyages: https://carbonheading.com/contact?service=check\n\n${alerts ? 'We will also email you when the EU ETS rules change. Reply "unsubscribe" to stop at any time.\n\n' : ''}Carbon Heading · carbonheading.com`,
      html: html(alerts) });
    if (!ok) return res.status(502).json({ ok: false });
    if (alerts) await addContact(email);
    await send({ to: [TO], reply_to: email, subject: `Checklist downloaded: ${email} (${sector})`,
      text: `${email} asked for the readiness checklist (${SECTORS[sector]}). Rule-change alerts: ${alerts ? 'yes' : 'no'}.` }).catch(() => {});
    await lead({ type: 'checklist', email, sector, alerts });
    return res.status(200).json({ ok: true });
  } catch (e) { return res.status(502).json({ ok: false }); }
};

module.exports.html = html;
