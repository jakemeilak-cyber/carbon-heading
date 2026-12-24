// "Email me my plan" from the readiness planner. The email is built here from fixed choices only; no text from the page reaches it.
const { TO, EMAIL, SITE, C, FONT, HEAD, clean, guard, layout, btn, p, small, link, callout, send, addContact } = require('./_lib');
const { lead } = require('./_store');
const S = { air: 'aircraft operator', yacht: 'yacht owner or manager', ship: 'shipping company' };
const ST = { unknown: 'not sure yet', over: 'probably over 1,000 t', under: 'probably under 1,000 t', in: 'already in the EU ETS' };
const P = ['leon', 'fl3xx', 'foreflight', 'other', 'sheet'];
const COUNTRY = /^[A-Z][a-z]+( [A-Z][a-z]+)?$/;
const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
const m = (y, i) => `${MONTHS[((i % 12) + 12) % 12]} ${y + Math.floor(i / 12)}`;

function html({ who, steps, url, alerts, y, st }) {
  const key = d => /^1 January/.test(d);
  const last = steps[steps.length - 1];
  const row = ([d, s], i) => {
    const k = key(d), end = i === steps.length - 1;
    return `<tr>
<td width="22" valign="top" style="width:22px;padding:0">
 <table role="presentation" width="22" cellpadding="0" cellspacing="0"><tr><td align="center" style="padding-top:19px"><div style="width:${k ? 12 : 8}px;height:${k ? 12 : 8}px;border-radius:${k ? 2 : 50}${k ? 'px' : '%'};background:${k ? C.ink : C.fern};${k ? 'transform:rotate(45deg);' : ''}font-size:0;line-height:0">&nbsp;</div></td></tr></table>
</td>
<td valign="top" style="padding:14px 0 14px 14px;border-top:1px solid ${C.line}${end ? `;border-bottom:1px solid ${C.line}` : ''}">
 <div style="font:500 12.5px/1.3 ${FONT};color:${k ? C.fern : C.slate}">${d}</div>
 <div style="margin-top:3px;font:${k ? '400 18px/1.35 ' + HEAD : '15px/1.5 ' + FONT};color:${C.ink}">${s.charAt(0).toUpperCase() + s.slice(1)}</div>
</td></tr>`;
  };
  const table = `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-collapse:collapse;margin:0 0 6px">${steps.map(row).join('')}</table>`;
  const hero = `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:22px;border-top:1px solid ${C.hair}"><tr>
<td style="padding-top:20px;font:14px/1.5 ${FONT};color:${C.sage}">${who.charAt(0).toUpperCase() + who.slice(1)}</td></tr>
<tr><td style="padding-top:14px"><span style="font:300 44px/1 ${HEAD};color:${C.lime};letter-spacing:-1px">${steps.length}</span><span style="font:14px ${FONT};color:${C.light};margin-left:10px">${st === 'in' ? 'deadlines every year' : `steps, to ${last[0].replace(/^By /, '')}`}</span></td></tr></table>`;
  return layout({ preheader: st === 'in' ? 'Your yearly EU ETS deadlines.' : `Every step to your first surrender of allowances, dated for ${y}.`,
    kicker: 'Readiness plan', title: st === 'in' ? 'Your EU ETS deadlines' : `Your EU ETS plan for ${y}`, hero,
    body: `<h2 style="margin:0 0 6px;font:400 19px/1.3 ${HEAD};color:${C.ink}">${st === 'in' ? 'Every year' : 'Step by step'}</h2>${table}`
      + `<div style="margin:24px 0 0">${btn(url, 'Open your full plan')}</div>`
      + p('Tick off steps, see what is due next and add every date to your calendar.', 'margin:4px 0 0;font-size:14px;color:' + C.slate)
      + callout('Want help with any step?', 'Our readiness pack covers the monitoring plan, the registry account, the emissions procedure and team training, for a fixed fee.', `${SITE}/contact?service=readiness`, 'Ask for a quote')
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
