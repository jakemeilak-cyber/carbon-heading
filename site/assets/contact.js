(function () {
'use strict';
// Set these when the site is live
const FORM_ENDPOINT = '/api/contact';   // Vercel function that sends through Resend; falls back to an email if it fails
const BOOKING_URL = '';     // e.g. a Calendly link
const TO = 'hello@carbonheading.com';
const $ = id => document.getElementById(id);
const res = window.CH.readResult();
const qs = new URLSearchParams(location.search);
const topic = qs.get('topic');
if (topic === 'marine' || topic === 'aviation') $('c_sector').value = topic;
const chips = [...document.querySelectorAll('input[name=svc]')];
const wanted = (qs.get('service') || '').split(',');
chips.forEach(c => { c.checked = wanted.includes(c.value); });
if (wanted.includes('marine') && !topic) $('c_sector').value = 'marine';
const chosen = () => chips.filter(c => c.checked).map(c => c.nextElementSibling.textContent);
function label() {
  const v = chips.filter(c => c.checked).map(c => c.value);
  $('c_submit').textContent = !v.length || (v.length === 1 && v[0] === 'check') ? 'Request my free check' : v.includes('check') ? 'Request my free check and quote' : 'Ask for a fixed quote';
}
chips.forEach(c => c.addEventListener('change', label)); label();
if (res) { $('c_resultwrap').hidden = false; $('c_result').textContent = res; }
if (BOOKING_URL.startsWith('https://')) { $('bookbtn').href = BOOKING_URL; $('bookbtn').hidden = false; }
function message() {
  const v = id => $(id).value.trim();
  const L = [`Name: ${v('c_name')}`, `Company: ${v('c_company')}`, `Email: ${v('c_email')}`];
  if (chosen().length) L.push(`Interested in: ${chosen().join(', ')}`);
  if (v('c_phone')) L.push(`Phone: ${v('c_phone')}`);
  if (v('c_sector')) L.push(`Sector: ${v('c_sector')}`);
  if (v('c_fleet')) L.push(`Fleet size: ${v('c_fleet')}`);
  if (v('c_country')) L.push(`Country of registration or AOC: ${v('c_country')}`);
  if (v('c_msg')) L.push('', v('c_msg'));
  if (res && $('c_attach').checked) L.push('', res);
  return L.join('\n');
}
$('copymsg').addEventListener('click', () => window.CH.copy($('msgtext').textContent, 'copied4'));
$('cform').addEventListener('submit', async e => {
  e.preventDefault();
  const need = ['c_email', 'c_name', 'c_company'].filter(id => !$(id).value.trim());
  if (need.length) { $('cerr').textContent = 'Please add your email, name and company.'; $(need[0]).focus(); return; }
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test($('c_email').value.trim())) { $('cerr').textContent = 'Please check your email address.'; $('c_email').focus(); return; }
  if (!$('c_ok').checked) { $('cerr').textContent = 'Please tick the agreement box so we can reply.'; return; }
  $('cerr').textContent = '';
  const text = message(), subject = `EU ETS enquiry: ${$('c_company').value.trim()}${chosen().length ? ' (' + chosen().join(', ') + ')' : ''}`;
  if (FORM_ENDPOINT) {
    try {
      $('c_submit').disabled = true; $('cerr').textContent = 'Sending…';
      const r = await fetch(FORM_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ subject, message: text, email: $('c_email').value.trim(), name: $('c_name').value.trim(), company: $('c_company').value.trim(), botcheck: $('c_web').value }) });
      if (!r.ok) throw new Error();
      $('cform').hidden = true; $('done').hidden = false; $('done').focus(); return;
    } catch (err) { /* fall back to email below */ }
    $('c_submit').disabled = false; $('cerr').textContent = '';
  }
  $('msgtext').textContent = text;
  $('mailbtn').href = `mailto:${TO}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(text)}`;
  $('sent').hidden = false;
  $('sent').scrollIntoView({ block: 'nearest' });
});
})();
