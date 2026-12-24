// Labels for stacked tables on small screens
new MutationObserver(() => {
  for (const c of document.querySelectorAll('.stack td:not([data-l])')) {
    let i = 0, p = c; while ((p = p.previousElementSibling)) i += p.colSpan;
    c.dataset.l = c.closest('table').rows[0].cells[i]?.textContent || '';
  }
}).observe(document, { childList: true, subtree: true });

// Visitor statistics: Vercel Web Analytics, cookie-free, only on the live domain
if (/(^|\.)carbonheading\.com$/.test(location.hostname)) {
  window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };
  const s = document.createElement('script'); s.defer = true; s.src = '/_vercel/insights/script.js'; document.head.appendChild(s);
}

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
  // Header: blends into the hero at the top, turns solid with a hairline once you scroll
  const top = () => document.documentElement.classList.toggle('at-top', window.scrollY < 12);
  top(); window.addEventListener('scroll', top, { passive: true });
  // Sector maps: the highlighted route draws once, the first time each map comes into view
  const maps = document.querySelectorAll('.sector');
  if (maps.length && 'IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    maps.forEach(m => m.querySelectorAll('.art .hi:not(.dash)').forEach(p => { try { p.style.setProperty('--len', Math.ceil(p.getTotalLength()) + 1); } catch (e) {} }));
    document.documentElement.classList.add('js-draw');
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('drawn'); io.unobserve(e.target); } }), { threshold: 0.45 });
    maps.forEach(m => io.observe(m));
  }

  // Countdown to the expected first monitoring year
  const cd = document.getElementById('countdown');
  if (cd) {
    const days = Math.max(0, Math.ceil((Date.UTC(2029, 0, 1) - Date.now()) / 864e5));
    cd.querySelector('[data-d]').textContent = days.toLocaleString('en-GB');
    cd.querySelector('[data-w]').textContent = Math.floor(days / 7).toLocaleString('en-GB');
  }
  // Mobile menu
  const mb = document.querySelector('.top .menu');
  if (mb) mb.addEventListener('click', () => {
    const open = document.querySelector('.top').classList.toggle('open');
    mb.setAttribute('aria-expanded', open); mb.textContent = open ? 'Close' : 'Menu';
  });
});

/* ---------- easter eggs ---------- */
(function () {
  const logo = () => document.querySelector('.top .logo svg');
  // 1. For the curious who open the console
  try {
    console.log('%c  ✈  Carbon Heading  ⚓', 'font:700 20px sans-serif;color:#0B2B26');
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
      if (typed === 'mayday') CH.toast('Mayday received. Help is one short form away: <a href="/contact">talk to us</a>.', 6000);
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

// Lead capture: "email me this result" and rule-change alerts.
// Calculators call CH.setResult with numbers only; the server writes the email from those.
(function () {
  const post = (url, body) => fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(body) })
    .then(r => r.ok).catch(() => false);
  const okEmail = v => /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v);
  // Anonymous usage counts: which calculator was used and a coarse result band. Never the figures, the log or who you are.
  const live = /(^|\.)carbonheading\.com$/.test(location.hostname);
  const beacon = o => { if (!live) return; try { navigator.sendBeacon('/api/event', JSON.stringify(o)); } catch (e) {} };
  const band = t => t < 500 ? 'under-500' : t < 1000 ? '500-1000' : t < 2500 ? '1000-2500' : t < 10000 ? '2500-10000' : 'over-10000';
  const counted = {}; let timer;
  window.CH.setResult = r => {
    window.CH.result = r;
    const calc = r.src || r.kind; if (counted[calc] || !(r.t >= 0)) return;
    clearTimeout(timer);   // wait until the numbers settle, then count this calculator once per visit to the page
    timer = setTimeout(() => { counted[calc] = 1; beacon({ e: 'calc', calc, page: location.pathname, band: band(r.t), proposed: r.proposed }); }, 2500);
  };
  if (!/^\/admin/.test(location.pathname)) {
    let ref = ''; try { const h = new URL(document.referrer).hostname; if (h && h !== location.hostname) ref = h; } catch (e) {}
    beacon({ e: 'view', page: location.pathname, ref });
  }
  document.addEventListener('submit', async e => {
    const f = e.target;
    if (!f.matches('form.emailres, form.alerts, form.checklist')) return;
    e.preventDefault();
    const st = f.querySelector('.erst'), btn = f.querySelector('button[type=submit]'), email = f.email.value.trim();
    if (!okEmail(email)) { st.textContent = 'Please check your email address.'; f.email.focus(); return; }
    let url, body;
    if (f.matches('.emailres')) {
      if (!window.CH.result) { st.textContent = 'Run the check first, then send the result.'; return; }
      url = '/api/result';
      body = { email, alerts: f.alerts.checked, follow: f.follow.checked, r: window.CH.result, botcheck: f.ch_botcheck.value };
    } else if (f.matches('.checklist')) {
      url = '/api/checklist';
      body = { email, sector: f.sector.value, alerts: f.alerts.checked, botcheck: f.ch_botcheck.value };
    } else {
      if (!f.consent.checked) { st.textContent = 'Please tick the box so we can email you.'; return; }
      url = '/api/subscribe';
      body = { email, sector: f.sector.value, consent: true, botcheck: f.ch_botcheck.value };
    }
    btn.disabled = true; st.textContent = 'Sending…';
    const ok = await post(url, body);
    btn.disabled = false;
    if (ok) {
      st.textContent = f.matches('.emailres') ? 'Sent. Check your inbox in a minute.' : f.matches('.checklist') ? 'Sent. The checklist is on its way to your inbox.' : 'You are on the list. We have sent you a confirmation.';
      f.email.value = '';
    } else {
      st.innerHTML = 'That did not go through. Please try again, or email <a href="mailto:hello@carbonheading.com">hello@carbonheading.com</a>.';
    }
  });
})();
