// Welcome screen: shows people who open the site in a browser how to keep it as an app on their device.
// It never appears inside the installed app, in an iframe, or again after "continue in the browser".
// The device logic is shared by all my projects; the scene, colours and words below belong to this one.
(() => {
  const W = {
    id: "tellal", name: "tellal", icon: "icons/icon-192.png", quiet: "appkit.install.dismissed",
    tr: ["Haftan bir dokunuş uzağında.","Tellal tam ekran açılır, onayını bekleyen paylaşımlar hemen karşında olur."],
    en: ["Your week, one tap away.","Tellal opens full screen, with the posts waiting for your approval right in front of you."],
    css: `dialog{--bg:#f5f5f8;--ink:#101118;--soft:#5b5e6c;--accent:#5847e6;--line:rgba(16,17,24,.13);--chip:#ebe8ff;--btn:linear-gradient(120deg,#5b5ff6,#8d50ee 60%,#c94aa8);--btn-ink:#fff;--r:15px;--text:Geist,system-ui,sans-serif;--head:Bricolage,Geist,system-ui,sans-serif;--w:700;--ls:-.035em;--lh:1.02}h2{font-size:clamp(31px,9vw,44px)}@keyframes c{from{opacity:0;transform:translateY(26px)}}.card{animation:c .5s cubic-bezier(.2,.8,.3,1) both}@keyframes pop{from{opacity:0;transform:scale(.4) rotate(-10deg)}}.pop{transform-origin:245px 240px;animation:pop .6s .75s cubic-bezier(.2,1.500,.4,1) both}`,
    scene: (icon) => `<svg viewBox="0 0 600 480" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5b5ff6"/><stop offset=".55" stop-color="#9b5cf6"/><stop offset="1" stop-color="#f0569b"/></linearGradient><radialGradient id="h"><stop offset="0" stop-color="#9b5cf6" stop-opacity=".34"/><stop offset="1" stop-color="#9b5cf6" stop-opacity="0"/></radialGradient></defs><rect x="-600" y="-600" width="1800" height="1700" fill="#f1f0f8"/><circle cx="245" cy="240" r="270" fill="url(#h)"/><g class="card" style="animation-delay:0.00s"><rect x="86" y="70" width="98" height="106" rx="18" fill="#fff"/><rect x="98" y="82" width="74" height="50" rx="10" fill="#e9e6ff"/><circle cx="113" cy="107" r="8" fill="#8f80f8" opacity=".55"/><rect x="98" y="144" width="43.8" height="6" rx="3" fill="#d4d5df"/><rect x="98" y="156" width="48" height="6" rx="3" fill="#e5e6ec"/></g><g class="card" style="animation-delay:0.05s"><rect x="196" y="70" width="98" height="106" rx="18" fill="#fff"/><rect x="208" y="82" width="74" height="50" rx="10" fill="#ffe3ef"/><circle cx="236" cy="107" r="10" fill="#f0569b" opacity=".55"/><rect x="208" y="144" width="63.4" height="6" rx="3" fill="#d4d5df"/><rect x="208" y="156" width="32" height="6" rx="3" fill="#e5e6ec"/></g><g class="card" style="animation-delay:0.10s"><rect x="306" y="70" width="98" height="106" rx="18" fill="#fff"/><rect x="318" y="82" width="74" height="50" rx="10" fill="#e4f4f3"/><circle cx="359" cy="107" r="12" fill="#0f9b95" opacity=".55"/><rect x="318" y="144" width="34" height="6" rx="3" fill="#d4d5df"/><rect x="318" y="156" width="44" height="6" rx="3" fill="#e5e6ec"/></g><g class="card" style="animation-delay:0.15s"><rect x="416" y="70" width="98" height="106" rx="18" fill="#fff"/><rect x="428" y="82" width="74" height="50" rx="10" fill="#efeaff"/><circle cx="446" cy="107" r="14" fill="#5b5ff6" opacity=".55"/><rect x="428" y="144" width="73.19999999999999" height="6" rx="3" fill="#d4d5df"/><rect x="428" y="156" width="25" height="6" rx="3" fill="#e5e6ec"/></g><g class="card" style="animation-delay:0.20s"><rect x="86" y="188" width="98" height="106" rx="18" fill="#fff"/><rect x="98" y="200" width="74" height="50" rx="10" fill="#e9e6ff"/><circle cx="129" cy="225" r="8" fill="#8f80f8" opacity=".55"/><rect x="98" y="262" width="50.8" height="6" rx="3" fill="#d4d5df"/><rect x="98" y="274" width="36" height="6" rx="3" fill="#e5e6ec"/></g><g class="card" style="animation-delay:0.30s"><rect x="306" y="188" width="98" height="106" rx="18" fill="#fff"/><rect x="318" y="200" width="74" height="50" rx="10" fill="#e4f4f3"/><circle cx="339" cy="225" r="12" fill="#0f9b95" opacity=".55"/><rect x="318" y="262" width="41" height="6" rx="3" fill="#d4d5df"/><rect x="318" y="274" width="41" height="6" rx="3" fill="#e5e6ec"/></g><g class="card" style="animation-delay:0.35s"><rect x="416" y="188" width="98" height="106" rx="18" fill="#fff"/><rect x="428" y="200" width="74" height="50" rx="10" fill="#efeaff"/><circle cx="462" cy="225" r="14" fill="#5b5ff6" opacity=".55"/><rect x="428" y="262" width="56.4" height="6" rx="3" fill="#d4d5df"/><rect x="428" y="274" width="20" height="6" rx="3" fill="#e5e6ec"/></g><g class="card" style="animation-delay:0.40s"><rect x="86" y="306" width="98" height="106" rx="18" fill="#fff"/><rect x="98" y="318" width="74" height="50" rx="10" fill="#e9e6ff"/><circle cx="145" cy="343" r="8" fill="#8f80f8" opacity=".55"/><rect x="98" y="380" width="43.8" height="6" rx="3" fill="#d4d5df"/><rect x="98" y="392" width="48" height="6" rx="3" fill="#e5e6ec"/></g><g class="card" style="animation-delay:0.45s"><rect x="196" y="306" width="98" height="106" rx="18" fill="#fff"/><rect x="208" y="318" width="74" height="50" rx="10" fill="#ffe3ef"/><circle cx="232" cy="343" r="10" fill="#f0569b" opacity=".55"/><rect x="208" y="380" width="63.4" height="6" rx="3" fill="#d4d5df"/><rect x="208" y="392" width="32" height="6" rx="3" fill="#e5e6ec"/></g><g class="card" style="animation-delay:0.50s"><rect x="306" y="306" width="98" height="106" rx="18" fill="#fff"/><rect x="318" y="318" width="74" height="50" rx="10" fill="#e4f4f3"/><circle cx="355" cy="343" r="12" fill="#0f9b95" opacity=".55"/><rect x="318" y="380" width="34" height="6" rx="3" fill="#d4d5df"/><rect x="318" y="392" width="44" height="6" rx="3" fill="#e5e6ec"/></g><g class="card" style="animation-delay:0.55s"><rect x="416" y="306" width="98" height="106" rx="18" fill="#fff"/><rect x="428" y="318" width="74" height="50" rx="10" fill="#efeaff"/><circle cx="478" cy="343" r="14" fill="#5b5ff6" opacity=".55"/><rect x="428" y="380" width="73.19999999999999" height="6" rx="3" fill="#d4d5df"/><rect x="428" y="392" width="25" height="6" rx="3" fill="#e5e6ec"/></g><g class="pop"><rect x="184" y="176" width="122" height="130" rx="26" fill="url(#a)"/><circle cx="302" cy="182" r="17" fill="#101118"/><path d="M295 182l5 5 9-10" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><g class="ic"><clipPath id="k"><rect x="207" y="203" width="76" height="76" rx="18"/></clipPath><image href="${icon}" x="207" y="203" width="76" height="76" clip-path="url(#k)"/></g></g></svg>`
  };
  const N = navigator, UA = N.userAgent, KEY = 'welcome.' + W.id, force = /[?&]welcome\b/.test(location.search);
  const get = (k) => { try { return localStorage.getItem(k); } catch { return '1'; } }, set = (k, v) => { try { localStorage.setItem(k, v); } catch { /* private window */ } };
  let bip = null; const waiting = [];
  addEventListener('beforeinstallprompt', (e) => { e.preventDefault(); bip = e; waiting.splice(0).forEach((f) => f()); });
  const app = ['standalone', 'fullscreen', 'minimal-ui', 'window-controls-overlay'].some((m) => matchMedia(`(display-mode: ${m})`).matches) || N.standalone === true;
  // Links that point at something inside the site (a shared level, a section) open it straight away.
  if (!force && (app || window.top !== window || get(KEY) || location.hash.length > 1 || N.webdriver || /bot|crawl|spider|slurp|lighthouse|facebookexternalhit|whatsapp|preview/i.test(UA) || !/^https?:/.test(location.protocol))) return;

  const ios = /iPhone|iPad|iPod/.test(UA) || (/Macintosh/.test(UA) && N.maxTouchPoints > 1), android = /Android/.test(UA), mac = /Macintosh/.test(UA) && !ios, win = /Windows/.test(UA);
  const firefox = /Firefox\//.test(UA), safari = /Safari\//.test(UA) && !/Chrom|CriOS|FxiOS|Edg|OPR/.test(UA);
  const inApp = (ios || android) && (/Instagram|FBAN|FBAV|FB_IAB|Line\/|Twitter|TikTok|musical_ly|Snapchat|LinkedInApp|GSA\//.test(UA) || (android && /; wv\)/.test(UA)));
  const place = ios || android ? 'home' : mac ? 'dock' : 'desk';
  let steps = !('BeforeInstallPromptEvent' in window) || inApp, done = false;
  const T = {
    tr: {
      go: { home: 'Ana ekrana ekle', dock: 'Mac’ine yükle', desk: win ? 'Bilgisayarına yükle' : 'Cihazına yükle' }, copy: 'Adresi kopyala', copied: 'Kopyalandı', skip: W.game ? 'Tarayıcıda oyna' : 'Tarayıcıda devam et', done: 'Eklendi. Artık kendi simgesinden açabilirsin.',
      ios: [['share', 'Paylaş düğmesine dokun', safari ? 'Görünmüyorsa önce üç noktaya dokun' : 'Adres çubuğunda ya da menüde'], ['add', 'Ana Ekrana Ekle’yi seç'], ['ok', 'Ekle’ye dokun, oradan aç']],
      android: [['dots', 'Tarayıcının menüsünü aç', 'Çoğunda üç nokta'], ['add', 'Ana ekrana ekle’yi seç', 'Uygulamayı yükle de yazabilir'], ['ok', 'Onayla, oradan aç']],
      safari: [['share', 'Paylaş düğmesine tıkla', 'Ya da üstten Dosya menüsünü aç'], ['add', 'Dock’a Ekle’yi seç', 'macOS Sonoma ve sonrasında var'], ['ok', 'Ekle’ye tıkla, Dock’tan aç']],
      chrome: [['down', 'Adres çubuğunun sağındaki yükleme simgesine tıkla'], ['ok', 'Yükle’ye bas'], ['add', mac ? 'Dock’taki simgeye sağ tıkla, Dock’ta Tut’u seç' : win ? 'Sorunca görev çubuğuna sabitle' : 'Uygulamalarından aç']],
      firefox: [['out', mac ? 'Sayfayı Safari ya da Chrome’da aç' : 'Sayfayı Edge ya da Chrome’da aç'], [mac ? 'add' : 'down', mac ? 'Paylaş menüsünden Dock’a Ekle’yi seç' : 'Adres çubuğundaki yükleme simgesine tıkla']],
      inapp: [['dots', 'Köşedeki üç noktaya dokun'], ['out', ios ? 'Tarayıcıda aç’ı seç' : 'Chrome’da aç’ı seç', 'Ya da adresi kopyalayıp tarayıcına yapıştır']]
    },
    en: {
      go: { home: 'Add to home screen', dock: 'Install on your Mac', desk: win ? 'Install on your PC' : 'Install on this device' }, copy: 'Copy the address', copied: 'Copied', skip: W.game ? 'Play in the browser' : 'Continue in the browser', done: 'Added. Open it from its own icon from now on.',
      ios: [['share', 'Tap the Share button', safari ? 'If it is hidden, tap the three dots first' : 'In the address bar or the menu'], ['add', 'Choose Add to Home Screen'], ['ok', 'Tap Add, then open it from there']],
      android: [['dots', 'Open the browser menu', 'Usually three dots'], ['add', 'Choose Add to home screen', 'It may say Install app'], ['ok', 'Confirm, then open it from there']],
      safari: [['share', 'Click the Share button', 'Or open the File menu at the top'], ['add', 'Choose Add to Dock', 'On macOS Sonoma and later'], ['ok', 'Click Add, then open it from the Dock']],
      chrome: [['down', 'Click the install icon at the right of the address bar'], ['ok', 'Press Install'], ['add', mac ? 'Right click its Dock icon and choose Keep in Dock' : win ? 'Pin it to the taskbar when asked' : 'Open it from your apps']],
      firefox: [['out', mac ? 'Open this page in Safari or Chrome' : 'Open this page in Edge or Chrome'], [mac ? 'add' : 'down', mac ? 'Choose Add to Dock from the Share menu' : 'Click the install icon in the address bar']],
      inapp: [['dots', 'Tap the three dots in the corner'], ['out', ios ? 'Choose Open in browser' : 'Choose Open in Chrome', 'Or copy the address and paste it into your browser']]
    }
  };
  const route = inApp ? 'inapp' : ios ? 'ios' : android ? 'android' : mac && safari ? 'safari' : firefox ? 'firefox' : 'chrome';
  const I = { share: 'M12 14.5V3M8 6.500 12 3l4 3.500M7.500 10H5v11h14V10h-2.500', add: 'M4.500 4.500h15v15h-15zM12 8.500v7M8.500 12h7', ok: 'M5 12.500l4.500 4.500L19 7.500', dots: 'M12 5v.1M12 12v.1M12 19v.1', out: 'M14 4h6v6M20 4l-9 9M11 5H4.500v14.500H19V13', down: 'M4 5h16v11H4zM9 20h6M12 7.500v5.500M9.500 10.500 12 13l2.500-2.500' };
  const icon = (k) => `<svg class="i i-${k}" viewBox="0 0 24 24" aria-hidden="true"><path d="${I[k]}"/></svg>`;
  const lang = () => (/^en/i.test(new URLSearchParams(location.search).get('lang') || document.documentElement.lang || N.language) ? 'en' : 'tr');

  const host = document.createElement('div'), root = host.attachShadow({ mode: 'open' }), base = document.currentScript?.src || location.href;
  host.id = 'install-welcome';
  // Keys and taps on this screen are not meant for the page underneath.
  for (const t of ['keydown', 'keyup', 'keypress', 'pointerdown', 'pointerup', 'mousedown', 'mouseup', 'click', 'touchstart', 'touchend', 'wheel']) host.addEventListener(t, (e) => e.stopPropagation(), { passive: true });
  root.innerHTML = `<style>
dialog{all:unset;position:fixed;inset:0;display:none;box-sizing:border-box;width:100%;height:100%;overflow:auto;overscroll-behavior:contain;background:var(--bg);color:var(--ink);font:400 16px/1.45 var(--text);-webkit-font-smoothing:antialiased;-webkit-tap-highlight-color:transparent}
dialog[open]{display:grid;grid-template-rows:minmax(230px,1fr) auto}dialog::backdrop{background:var(--bg)}
*{box-sizing:border-box}.scene{position:relative;overflow:hidden;min-height:0}.scene>svg{position:absolute;inset:0;width:100%;height:100%;display:block}
.panel{width:100%;max-width:500px;margin:0 auto;padding:22px max(22px,env(safe-area-inset-right)) calc(16px + env(safe-area-inset-bottom)) max(22px,env(safe-area-inset-left))}
.name{margin:0 0 4px;color:var(--accent);font:600 16px/1.3 var(--text)}
h2{margin:0 0 8px;font:var(--w,600) clamp(28px,8.2vw,38px)/var(--lh,1.1) var(--head);letter-spacing:var(--ls,-.015em);text-wrap:balance;outline:0}
.lead{margin:0;color:var(--soft)}
ol{list-style:none;margin:14px 0 0;padding:0}li{display:grid;grid-template-columns:42px 1fr;gap:14px;align-items:center;min-height:58px;padding:7px 0}li+li{border-top:1px solid var(--line)}
li b{display:block;font-weight:600;line-height:1.3}li small{color:var(--soft);font-size:14px}
.i{width:42px;height:42px;padding:10px;border-radius:var(--r);background:var(--chip);fill:none;stroke:var(--accent);stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}.i-dots{stroke-width:3.2}
button{all:unset;box-sizing:border-box;display:block;width:100%;min-height:50px;padding:12px 18px;text-align:center;cursor:pointer;font:600 17px/1.3 var(--text)}
.go{margin-top:18px;background:var(--btn);color:var(--btn-ink);border-radius:var(--br,var(--r))}.skip{margin-top:8px;color:var(--ink);border-radius:var(--br,var(--r));box-shadow:inset 0 0 0 1px var(--line)}
button:focus-visible{outline:3px solid var(--accent);outline-offset:3px}[hidden]{display:none!important}
@media (min-width:860px){dialog[open]{grid-template:minmax(100%,auto)/1.15fr 1fr}.panel{align-self:center;padding:36px 44px}}
@media (max-width:859px) and (max-height:620px){dialog[open]{grid-template-rows:minmax(110px,1fr) auto}.panel{padding-top:12px;padding-bottom:calc(10px + env(safe-area-inset-bottom))}dialog h2{font-size:26px;margin-bottom:4px}dialog .lead{font-size:15px;line-height:1.35}ol{margin-top:6px}li{min-height:44px;padding:4px 0;grid-template-columns:36px 1fr}.i{width:36px;height:36px;padding:8px}button{min-height:46px;padding:9px 16px}.go{margin-top:12px}}
@media (max-width:859px) and (max-height:480px) and (orientation:landscape){dialog[open]{grid-template:minmax(100%,auto)/.8fr 1fr}.panel{align-self:center}.name{font-size:14px;margin:0}li small{display:none}dialog li{min-height:40px;padding:2px 0}}
@media (min-width:860px) and (max-height:480px){.panel{padding:12px max(44px,env(safe-area-inset-right)) 12px 44px}dialog h2{font-size:28px;margin-bottom:4px}ol{margin-top:6px}li{min-height:44px;padding:3px 0}li small{display:none}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important}}
${W.css}</style><dialog aria-labelledby="t"><div class="scene" aria-hidden="true"></div><div class="panel"><p class="name"></p><h2 id="t" tabindex="-1" autofocus></h2><p class="lead" role="status"></p><ol></ol><button class="go" type="button"></button><button class="skip" type="button"></button></div></dialog>`;
  const $ = (s) => root.querySelector(s), d = $('dialog');
  $('.scene').innerHTML = W.scene(new URL(W.icon, base).href);
  function draw() {
    const l = lang(), t = T[l], c = W[l]; host.lang = l;
    $('.name').textContent = W.name; $('h2').textContent = c[0]; $('.lead').textContent = done ? t.done : c[1];
    $('ol').hidden = done || !steps; $('ol').innerHTML = t[route].map(([k, a, b]) => `<li>${icon(k)}<span><b>${a}</b>${b ? `<small>${b}</small>` : ''}</span></li>`).join('');
    $('.go').hidden = done || (steps && !inApp); $('.go').textContent = inApp ? t.copy : t.go[place]; $('.skip').textContent = t.skip;
  }
  $('.go').onclick = async () => {
    if (inApp) { const a = location.origin + location.pathname; try { await N.clipboard.writeText(a); $('.go').textContent = T[lang()].copied; } catch { prompt('', a); } return; }
    // Chromium sends its install request a moment after the page loads; without one, show the manual steps.
    if (!bip) await new Promise((f) => { waiting.push(f); setTimeout(f, 900); });
    const e = bip; bip = null; let ok = false;
    if (e) try { await e.prompt(); ok = (await e.userChoice).outcome === 'accepted'; } catch { /* already used */ }
    if (!ok) { steps = true; draw(); }
  };
  const close = () => { set(KEY, '1'); watch.disconnect(); langs.disconnect(); if (d.open) d.close(); host.remove(); };
  $('.skip').onclick = close; d.addEventListener('cancel', (e) => { e.preventDefault(); close(); });
  addEventListener('appinstalled', () => { done = true; draw(); });
  // Some pages open their own first-run dialog; this screen stays on top and theirs waits underneath.
  const watch = new MutationObserver((m) => { if (m.some((x) => x.target !== d && x.target.matches?.('dialog[open]')) && d.open) { d.close(); d.showModal(); $('h2').focus(); } });
  const langs = new MutationObserver(draw);
  const show = () => {
    // The project's own smaller install hint would ask the same thing again.
    if (W.quiet) set(W.quiet, String(Date.now() + 3650 * 864e5));
    document.body.append(host); draw(); d.showModal(); watch.observe(document.body, { subtree: true, attributes: true, attributeFilter: ['open'] }); langs.observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] }); };
  if (document.body) show(); else new MutationObserver((_, o) => { if (document.body) { o.disconnect(); show(); } }).observe(document.documentElement, { childList: true });
})();
