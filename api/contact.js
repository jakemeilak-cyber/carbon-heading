// Contact form: emails each enquiry to Carbon Heading, then sends the visitor a short confirmation.
const { TO, EMAIL, SITE, C, FONT, HEAD, clean, esc, guard, layout, btn, rows, p, small, link, send } = require('./_lib');

const step = (n, title, text) => `<tr><td width="44" valign="top" style="width:44px;padding:16px 0;border-top:1px solid ${C.line}"><div style="font:300 22px/1 ${HEAD};color:${C.fern}">0${n}</div></td><td valign="top" style="padding:16px 0;border-top:1px solid ${C.line}"><div style="font:600 15px/1.4 ${FONT};color:${C.ink}">${title}</div><div style="margin-top:3px;font:14px/1.6 ${FONT};color:${C.ink2}">${text}</div></td></tr>`;
// The confirmation carries no text from the form apart from the first name, so it cannot be used to send messages to others.
function confirmation(first) {
  return layout({ preheader: 'We will reply within two working days.', kicker: 'Enquiry received', title: `Thank you, ${first}.`,
    hero: `<div style="margin-top:14px;font:15px/1.6 ${FONT};color:${C.light}">We have your message. Here is what happens next.</div>`,
    body: `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-collapse:collapse;border-bottom:1px solid ${C.line};margin:0 0 26px">`
      + step(1, 'We read it properly', 'An adviser looks at your operation, not a ticket queue.')
      + step(2, 'You hear back within two working days', 'With an answer, or a fixed quote if you need one.')
      + step(3, 'You decide', 'No obligation. Everything stays advisory: your company signs and submits every plan and report.')
      + `</table>`
      + p('Have a year of flights or voyages to hand? Run the full check while you wait. It reads your data in the browser and uploads nothing.')
      + `<div style="margin:6px 0 0">${btn(`${SITE}/aviation`, 'Aviation check')}${btn(`${SITE}/marine`, 'Marine check', true)}</div>`
      + small('Reply to this email to add anything to your enquiry.') });
}
// Internal: the enquiry itself, laid out for a quick read and a direct reply.
function enquiry({ name, company, email, subject, message }) {
  return layout({ internal: true, kicker: 'New enquiry', title: esc(company),
    hero: `<div style="margin-top:14px;font:15px/1.6 ${FONT};color:${C.light}">${esc(name)} · <a href="mailto:${esc(email)}" style="color:${C.lime};text-decoration:none">${esc(email)}</a></div>`,
    body: rows([['Subject', esc(subject)], ['From', `${esc(name)}, ${esc(company)}`], ['Email', esc(email)]])
      + `<div style="margin:22px 0 0;padding:20px 22px;background:#FFFFFF;border:1px solid ${C.line};border-radius:3px;font:15px/1.65 ${FONT};color:${C.ink};white-space:pre-wrap">${esc(message)}</div>`
      + small(`Reply to this email to answer ${esc(name)} directly.`) });
}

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
      html: enquiry({ name, company, email, subject, message })
    });
    if (!ok) return res.status(502).json({ ok: false });
    const first = esc(name.split(/\s+/)[0]);
    await send({
      to: [email], reply_to: TO, subject: 'We have your enquiry',
      text: `Hello ${name.split(/\s+/)[0]},\n\nThank you for getting in touch. We have your enquiry and will reply within two working days.\n\nIf you have a year of flights or voyages to hand, you can run the full check while you wait: https://carbonheading.com/aviation or https://carbonheading.com/marine\n\nCarbon Heading`,
      html: confirmation(first)
    }).catch(() => {});
    await lead({ type: 'contact', email, name, company, subject });
    return res.status(200).json({ ok: true });
  } catch (e) { return res.status(502).json({ ok: false }); }
};

module.exports.confirmation = confirmation; module.exports.enquiry = enquiry;
