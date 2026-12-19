// Labels for stacked tables on small screens
new MutationObserver(() => {
  for (const c of document.querySelectorAll('.stack td:not([data-l])')) {
    let i = 0, p = c; while ((p = p.previousElementSibling)) i += p.colSpan;
    c.dataset.l = c.closest('table').rows[0].cells[i]?.textContent || '';
  }
}).observe(document, { childList: true, subtree: true });

window.CH = {
  // Remember a one-line result summary for the contact form (this browser tab only)
  saveResult(text) { try { sessionStorage.setItem('ch_result', text); } catch (e) {} },
  readResult() { try { return sessionStorage.getItem('ch_result') || ''; } catch (e) { return ''; } },
  async copy(text, out) {
    const el = document.getElementById(out);
    try { await navigator.clipboard.writeText(text); el.textContent = 'Copied.'; }
    catch (e) { el.textContent = 'Copy was blocked. Select the text and copy it instead.'; }
    setTimeout(() => { el.textContent = ''; }, 3000);
  },
  toast(html, ms) {
    let t = document.querySelector('.toast');
    if (!t) { t = document.createElement('div'); t.className = 'toast'; t.setAttribute('role', 'status'); document.body.append(t); }
    t.innerHTML = html; requestAnimationFrame(() => t.classList.add('on'));
    clearTimeout(t._h); t._h = setTimeout(() => t.classList.remove('on'), ms || 4200);
  }
};

document.addEventListener('DOMContentLoaded', () => {
  // Countdown to the expected first monitoring year
  const cd = document.getElementById('countdown');
  if (cd) {
    const days = Math.max(0, Math.ceil((Date.UTC(2029, 0, 1) - Date.now()) / 864e5));
    cd.querySelector('[data-d]').textContent = days.toLocaleString('en-GB');
    cd.querySelector('[data-w]').textContent = Math.floor(days / 7).toLocaleString('en-GB');
  }
  // Footer METAR, built from the current UTC time. CAVOK, always.
  const m = document.getElementById('metar');
  if (m) {
    const d = new Date(), p = n => String(n).padStart(2, '0');
    m.textContent = `METAR LMML ${p(d.getUTCDate())}${p(d.getUTCHours())}${p(Math.floor(d.getUTCMinutes() / 30) * 30)}Z 31008KT CAVOK 18/09 Q1016 NOSIG`;
    m.title = 'Malta, wind from 310° at 8 knots, ceiling and visibility OK. The runway in use is 31, naturally.';
  }
});

/* ---------- easter eggs ---------- */
(function () {
  const logo = () => document.querySelector('.top .logo svg');
  // 1. For the curious who open the console
  try {
    console.log('%c  ✈  Carbon Heading  ⚓', 'font:700 20px sans-serif;color:#021932');
    console.log('Looking under the cowling? The calculators are plain JavaScript and run entirely in your browser: no uploads, no trackers, no cookies.\nIf you build ops software and want to integrate, say hello: hello@carbonheading.com');
  } catch (e) {}
  // 2. Konami code: cleared for take-off
  const seq = ['ArrowUp', 'ArrowUp', 'ArrowDown', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'ArrowLeft', 'ArrowRight', 'b', 'a'];
  let i = 0, typed = '';
  document.addEventListener('keydown', e => {
    if (e.target.closest('input,textarea,select')) return;
    i = e.key === seq[i] ? i + 1 : (e.key === seq[0] ? 1 : 0);
    if (i === seq.length) {
      i = 0; const l = logo(); if (l) { l.style.transform = 'rotate(310deg)'; setTimeout(() => { l.style.transform = ''; }, 2400); }
      CH.toast('Carbon Heading, runway 31, wind 310 at 8, cleared for take-off. ✈');
    }
    // 3. Type "mayday" anywhere
    if (e.key.length === 1) {
      typed = (typed + e.key.toLowerCase()).slice(-6);
      if (typed === 'mayday') CH.toast('Mayday received. Help is one short form away: <a href="contact.html">talk to us</a>.', 6000);
    }
  });
  // 4. Click the logo mark five times quickly to set a new heading
  let clicks = 0, t0 = 0;
  document.addEventListener('click', e => {
    const mark = e.target.closest('.top .logo svg'); if (!mark) return;
    const home = /(^|\/)(index\.html)?$/.test(location.pathname);
    if (!home) return; // elsewhere the logo just goes home
    e.preventDefault();
    const now = Date.now(); clicks = now - t0 < 600 ? clicks + 1 : 1; t0 = now;
    if (clicks >= 5) {
      clicks = 0;
      const hdg = Math.floor(Math.random() * 36) * 10 || 360;
      mark.style.transform = `rotate(${hdg}deg)`;
      CH.toast(`New heading ${String(hdg).padStart(3, '0')}°. Charlie Hotel copies.`);
      setTimeout(() => { mark.style.transform = ''; }, 3000);
    }
  }, true);
})();
