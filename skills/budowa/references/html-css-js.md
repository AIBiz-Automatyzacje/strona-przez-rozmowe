# HTML, CSS i JS strony — podręcznik implementacji budowy

*Kurs „strona przez rozmowę", krok budowy. Wszystko, czego trzy umowy
(`styl.md` JAK, `tresc.md` CO, `grafiki.md` KTÓRY PLIK) nie rozstrzygają,
rozstrzyga ten plik — bez pytania. Umowa zawsze wygrywa z tym plikiem.
Lint `scripts/sprawdz-strone.py` sprawdza większość reguł stąd; nazwy
tokenów, klucze `data-zrodlo` i inwentarz `ui:` są dla lintu wiążące.*

## 1. Zamknięty inwentarz tekstów interfejsu (`ui:`)

Jedyne teksty, które budowa pisze sama. Każdy widoczny tekst spoza
`tresc.md` musi mieć klucz z tej listy, ten sam klucz w `data-zrodlo`
i wiersz w `docs/strona.md ## Teksty interfejsu` (lint porównuje tekst
z tym wierszem; klucz spoza listy = błąd). Nic więcej nie wolno dopisać —
także „ładniejszych" podpisów, nagłówków sekcji, tekstów zastępczych.

| Klucz | Tekst (dosłownie) | Gdzie / uwagi |
|---|---|---|
| `ui:przewin-do-tresci` | Przewiń do treści | skip link, pierwszy element `<body>` każdej podstrony |
| `ui:menu-otworz` | Menu | przycisk menu na telefonie, stan zamknięty |
| `ui:menu-zamknij` | Zamknij menu | ten sam przycisk po otwarciu (JS podmienia tekst **i** `data-zrodlo`) |
| `ui:nav-<rdzeń>` | nazwa podstrony **dosłownie ze `styl.md`** (linia „Nawigacja:" albo nagłówek `###` podstrony) | odnośniki nawigacji i stopki; rdzeń: `index.html` → `glowna`, inne → nazwa pliku bez `.html` (`uslugi`, `efekty`, `kontakt`) |
| `ui:naglowek-cta` | tekst przycisku **dosłownie z cudzysłowu** w opisie nagłówka w rozstrzygnięciach układowych `styl.md` (próba 2: „Zapisz się") | przycisk CTA w nagłówku strony — tylko gdy `styl.md` go zamawia; cel (`href`) rozwiązuj wg §6; brak zamówienia w `styl.md` = brak przycisku |
| `ui:pasek-zadzwon` | Zadzwoń | dolny pasek (telefon); tekst **dosłownie z cudzysłowu** w rozstrzygnięciach układowych `styl.md` (łącznie z nawiasem, jeśli stoi w cudzysłowie); gdy `styl.md` nie podaje — „Zadzwoń" |
| `ui:pasek-napisz` | Napisz (WhatsApp) | dolny pasek (WhatsApp / e-mail / formularz — wg `styl.md`); tekst dosłownie z cudzysłowu w `styl.md` (u Pawła „Napisz (WhatsApp)"); gdy `styl.md` nie podaje — „Napisz" |
| `ui:wideo-pauza` | Zatrzymaj animację | przycisk przy wideo, gdy gra |
| `ui:wideo-wznow` | Wznów animację | ten sam przycisk po zatrzymaniu (JS podmienia tekst i `data-zrodlo`) |
| `ui:formularz-stan` | (nic — element pusty) | kontener `aria-live="polite"` na stany „wysłano"/„błąd" z `tresc.md` (JS wstawia tekst z `data-*`); w `## Teksty interfejsu` komórka „Tekst" **pusta** (nic między kreskami — nie „—", nie „(pusty)") |
| `ui:formularz-wysylanie` | Wysyłanie… | tekst przycisku wysyłki w trakcie `fetch` (JS) |
| `ui:formularz-brak-telefonu` | Wpisz numer telefonu. | walidacja pustego pola wymaganego po stronie przeglądarki (`aria-live`) — tylko gdy `tresc.md` nie ma własnego tekstu |
| `ui:php-405` | Ta strona przyjmuje tylko wysyłkę formularza. | `wyslij.php` (`GET`) — w bloku `$DANE` |
| `ui:php-tytul-wyslano` | Wiadomość wysłana | `<title>` strony odpowiedzi HTML `wyslij.php` |
| `ui:php-tytul-blad` | Nie udało się wysłać | j.w., stan „błąd" |
| `ui:php-powrot` | Wróć na stronę | link powrotny na stronie odpowiedzi HTML |

**Konflikt kontraktów — `styl.md` wymaga elementu, inwentarz nie ma
klucza**: budowa nie pomija elementu po cichu i nie wymyśla klucza.
Tekst merytoryczny (opis, nagłówek, obietnica), którego brakuje
w `tresc.md` → rozjazd umów: `nieaktualne: tresc`, jedno zdanie, koniec.
Tekst czysto interfejsowy bez klucza na tej liście → zapisz pozycję
w `docs/strona.md ## Rozliczenie kompletności` jako `zastrzeżenie`
z powodem „brak klucza w inwentarzu" i zgłoś w `## Otwarte` —
rozszerzenie inwentarza to zmiana pluginu, nie decyzja budowy (próba 2:
CTA nagłówka ze `styl.md` nie miał klucza i zniknął bez śladu — stąd
`ui:naglowek-cta`).

Atrybuty `aria-label` (nie są węzłami tekstowymi, **nie dostają
`data-zrodlo`**), pisane po polsku i krótko: `<nav aria-label="Menu
strony">`, `<nav aria-label="Szybki kontakt">` (dolny pasek), `<nav
aria-label="Stopka">`, `<video aria-label="…">` tylko z altu postera.

Klucze pozostałych tekstów: `tresc:<podstrona>#<id>.<pole>[.<n>]`,
`wspolne:<pole>` (mogą się powtarzać: nazwa, telefon, stopka),
`zdjecia:<plik źródłowy>.podpis` (na `<figcaption>`). Alty obrazów nie
niosą `data-zrodlo` — lint porównuje `alt` po alt-kluczu z manifestu.

### 1a. Klucze segmentów `tresc.md` → elementy HTML (wiążące, jak w parserze `scripts/segmenty-tresc.py`)

Listę kanoniczną **nie zgaduj — wygeneruj**: `python3 "{baseDir}/scripts/segmenty-tresc.py" docs/tresc.md`
(przy `PYTHON_OK`, weryfikacja.md §0) drukuje JSON z każdym kluczem
i znormalizowanym tekstem; to dokładnie te klucze i teksty, które lint
porówna z HTML. Bez Pythona — reguły niżej.

| Pole w `tresc.md` | Klucz | Element HTML (kontener z `data-zrodlo`) |
|---|---|---|
| `- tytuł:` / `- opis:` (`### wyszukiwarka`) | `tresc:<plik>#wyszukiwarka.tytul` / `.opis` | `<title>` / `<meta name="description">` — **bez** `data-zrodlo` (lint porównuje wprost) |
| `- nagłówek:` | `#<id>.naglowek` | `<h1>` (pierwsza sekcja podstrony) albo `<h2>` |
| `- wstęp:` | `#<id>.wstep` | `<p>` |
| `- treść:` — akapit (blok bez markerów list) | `#<id>.akapit.<n>` | `<p>` (numeracja osobna od list) |
| `- treść:` — element listy (blok z `-`/`1.`; pierwsza linia bloku liczy się jako element nawet bez myślnika) | `#<id>.lista.<n>` | `<li>` w `<ul>`/`<ol>` — **albo** `<details>` w FAQ (niżej) |
| `- przycisk: „X" → cel: Y` | `#<id>.przycisk.<n>` | `<a class="przycisk" href=…>` (href z §6) |
| `- fakt:` | `#<id>.fakt.<n>` | `<li class="fakt">` w `<ul class="fakty">` pod przyciskami sekcji — krótkie frazy w jednym rzędzie (zawijane), stopień i znacznik przed frazą wg `styl.md` (u Pawła `--st-drobne`, kropka `--akcent`) |
| `- warunek:` | `#<id>.warunek` | **nie wyświetlany** — nic na stronie |
| `- forma:` | `#<id>.forma` | **nie wyświetlany** — kontrakt ze `styl.md`; wartość musi się zgadzać z kolumną „forma treści" w umowie i z `data-archetyp` sekcji |
| `- liczba: <wartość> \| podpis: <co to>` (forma `liczby`) | `#<id>.liczba.<n>.wartosc` / `.podpis` | `<p class="liczba">` (stopień 36–44 px) + `<p class="liczba-podpis">` (16 px) w jednym elemencie pasa |
| `- zastrzeżenie:` (forma `liczby`) | `#<id>.zastrzezenie` | `<p class="zastrzezenie">` pod pasem liczb — **obowiązkowe przy kwotach „od"** |
| `- oznaczenie wymagane:` | `#formularz.oznaczenie-wymagane` | `<span class="wymagane">` przy każdej etykiecie pola `required`; jeden tekst, wiele wystąpień (jak `wspolne:*`) |
| `- pomoc pola <nazwa>:` | `#formularz.pole.<nazwa>.pomoc` | `<p class="pomoc" id="pomoc-<nazwa>">` + `aria-describedby` na polu |
| `- nota prywatności:` | `#formularz.nota-prywatnosci` | `<p class="nota">` **przed** przyciskiem; wartość `—` → pusty marker `<!-- publikacja:prywatnosc -->` |
| kolumny „Etykieta lewa"/„prawa" w tabeli zdjęć | `zdjecia:<plik>.etykieta-lewa` / `.etykieta-prawa` | plakietki w górnych **rogach** obrazu (`<figure>` → kontener `position:relative`; limit w §7) |
| `- wariant podstawowy (gotowy):` + pola | `#<id>.podstawowy.naglowek` / `.podstawowy.akapit.<n>` / `.podstawowy.lista.<n>` | jak wyżej; `wariant docelowy (gotowy)` → `.docelowy.*` |
| `- pole <nazwa>: etykieta „…" (przykład w polu: „…")` | `#formularz.pole.<nazwa jak w tresc.md, z polskimi znakami>.etykieta` / `.przyklad` | `<label for=…>` / atrybut `placeholder` (bez `data-zrodlo`; `—` = bez placeholdera) |
| `- przycisk wysyłki: „…"` | `#formularz.wyslij` | `<button type="submit">` |
| `- stan „wysłano”:` / `- stan „błąd”:` | `#formularz.stan.wyslano` / `.stan.blad` | **nie w HTML** jako tekst — `data-wyslano`/`data-blad` na `#formularz-stan` i blok `$DANE` w `wyslij.php` |
| tabela `## Zdjęcia` | `zdjecia:<plik źródłowy>.alt` / `.podpis` | `alt` (bez `data-zrodlo`) / `<figcaption data-zrodlo>` (`—` = bez figcaption) |
| `## Teksty wspólne` | `wspolne:<pole>` (`nazwa`, `telefon`, `teren`, `godziny`, `stopka`, …) | dowolny element; wolno powtarzać na wielu podstronach |

Reguły wykonania:

- **Rodzaj segmentu = znacznik**: akapit → `<p>`, element listy → `<li>`;
  nie przerabiaj akapitu na listę ani listy na akapity, nawet gdy
  `styl.md` opisuje sekcję inaczej (np. „lista miejscowości", a tekst
  jest prozą) — tekst wygrywa; rozjazd formy zapisz w `## Otwarte`.
- **Wewnątrz kontenera wolno dzielić** na `<strong>`, `<span>`, `<a>`
  (np. numer telefonu jako `tel:` w środku akapitu, cena w `<span>` o
  większym rozmiarze — `styl.md`: „ceny „od" większe niż podpisy"), byle
  `textContent` po zwinięciu białych znaków był identyczny z segmentem
  — pilnuj spacji między sąsiednimi `<span>`. `**…**` z `tresc.md` →
  `<strong>` (lint zdejmuje pogrubienie po obu stronach).
- **FAQ** (`styl.md`: lista rozwijana): każdy element `.lista.<n>` to
  pytanie **i** odpowiedź w jednym segmencie → `<details
  data-zrodlo="tresc:<plik>#<id>.lista.<n>"><summary><svg …ikona
  szewron…></svg><strong>Pytanie?</strong></summary><p>Odpowiedź.</p></details>`;
  pierwszy `<details open>`. Lint składa tekst `<summary>` + `<p>`
  z odstępem — nie rozbijaj pytania i odpowiedzi na dwa `data-zrodlo`.
- **Sekcja bez pola `nagłówek`** (np. `formularz` u Pawła ma tylko
  `wstęp`) → **bez nagłówka**; nie dopisuj własnego („Formularz",
  „Napisz do nas"). Sekcja bez `treść` → tylko to, co ma.
- **Numeracja `<n>`** liczona osobno dla `akapit`, `lista`, `przycisk`
  wewnątrz sekcji (i osobno wewnątrz wariantu), od 1, w kolejności
  zapisu w `tresc.md`. Kolejność elementów w HTML = kolejność w `tresc.md`.
- Sekcja z etykietą `uwaga:` w `styl.md` — zwykła (bez wariantów).
- Segment `.przycisk.<n>` z celem `telefon` może stać w kilku miejscach
  tylko wtedy, gdy `tresc.md` zapisał go w kilku sekcjach (każdy ma swój
  klucz) — jeden klucz `tresc:` = dokładnie jeden kontener na stronie.

## 2. Szkielet podstrony

```html
<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{tresc:<plik>#wyszukiwarka.tytul — bez cudzysłowów}</title>
<meta name="description" content="{tresc:<plik>#wyszukiwarka.opis}">
<meta name="theme-color" content="{--tlo}">
<link rel="icon" href="img/favicon-32.png?v=XXXXXXXX" sizes="32x32">          <!-- tylko gdy manifest ma wynik -->
<link rel="apple-touch-icon" href="img/favicon-180.png?v=XXXXXXXX">           <!-- j.w. -->
<link rel="icon" href="img/favicon-512.png?v=XXXXXXXX" sizes="512x512">        <!-- j.w. -->
<script>if('IntersectionObserver' in window){document.documentElement.classList.add('js');}</script>
<link rel="stylesheet" href="css/styl.css?v=XXXXXXXX">
<script type="application/ld+json">{ …JSON-LD, §8… }</script>               <!-- opcjonalnie -->
<!-- publikacja:canonical --><!-- /publikacja:canonical -->                 <!-- pusty; publikacja wstawi <link rel="canonical"> po znaniu domeny -->
</head>
<body>
<a class="skip" href="#tresc" data-zrodlo="ui:przewin-do-tresci">Przewiń do treści</a>
<header class="naglowek"> …logo/nazwa, przycisk CTA (ui:naglowek-cta — tylko gdy styl.md go zamawia), przycisk menu, <nav aria-label="Menu strony" id="menu">… </header>   <!-- #menu BEZ atrybutu hidden w HTML (widoczne bez JS); chowa je dopiero JS -->
<main id="tresc">
  <section id="{id ze styl.md}" class="sekcja rv"
           data-archetyp="{archetyp ze styl.md}" data-rola="{usluga|dowod|cena|kontakt|dekoracja}" data-priorytet="{1..N z tabeli rankingu}">
    <h1|h2 data-zrodlo="tresc:…naglowek">…</h1|h2> …
  </section>
  …
</main>
<footer class="stopka"> …logo/nazwa, wspolne:stopka, <nav aria-label="Stopka">…</nav>
  <!-- publikacja:prywatnosc --><!-- /publikacja:prywatnosc -->
</footer>
<nav class="pasek" aria-label="Szybki kontakt"> …tylko gdy styl.md ma dolny pasek; PO treści w DOM… </nav>
<script src="js/strona.js?v=XXXXXXXX" defer></script>
</body>
</html>
```

### 2a. Metadane umowy w HTML (`data-*`) — wiążące

Kontrola wizualna nie może **zgadywać intencji z nazw klas CSS** — takie
testy są kruche i łatwe do ogrania. Umowa przenosi więc swoje decyzje
do dokumentu, a sonda porównuje geometrię z deklaracją:

| Atrybut | Gdzie | Wartość |
|---|---|---|
| `data-archetyp` | `<section>` | dokładnie z kolumny „archetyp" w `styl.md` |
| `data-rola` | `<section>` i element niosący rolę pierwszego ekranu | `usluga` · `dowod` · `cena` · `kontakt` · `dekoracja` |
| `data-priorytet` | element wskazany w tabeli rankingu `styl.md` | liczba `1..N`, bez remisów |
| `data-typ-zasobu` | `<img>`, `<video>` | `dowod` · `logo` · `dekoracja` · `wideo` |

Reguły: element z `data-priorytet="1"` istnieje dokładnie jeden na
podstronę; `data-rola="cena"` wolno postawić **tylko** na elemencie
zawierającym widoczną kwotę (obietnica ceny to `usluga`); atrybutów nie
wymyślasz — brak wartości w `styl.md` to konflikt do zgłoszenia, nie
miejsce na własną ocenę, co tu jest ważne.

Reguły: jeden `h1` na podstronę (nagłówek pierwszej sekcji), sekcje `h2`
(pytania FAQ / pozycje list to nie nagłówki — `<summary>`, `<li>`,
`<strong>`); **sekcja bez nagłówka w `tresc.md` to `<div>`, nie
nienazwana `<section>`** — nienazwany landmark jest przystankiem bez
etykiety przy nawigacji po nagłówkach; canonical: budowa **nie wpisuje**
`<link rel="canonical">` (domena nieznana) — w `<head>` każdej podstrony
zostaje pusty marker `publikacja:canonical`, który wypełnia publikacja
po znaniu domeny; brak `og:url`, analityki, CDN, zewnętrznych map. Bieżąca podstrona w nawigacji: `aria-current="page"`.
Nagłówek, stopka i pasek to **identyczne bloki** kopiowane do każdej
podstrony (różni się tylko `aria-current`).

Cache-bust: **każdy lokalny zasób** (`css/`, `js/`, `img/` w HTML i CSS,
`fonts/` w CSS, `poster`, `<source>`) ma `?v=` = pierwsze 8 znaków SHA-256
pliku (`shasum -a 256 <plik> | cut -c1-8`). Zasób zmieniony → nowy `?v=`
w każdym miejscu, gdzie jest wpisany. Kolejność liczenia: fonty → CSS
(hashe fontów w środku) → JS → HTML (hashe CSS/JS/obrazów). Odnośniki
do podstron (`uslugi.html#cennik`) i `wyslij.php` — bez `?v=`.

## 3. Tokeny `:root` — nazwy wiążące

Wartości **dosłownie** z tabeli kolorów `styl.md`; skala, odstępy,
promienie, cienie, progi z „Dla budowy" `styl.md`. Poza `:root` w całym
arkuszu **nie ma ani jednego hexa** (lint) — także w `@media`,
`::selection`, cieniach.

```css
:root {
  --tlo: #…;            /* Tło strony            */  --tekst: #…;      /* Tekst            */
  --tekst-2: #…;        /* Tekst pomocniczy      */  --akcent: #…;     /* Akcent / przycisk */
  --akcent-ciemny: #…;  /* najechanie przycisku  */  --przycisk-tekst: #…;
  --karta: #…;          /* Tło kart              */  --obrys-pola: #…; /* pola formularza  */
  --link: #…;           /* Linki w tekście       */  --karta-zdjecia: #…; /* biel kart zdjęć, gdy styl.md ją wymienia */
  --promien: 12px; --cien: 0 2px 12px rgba(0,0,0,.08); --szer-tresci: 1100px;
  --t-16: 16px; --t-18: 18px; --t-22: 22px; --t-28: 28px; --t-36: 36px; --t-44: 44px;
  --odstep-8: 8px; --odstep-16: 16px; --odstep-24: 24px; --odstep-32: 32px;
  --odstep-48: 48px; --odstep-64: 64px; --odstep-96: 96px;
  --ruch-przesuniecie: 16px; --ruch-czas: 400ms; --ruch-opoznienie: 80ms;  /* ## Ruch */
  --pasek-h: 80px;      /* wysokość dolnego paska, gdy jest — teksty ze styl.md („Napisz (WhatsApp)”) łamią się na 320–375 px w dwa wiersze; zmierz `offsetHeight` paska w podglądzie i ustaw token ≥ pomiar (próba 1: 78 px) */
}
```

Skala rozmiarów: tokeny `--t-<px>` dla **każdej** wartości, którą
`styl.md` wymienia (u Pawła także „32 na telefonie" dla nagłówka
otwarcia → `--t-32: 32px`, choć lista skali go nie zawiera — liczba
zapisana w umowie wygrywa; nie zaokrąglaj do sąsiedniego stopnia).
Progi (`@media`) i odstępy — dosłownie z „Dla budowy".

Nazwy ról nieobecnych w `styl.md` (np. brak „Linki w tekście") — nie
wymyślaj koloru: użyj tokena roli najbliższej z **tej samej** tabeli
(link = `--akcent-ciemny` albo `--akcent`, gdy spełnia 4,5:1) i zapisz
w `docs/strona.md ## Mapa sekcji`/„Uwagi" skąd. Kolor spoza tabeli
`styl.md` = błąd (rozjazd wraca do stylu). Cień: tylko tam, gdzie
`styl.md` go dopuszcza; `rgba()` czerni z kryciem to nie hex — dozwolony
w tokenie, poza `:root` używaj `var(--cien)`.

## 4. CSS — wzorce

Mobile-first, jeden próg składania ze `styl.md` (`@media (min-width:
760px)`), pomocnicze progi tylko gdy potrzebne (np. 1100 px dla szyny).

```css
*,*::before,*::after{box-sizing:border-box}
html{background:var(--tlo);color:var(--tekst);font:var(--t-16)/1.6 Inter,system-ui,sans-serif;-webkit-text-size-adjust:100%}
body{margin:0;padding-bottom:calc(var(--pasek-h) + env(safe-area-inset-bottom))}   /* zapas pod dolny pasek */
@media (min-width:760px){body{padding-bottom:0}}
html{scroll-padding-top:var(--odstep-16);scroll-padding-bottom:calc(var(--pasek-h) + var(--odstep-16))} /* fokus nigdy pod paskiem */
h1,h2,h3{font-family:Manrope,system-ui,sans-serif;line-height:1.15;margin:0 0 var(--odstep-16)}
h1{font-size:var(--t-36)} @media (min-width:760px){h1{font-size:var(--t-44)}}   /* skala ze styl.md */
h2{font-size:var(--t-28)} p{margin:0 0 var(--odstep-16)}
a{color:var(--link);text-decoration:underline}
.sekcja{padding:var(--odstep-64) var(--odstep-24)} @media (min-width:760px){.sekcja{padding:var(--odstep-96) var(--odstep-32)}}
.sekcja>*{max-width:var(--szer-tresci);margin-left:auto;margin-right:auto}
.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
.skip{position:absolute;left:-9999px;top:var(--odstep-8);background:var(--akcent);color:var(--przycisk-tekst);padding:var(--odstep-8) var(--odstep-16);border-radius:var(--promien);z-index:20}
.skip:focus{left:var(--odstep-8)}
:focus-visible{outline:3px solid var(--akcent);outline-offset:3px}      /* obwódka ≥ 3:1 do tła */
/* przyciski: min. 44×44 */
.przycisk{display:inline-flex;align-items:center;justify-content:center;gap:var(--odstep-8);min-height:44px;min-width:44px;padding:12px 20px;border-radius:var(--promien);font-weight:600;text-decoration:none;border:2px solid var(--akcent);background:var(--akcent);color:var(--przycisk-tekst);cursor:pointer;transition:background var(--ruch-czas) ease-out,color var(--ruch-czas) ease-out}
.przycisk:hover,.przycisk:active{background:var(--akcent-ciemny);border-color:var(--akcent-ciemny)}
.przycisk--drugi{background:transparent;color:var(--akcent)}   /* tokeny komponentu 1:1 ze styl.md: tło DOSŁOWNIE z umowy — transparent, gdy umowa mówi „tło przezroczyste” (próba 2); var(--tlo), gdy tak każe albo milczy (próba 1: „obrys na jasnym tle”); przezroczysty przycisk leżący na wideo/obrazie traci kontrast — to konflikt umowy do zgłoszenia, nie powód do cichej podmiany tła */
.przycisk--drugi:hover,.przycisk--drugi:active{background:var(--akcent);color:var(--przycisk-tekst)}
.przycisk svg{width:20px;height:20px;flex:none}
/* nagłówek + menu (nieprzyklejony) */
.naglowek{display:flex;flex-wrap:wrap;align-items:center;gap:var(--odstep-16);padding:var(--odstep-16) var(--odstep-24)}
.naglowek .logo{display:inline-flex;align-items:center;min-height:44px}   /* logo-link to cel dotykowy: ≥ 44 px, choć znak ma 36 */
.naglowek .logo img{display:block;height:36px;width:auto}      /* ≥ min. wysokość ze styl.md ## Logo */
.stopka nav a{display:inline-flex;align-items:center;min-height:44px;padding:0 var(--odstep-8)}   /* odnośniki stopki poza tekstem ciągłym = cele 44 px */
.menu-przycisk{margin-left:auto}
#menu{flex-basis:100%;display:flex;flex-direction:column;gap:var(--odstep-8)}
.js #menu[hidden]{display:none}          /* bez JS lista zawsze widoczna: atrybut hidden ustawia JS */
#menu a{padding:12px var(--odstep-16);min-height:44px;display:flex;align-items:center;text-decoration:none;color:var(--tekst);border-radius:var(--promien)}
#menu a[aria-current=page]{font-weight:600;color:var(--akcent)}
@media (min-width:760px){.menu-przycisk{display:none}#menu{flex-basis:auto;flex-direction:row;margin-left:auto}.js #menu[hidden]{display:flex}}
/* dolny pasek: fixed, po treści w DOM, safe-area, ukryty od progu składania */
.pasek{position:fixed;left:0;right:0;bottom:0;display:flex;gap:var(--odstep-8);padding:var(--odstep-8) var(--odstep-16) calc(var(--odstep-8) + env(safe-area-inset-bottom));background:var(--tlo);box-shadow:var(--cien);z-index:10}
.pasek .przycisk{flex:1} @media (min-width:760px){.pasek{display:none}}
/* karty, siatka galerii (2 kolumny od progu, 1 na telefonie), składanki w całości */
.karta{background:var(--karta);border-radius:var(--promien);padding:var(--odstep-24)}
.karta--zdjecie{background:var(--karta-zdjecia)}   /* biel kart zdjęć, gdy styl.md ją wymienia — jako token w :root, nigdy hex tutaj */
.siatka{display:grid;gap:var(--odstep-24)} @media (min-width:760px){.siatka{grid-template-columns:repeat(2,1fr)}}
figure{margin:0} figure img{display:block;width:100%;height:auto;border-radius:var(--promien)}
figcaption{color:var(--tekst-2);font-size:var(--t-16);margin-top:var(--odstep-8)}
.pole-ilustracji{aspect-ratio:3/2;display:grid;place-items:center} .pole-ilustracji img{width:100%;height:100%;object-fit:contain}
/* FAQ: natywne <details> */
details{border-top:1px solid var(--obrys-pola);padding:var(--odstep-16) 0} summary{cursor:pointer;font-weight:600;min-height:44px;display:flex;align-items:center;gap:var(--odstep-8);list-style:none}
summary::-webkit-details-marker{display:none} summary svg{flex:none;transition:transform var(--ruch-czas)} details[open] summary svg{transform:rotate(180deg)}
/* formularz: 16 px, etykiety widoczne, obrys ≥ 3:1 */
label{display:block;font-weight:600;margin:var(--odstep-16) 0 var(--odstep-8)}
input,textarea,select{font:inherit;font-size:var(--t-16);width:100%;min-height:44px;padding:10px 12px;border:1px solid var(--obrys-pola);border-radius:var(--promien);background:var(--tlo);color:var(--tekst)}
input[aria-invalid=true],textarea[aria-invalid=true]{border-width:2px;border-color:var(--akcent-ciemny)}
.honeypot{position:absolute;left:-9999px}    /* pole-pułapka poza ekranem, tabindex=-1, aria-hidden */
/* wideo tła otwarcia (tylko gdy manifest ma wideo:<slot>) */
.otwarcie{position:relative;isolation:isolate;min-height:100vh;min-height:100svh}   /* tylko gdy styl.md chce pełnego ekranu */
.otwarcie__tlo{position:absolute;inset:0;z-index:-2;width:100%;height:100%;object-fit:cover}
.otwarcie__tlo-warstwa{position:absolute;inset:0;z-index:-1;background:var(--tlo);opacity:.72}   /* przygaszenie z tokena tła; kontrast liczony jak w §7 */
.wideo-pauza{position:absolute;right:var(--odstep-16);bottom:var(--odstep-16);z-index:1}
/* ruch: ujawnianie tylko pod .js, raz; reduced-motion = zero ruchu */
.js .rv{opacity:0;transform:translateY(var(--ruch-przesuniecie));transition:opacity var(--ruch-czas) ease-out,transform var(--ruch-czas) ease-out}
.js .rv.on{opacity:1;transform:none}
.js .rv:nth-child(2){transition-delay:var(--ruch-opoznienie)}   /* opóźnienia z tokena */
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}
  .js .rv{opacity:1;transform:none}
}
@media print{.pasek,.wideo-pauza,video,.menu-przycisk{display:none!important}.js .rv{opacity:1;transform:none}}
```

Zakazy (lint albo twarda porażka): `100vh` bez `100svh` obok; hex poza
`:root`; `font-size` pól < 16 px; `.rv{opacity:0}` poza `.js`; `@import`
/`url(https://…)`; emoji; `position: sticky` nagłówka, gdy `styl.md`
mówi „nie jest przyklejony"; karuzele, liczniki, parallax, przypinanie.

## 5. JS — `js/strona.js` (jeden plik, `defer`, bez zależności)

```js
(function () {
  'use strict';
  var de = document.documentElement;
  var rm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  // 1. ujawnianie sekcji — raz, tylko z IO; bez IO/reduced-motion wszystko od razu widoczne
  var rv = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window && !rm) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -10% 0px' });
    rv.forEach(function (el) { io.observe(el); });
  } else { rv.forEach(function (el) { el.classList.add('on'); }); }
  // 2. menu mobilne: przycisk aria-expanded/aria-controls, Esc zamyka i wraca fokusem
  var btn = document.querySelector('.menu-przycisk'), menu = btn && document.getElementById(btn.getAttribute('aria-controls'));
  if (btn && menu) {
    var btnTekst = btn.querySelector('span') || btn, btnIkona = btn.querySelector('svg path');   /* tekst w <span>, ikona obok — textContent całego przycisku wymazałby SVG */
    var ustaw = function (otwarte) { btn.setAttribute('aria-expanded', String(otwarte)); menu.hidden = !otwarte;
      btnTekst.textContent = otwarte ? 'Zamknij menu' : 'Menu'; btn.setAttribute('data-zrodlo', otwarte ? 'ui:menu-zamknij' : 'ui:menu-otworz');
      if (btnIkona) btnIkona.setAttribute('d', otwarte ? 'M6 6l12 12M18 6L6 18' : 'M4 7h16M4 12h16M4 17h16'); };
    var mq = matchMedia('(min-width: 760px)');   /* próg ze styl.md */
    var start = function () { if (mq.matches) { menu.hidden = false; btn.setAttribute('aria-expanded', 'false'); } else { ustaw(false); } };
    start(); mq.addEventListener ? mq.addEventListener('change', start) : mq.addListener(start);
    btn.addEventListener('click', function () { ustaw(btn.getAttribute('aria-expanded') !== 'true'); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && btn.getAttribute('aria-expanded') === 'true' && !mq.matches) { ustaw(false); btn.focus(); } });
  }
  // 3. wideo tła: start DOPIERO po load/idle (nie w ścieżce krytycznej — patrz SKILL.md reguła 5); bez reduced-motion i Save-Data; przycisk pauzy z aria-pressed
  document.querySelectorAll('video[data-tlo]').forEach(function (v) {
    var p = document.querySelector('[aria-controls="' + v.id + '"]');
    var wolno = !rm && !(navigator.connection && navigator.connection.saveData);
    var pTekst = p && (p.querySelector('span') || p), pIkona = p && p.querySelector('svg path');
    var pokaz = function (gra) { if (!p) return; p.setAttribute('aria-pressed', String(!gra));
      pTekst.textContent = gra ? 'Zatrzymaj animację' : 'Wznów animację'; p.setAttribute('data-zrodlo', gra ? 'ui:wideo-pauza' : 'ui:wideo-wznow');
      if (pIkona) pIkona.setAttribute('d', gra ? 'M8 5v14M16 5v14' : 'M7 5l12 7-12 7z'); };
    /* preload="none" NIE chroni pierwszego ekranu, jeśli play() woła się od razu: samo wywołanie inicjuje pobranie (audyt 18.08.2026). Odraczamy je za load, a przy wsparciu — do bezczynności. NIE zmieniaj atrybutu preload (sonda sprawdza preload="none" także po starcie JS — próba 1). */
    var start = function () { if (!wolno) return pokaz(false);
      v.play().then(function () { pokaz(true); }).catch(function () { pokaz(false); }); };
    var pozniej = function () { if (window.requestIdleCallback) requestIdleCallback(start, { timeout: 2000 }); else setTimeout(start, 200); };
    if (document.readyState === 'complete') pozniej(); else addEventListener('load', pozniej, { once: true });
    pokaz(false);   /* do czasu startu przycisk pokazuje stan „wznów" — nigdy nie kłamie o tym, co się dzieje */
    if (p) p.addEventListener('click', function () { if (v.paused) { v.play().then(function () { pokaz(true); }); } else { v.pause(); pokaz(false); } });
  });
  // 4. formularz: fetch + JSON, stany dosłownie z tresc.md (data-wyslano/data-blad na kontenerze aria-live), fokus na złe pole
  var f = document.querySelector('form[data-formularz]');
  if (f) {
    var stan = document.getElementById('formularz-stan'), wyslij = f.querySelector('[type=submit]');   /* przycisk wysyłki: sam tekst, bez ikony (textContent podmieniany) */
    var znacznik = f.querySelector('input[name=_ts]'); if (znacznik) znacznik.value = String(Date.now());   /* pułapka czasowa korpusu PHP: milisekundy */
    f.addEventListener('submit', function (ev) {
      var tel = f.querySelector('input[name=telefon]');
      if (tel && tel.required && !tel.value.trim()) { ev.preventDefault(); tel.setAttribute('aria-invalid', 'true'); stan.textContent = stan.getAttribute('data-brak-telefonu'); tel.focus(); return; }
      if (tel) tel.removeAttribute('aria-invalid');
      if (!window.fetch || !window.FormData) return;            /* bez fetch: zwykły POST → odpowiedź HTML z wyslij.php */
      ev.preventDefault();
      var etykieta = wyslij.textContent; wyslij.disabled = true; wyslij.textContent = 'Wysyłanie…';
      fetch(f.action, { method: 'POST', body: new FormData(f), headers: { 'Accept': 'application/json' } })
        .then(function (r) { return r.json(); })
        .then(function (j) { stan.textContent = j.ok ? stan.getAttribute('data-wyslano') : (j.komunikat || stan.getAttribute('data-blad')); if (j.ok) f.reset(); })
        .catch(function () { stan.textContent = stan.getAttribute('data-blad'); })
        .then(function () { wyslij.disabled = false; wyslij.textContent = etykieta; stan.focus && stan.setAttribute('tabindex', '-1'); stan.focus(); });
    });
  }
})();
```

Kontener stanu: `<p id="formularz-stan" aria-live="polite"
data-zrodlo="ui:formularz-stan" data-wyslano="{stan wysłano}"
data-blad="{stan błąd}" data-brak-telefonu="Wpisz numer telefonu."></p>`.
Przyciski z podmienianym tekstem (menu, pauza wideo) mają tekst w
`<span>` obok `<svg>`: `<button class="menu-przycisk" type="button"
aria-expanded="false" aria-controls="menu" data-zrodlo="ui:menu-otworz"><svg
class="ikona" …><path d="M4 7h16M4 12h16M4 17h16"/></svg><span>Menu</span></button>`
— `data-zrodlo` na przycisku, `textContent` przycisku = tekst z inwentarza.
Pole `_ts` (znacznik czasu w ms, `type="hidden"`, wartość ustawia JS;
bez JS puste — korpus pomija kontrolę) i honeypot `firma_www`
(`class="honeypot" tabindex="-1" autocomplete="off" aria-hidden="true"`)
— nazwy z korpusu PHP. W podglądzie (Ruby, bez PHP) POST kończy się 405
→ `r.json()` rzuca → `catch` → stan „błąd" z `tresc.md`. Bez JS: zwykły
`POST` na `wyslij.php` (`method="post" action="wyslij.php"
enctype="multipart/form-data"` gdy jest pole pliku).

## 6. Cele przycisków (`cel:` z `tresc.md`) → `href` — deterministycznie

Kolejność wiążąca (słownik z `format-tresc.md`):

1. **akcja**: `telefon` → `tel:+48600123456` (numer z „Teksty wspólne";
   `+48…` zachowaj, dziewięć polskich cyfr → dopisz `+48`, spacje usuń;
   inny format = błąd kontraktu tekstów → `nieaktualne: tresc`);
   `WhatsApp` → `https://wa.me/48600123456` (jedyny dozwolony obcy adres —
   w `href`, nie zasób); `e-mail` → `mailto:` tylko, gdy teksty wspólne
   mają e-mail (inaczej błąd kontraktu);
2. **id sekcji** (po normalizacji: małe litery, bez diakrytyków, spacje →
   myślnik) unikalne w tabelach `styl.md` → `<plik>.html#<id>` (na tej
   samej podstronie → `#<id>`); u Pawła: `cennik` → `uslugi.html#cennik`,
   `galeria` → `efekty.html#galeria`, `formularz` → `kontakt.html#formularz`;
3. **rdzeń nazwy podstrony** (`usługi` → `uslugi.html`, `kontakt` →
   `kontakt.html`, `efekty` → `efekty.html`) → adres podstrony;
4. nic nie pasuje albo pasują dwie rzeczy → błąd kontraktu tekstów →
   `nieaktualne: tresc`, jedno zdanie, budowa się nie zaczyna.

Przycisk pierwszy w sekcji = główny (`.przycisk`), kolejne = drugorzędne
(`.przycisk--drugi`), chyba że `styl.md` mówi inaczej. Ikony obok tekstu
przycisku (słuchawka przy telefonie, dymek przy WhatsApp) — z `ikony.md`,
`aria-hidden`. Grubość kreski wszystkich ikon inline-SVG = **jedna
wspólna wartość, dosłownie ze `styl.md`** (`## Grafika i ikony`, np.
`stroke-width="1.75"`); gdy `styl.md` milczy — 2. Jedna stała w całym
projekcie: rozjazd choćby jednej ikony to błąd (próba 2: umowa mówiła
1,75 px, kod wpisał 2).

## 7. Obrazy, wideo, logo, favicony

- `<img src="img/<Wynik>?v=…" width="<W>" height="<H>" alt="…">` —
  wymiary **dosłownie z `## Pliki`** manifestu; alt = „Opis dla
  niewidzących" z tabeli zdjęć `tresc.md` po alt-kluczu (`""` → `alt=""`);
  podpis ≠ `—` → `<figure>` + `<figcaption data-zrodlo="zdjecia:<plik
  źródłowy>.podpis">`. **`fetchpriority="high"` dostaje dokładnie jeden
  element na podstronę** — zadeklarowany kandydat LCP, czyli element
  z `data-priorytet="1"`; **nigdy logo**, nawet jeśli stoi wyżej w DOM.
  Logo z wysokim priorytetem konkuruje o pasmo z materiałem, który ma
  pojawić się pierwszy (18.08.2026: 161 KB logo obok składanki hero).
  Reszta `loading="lazy" decoding="async"`. **Kandydat LCP nigdy nie
  dostaje `loading="lazy"`** — element z `data-priorytet="1"` ma
  `fetchpriority="high"` i ładuje się od razu. **Obrazy responsywne**:
  plik o szerokości > 1200 px użyty w treści dostaje `srcset`/`sizes`
  z wariantem mobilnym z manifestu grafik (wiersz wariantu w `## Pliki`
  `grafiki.md`); `sizes` opisuje rzeczywisty układ (np. `(min-width:
  760px) 50vw, 100vw`). Plik > 1200 px **bez** wariantu mobilnego
  w manifeście = rozjazd do kroku grafik (`nieaktualne: grafiki`) —
  telefon nie pobiera desktopowych pikseli (próba 2: pełna strona
  główna 1,16 MB, wszystkie obrazy w jednym rozmiarze). Składanka
  przed/po = jeden
  `<img>`, nigdy `object-fit: cover` z kadrem.
  **Slot o innej proporcji niż plik to konflikt umowy, nie zadanie
  implementacyjne**: `styl.md` zapisuje proporcję slotu, `grafiki`
  dostarczają plik w tej proporcji. Rozjazd zgłaszasz do właściwego
  kroku; `object-fit: contain` z pustymi pasami jest ostatecznością
  odnotowywaną w `## Otwarte`, a nie cichym ratunkiem.
- **Mikroetykiety składanek przed/po**: gdy `tresc.md` podaje w tabeli
  zdjęć „Etykietę lewą"/„prawą", budowa umieszcza je jako **plakietki
  w górnych rogach obrazu** (decyzja Kacpra 18.08.2026 — oko skanuje
  zdjęcie, nie podpis). Limity nienaruszalne: tylko rogi, wysokość
  plakietki ≤ 10% wysokości obrazu, **nigdy na osi składanki** ani na
  zawartości dowodu (plamy, mebel w części centralnej) — plik-dowód
  pozostaje nietknięty, plakietka to nakładka CSS (`position:absolute`),
  nie edycja pliku. Klucz `data-zrodlo="zdjecia:<plik>.etykieta-lewa"`
  / `.etykieta-prawa`. Brak etykiet w umowie = brak plakietek;
  **budowie nie wolno ich wymyślić** (zamknięty inwentarz `ui:`, §1) —
  brakujące etykiety zgłaszasz krokowi tekstów.
- **Wideo** (`wideo:<slot>` w mapie): `<video id="tlo-otwarcie" class=
  "otwarcie__tlo" data-tlo data-typ-zasobu="wideo" muted loop playsinline
  preload="none"
  poster="img/<poster>?v=…" width="<W>" height="<H>" aria-hidden="true">
  <source src="img/<mp4>?v=…" type="video/mp4"></video>` + `<button
  type="button" class="przycisk przycisk--drugi
  wideo-pauza" aria-controls="tlo-otwarcie" aria-pressed="false"
  data-zrodlo="ui:wideo-pauza"><svg …ikona pauza…></svg><span>Zatrzymaj
  animację</span></button>` (tekst w `<span>`, §5). Alt-klucz
  postera `""` → `aria-hidden="true"`; niepusty → `aria-label="<opis>"`.
  `object-fit: cover` wolno tylko dla tła dekoracyjnego. Bez JS gra się
  nie zaczyna — widać poster (to jest poprawne).
  **Start dopiero po `load`/idle** (SKILL.md, reguła 5) i **nigdy pod
  tekstem**: wideo w roli tła treści wymusza warstwę przygaszającą,
  która je kasuje. Jeśli `styl.md` przewiduje wideo jako tło sekcji
  z tekstem — to jest konflikt umowy do zgłoszenia krokowi stylu.
  Poprawny wariant: wydzielony panel obok treści, bez warstwy.
- **Kontrast tekstu na wideo/obrazie** (gdy mimo wszystko tekst leży na
  materiale — sytuacja, którą umowa powinna wykluczyć): nie
  z `getComputedStyle`.
  Rachunek warstwy: kolor efektywny tła = `tlo·α + kolor_klatki·(1−α)`
  dla najjaśniejszego i najciemniejszego piksela postera (zmierz
  w przeglądarce przez `canvas` albo przyjmij zakres 0–255 przy braku
  pomiaru — wtedy α musi dawać ≥ 4,5:1 nawet dla białego/czarnego
  piksela); zapisz metodę i wynik w `## Weryfikacja`. Przy braku
  możliwości → mocniejsza warstwa (α↑) aż rachunek przejdzie w
  najgorszym przypadku.
- **Logo**: `<a class="logo" href="index.html"><img src="img/logo.png?v=…"
  width height alt="{zdjecia:logo.png.alt}"></a>`; wysokość CSS ≥
  minimum ze `styl.md ## Logo`, `width:auto`. Bez wyniku → `<a class="logo"
  data-zrodlo="wspolne:nazwa">Nazwa</a>` krojem nagłówków (waga wg
  `## Logo`). Stopka: to samo albo nazwa — wg `styl.md`.
- **Favicony**: linki tylko do wyników `layout-favicon-*` z mapy; brak
  wyniku = brak `<link rel="icon">` (żadnej zastępczej, żadnego `.ico`).

## 8. JSON-LD (opcjonalny, minimalny)

Tylko z umów: `{"@context":"https://schema.org","@type":
"LocalBusiness","name":"{wspolne:nazwa}","telephone":"+48…","areaServed":
"{wspolne:teren}","description":"{tresc:index.html#wyszukiwarka.opis}"}`
— bez adresu (dane formalne nie są czytane), bez `url`, bez
`openingHoursSpecification` z godzin „orientacyjnych", bez ocen.
`@type` = `LocalBusiness` **albo jego prawidłowy podtyp z oficjalnego
słownika Schema.org** (np. `NailSalon`, `HairSalon`, `Plumber`), gdy
podtyp pasuje do firmy — podtyp nie jest błędem (próba 2: `NailSalon`
flagowano za sam brak literału); typ spoza słownika = błąd.

**`description` opisuje firmę, nie godziny.** Do 18.08.2026 wzorzec
mapował tu `{wspolne:godziny}` — znacznik był składniowo poprawny
i semantycznie mylący: pole opisowe nie opisywało niczego. Bierz opis
dla wyszukiwarki ze strony głównej (skróć do 300 znaków bez tworzenia
nowego tekstu — ucinaj na granicy zdania). Godziny orientacyjne zostają
**wyłącznie w widocznej treści**; formalne `openingHoursSpecification`
wchodzi dopiero, gdy `wywiad` oznaczy godziny jako potwierdzone.
Kontrola sprawdza **mapowanie pól**, nie samą obecność JSON-LD. `https://schema.org` w `@context`
to nie zasób (lint go nie liczy jako obcy host).

## 9. Waga i porządek

HTML ≤ ~60 KB per podstrona, CSS ≤ ~40 KB, JS ≤ ~15 KB, fonty ≤ ~400 KB
łącznie (pełne pliki, świadomie), obrazy dokładnie z manifestu, wideo
`preload="none"`. Kodowanie UTF-8 bez BOM, wcięcia dwie spacje, brak
komentarzy-notatek roboczych w HTML (poza markerami `publikacja:*`).
Atrybut `data-zrodlo` zostaje w produkcji.
