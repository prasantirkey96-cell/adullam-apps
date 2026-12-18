{
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const touch = matchMedia('(hover: none)').matches;
const root = document.documentElement.dataset.root || '';

/* stars */
const cv = document.getElementById('stars');
if (cv && !reduce) {
  const cx = cv.getContext('2d'); let W, H, S = [];
  const size = () => { W = cv.width = innerWidth; H = cv.height = innerHeight; S = Array.from({length: Math.round(W * H / 9000)}, () => ({x: Math.random() * W, y: Math.random() * H, r: Math.random() * 1.2 + .2, s: Math.random() * .3 + .05, a: Math.random()})); };
  size(); addEventListener('resize', size);
  const tick = () => { cx.clearRect(0, 0, W, H); for (const p of S) { p.y -= p.s; if (p.y < 0) p.y = H; p.a += .02; cx.globalAlpha = .35 + Math.sin(p.a) * .3; cx.fillStyle = '#cfe0ff'; cx.beginPath(); cx.arc(p.x, p.y, p.r, 0, 7); cx.fill(); } requestAnimationFrame(tick); };
  tick();
}

/* reveal on scroll */
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), {threshold: .12});
document.querySelectorAll('.rv').forEach((el, i) => { el.style.transitionDelay = (el.dataset.d || 0) + 'ms'; io.observe(el); });

/* card spotlight + tilt */
document.querySelectorAll('.card').forEach(c => {
  c.addEventListener('pointermove', e => { const r = c.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top; c.style.setProperty('--mx', x + 'px'); c.style.setProperty('--my', y + 'px'); if (!reduce) c.style.transform = `rotateX(${(y / r.height - .5) * -5}deg) rotateY(${(x / r.width - .5) * 6}deg) translateY(-4px)`; });
  c.addEventListener('pointerleave', () => { c.style.transform = ''; });
});

/* phones parallax */
const stage = document.querySelector('.stage');
if (stage && !reduce && !touch) addEventListener('pointermove', e => {
  const dx = e.clientX / innerWidth - .5, dy = e.clientY / innerHeight - .5;
  stage.querySelectorAll('.ph').forEach((p, i) => { const k = [14, 24, 18][i] || 16; p.style.transform = `${p.classList.contains('center') ? 'translateX(-50%) ' : ''}translate(${dx * k}px,${dy * k}px) rotateY(${dx * 8}deg) rotateX(${-dy * 6}deg)`; });
});

/* ---------- AI agent ---------- */
const ag = document.createElement('div'); ag.id = 'agent';
ag.innerHTML = '<div class="orb" role="button" tabindex="0" aria-label="Open the Adullam assistant"><div class="eyes"><i></i><i></i></div></div><div class="bub" aria-live="polite"><small>ADULLAM AI</small><span class="tx"></span></div>';
document.body.appendChild(ag);
const tx = ag.querySelector('.tx'), orb = ag.querySelector('.orb');
let sayTok = 0, frozen = false, mx = innerWidth * .7, my = innerHeight * .6, ax = mx, ay = my, lastSay = '', typing = 0, hideT = 0, idleT = 0;
const say = (t, hold = 4200) => {
  if (!t || t === lastSay) return; lastSay = t; clearTimeout(hideT); clearInterval(typing);
  ag.classList.add('talk', 'think'); tx.innerHTML = '<span class="caret"></span>';
  let i = 0; const tok = ++sayTok; setTimeout(() => { if (tok !== sayTok) return; ag.classList.remove('think'); typing = setInterval(() => { i += 2; tx.innerHTML = t.slice(0, i).replace(/&/g, '&amp;').replace(/</g, '&lt;') + (i < t.length ? '<span class="caret"></span>' : ''); if (i >= t.length) clearInterval(typing); }, reduce ? 0 : 18); }, reduce ? 0 : 380);
  hideT = setTimeout(() => { ag.classList.remove('talk'); lastSay = ''; }, hold + t.length * 20);
};
if (!touch) {
  addEventListener('pointermove', e => { mx = e.clientX; my = e.clientY; clearTimeout(idleT); idleT = setTimeout(() => say(pick(idle)), 9000); });
  orb.addEventListener('pointerenter', () => frozen = true); orb.addEventListener('pointerleave', () => frozen = false);
  const loop = () => { if (frozen) return requestAnimationFrame(loop); ax += (mx + 26 - ax) * (reduce ? 1 : .09); ay += (my + 22 - ay) * (reduce ? 1 : .09); ag.classList.toggle('flip', ax > innerWidth - 330); ag.style.transform = `translate(${ax}px,${ay}px) rotate(${(mx - ax) * .08}deg)`; requestAnimationFrame(loop); };
  loop();
}
const pick = a => a[Math.floor(Math.random() * a.length)];
const idle = ['Need help choosing an app? Click me.', 'Every app here works on any Android phone.', 'Tip: open an app to see its screens and features.', 'Money goes straight to your own UPI. No middleman.'];
if (!touch) document.addEventListener('pointerover', e => { const el = e.target.closest('[data-say]'); if (el) say(el.dataset.say); });
setTimeout(() => say(touch ? 'Hi! Tap me to ask about our apps.' : document.body.dataset.hello || 'Hi, I am the Adullam AI guide. Point at anything and I will explain it.', 5000), 1200);

/* chat panel */
const panel = document.createElement('div'); panel.id = 'panel'; panel.setAttribute('role', 'dialog'); panel.setAttribute('aria-label', 'Adullam assistant');
panel.innerHTML = `<button class="x" aria-label="Close">×</button><h4><img src="${root}img/logo-512.png" alt="">Adullam AI guide</h4><div class="msgs"></div><div class="qs"></div>`;
document.body.appendChild(panel);
const msgs = panel.querySelector('.msgs'), qs = panel.querySelector('.qs');
const A = {
  pick: ['Which app is right for me?', 'What kind of business do you run?', [['Gym or classes', 'gym'], ['Office or shop', 'office'], ['PG, hostel or rentals', 'stay'], ['GST for many clients', 'gst']]],
  gym: ['Gym or classes', `<b>MemberDesk</b> fits you: members, plans, session packs, dues, QR check-in and WhatsApp reminders. <a href="${root}apps/memberdesk.html">Open MemberDesk →</a>`],
  office: ['Office or shop', `<b>PettyDesk</b> fits you: a monthly team budget, split bills, approvals and UPI pay-backs. <a href="${root}apps/pettydesk.html">Open PettyDesk →</a>`],
  stay: ['PG, hostel or rentals', `<b>StayDesk</b> fits you: beds, rent, deposits, complaints and leases, with four modes. <a href="${root}apps/staydesk.html">Open StayDesk →</a>`],
  gst: ['GST for many clients', `<b>GSTDesk</b> fits you: every client GSTIN in one place, filing type, LUT alerts, due dates and team roles, with two-step sign-in. <a href="${root}apps/gstdesk.html">Open GSTDesk →</a>`],
  install: ['How do I install?', `Tap <b>Download for Android</b>, allow your browser to install unknown apps, and tap <b>Install anyway</b> if Play Protect asks. <a href="${root}install.html">Full guide →</a>`],
  data: ['Is my data safe?', 'MemberDesk, PettyDesk and GSTDesk sign in with an email code and keep data in the cloud (GSTDesk also needs an authenticator code). StayDesk keeps data on your phone in this version. Payments go straight to your own UPI ID.'],
  human: ['Talk to a person', 'Write to us at <b>admin@adullamcorp.com</b> for a demo, pricing or a custom app. <a href="mailto:admin@adullamcorp.com">Send an email →</a>'],
};
const menu = [['Which app is right for me?', 'pick'], ['How do I install?', 'install'], ['Is my data safe?', 'data'], ['Talk to a person', 'human']];
const API = window.ADULLAM_API || 'https://adullam-whatsapp-crm.onrender.com';
const hist = []; let woke = false, busy = false;
const esc = t => t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const add = (h, me) => { const d = document.createElement('div'); d.className = 'm' + (me ? ' me' : ''); if (me) d.textContent = h; else d.innerHTML = h; msgs.appendChild(d); msgs.scrollTop = 1e6; return d; };
const buttons = list => { qs.innerHTML = ''; list.forEach(([l, k]) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = l; b.onclick = () => ask(k); qs.appendChild(b); }); };
const ask = k => { const a = A[k]; add(a[0], true); hist.push({role: 'user', content: a[0]}); ag.classList.add('think'); setTimeout(() => { ag.classList.remove('think'); add(a[1]); hist.push({role: 'assistant', content: a[1].replace(/<[^>]+>/g, '')}); buttons(a[2] || menu); }, reduce ? 0 : 450); };
const links = t => { const out = []; for (const [n, id] of [['MemberDesk', 'memberdesk'], ['PettyDesk', 'pettydesk'], ['StayDesk', 'staydesk'], ['GSTDesk', 'gstdesk']]) if (t.includes(n)) out.push(`<a href="${root}apps/${id}.html">Open ${n} →</a>`); return out.length ? '<br>' + out.join(' · ') : ''; };
const offline = q => { const t = q.toLowerCase();
  if (/gym|fitness|yoga|dance|zumba|coach|trainer|class|studio|member/.test(t)) return A.gym[1];
  if (/office|petty|expense|budget|staff|shop|bill|vendor/.test(t)) return A.office[1];
  if (/pg|hostel|rent|tenant|room|bed|apartment|flat|landlord|co-?living/.test(t)) return A.stay[1];
  if (/gst|gstin|tax|return|gstr|accountant|accounting|\bca\b|filing/.test(t)) return A.gst[1];
  if (/install|download|apk|play ?store|iphone|ios/.test(t)) return A.install[1];
  if (/price|cost|fee|charge|demo|call|contact|human|person/.test(t)) return A.human[1];
  if (/safe|data|secure|privacy|cloud/.test(t)) return A.data[1];
  return 'I can help with MemberDesk (gyms and classes), PettyDesk (office petty cash) and StayDesk (PGs, hostels and rentals) and GSTDesk (GST for offices with many GSTINs). Which kind of business do you run?'; };
const wake = () => { if (woke) return; woke = true; fetch(API + '/healthz', {mode: 'no-cors'}).catch(() => {}); };
const send = async q => {
  q = q.trim().slice(0, 500); if (!q || busy) return; busy = true;
  add(q, true); hist.push({role: 'user', content: q}); ag.classList.add('think');
  const wait = add('<span class="caret"></span>'); const slow = setTimeout(() => { wait.innerHTML = 'Waking up the AI, one moment… <span class="caret"></span>'; }, 5000);
  let reply = '', ai = false;
  try {
    const ctl = new AbortController(); const to = setTimeout(() => ctl.abort(), 55000);
    const r = await fetch(API + '/site-chat', {method: 'POST', headers: {'content-type': 'application/json'}, body: JSON.stringify({messages: hist.slice(-10)}), signal: ctl.signal});
    clearTimeout(to); const j = await r.json().catch(() => ({}));
    if (r.ok && j.reply) { reply = j.reply; ai = true; } else if (r.status === 429 && j.error) reply = j.error;
  } catch (e) {}
  clearTimeout(slow); ag.classList.remove('think'); busy = false;
  if (ai) { wait.innerHTML = esc(reply) + links(reply); hist.push({role: 'assistant', content: reply}); }
  else { const h = reply ? esc(reply) : offline(q); wait.innerHTML = h; hist.push({role: 'assistant', content: h.replace(/<[^>]+>/g, '')}); }
  msgs.scrollTop = 1e6; buttons(menu);
};
const form = document.createElement('form'); form.className = 'ask';
form.innerHTML = '<input id="ai-q" maxlength="500" autocomplete="off" placeholder="Ask anything about our apps…" aria-label="Your question"><button type="submit" aria-label="Send">➤</button>';
panel.appendChild(form);
form.addEventListener('submit', e => { e.preventDefault(); const i = form.querySelector('input'); send(i.value); i.value = ''; });
const open = () => { if (!panel.classList.contains('open')) { wake(); panel.classList.add('open'); if (!msgs.children.length) { add('Hi! Ask me anything about our apps, or tap a question below.'); buttons(menu); } setTimeout(() => form.querySelector('input').focus(), 50); } else panel.classList.remove('open'); };
orb.addEventListener('click', open); orb.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(); } });
document.querySelectorAll('[data-open-ai]').forEach(b => b.addEventListener('click', e => { e.preventDefault(); open(); }));
panel.querySelector('.x').onclick = () => panel.classList.remove('open');
addEventListener('keydown', e => { if (e.key === 'Escape') panel.classList.remove('open'); });
}
