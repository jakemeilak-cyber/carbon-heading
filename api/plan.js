// "Email me my plan" from the readiness planner. The email is built here from fixed choices only; no text from the page reaches it.
const { TO, EMAIL, SITE, clean, guard, layout, btn, p, small, link, send, addContact } = require('./_lib');
const { lead } = require('./_store');
const S = { air: 'aircraft operator', yacht: 'yacht owner or manager', ship: 'shipping company' };
const ST = { unknown: 'not sure yet', over: 'probably over 1,000 t', under: 'probably under 1,000 t', in: 'already in the EU ETS' };
const P = ['leon', 'fl3xx', 'foreflight', 'other', 'sheet'];
const COUNTRY = /^[A-Z][a-z]+( [A-Z][a-z]+)?$/;
const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
const m = (y, i) => `${MONTHS[((i % 12) + 12) % 12]} ${y + Math.floor(i / 12)}`;

function html({ who, steps, url, alerts, y, st }) {
  const F = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif";
  const key = d => /^1 January/.test(d);
  const table = `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-collapse:collapse;margin:6px 0 4px">${steps.map(([d, s]) => `<tr><td style="padding:11px 14px 11px 0;border-top:1px solid #DFE2E6;font:600 14px ${F};color:${key(d) ? '#021932' : '#5B6676'};white-space:nowrap;vertical-align:top">${d}</td><td style="padding:11px 0;border-top:1px solid #DFE2E6;font:${key(d) ? '700' : '400'} 15px/1.5 ${F};color:#021932;vertical-align:top">${s.charAt(0).toUpperCase() + s.slice(1)}</td></tr>`).join('')}</table>`;
  return layout({ preheader: st === 'in' ? 'Your yearly EU ETS deadlines.' : `Every step to your first surrender of allowances, dated for ${y}.`,
    title: st === 'in' ? 'Your EU ETS deadlines' : `Your EU ETS plan for ${y}`,
    body: `<p style="margin:0 0 18px;font:15px ${F};color:#5B6676">${who.charAt(0).toUpperCase() + who.slice(1)}</p>${table}`
      + `<div style="margin:22px 0 6px">${btn(url, 'Open your full plan')}${btn(`${SITE}/contact?service=readiness`, 'Get help with it', true)}</div>`
      + p('Your full plan lets you tick off steps, see what is due next and add every date to your calendar.', 'margin-top:12px')
      + (alerts ? small('We will also email you when the EU ETS rules change. Reply &ldquo;unsubscribe&rdquo; to stop at any time.') : '')
      + small('General information, not legal advice. Dates depend on the final law. Reply to this email with any question.') });
}

module.exports = async (req, res) => {
  const b = guard(req, res); if (!b) return;
  const email = clean(b.email, 254), q = b.q || {}, alerts = b.alerts === true;
  if (!EMAIL.test(email)) return res.status(400).json({ ok: false });
  const a = { s: S[q.s] ? q.s : 'air', op: q.op === 'pvt' ? 'pvt' : 'com', st: ST[q.st] ? q.st : 'unknown', y: ['2029', '2030', '2031'].includes(q.y) ? q.y : '2029',
              c: COUNTRY.test(String(q.c || '')) ? String(q.c) : '', p: P.includes(q.p) ? q.p : 'other', t: /^\d{1,7}$/.test(String(q.t || '')) ? String(q.t) : '' };
  const qs = new URLSearchParams(Object.entries(a).filter(([, v]) => v !== '')).toString();
  const url = `https://carbonheading.com/readiness-planner#${qs}`, y = +a.y;
  const steps = a.st === 'in'
    ? [['31 March', 'annual emissions report for the previous year'], ['30 September', 'surrender allowances for the previous year']]
    : [['By ' + m(y - 2, 6), 'fix the data at source'], ['By ' + m(y - 2, 9), 'choose the monitoring route'], ['January ' + (y - 1), 'start a trial monitoring year'],
       ['By ' + m(y - 1, 2), 'draft the monitoring plan'], ['By ' + m(y - 1, 6), 'submit it for approval'], ['By ' + m(y - 1, 10), 'open the Union Registry account and train the team'],
       ['1 January ' + y, 'first monitoring year begins'], ['31 March ' + (y + 1), 'first annual emissions report'], ['30 September ' + (y + 1), 'first surrender of allowances']];
  const who = `${S[a.s]}, ${ST[a.st]}${a.c ? ', ' + a.c : ''}`;
  try {
    const ok = await send({ to: [email], reply_to: TO, subject: `Your EU ETS readiness plan${a.st === 'in' ? '' : ' for ' + y}`,
      text: [`Your EU ETS readiness plan (${who}).`, '', ...steps.map(([d, s]) => `${d}: ${s}`), '', `Open your full plan, tick off steps and add the dates to your calendar: ${url}`, '',
        'Want help with any step? Reply to this email.', alerts ? '\nWe will also email you when the EU ETS rules change. Reply "unsubscribe" to stop at any time.' : '', '', 'General information, not legal advice. Dates depend on the final law.', 'Carbon Heading · carbonheading.com'].join('\n'),
      html: html({ who, steps, url, alerts, y, st: a.st }) });
    if (!ok) return res.status(502).json({ ok: false });
    if (alerts) await addContact(email);
    await send({ to: [TO], reply_to: email, subject: `Plan emailed: ${email} (${who})`, text: `${email} emailed themselves a readiness plan.\n${who}, first year ${a.y}${a.t ? ', about ' + a.t + ' t' : ''}, platform ${a.p}.\nAlerts: ${alerts ? 'yes' : 'no'}.\n${url}` }).catch(() => {});
    await lead({ type: 'plan', email, sector: a.s, stand: a.st, start: a.y, country: a.c, t: a.t ? +a.t : null, alerts });
    return res.status(200).json({ ok: true });
  } catch (e) { return res.status(502).json({ ok: false }); }
};

module.exports.html = html;
