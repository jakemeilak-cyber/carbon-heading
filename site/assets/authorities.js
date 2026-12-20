// Competent authority finder: which country administers you, and who its authority is. Runs in the browser only.
(function () {
'use strict';
const CA = window.CH_CA || {}, box = document.getElementById('finder'); if (!box) return;
const v = n => (box.querySelector(`input[name=${n}]:checked`) || {}).value;
const out = box.querySelector('.fout'), sel = document.getElementById('fc');
const LIST = 'https://climate.ec.europa.eu/eu-action/eu-emissions-trading-system-eu-ets/monitoring-reporting-and-verification-eu-ets-emissions/aircraft-operators-and-their-administering-countries_en';
const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
function render() {
  const sea = v('fs') === 'sea', inEEA = v('fl') === 'yes';
  box.querySelector('.q2').textContent = sea ? 'Where is your shipping company registered?' : 'Where is your operating licence (AOC) issued?';
  box.querySelector('.l2').textContent = sea ? 'Outside the EU and EEA' : 'Elsewhere, or none';
  sel.previousSibling.textContent = inEEA ? (sea ? 'Country of registration' : 'Country that issued your licence') : (sea ? 'Country your ships call at most' : 'Country where most of your flights are');
  const c = sel.value, a = CA[c];
  let rule = sea
    ? (inEEA ? 'A shipping company registered in an EU or EEA country is administered by that country.' : 'A company registered outside the EU and EEA is administered by the country where its ships called most often over the previous four years. Check the Commission&#39;s published list.')
    : (inEEA ? 'An operator with an EU or EEA operating licence is administered by the country that issued it.' : `Without an EU or EEA licence, you are administered by the country where most of your flights&#39; emissions are attributed. The Commission publishes the list each year: <a href="${LIST}" rel="noopener">find your operator</a>.`);
  if (!a) { out.innerHTML = `<p class="rule">${rule}</p>`; return; }
  const name = a.u ? `<a href="${esc(a.u)}" rel="noopener">${esc(a.n)}</a>` : esc(a.n);
  const note = sea && !a.s ? `<p class="small">This is ${esc(c)}&#39;s aviation authority. Shipping is often handled by a different body, so confirm with it.</p>` : '';
  const when = a.c ? 'Checked December 2026.' : 'From the Commission&#39;s 2018 contact list. Confirm current details before you write.';
  out.innerHTML = `<p class="rule">${rule}</p><div class="ans"><p class="small">${sea && !inEEA ? 'Likely authority' : 'Your competent authority'}</p><p class="nm">${name}</p><p class="small">${when}</p>${note}</div>`;
}
box.addEventListener('change', render); render();
})();
