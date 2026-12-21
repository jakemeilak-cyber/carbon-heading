// Rule-change alerts sign-up: adds the address to the Resend audience, tells Carbon Heading, and confirms to the subscriber.
const { TO, EMAIL, SITE, clean, guard, layout, p, small, link, send, addContact } = require('./_lib');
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
      html: layout({ preheader: 'Only when something changes: a vote, a deal or a new deadline.', title: 'You are signed up for rule-change alerts',
        body: p(`We will email you when the EU ETS rules for ${SECTORS[sector]} change: a vote, a deal or a new deadline. No more than that.`)
          + p(`Meanwhile, the ${link(`${SITE}/updates`, 'law updates page')} shows where things stand today.`)
          + small('To stop at any time, reply to this email with &ldquo;unsubscribe&rdquo;.') }) }).catch(() => {});
    await lead({ type: 'alerts', email, sector });
    return res.status(200).json({ ok: true });
  } catch (e) { return res.status(502).json({ ok: false }); }
};
