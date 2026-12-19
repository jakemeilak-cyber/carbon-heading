// Services chooser: three answers in, up to three suggested services out. Runs in the browser only.
(function () {
'use strict';
const S = window.CH_SERVICES || {};
const box = document.getElementById('chooser'); if (!box) return;
const val = n => (box.querySelector(`input[name=${n}]:checked`) || {}).value;
function pick() {
  const sector = val('q1'), inEts = val('q2'), hand = val('q3') === 'hand';
  let ids;
  if (inEts === 'yes') ids = sector === 'aviation' ? ['simplify', hand ? 'reporting' : 'support', 'schemes'] : [hand ? 'reporting' : 'support', 'marine'];
  else if (inEts === 'no') ids = sector === 'aviation' ? ['check', 'readiness', hand ? 'reporting' : 'platform'] : ['check', 'marine', hand ? 'reporting' : 'support'];
  else ids = sector === 'aviation' ? ['check', 'readiness'] : ['check', 'marine'];
  return { sector, ids: ids.filter(i => S[i]) };
}
function render() {
  const r = pick();
  document.getElementById('rec').innerHTML = r.ids.map(i =>
    `<li><a href="#${i}"><b>${S[i].name}</b></a><span>${S[i].price}</span></li>`).join('');
  const go = document.getElementById('recgo');
  go.href = `contact.html?topic=${r.sector}&service=${r.ids.join(',')}`;
  go.textContent = r.ids[0] === 'check' ? 'Book the free check' : 'Ask for a fixed quote';
}
box.addEventListener('change', render); render();
})();
