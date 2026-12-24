// Readiness checklist: emails the PDF link to the visitor, optionally signs them up for rule-change alerts, and tells Carbon Heading.
const { TO, EMAIL, SITE, C, FONT, HEAD, clean, guard, layout, btn, p, small, link, callout, send, addContact } = require('./_lib');
const { lead } = require('./_store');
const SECTORS = { aviation: 'aviation', marine: 'marine', both: 'aviation and marine' };
const PDF = 'https://carbonheading.com/downloads/eu-ets-2029-readiness-checklist.pdf';

function html(alerts) {
  const doc = `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 8px"><tr>
<td width="150" valign="top" style="width:150px;padding:0 24px 0 0"><a href="${PDF}"><img src="${SITE}/assets/checklist-thumb.png?v=2" width="150" height="212" alt="First page of the checklist" style="display:block;border:1px solid ${C.line};width:150px;height:212px"></a></td>
<td valign="top">
 <div style="font:500 12.5px ${FONT};color:${C.fern}">PDF · 2 pages · A4</div>
 <div style="margin:6px 0 10px;font:400 20px/1.3 ${HEAD};color:${C.ink};letter-spacing:-0.2px">Twelve steps, in the order they need doing</div>
 <div style="margin:0 0 18px;font:14px/1.6 ${FONT};color:${C.ink2}">From your first threshold check to your first surrender of allowances. Ready to print for the board.</div>
 ${btn(PDF, 'Download the checklist')}
</td></tr></table>`;
  return layout({ preheader: 'Twelve steps from your first threshold check to your first surrender of allowances.',
    kicker: 'Readiness checklist', title: 'Your 2029 readiness checklist',
    body: doc
      + `<div style="height:1px;background:${C.line};margin:22px 0 22px;font-size:0;line-height:0">&nbsp;</div>`
      + p(`<strong style="color:${C.ink}">Prefer it dated for your own start year?</strong> The ${link(`${SITE}/readiness-planner`, 'readiness planner')} builds the same steps with your dates and your competent authority, and adds them to your calendar.`)
      + callout('Not sure whether you are over 1,000 t?', 'Our free threshold check confirms it from a year of flights or voyages, with a one-page note for your accountable manager or owner.', `${SITE}/contact?service=check`, 'Book a free threshold check')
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
