// Sonda strony — kurs „strona przez rozmowę", krok budowy.
// Uruchamiana W KONTEKŚCIE STRONY narzędziem przeglądarki (javascript_tool /
// Playwright evaluate) po ustawieniu viewportu przez sterownik. Zwraca JSON
// z pomiarami DOM; nie zmienia strony trwale (test klasy `js` przywraca stan).
// Sterownik hosta odpowiada za: viewport, konsolę, sieć, zrzuty, emulacje.
// Każdy pomiar, którego tu nie da się wykonać, ma pole `zmierzono: false`.
//
// Użycie: wklej cały plik jako wyrażenie — ostatnia linia zwraca string JSON.
// Progi: kontrast tekstu 4,5 (duży tekst ≥ 24 px lub pogrubiony ≥ 18,66 px: 3),
// cele dotykowe 44×44, pola formularza ≥ 16 px.

(() => {
  const de = document.documentElement;
  const wynik = { viewport: { w: innerWidth, h: innerHeight, hidden: document.hidden, url: location.href }, problemy: [], pomiary: {} };
  const problem = (kod, opis, dane) => wynik.problemy.push({ kod, opis, ...(dane || {}) });
  const opis = (e) => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.className && typeof e.className === 'string' ? '.' + e.className.trim().split(/\s+/).slice(0, 2).join('.') : '');
  const celowoUkryty = (e) => !!e.closest('.sr-only,.honeypot');
  // widoczny = ma rozmiar, nie jest ukryty i nie stoi celowo poza DOKUMENTEM (sr-only, honeypot: left ≪ 0);
  // liczone względem dokumentu (+scrollX/scrollY), żeby wynik nie zależał od pozycji przewinięcia
  const widoczny = (e) => { if (celowoUkryty(e)) return false; const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && s.opacity !== '0' && r.right + scrollX > 0 && r.bottom + scrollY > -1; };
  const przyciety = (e) => { for (let a = e.parentElement; a && a !== document.body; a = a.parentElement) { const o = getComputedStyle(a); if (/(hidden|clip)/.test(o.overflowX) || /(hidden|clip)/.test(o.overflow)) return true; } return false; };

  // ── 1. przewijanie poziome i elementy poza viewportem ──
  wynik.pomiary.przewijanie = { scrollWidth: de.scrollWidth, clientWidth: de.clientWidth, ok: de.scrollWidth <= de.clientWidth };
  if (!wynik.pomiary.przewijanie.ok) problem('przewijanie-poziome', 'scrollWidth > clientWidth', wynik.pomiary.przewijanie);
  // liczą się elementy, które REALNIE wystają (nie: celowo schowane poza ekranem, nie: przycięte przez overflow hidden/clip przodka)
  const poza = [...document.querySelectorAll('body *')].filter(e => { if (celowoUkryty(e)) return false; const r = e.getBoundingClientRect(); if (r.width === 0 || r.right <= 0) return false; if (!(r.right > de.clientWidth + 2 || r.left < -2)) return false; if (getComputedStyle(e).position === 'fixed') return false; return !przyciety(e); }).map(e => ({ el: opis(e), right: Math.round(e.getBoundingClientRect().right), left: Math.round(e.getBoundingClientRect().left) }));
  wynik.pomiary.pozaViewportem = poza.slice(0, 20);
  poza.forEach(p => problem('poza-viewportem', 'element wystaje poza szerokość okna', p));

  // ── 2. kontrast (kolor tekstu vs efektywne tło; warstwa/obraz/wideo = NIE ZMIERZONO) ──
  const parse = (c) => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const [r, g, b, a = 1] = m[1].split(',').map(parseFloat); return { r, g, b, a }; };
  const lum = ({ r, g, b }) => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
  const ratio = (a, b) => { const [l1, l2] = [lum(a), lum(b)].sort((x, y) => y - x); return (l1 + 0.05) / (l2 + 0.05); };
  const blend = (fg, bg) => ({ r: fg.r * fg.a + bg.r * (1 - fg.a), g: fg.g * fg.a + bg.g * (1 - fg.a), b: fg.b * fg.a + bg.b * (1 - fg.a), a: 1 });
  const tloElementu = (e) => {
    let warstwa = false, kolor = null, el = e;
    while (el && el !== document) {
      const s = getComputedStyle(el);
      if (s.backgroundImage && s.backgroundImage !== 'none') warstwa = true;
      if (el.tagName === 'VIDEO' || el.querySelector?.(':scope > video, :scope > img.tlo, :scope > picture')) warstwa = true;
      const bg = parse(s.backgroundColor);
      if (bg && bg.a > 0) { if (bg.a >= 1) { kolor = kolor ? blend(kolor, bg) : bg; break; } kolor = kolor ? blend(kolor, bg) : bg; }
      el = el.parentElement;
    }
    if (!kolor || kolor.a < 1) { const body = parse(getComputedStyle(document.body).backgroundColor); const html = parse(getComputedStyle(de).backgroundColor); const baza = (body && body.a >= 1) ? body : (html && html.a >= 1 ? html : { r: 255, g: 255, b: 255, a: 1 }); kolor = kolor ? blend(kolor, baza) : baza; }
    return { kolor, warstwa };
  };
  const probki = []; let minKontrast = Infinity;
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, { acceptNode: n => n.nodeValue.trim().length >= 2 && n.parentElement && !['SCRIPT', 'STYLE', 'NOSCRIPT', 'TEMPLATE'].includes(n.parentElement.tagName) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT });
  const widziane = new Set();
  for (let n = walker.nextNode(); n; n = walker.nextNode()) {
    const e = n.parentElement; if (widziane.has(e) || !widoczny(e)) continue; widziane.add(e);
    const s = getComputedStyle(e); const fg = parse(s.color); if (!fg) continue;
    const { kolor: bg, warstwa } = tloElementu(e);
    const px = parseFloat(s.fontSize); const bold = parseInt(s.fontWeight, 10) >= 700;
    const duzy = px >= 24 || (bold && px >= 18.66); const prog = duzy ? 3 : 4.5;
    const k = ratio(fg.a < 1 ? blend(fg, bg) : fg, bg);
    const probka = { el: opis(e), tekst: n.nodeValue.trim().slice(0, 30), kontrast: +k.toFixed(2), prog, px, warstwa, zmierzono: !warstwa };
    probki.push(probka);
    if (!warstwa) { minKontrast = Math.min(minKontrast, k); if (k < prog) problem('kontrast', 'kontrast poniżej progu', probka); }
  }
  wynik.pomiary.kontrast = { min: minKontrast === Infinity ? null : +minKontrast.toFixed(2), probek: probki.length, naWarstwie: probki.filter(p => p.warstwa).map(p => p.el).slice(0, 10), ponizej: probki.filter(p => !p.warstwa && p.kontrast < p.prog).slice(0, 20) };

  // ── 3. cele dotykowe ──
  const cele = [...document.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button]')].filter(widoczny);
  const male = cele.filter(e => { const r = e.getBoundingClientRect(); const wTekscie = e.tagName === 'A' && e.parentElement && ['P', 'LI', 'TD', 'FIGCAPTION', 'SMALL', 'SPAN'].includes(e.parentElement.tagName) && getComputedStyle(e).display === 'inline'; return !wTekscie && (r.width < 44 || r.height < 44); }).map(e => { const r = e.getBoundingClientRect(); return { el: opis(e), w: Math.round(r.width), h: Math.round(r.height) }; });
  wynik.pomiary.celeDotykowe = { razem: cele.length, ponizej44: male.slice(0, 20) };
  male.forEach(m => problem('cel-dotykowy', 'element interaktywny mniejszy niż 44×44', m));

  // ── 4. obrazy i wideo ──
  const obrazy = [...document.images].map(img => ({ src: img.getAttribute('src'), alt: img.getAttribute('alt'), w: img.getAttribute('width'), h: img.getAttribute('height'), naturalW: img.naturalWidth, naturalH: img.naturalHeight, complete: img.complete, loading: img.getAttribute('loading'), fetchpriority: img.getAttribute('fetchpriority'), decoding: img.getAttribute('decoding') }));
  wynik.pomiary.obrazy = obrazy;
  obrazy.forEach(o => {
    if (o.alt === null) problem('img-bez-alt', 'obraz bez atrybutu alt', { src: o.src });
    if (!o.w || !o.h) problem('img-bez-wymiarow', 'obraz bez width/height', { src: o.src });
    if (o.complete && o.naturalW && o.w && (+o.w !== o.naturalW || +o.h !== o.naturalH)) problem('img-wymiary', 'width/height ≠ naturalne wymiary pliku', o);
    if (o.complete && o.naturalW === 0) problem('img-nie-zaladowany', 'obraz nie załadował się', { src: o.src });
  });
  wynik.pomiary.wideo = [...document.querySelectorAll('video')].map(v => {
    const pauza = document.querySelector(`[aria-controls="${v.id}"]`) || v.parentElement?.querySelector('button[aria-pressed]');
    const d = { id: v.id, muted: v.muted, loop: v.loop, playsinline: v.hasAttribute('playsinline'), preload: v.getAttribute('preload'), poster: v.getAttribute('poster'), ariaHidden: v.getAttribute('aria-hidden'), ariaLabel: v.getAttribute('aria-label'), przyciskPauzy: !!pauza, paused: v.paused, w: v.getAttribute('width'), h: v.getAttribute('height') };
    if (!d.muted || !d.loop || !d.playsinline) problem('wideo-atrybuty', 'wideo bez muted/loop/playsinline', d);
    if (d.preload !== 'none') problem('wideo-preload', 'wideo bez preload="none"', d);
    if (!d.poster) problem('wideo-poster', 'wideo bez postera', d);
    if (!d.przyciskPauzy) problem('wideo-pauza', 'brak przycisku pauzy (aria-controls / aria-pressed)', d);
    if (!d.ariaHidden && !d.ariaLabel) problem('wideo-nazwa', 'wideo bez aria-hidden (dekoracyjne) ani aria-label', d);
    return d;
  });

  // ── 5. fonty i polskie znaki ──
  const rodziny = [...new Set([...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/["']/g, '')))];
  const znaki = 'ąćęłńóśźżĄĆĘŁŃÓŚŹŻ';
  const szer = (fam) => { const c = document.createElement('canvas').getContext('2d'); c.font = `20px ${fam}`; return c.measureText(znaki).width; };
  const polskie = rodziny.map(f => ({ rodzina: f, szerokosc: szer(`"${f}"`), zapasSerif: szer('serif'), zapasSans: szer('sans-serif'), ok: szer(`"${f}", serif`) !== szer('serif') && szer(`"${f}", sans-serif`) !== szer('sans-serif') }));
  wynik.pomiary.fonty = { zaladowane: rodziny, niezaladowane: [...document.fonts].filter(f => f.status !== 'loaded').map(f => f.family + ':' + f.status), polskieZnaki: polskie };
  polskie.filter(p => !p.ok).forEach(p => problem('font-polskie-znaki', 'polskie znaki nie renderują się krojem docelowym', p));

  // ── 6. zasoby spoza własnego źródła (DOM + performance) ──
  const wlasne = location.origin;
  const zewn = new Set();
  document.querySelectorAll('link[href],script[src]:not([data-sonda]),img[src],source[src],video[src],video[poster],iframe[src]').forEach(e => { const u = e.getAttribute('src') || e.getAttribute('href') || e.getAttribute('poster'); try { const a = new URL(u, location.href); if (a.origin !== wlasne && a.protocol.startsWith('http')) zewn.add(a.href); } catch (_) {} });
  // wpisy performance filtrowane jak DOM: tylko http(s) — inline `data:` (ziarno
  // tła z umowy) ma origin "null" i fałszywie wpadał jako obcy host (18.08 wieczór)
  (performance.getEntriesByType('resource') || []).forEach(r => { try { const a = new URL(r.name); if (a.protocol.startsWith('http') && a.origin !== wlasne) zewn.add(r.name); } catch (_) {} });
  wynik.pomiary.zasobyZewnetrzne = [...zewn];
  [...zewn].forEach(u => problem('obcy-host', 'zasób ładowany z obcego hosta', { url: u }));
  const linkiZewn = [...document.querySelectorAll('a[href^="http"]')].map(a => a.href).filter(h => !h.startsWith(wlasne)).filter(h => !/^https:\/\/wa\.me\//.test(h));
  wynik.pomiary.linkiWychodzace = [...new Set(linkiZewn)];

  // ── 7. struktura i dostępność ──
  const h1 = document.querySelectorAll('h1').length;
  const naglowki = [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].map(h => +h.tagName[1]);
  let skok = null; for (let i = 1; i < naglowki.length; i++) if (naglowki[i] > naglowki[i - 1] + 1) { skok = `${naglowki[i - 1]}→${naglowki[i]}`; break; }
  // pierwszy fokusowalny w KOLEJNOŚCI DOM (skip link stoi poza ekranem do czasu fokusu — nie filtruj go przez `widoczny`)
  const fokusowalne = [...document.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,summary,[tabindex]')].filter(e => e.getAttribute('tabindex') !== '-1' && !e.closest('[hidden]') && getComputedStyle(e).display !== 'none' && getComputedStyle(e).visibility !== 'hidden');
  const pierwszy = fokusowalne[0];
  const skipLink = pierwszy && pierwszy.tagName === 'A' && (pierwszy.getAttribute('href') || '').startsWith('#') && document.querySelector(pierwszy.getAttribute('href'));
  wynik.pomiary.struktura = { lang: de.getAttribute('lang'), h1, skokNaglowka: skok, main: !!document.querySelector('main'), nav: document.querySelectorAll('nav').length, navBezLabel: [...document.querySelectorAll('nav')].filter(n => !n.getAttribute('aria-label')).length, header: !!document.querySelector('header'), footer: !!document.querySelector('footer'), skipLink: !!skipLink, pierwszyFokus: pierwszy ? opis(pierwszy) : null, ariaCurrent: !!document.querySelector('[aria-current="page"]'), title: document.title, description: document.querySelector('meta[name="description"]')?.content || null, viewportMeta: !!document.querySelector('meta[name="viewport"]'), themeColor: document.querySelector('meta[name="theme-color"]')?.content || null, favicony: [...document.querySelectorAll('link[rel~="icon"],link[rel="apple-touch-icon"]')].map(l => l.getAttribute('href')) };
  if (de.getAttribute('lang') !== 'pl') problem('lang', 'brak lang="pl"');
  if (h1 !== 1) problem('h1', `liczba h1 = ${h1}`);
  if (skok) problem('naglowki-skok', 'przeskok poziomu nagłówka', { skok });
  if (!skipLink) problem('skip-link', 'pierwszy fokusowalny element nie jest linkiem „przewiń do treści”', { pierwszy: pierwszy ? opis(pierwszy) : null });
  if (!wynik.pomiary.struktura.main) problem('main', 'brak <main>');
  const menuBtn = document.querySelector('button[aria-expanded]');
  wynik.pomiary.menu = menuBtn ? { el: opis(menuBtn), ariaControls: menuBtn.getAttribute('aria-controls'), celIstnieje: !!document.getElementById(menuBtn.getAttribute('aria-controls') || '') } : null;
  if (menuBtn && !wynik.pomiary.menu.celIstnieje) problem('menu-aria-controls', 'przycisk menu bez działającego aria-controls', wynik.pomiary.menu);

  // ── 8. formularz ──
  const pola = [...document.querySelectorAll('input:not([type=hidden]):not([type=submit]),select,textarea')].filter(widoczny).map(p => { const s = getComputedStyle(p); const label = p.labels && p.labels.length ? p.labels[0].textContent.trim() : (p.getAttribute('aria-label') || null); return { el: opis(p), name: p.name, type: p.type, label, fontSize: parseFloat(s.fontSize), autocomplete: p.getAttribute('autocomplete'), inputmode: p.getAttribute('inputmode'), required: p.required }; });
  wynik.pomiary.formularz = { pola, form: !!document.querySelector('form'), method: document.querySelector('form')?.getAttribute('method'), action: document.querySelector('form')?.getAttribute('action'), enctype: document.querySelector('form')?.getAttribute('enctype'), ariaLive: !!document.querySelector('form [aria-live], form ~ [aria-live], [aria-live]') };
  pola.forEach(p => { if (!p.label) problem('pole-bez-etykiety', 'pole formularza bez <label>', p); if (p.fontSize < 16) problem('pole-16px', 'pole formularza poniżej 16 px (Safari przybliża)', p); if (p.name && /\s/.test(p.name)) problem('pole-nazwa-spacja', 'nazwa pola ze spacją (PHP zamieni na _)', p); });
  if (wynik.pomiary.formularz.form && document.querySelector('form input[type=file]') && wynik.pomiary.formularz.enctype !== 'multipart/form-data') problem('form-enctype', 'formularz z plikiem bez enctype multipart/form-data');

  // ── 9. ujawnianie sekcji: klasa js, IO, test awaryjny ──
  const rv = [...document.querySelectorAll('.rv')];
  const rvOn = rv.filter(e => e.classList.contains('on')).length;
  const mialJs = de.classList.contains('js');
  let bezJs = null;
  if (rv.length) {
    const stylTestu = document.createElement('style');
    stylTestu.setAttribute('data-sonda-bez-js', '');
    stylTestu.textContent = '*,*::before,*::after{transition:none!important;animation:none!important}';
    document.head.appendChild(stylTestu);
    de.classList.remove('js'); void de.offsetWidth;
    bezJs = rv.map(e => getComputedStyle(e).opacity);
    if (mialJs) { de.classList.add('js'); void de.offsetWidth; }
    stylTestu.remove();
  }
  wynik.pomiary.ujawnianie = { rv: rv.length, rvOn, klasaJs: mialJs, ioZmierzono: !document.hidden, bezJsOpacity1: bezJs ? bezJs.every(o => o === '1') : null };
  if (bezJs && !bezJs.every(o => o === '1')) problem('bez-js-ukryte', 'po zdjęciu klasy js sekcje .rv pozostają niewidoczne (ukrywanie poza .js)', { opacity: bezJs.slice(0, 5) });
  if (rv.length && !document.hidden && rvOn !== rv.length) problem('io-nie-odpalil', 'panel widoczny, a nie wszystkie sekcje .rv dostały klasę on (przewiń progresywnie przed pomiarem)', { rv: rv.length, rvOn });

  // ── 10. proweniencja tekstów: węzły tekstowe poza [data-zrodlo] ──
  const bezZrodla = [];
  const w2 = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, { acceptNode: n => n.parentElement && !['SCRIPT', 'STYLE', 'NOSCRIPT', 'TEMPLATE'].includes(n.parentElement.tagName) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT });
  for (let n = w2.nextNode(); n; n = w2.nextNode()) { const t = n.nodeValue.replace(/\s+/g, ' ').trim(); if (!t || /^[\p{P}\p{S}\s·—–-]+$/u.test(t)) continue; if (!n.parentElement.closest('[data-zrodlo]')) bezZrodla.push({ el: opis(n.parentElement), tekst: t.slice(0, 60) }); }
  wynik.pomiary.proweniencja = { kontenerow: document.querySelectorAll('[data-zrodlo]').length, tekstyBezZrodla: bezZrodla.slice(0, 30) };
  bezZrodla.forEach(b => problem('tekst-bez-zrodla', 'tekst poza kontenerem data-zrodlo', b));

  // ── 11. BRAMKI WIZUALNE (kody wiz-*) ──────────────────────────────
  // Powód istnienia: 18.08.2026 strona przeszła 20/20 kontroli poprawności
  // i nie robiła żadnego wrażenia. Zestaw mierzył, czy nic nie jest zepsute,
  // i milcząco zakładał, że poprawne = dobre. Poniższe bramki mierzą to,
  // co odpowiada za wrażenie: dominantę, zgodność powierzchni z priorytetem,
  // rytm, segmentację, integralność dowodu i ścieżkę krytyczną.
  // NIE oceniają gustu — wykrywają płaskość. Progi są WARUNKOWE wobec
  // strategii zadeklarowanej w styl.md i przekazanej przez data-*.
  const VP = innerWidth * innerHeight;
  const mobil = innerWidth < 768;
  // 768–999 px to strefa przejściowa: skala clamp() rośnie płynnie między
  // deklaracją mobilną (375) a desktopową (1440), a układ nie jest jeszcze
  // dwukolumnowy. Bramki dominanty i pierwszego ekranu raportują tu
  // OSTRZEŻENIE zamiast blokady — bilans styl.md jest deklarowany dla 375
  // i 1440, nie dla tabletu (18.08 wieczór; wcześniej mierzono tylko 1440
  // i luka była niewidoczna).
  const przejsciowa = innerWidth >= 768 && innerWidth < 1000;
  const przeciecie = (e) => { const r = e.getBoundingClientRect(); const w = Math.max(0, Math.min(r.right, innerWidth) - Math.max(r.left, 0)); const h = Math.max(0, Math.min(r.bottom, innerHeight) - Math.max(r.top, 0)); return w * h; };
  const udzial = (e) => VP ? przeciecie(e) / VP : 0;
  const stopien = (e) => parseFloat(getComputedStyle(e).fontSize) || 0;
  const wiz = {};
  const metadane = document.querySelectorAll('[data-archetyp],[data-rola],[data-priorytet],[data-typ-zasobu]').length;
  wiz.metadane = metadane;
  if (!metadane) {
    // Bez metadanych z umowy sonda musiałaby zgadywać intencje z klas CSS —
    // testy byłyby kruche i łatwe do ogrania. Milczenie byłoby najgorsze:
    // raport wyglądałby na czysty, bo nic nie zostało zmierzone.
    problem('wiz-brak-metadanych', 'brak atrybutów data-rola/priorytet/archetyp/typ-zasobu — NIE ZMIERZONO żadnej bramki wizualnej (html-css-js.md §2a)');
  } else if (!VP) {
    // ukryty panel bez resize_window daje innerWidth/innerHeight 0×0 —
    // wtedy każdy udział pola wychodzi 0 i bramki fałszywie zgłaszałyby
    // brak dominanty; uczciwy wynik to NIE ZMIERZONO, nie pomiar z zera
    problem('wiz-nie-zmierzono', 'viewport 0×0 (panel bez resize_window) — bramki wizualne NIE ZMIERZONO; wykonaj resize_window i powtórz pomiar');
  } else {
    const glowna = document.querySelector('main');

    // wiz-01 dominanta: typografia albo obraz — wystarczy jedno.
    // Strategia jest deklarowana przez styl.md i przenoszona atrybutem
    // data-dominanta; „brak" wolno zadeklarować stronie funkcjonalnej
    // (np. kontaktowej), ale zostawia ślad w raporcie — żeby bramki nie dało
    // się wyciszyć po cichu na każdej podstronie po kolei.
    const strategia = (glowna && glowna.getAttribute('data-dominanta')) || 'mieszana';
    // dominantą bywa liczba, nie nagłówek (numer telefonu, kwota) — dlatego
    // do kandydatów wchodzi też element oznaczony jako priorytet 1
    const naglowki = [...document.querySelectorAll('h1,h2,h3,[data-priorytet="1"]')].filter(widoczny);
    const bazowy = parseFloat(getComputedStyle(document.body).fontSize) || 16;
    const najwiekszy = naglowki.reduce((a, e) => Math.max(a, stopien(e)), 0);
    const stosunek = bazowy ? +(najwiekszy / bazowy).toFixed(2) : 0;
    const prio1 = document.querySelector('[data-priorytet="1"]');
    const poleP1 = prio1 ? +(udzial(prio1) * 100).toFixed(1) : 0;
    const progTyp = mobil ? 2.5 : 3.5, progObr = mobil ? 30 : 20;
    wiz.dominanta = { strategia, stosunekSkali: stosunek, bazowy, najwiekszy, polePriorytetu1: poleP1, progTyp, progObr };
    if (strategia === 'brak') {
      wynik.problemy.push({ kod: 'wiz-dominanta-wylaczona', opis: 'podstrona deklaruje brak dominanty (data-dominanta="brak") — bramka pominięta na wniosek umowy; sprawdź, czy to nadal uzasadnione', ostrzezenie: true });
    } else if (stosunek < progTyp && poleP1 < progObr) {
      if (przejsciowa) wynik.problemy.push({ kod: 'wiz-brak-dominanty', opis: `strefa przejściowa ${innerWidth} px: skala ${stosunek}× / priorytet 1 ${poleP1}% — poniżej progów desktopowych, bilans deklarowany dla 375 i 1440`, ostrzezenie: true });
      else problem('wiz-brak-dominanty', `nic nie dominuje: skala ${stosunek}× (próg ${progTyp}) i priorytet 1 zajmuje ${poleP1}% ekranu (próg ${progObr}%)`, wiz.dominanta);
    }

    // wiz-02 zgodność powierzchni z priorytetem: dekoracja nie może przykryć dowodu
    const dekoracje = [...document.querySelectorAll('[data-typ-zasobu="dekoracja"],[data-typ-zasobu="wideo"]')].filter(widoczny);
    const najwiekszaDek = dekoracje.reduce((a, e) => (udzial(e) > (a ? udzial(a) : 0) ? e : a), null);
    wiz.dekoracja = najwiekszaDek ? { el: opis(najwiekszaDek), pole: +(udzial(najwiekszaDek) * 100).toFixed(1) } : null;
    if (prio1 && najwiekszaDek && udzial(najwiekszaDek) > udzial(prio1)) {
      problem('wiz-dekoracja-nad-dowodem', `dekoracja zajmuje ${wiz.dekoracja.pole}% pierwszego ekranu, a priorytet 1 tylko ${poleP1}% — ranking powierzchni jest odwrotny do rankingu treści`, { dekoracja: wiz.dekoracja, priorytet1: opis(prio1) });
    }
    if (!prio1) problem('wiz-brak-priorytetu-1', 'żaden element nie ma data-priorytet="1" — umowa nie wskazała dominanty (styl.md ## Dominanta i ranking)');

    // wiz-03 kompletność pierwszego ekranu: role widoczne „w kilka sekund".
    // Zestaw ról NIE jest sztywną czwórką — bierze się z deklaracji styl.md
    // przeniesionej do HTML, osobno dla telefonu i komputera. Powód: na 375×812
    // nagłówek, lid, dwa przyciski i składanka dowodu zajmują ok. 874 px, więc
    // czwarta rola fizycznie nie mieści się w ekranie. Umowa ma to rozstrzygnąć
    // świadomie i jawnie, a bramka — sprawdzić rozstrzygnięcie, nie ideał.
    const deklaracja = glowna && glowna.getAttribute(mobil ? 'data-pierwszy-ekran-mobil' : 'data-pierwszy-ekran-desktop');
    const wymaganeRole = deklaracja ? deklaracja.split(',').map(x => x.trim()).filter(Boolean)
                                    : ['usluga', 'dowod', 'cena', 'kontakt'];
    if (!deklaracja) wynik.problemy.push({ kod: 'wiz-brak-deklaracji-ekranu', opis: 'brak data-pierwszy-ekran-desktop/-mobil na <main> — sprawdzam domyślną czwórkę ról zamiast bilansu ze styl.md', ostrzezenie: true });
    const role = {};
    wymaganeRole.forEach(r => {
      const el = [...document.querySelectorAll(`[data-rola="${r}"]`)].filter(widoczny)
        .find(e => { const p = e.getBoundingClientRect(); const pole = p.width * p.height; return pole > 0 && przeciecie(e) / pole >= 0.5; });
      role[r] = !!el;
    });
    wiz.pierwszyEkran = { zadeklarowane: wymaganeRole, widoczne: role };
    const brakujace = Object.keys(role).filter(r => !role[r]);
    if (brakujace.length) {
      if (przejsciowa) wynik.problemy.push({ kod: 'wiz-pierwszy-ekran', opis: `strefa przejściowa ${innerWidth} px: brakuje ról ${brakujace.join(', ')} — bilans deklarowany dla 375 i 1440`, ostrzezenie: true });
      else problem('wiz-pierwszy-ekran', `w pierwszym ekranie brakuje ról zadeklarowanych w styl.md: ${brakujace.join(', ')} (obietnica ceny w prozie NIE jest rolą „cena")`, wiz.pierwszyEkran);
    }

    // wiz-04 rytm: liczba i rozkład archetypów sekcji
    const arche = [...document.querySelectorAll('main [data-archetyp]')].map(e => e.getAttribute('data-archetyp'));
    if (arche.length) {
      const rozne = new Set(arche).size;
      const licz = {}; arche.forEach(a => licz[a] = (licz[a] || 0) + 1);
      const dominujacy = Math.max(...Object.values(licz));
      let podRzad = 1, najdluzszy = 1;
      for (let i = 1; i < arche.length; i++) { podRzad = arche[i] === arche[i - 1] ? podRzad + 1 : 1; najdluzszy = Math.max(najdluzszy, podRzad); }
      // podstrona z jedną sekcją nie może mieć dwóch archetypów — progi rytmu
      // rosną dopiero od dwóch sekcji (wykryte na fixturze 18.08.2026)
      const wymagane = arche.length >= 7 ? 4 : arche.length >= 5 ? 3 : arche.length >= 2 ? 2 : 1;
      wiz.rytm = { sekcji: arche.length, rozne, wymagane, najczestszy: dominujacy, najdluzszaSeria: najdluzszy, rozklad: licz };
      if (rozne < wymagane) problem('wiz-rytm-ubogi', `${arche.length} sekcji na ${rozne} archetypach (wymagane ${wymagane}) — oko przewiduje każdą następną sekcję`, wiz.rytm);
      if (arche.length > 1 && dominujacy > arche.length / 2) problem('wiz-rytm-monotonny', `jeden archetyp obejmuje ${dominujacy} z ${arche.length} sekcji (limit: połowa)`, wiz.rytm);
      if (najdluzszy > 2) problem('wiz-rytm-seria', `${najdluzszy} identyczne archetypy z rzędu (limit 2)`, wiz.rytm);
    }

    // wiz-05 segmentacja pasów: sąsiednie sekcje muszą być rozróżnialne
    const sekcje = [...document.querySelectorAll('main > section')].filter(widoczny);
    const tloSekcji = (e) => { let el = e; while (el && el !== document) { const k = parse(getComputedStyle(el).backgroundColor); if (k && k.a > 0.99) return k; el = el.parentElement; } return { r: 255, g: 255, b: 255, a: 1 }; };
    const pasy = [];
    for (let i = 1; i < sekcje.length; i++) {
      const a = tloSekcji(sekcje[i - 1]), b = tloSekcji(sekcje[i]);
      const k = +ratio(a, b).toFixed(3);
      const rowneTla = k < 1.02;
      // separator inny niż tło: linia, skok odstępu albo zmiana szerokości kolumny
      const s1 = getComputedStyle(sekcje[i - 1]), s2 = getComputedStyle(sekcje[i]);
      const linia = parseFloat(s2.borderTopWidth) > 0 || parseFloat(s1.borderBottomWidth) > 0;
      const szer = Math.abs(sekcje[i].getBoundingClientRect().width - sekcje[i - 1].getBoundingClientRect().width) / Math.max(1, sekcje[i - 1].getBoundingClientRect().width) >= 0.25;
      const arch = sekcje[i].getAttribute('data-archetyp') !== sekcje[i - 1].getAttribute('data-archetyp');
      const ok = (!rowneTla && k >= 1.15) || linia || szer || arch;
      pasy.push({ para: `${sekcje[i - 1].id || i - 1}→${sekcje[i].id || i}`, kontrastTla: k, linia, zmianaSzerokosci: szer, zmianaArchetypu: arch, ok });
      if (!ok) problem('wiz-pas-nierozroznialny', `sekcje „${sekcje[i - 1].id}" i „${sekcje[i].id}" nie mają żadnego separatora (kontrast teł ${k}, próg 1,15; brak linii, skoku szerokości i zmiany archetypu)`, pasy[pasy.length - 1]);
    }
    wiz.pasy = pasy;

    // wiz-06 integralność dowodów: składanka przed/po bez cięcia i odbicia
    [...document.querySelectorAll('[data-typ-zasobu="dowod"]')].filter(widoczny).forEach(e => {
      const s = getComputedStyle(e);
      const nat = e.naturalWidth && e.naturalHeight ? e.naturalWidth / e.naturalHeight : null;
      const r = e.getBoundingClientRect();
      const rend = r.height ? r.width / r.height : null;
      const odchylenie = nat && rend ? Math.abs(nat - rend) / nat : 0;
      const zleFit = /cover/.test(s.objectFit);
      // odbicie = ujemna skala w macierzy: poziome (a<0), pionowe (d<0) albo obrót 180°
      // (a i d ujemne). Test /matrix\(-/ łapał tylko poziome (przegląd 18.08.2026).
      const mtr = s.transform && s.transform !== 'none' ? (s.transform.match(/matrix(?:3d)?\(([^)]+)\)/) || [])[1] : null;
      const wsp = mtr ? mtr.split(',').map(parseFloat) : null;
      const przeksztalcenie = wsp ? (wsp.length >= 16 ? (wsp[0] < 0 || wsp[5] < 0) : (wsp[0] < 0 || wsp[3] < 0)) : false;
      const maska = s.clipPath && s.clipPath !== 'none';
      if (zleFit || przeksztalcenie || maska || odchylenie > 0.01) {
        problem('wiz-dowod-naruszony', 'zdjęcie-dowód jest przycięte, odbite albo zniekształcone — składanki przed/po pokazujemy w całości (ograniczenie właściciela, nie preferencja)', { el: opis(e), objectFit: s.objectFit, transform: s.transform, clipPath: s.clipPath, odchylenieProporcji: +odchylenie.toFixed(3) });
      }
    });

    // wiz-07 nadmiar rozdzielczości rastrów — krotność liczona FIZYCZNIE
    // (naturalWidth / miejsce w pikselach urządzenia): bez dzielenia przez
    // devicePixelRatio ten sam plik przechodził na retinie i oblewał na
    // ekranie 1× — bramka mierzyła monitor, nie plik (przegląd 18.08.2026)
    const dpr = window.devicePixelRatio || 1;
    const nadmiary = [];
    [...document.querySelectorAll('img')].filter(widoczny).forEach(e => {
      const r = e.getBoundingClientRect();
      if (!e.naturalWidth || !r.width) return;
      const k = +(e.naturalWidth / (r.width * dpr)).toFixed(1);
      const rola = e.getAttribute('data-typ-zasobu') || '';
      nadmiary.push({ plik: (e.currentSrc || e.src).split('/').pop().split('?')[0], krotnoscFizyczna: k, dpr, rola });
      if (k > 1.4 && rola !== 'dowod') problem('wiz-nadmiar-rozdzielczosci', `plik jest ${k}× szerszy niż fizyczne miejsce, w którym się wyświetla (limit 1,4× po uwzględnieniu gęstości ekranu; wyjątek tylko dla dowodu)`, nadmiary[nadmiary.length - 1]);
    });
    wiz.rastry = nadmiary;

    // wiz-08 ścieżka krytyczna i LCP
    const zasoby = performance.getEntriesByType ? performance.getEntriesByType('resource') : [];
    const wysokie = [...document.querySelectorAll('[fetchpriority="high"]')];
    wiz.fetchPriorityHigh = wysokie.map(opis);
    if (wysokie.length > 1) problem('wiz-priorytet-rozmyty', `${wysokie.length} zasobów z fetchpriority="high" — wysoki priorytet należy się dokładnie jednemu, zadeklarowanemu kandydatowi LCP`, { elementy: wiz.fetchPriorityHigh });
    wysokie.forEach(e => { if ((e.getAttribute('data-typ-zasobu') || '') === 'logo' || /logo/i.test(e.src || '')) problem('wiz-priorytet-logo', 'logo ma fetchpriority="high" — konkuruje o pasmo z materiałem, który ma pojawić się pierwszy', { el: opis(e) }); });
    const wideoStart = [...document.querySelectorAll('video[data-tlo]')].filter(v => !v.paused);
    // LCP nie jest dostępny przez getEntriesByType — wyłącznie przez obserwatora
    // z buforem wpisów sprzed jego utworzenia. Przy UKRYTYM panelu przeglądarka
    // w ogóle nie emituje LCP (dokument startuje jako hidden): wynik jest wtedy
    // `zmierzono: false`, a nie zero — nie zaliczaj go jako przejścia bramki
    // (zmierzone 18.08.2026, sterownik A).
    let lcpWpisy = [];
    try { const po = new PerformanceObserver(() => { }); po.observe({ type: 'largest-contentful-paint', buffered: true }); lcpWpisy = po.takeRecords(); po.disconnect(); } catch (e) { }
    const lcp = lcpWpisy.length ? lcpWpisy[lcpWpisy.length - 1] : null;
    wiz.lcp = lcp ? { element: lcp.element ? opis(lcp.element) : null, url: lcp.url || null, czasMs: Math.round(lcp.startTime), priorytet: lcp.element ? lcp.element.getAttribute('data-priorytet') : null, typZasobu: lcp.element ? lcp.element.getAttribute('data-typ-zasobu') : null } : { zmierzono: false };
    if (lcp && lcp.element) {
      const t = lcp.element.getAttribute('data-typ-zasobu');
      if (t === 'dekoracja' || t === 'wideo') problem('wiz-lcp-dekoracja', 'największym malowanym elementem jest dekoracja, a nie treść z priorytetem 1', wiz.lcp);
    }
    const doLcp = lcp ? zasoby.filter(z => z.startTime < lcp.startTime) : zasoby;
    const bajty = doLcp.reduce((a, z) => a + (z.transferSize || z.encodedBodySize || 0), 0);
    // transferSize = 0 dla zasobów z cache — wtedy suma jest zaniżona i próg
    // nie znaczy nic. Mierz po twardym odświeżeniu albo z nowym ?v=.
    const zCache = doLcp.filter(z => !z.transferSize && z.decodedBodySize).length;
    wiz.sciezkaKrytyczna = { zasobow: doLcp.length, bajty, limit: 750000, zCache, lcpZmierzone: !!lcp, wideoGra: wideoStart.length };
    if (zCache) wynik.problemy.push({ kod: 'wiz-sciezka-z-cache', opis: `${zCache} zasobów pobrano z pamięci podręcznej — suma bajtów jest zaniżona, pomiar wagi NIE ZMIERZONO. Powtórz po twardym odświeżeniu`, ostrzezenie: true });
    else if (bajty > 750000) problem('wiz-sciezka-ciezka', `do LCP pobrano ok. ${Math.round(bajty / 1024)} KB (limit 750 KB) — dekoracja konkuruje o pasmo z dowodem`, wiz.sciezkaKrytyczna);
    const mp4PrzedLcp = doLcp.filter(z => /\.mp4(\?|$)/i.test(z.name));
    if (mp4PrzedLcp.length) problem('wiz-wideo-w-sciezce', 'dekoracyjne wideo zaczęło się pobierać przed LCP — preload="none" nie chroni, jeśli play() woła się od razu (SKILL.md reguła 5)', { pliki: mp4PrzedLcp.map(z => z.name.split('/').pop()) });

    // wiz-08a zimny transfer PEŁNEJ podstrony (weryfikacja.md §2a): na szerokości
    // 375 suma transferSize wszystkich zasobów + dokumentu; index.html < 1 MB
    // blokuje, pozostałe podstrony > 1 MB — ostrzeżenie; pomiar z cache nieważny
    // jak wiz-sciezka-z-cache (próba 2: pełna strona główna 1,16 MB — 16% nad
    // celem i żadna bramka tego nie mierzyła).
    const nawigacja = (performance.getEntriesByType ? performance.getEntriesByType('navigation') : [])[0];
    const bajtyPelne = zasoby.reduce((a, z) => a + (z.transferSize || z.encodedBodySize || 0), 0) + (nawigacja ? (nawigacja.transferSize || nawigacja.encodedBodySize || 0) : 0);
    const zCachePelne = zasoby.filter(z => !z.transferSize && z.decodedBodySize).length;
    const jestIndex = /(?:^|\/)(?:index\.html)?$/.test(location.pathname);
    wiz.pelnaPodstrona = { zasobow: zasoby.length, bajty: bajtyPelne, limit: 1000000, zCache: zCachePelne, index: jestIndex, szerokosc: innerWidth };
    if (innerWidth > 0 && innerWidth <= 430) {
      if (zCachePelne) { if (!zCache) wynik.problemy.push({ kod: 'wiz-sciezka-z-cache', opis: `${zCachePelne} zasobów podstrony pobrano z pamięci podręcznej — waga pełnej podstrony NIE ZMIERZONO. Powtórz ze świeżym ?v=`, ostrzezenie: true }); }
      else if (bajtyPelne > 1000000) {
        if (jestIndex) problem('wiz-podstrona-ciezka', `pełna podstrona pobiera na zimno ok. ${Math.round(bajtyPelne / 1024)} KB na telefonie (limit 1 MB dla strony głównej) — telefon pobiera desktopowe piksele`, wiz.pelnaPodstrona);
        else wynik.problemy.push({ kod: 'wiz-podstrona-ciezka', opis: `podstrona pobiera na zimno ok. ${Math.round(bajtyPelne / 1024)} KB na telefonie (ponad 1 MB) — sprawdź warianty mobilne obrazów`, ostrzezenie: true, ...wiz.pelnaPodstrona });
      }
    }

    // wiz-09 mikroetykiety składanek (ostrzeżenie do czasu wdrożenia umowy tekstów)
    const skladanki = [...document.querySelectorAll('figure [data-typ-zasobu="dowod"]')];
    skladanki.forEach(e => {
      const fig = e.closest('figure');
      const ma = fig && fig.querySelector('[data-zrodlo*=".etykieta-"]');
      if (!ma) wynik.problemy.push({ kod: 'wiz-brak-etykiet-pary', opis: 'składanka przed/po bez etykiet stron — czytelnik skanuje obraz przed podpisem; przy niejednolitej kolejności domyśli się odwrotnie', ostrzezenie: true, el: opis(e) });
    });
  }
  wynik.pomiary.wizualne = wiz;

  wynik.podsumowanie = { problemow: wynik.problemy.length, kody: [...new Set(wynik.problemy.map(p => p.kod))] };
  return JSON.stringify(wynik);
})()
