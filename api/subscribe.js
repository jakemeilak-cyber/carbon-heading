// Rule-change alerts sign-up: adds the address to the Resend audience, tells Carbon Heading, and confirms to the subscriber.
const { TO, EMAIL, SITE, C, FONT, HEAD, clean, guard, layout, btn, p, small, link, send, addContact } = require('./_lib');

function welcome(sector) {
  const item = (t, d) => `<td width="33%" valign="top" style="width:33%;padding:18px 14px 18px 0;border-top:2px solid ${C.fern}"><div style="font:400 17px/1.3 ${HEAD};color:${C.ink}">${t}</div><div style="margin-top:4px;font:13px/1.5 ${FONT};color:${C.slate}">${d}</div></td>`;
  return layout({ preheader: 'Only when something changes: a vote, a deal or a new deadline.', kicker: 'Rule-change alerts', title: 'You are signed up.',
    hero: `<div style="margin-top:14px;font:15px/1.6 ${FONT};color:${C.light}">We will email you when the EU ETS rules for ${SECTORS[sector]} change. Nothing else.</div>`,
    body: `<h2 style="margin:0 0 14px;font:400 19px/1.3 ${HEAD};color:${C.ink}">What you will hear about</h2>`
      + `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 24px"><tr>${item('A vote', 'Parliament or Council positions')}${item('A deal', 'The final text, and what it means for you')}${item('A deadline', 'A new date to plan around')}</tr></table>`
      + p('Where things stand today, with sources:')
      + `<div style="margin:4px 0 0">${btn(`${SITE}/updates`, 'Read the law updates')}${btn(`${SITE}/readiness-planner`, 'Build your plan', true)}</div>`
      + small('To stop at any time, reply to this email with &ldquo;unsubscribe&rdquo;.') });
}

const { lead } = require('./_store');
const SECTORS = { aviation: 'aviation', marine: 'marine', both: 'aviation and marine' };

module.exports = async (req, res) => {
  const b = guard(req, res); if (!b) return;
  const email = clean(b.email, 254), sector = SECTORS[b.sector] ? b.sector : 'both';
  if (!EMAIL.test(email) || b.consent !== true) return res.status(400).json({ ok: false });
  try {
    const added = await addContact(email);
    const told = await send({ to: [TO], reply_to: email, subject: `New alerts subscriber: ${email} (${sector})`,
      text: `${email} signed up for rule-change alerts (${SECTORS[sector]}).${added ? ' Added to the Resend audience.' : ' Not added to an audience: set RESEND_AUDIENCE_ID in Vercel, or add them by hand.'}` });
    if (!added && !told) return res.status(502).json({ ok: false });
    await send({ to: [email], reply_to: TO, subject: 'You will hear from us when the rules change',
      text: `Thank you for signing up. We will email you when the EU ETS rules for ${SECTORS[sector]} change: a vote, a deal or a new deadline. No more than that.\n\nTo stop at any time, reply to this email with "unsubscribe".\n\nCarbon Heading · carbonheading.com`,
      html: welcome(sector) }).catch(() => {});
    await lead({ type: 'alerts', email, sector });
    return res.status(200).json({ ok: true });
  } catch (e) { return res.status(502).json({ ok: false }); }
};

module.exports.welcome = welcome;
