// Contact form: emails each enquiry to Carbon Heading, then sends the visitor a short confirmation.
const { TO, EMAIL, SITE, clean, esc, guard, shell, layout, btn, p, small, link, send } = require('./_lib');
const { lead } = require('./_store');

module.exports = async (req, res) => {
  const b = guard(req, res); if (!b) return;
  const email = clean(b.email, 254), name = clean(b.name, 120), company = clean(b.company, 160);
  const message = clean(b.message, 8000);
  const subject = clean(b.subject, 200).replace(/\n/g, ' ') || `EU ETS enquiry: ${company}`;
  if (!name || !company || !message || !EMAIL.test(email)) return res.status(400).json({ ok: false });
  try {
    const ok = await send({
      to: [TO], reply_to: email, subject,
      text: message + '\n\nSent from the contact form on carbonheading.com',
      html: shell(`<div style="white-space:pre-wrap">${esc(message)}</div><p style="color:#5B6676">Reply to this email to answer ${esc(name)} directly.</p>`)
    });
    if (!ok) return res.status(502).json({ ok: false });
    // The confirmation carries no text from the form apart from the first name, so it cannot be used to send messages to others.
    const first = esc(name.split(/\s+/)[0]);
    await send({
      to: [email], reply_to: TO, subject: 'We have your enquiry',
      text: `Hello ${name.split(/\s+/)[0]},\n\nThank you for getting in touch. We have your enquiry and will reply within two working days.\n\nIf you have a year of flights or voyages to hand, you can run the full check while you wait: https://carbonheading.com/aviation or https://carbonheading.com/marine\n\nCarbon Heading`,
      html: layout({ preheader: 'We will reply within two working days.', title: `Thank you, ${first}`,
        body: p('We have your enquiry and will reply within two working days, with a fixed quote if you need one.')
          + p('If you have a year of flights or voyages to hand, you can run the full check while you wait:')
          + `<div style="margin:8px 0 4px">${btn(`${SITE}/aviation`, 'Aviation check')}${btn(`${SITE}/marine`, 'Marine check', true)}</div>`
          + small('Carbon Heading is advisory only: your company signs and submits every plan and report.') })
    }).catch(() => {});
    await lead({ type: 'contact', email, name, company, subject });
    return res.status(200).json({ ok: true });
  } catch (e) { return res.status(502).json({ ok: false }); }
};
