// "Email me this result": the email is written here from numbers and fixed choices only.
// Free text from the page never reaches the recipient, so the form cannot be used to send anyone else a message.
const { TO, EMAIL, clean, num, fmt, k, guard, shell, send, addContact } = require('./_lib');
const { lead } = require('./_store');
const STATUS = new Set(['covered', 'exempt', 'not covered']);
const st = v => (STATUS.has(v) ? v : null);

function compose(r) {
  const kind = r.kind;
  const t = num(r.t, 5e6), price = num(r.price, 1000) || 85;
  const tc = num(r.tc, 5e6) ?? t;   // tonnes with a surrender duty, when the page knows it
  if (t == null) return null;
  const lines = [];
  if (kind === 'air' || kind === 'air-quick') {
    const year = num(r.year, 2100), flights = num(r.flights, 1e6), today = st(r.today), prop = st(r.proposed);
    lines.push(`Estimated emissions: about ${fmt(t)} t CO2 a year${year ? ` (${year} flights)` : ''}${flights ? `, from ${fmt(flights)} flights` : ''}.`);
    if (today) lines.push(`Today: ${today}.`);
    if (prop) lines.push(`From 2029 under the 1,000 t proposal: ${prop}.`);
    if (prop === 'covered' || today === 'covered') lines.push(`Allowance cost: about €${k(tc * price)} a year at €${fmt(price)} a tonne (€${k(tc * 70)} to €${k(tc * 100)} at €70 to €100).`);
    if (kind === 'air-quick') lines.push('This is an estimate from aircraft types and block hours. Your flight log gives the real figure: https://carbonheading.com/aviation');
  } else if (kind === 'sea') {
    const today = st(r.today), prop = st(r.proposed);
    lines.push(`Estimated emissions in EU ETS scope: about ${fmt(t)} t CO2e a year.`);
    if (today) lines.push(`Today: ${today}.`);
    if (prop) lines.push(`Under the current proposals: ${prop}.`);
    if (prop === 'covered' || today === 'covered') lines.push(`Allowance cost: about €${k(tc * price)} a year at €${fmt(price)} a tonne (€${k(tc * 70)} to €${k(tc * 100)} at €70 to €100).`);
  } else return null;
  return lines;
}

module.exports = async (req, res) => {
  const b = guard(req, res); if (!b) return;
  const email = clean(b.email, 254);
  const lines = compose(b.r || {});
  if (!EMAIL.test(email) || !lines) return res.status(400).json({ ok: false });
  const alerts = b.alerts === true, follow = b.follow === true;
  const html = shell(`<h2 style="font-size:22px;margin:0 0 12px">Your EU ETS check</h2>${lines.map(l => `<p style="margin:0 0 8px">${l.replace(/(https:\/\/\S+)/g, '<a href="$1" style="color:#021932">$1</a>')}</p>`).join('')}
<p style="margin-top:20px">Want a second opinion on where you stand, or help getting ready? Reply to this email, or see <a href="https://carbonheading.com/services" style="color:#021932">our services</a>.</p>
<p style="font-size:13px;color:#5B6676">An estimate based on what you entered, not legal advice. The rules are still being negotiated.</p>`);
  try {
    const ok = await send({ to: [email], reply_to: TO, subject: 'Your EU ETS check result', html,
      text: ['Your EU ETS check', '', ...lines, '', 'Want a second opinion, or help getting ready? Reply to this email.', 'An estimate based on what you entered, not legal advice.', '', 'Carbon Heading · carbonheading.com'].join('\n') });
    if (!ok) return res.status(502).json({ ok: false });
    if (alerts) await addContact(email);
    await send({ to: [TO], reply_to: email, subject: `Result emailed: ${email}`,
      text: [`${email} emailed themselves a check result.`, `Rule-change alerts: ${alerts ? 'yes' : 'no'}. Happy to be contacted about it: ${follow ? 'yes' : 'no'}.`, '', ...lines].join('\n') }).catch(() => {});
    const r = b.r || {}, t = num(r.t, 5e6);
    await lead({ type: 'result', email, kind: String(r.src || r.kind || '').slice(0, 20), t: t == null ? null : Math.round(t), today: st(r.today), proposed: st(r.proposed), alerts, follow });
    return res.status(200).json({ ok: true });
  } catch (e) { return res.status(502).json({ ok: false }); }
};
