// "Email me this result": the email is written here from numbers and fixed choices only.
// Free text from the page never reaches the recipient, so the form cannot be used to send anyone else a message.
const { TO, EMAIL, SITE, C, FONT, HEAD, clean, num, fmt, k, guard, layout, btn, pill, rows, p, h2, small, link, callout, send, addContact } = require('./_lib');
const { lead } = require('./_store');
const STATUS = new Set(['covered', 'exempt', 'not covered']);
const st = v => (STATUS.has(v) ? v : null);

function compose(r) {
  const kind = r.kind;
  const t = num(r.t, 5e6), price = num(r.price, 1000) || 85;
  const tc = num(r.tc, 5e6) ?? t;   // tonnes with a surrender duty, when the page knows it
  if (t == null || !['air', 'air-quick', 'sea'].includes(kind)) return null;
  const air = kind !== 'sea', today = st(r.today), prop = st(r.proposed);
  const year = air ? num(r.year, 2100) : null, flights = air ? num(r.flights, 1e6) : null;
  const covered = prop === 'covered' || today === 'covered';
  const cost = covered ? `about €${k(tc * price)} a year at €${fmt(price)} a tonne (€${k(tc * 70)} to €${k(tc * 100)} at €70 to €100)` : null;
  const basis = air ? (kind === 'air-quick' ? 'Aircraft types and yearly block hours' : `Your flight log${year ? `, ${year}` : ''}${flights ? `, ${fmt(flights)} flights` : ''}`) : 'Your fuel or voyage data';
  const unit = air ? 't CO2 a year' : 't CO2e a year in EU ETS scope';
  const lines = [`Estimated emissions: about ${fmt(t)} ${unit}.`, `Based on: ${basis}.`];
  if (today) lines.push(`Today: ${today}.`);
  if (prop) lines.push(`${air ? 'From 2029 under the 1,000 t proposal' : 'Under the current proposals'}: ${prop}.`);
  if (cost) lines.push(`Allowance cost: ${cost}.`);
  if (kind === 'air-quick') lines.push(`This is an estimate. Your flight log gives the real figure: ${SITE}/aviation`);
  return { air, quick: kind === 'air-quick', t, unit, today, prop, covered, cost, basis, lines };
}

function html(c) {
  const list = [['Based on', c.basis]];
  if (c.today) list.push(['Today', pill(c.today)]);
  if (c.prop) list.push([c.air ? 'From 2029, as proposed' : 'Under the proposals', pill(c.prop)]);
  if (c.cost) list.push(['Allowance cost', c.cost.replace(/^about /, 'About ')]);
  const title = c.covered ? 'You look to be in scope.' : 'You look to be under the line, for now.';
  const hero = `<table role="presentation" cellpadding="0" cellspacing="0" style="margin-top:22px;border-top:1px solid ${C.hair}"><tr><td style="padding-top:22px">
<div class="fig" style="font:300 64px/1 ${HEAD};color:${C.lime};letter-spacing:-2px">${fmt(c.t)}</div>
<div style="margin-top:10px;font:14px/1.4 ${FONT};color:${C.sage}">${c.unit}, estimated</div></td></tr></table>`;
  const next = c.covered
    ? callout('Have us confirm it, free', 'Monitoring plans need approval before the first monitoring year, so the work starts well before 2029. Send us a year of flights or voyages and we confirm your number, with a one-page note for your accountable manager or owner.', `${SITE}/contact?service=check`, 'Book a free threshold check')
    : callout('Confirm the margin once, free', 'Your position moves with your fleet and flying. Send us a full year of data and we confirm where you stand, with a one-page note for your records.', `${SITE}/contact?service=check`, 'Book a free threshold check');
  return layout({
    preheader: `About ${fmt(c.t)} ${c.unit}${c.prop ? `: ${c.prop} under the proposal` : ''}.`,
    kicker: 'Your EU ETS check', title, hero,
    body: `${h2('Your result')}${rows(list)}
${next}
<div style="margin:22px 0 0">${btn(`${SITE}/readiness-planner`, 'Build your readiness plan', true)}</div>
${c.quick ? small(`This is an estimate from aircraft types and block hours. ${link(`${SITE}/aviation`, 'Load a year of flights')} for the real figure.`) : ''}
${small('An estimate based on what you entered, not legal advice. The rules are proposals and can still change. Reply to this email with any question.')}`
  }).replace(h2('Your result'), h2('Your result').replace('margin:28px', 'margin:0'));
}

module.exports = async (req, res) => {
  const b = guard(req, res); if (!b) return;
  const email = clean(b.email, 254);
  const c = compose(b.r || {});
  if (!EMAIL.test(email) || !c) return res.status(400).json({ ok: false });
  const lines = c.lines;
  const alerts = b.alerts === true, follow = b.follow === true;
  try {
    const ok = await send({ to: [email], reply_to: TO, subject: 'Your EU ETS check result', html: html(c),
      text: ['Your EU ETS check', '', ...lines, '', `Book a free threshold check: ${SITE}/contact?service=check`, `Build your readiness plan: ${SITE}/readiness-planner`, '', 'Reply to this email with any question.', 'An estimate based on what you entered, not legal advice.', '', 'Carbon Heading · carbonheading.com'].join('\n') });
    if (!ok) return res.status(502).json({ ok: false });
    if (alerts) await addContact(email);
    await send({ to: [TO], reply_to: email, subject: `Result emailed: ${email}`,
      text: [`${email} emailed themselves a check result.`, `Rule-change alerts: ${alerts ? 'yes' : 'no'}. Happy to be contacted about it: ${follow ? 'yes' : 'no'}.`, '', ...lines].join('\n') }).catch(() => {});
    const r = b.r || {}, t = num(r.t, 5e6);
    await lead({ type: 'result', email, kind: String(r.src || r.kind || '').slice(0, 20), t: t == null ? null : Math.round(t), today: st(r.today), proposed: st(r.proposed), alerts, follow });
    return res.status(200).json({ ok: true });
  } catch (e) { return res.status(502).json({ ok: false }); }
};

module.exports.compose = compose; module.exports.html = html;
