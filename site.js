// Atlas HVAC. Everything on the site reads and works without this file.
document.documentElement.classList.add('js');

// Town list lights up its dot on the map (areas page)
(() => {
  const list = document.getElementById('townlist');
  if (!list) return;
  let cur = null;
  const mark = (i, on) => document.querySelectorAll('.vt .d' + i + ', .vt .t' + i).forEach(n => n.classList.toggle('on', on));
  const show = b => {
    if (cur) { cur.classList.remove('on'); mark(cur.dataset.i, false); }
    cur = b; b.classList.add('on'); mark(b.dataset.i, true);
  };
  list.querySelectorAll('button').forEach(b => ['mouseenter', 'focus', 'click'].forEach(ev => b.addEventListener(ev, () => show(b))));
})();

// Quote request: one question at a time
(() => {
  const form = document.getElementById('quote-form');
  if (!form) return;
  const steps = [...form.querySelectorAll('[data-step]')], back = document.getElementById('q-back'), next = document.getElementById('q-next'),
        send = document.getElementById('q-send'), count = document.getElementById('q-count'), err = document.getElementById('q-err'), done = document.getElementById('q-done');
  let i = 0;
  // A service page link such as quote.html#job-boilers picks that job
  const pick = document.getElementById(location.hash.slice(1));
  if (pick && pick.name === 'job') pick.checked = true;
  const draw = focus => {
    steps.forEach((s, n) => s.hidden = n !== i);
    back.hidden = i === 0; next.hidden = i === steps.length - 1; send.hidden = i !== steps.length - 1;
    count.textContent = 'Question ' + (i + 1) + ' of ' + steps.length;
    const rail = document.getElementById('q-rail');
    if (rail) { const v = n => (form.elements[n] && form.elements[n].value || '').trim();
      const vals = [v('when'), v('job'), [v('name'), v('phone')].filter(Boolean).join(', '), v('town') || v('address'), v('details') ? 'Added' : ''];
      [...rail.children].forEach((li, n) => { li.classList.toggle('now', n === i); li.classList.toggle('set', !!vals[n] && n !== i); li.lastElementChild.textContent = vals[n]; }); }
    err.hidden = true;
    if (focus) { const f = steps[i].querySelector('input,textarea'); if (f) f.focus(); }
  };
  const ok = () => {
    const bad = [...steps[i].querySelectorAll('[required]')].find(f => !f.value.trim());
    if (bad) { err.textContent = 'Please add your ' + bad.labels[0].textContent.toLowerCase().replace('your ', '') + ' so we can reach you.'; err.hidden = false; bad.focus(); return false; }
    return true;
  };
  next.addEventListener('click', () => { if (ok()) { i++; draw(true); } });
  back.addEventListener('click', () => { i--; draw(true); });
  form.addEventListener('change', e => { if (e.target.type === 'radio' && i < 2 && steps[i].contains(e.target)) setTimeout(() => { i++; draw(false); }, 180); });
  form.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.tagName === 'INPUT' && i < steps.length - 1) { e.preventDefault(); next.click(); } });
  let sent = false;
  form.addEventListener('submit', e => {
    e.preventDefault();
    if (sent) return;
    const miss = [...form.querySelectorAll('[required]')].find(f => !f.value.trim());
    if (miss) { i = steps.findIndex(s => s.contains(miss)); draw(false); ok(); return; }
    sent = true; form.hidden = true; done.hidden = false; done.focus(); form.reset();
  });
  draw(false);
})();

// Dark and light switch. Follows the device until the visitor chooses.
(() => {
  const b = document.getElementById('theme');
  if (!b) return;
  const root = document.documentElement, mq = matchMedia('(prefers-color-scheme: dark)');
  const now = () => root.dataset.theme || (mq.matches ? 'dark' : 'light');
  const draw = () => { const d = now() === 'dark'; b.setAttribute('aria-pressed', d); b.querySelector('span').textContent = d ? 'Light' : 'Dark'; b.setAttribute('aria-label', d ? 'Switch to light mode' : 'Switch to dark mode'); };
  b.addEventListener('click', () => { const t = now() === 'dark' ? 'light' : 'dark'; const go = () => { root.dataset.theme = t; try { localStorage.setItem('atlas-theme', t); } catch (e) {} draw(); };
    // The photo wipe from the design notes, used for the whole page: the new mode wipes up over the old one.
    if (document.startViewTransition && !matchMedia('(prefers-reduced-motion: reduce)').matches) { root.classList.add('theme-wipe'); document.startViewTransition(go).finished.finally(() => root.classList.remove('theme-wipe')); } else go(); });
  mq.addEventListener('change', draw);
  draw();
})();

// Snowfall behind the first screen: the painted clip in light mode, drawn flakes over the night valley in dark mode.
// One pause button for both, and no motion at all when the visitor asked for less.
(() => {
  const v = document.querySelector('.hero-vid'), c = document.querySelector('.hero-snow');
  if (!v || !c) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { v.removeAttribute('autoplay'); v.pause(); return; }
  let seen = true, flakes = [], last = 0;
  if ('IntersectionObserver' in window) new IntersectionObserver(e => { seen = e[0].isIntersecting; }).observe(c);
  const x = c.getContext('2d');
  const size = () => { const r = c.getBoundingClientRect(), d = Math.min(devicePixelRatio || 1, 2); c.width = r.width * d; c.height = r.height * d; x.setTransform(d, 0, 0, d, 0, 0);
    const n = Math.round(r.width * r.height / 9000); flakes = Array.from({ length: n }, () => ({ x: Math.random() * r.width, y: Math.random() * r.height, r: .8 + Math.random() * 1.9, s: 14 + Math.random() * 26, w: Math.random() * 6.28 })); };
  const tick = t => { requestAnimationFrame(tick);
    if (!seen || getComputedStyle(c).display === 'none') { last = 0; return; }
    if (!c.width || c.width !== Math.round(c.getBoundingClientRect().width * Math.min(devicePixelRatio || 1, 2))) size();
    const dt = last ? Math.min((t - last) / 1000, .05) : 0; last = t;
    const W = c.clientWidth, H = c.clientHeight; x.clearRect(0, 0, W, H); const lt = document.documentElement.dataset.theme !== 'dark'; x.fillStyle = '#fff'; x.shadowColor = lt ? 'rgba(84,104,136,.8)' : 'transparent'; x.shadowBlur = lt ? 5 : 0;
    for (const f of flakes) { f.y += f.s * dt; f.w += dt; f.x += Math.sin(f.w) * 6 * dt; if (f.y > H + 4) { f.y = -4; f.x = Math.random() * W; }
      x.globalAlpha = lt ? 1 : .35 + f.r * .2; x.beginPath(); x.arc(f.x, f.y, lt ? f.r + .7 : f.r, 0, 6.28); x.fill(); } };
  requestAnimationFrame(tick);
})();
