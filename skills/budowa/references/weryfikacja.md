# Weryfikacja — podgląd własny, trzy kontrole, `NIE ZMIERZONO`

*Krok budowy pokazuje stronę kursantowi dopiero po własnej pętli:
zbuduj → zwaliduj (lint) → zmierz (przeglądarka) → obejrzyj → popraw.
Ocena wyglądu okiem, poprawności — liczbą. Wynik każdej pętli trafia do
`docs/strona.md ## Weryfikacja` (`format-strona.md`, reguła 5). Sonda
narzędzi: `kurs/narzedzia-budowa/SONDA.md` (17.08.2026).*

## 0. Narzędzia u kursanta — sterownik A (bez instalacji)

| Co | Jak |
|---|---|
| serwer podglądu | narzędzie **Bash z `run_in_background`**: `cd "<folder projektu>" && ruby -run -e httpd . -p 8788` — serwuj **folder projektu**, nie `strona/`: strona jest pod `http://localhost:8788/strona/…`, a sondę można wtedy pobrać z tego samego źródła — 32 KB nie musi być wklejane do każdego wywołania (próba 1). Ścieżka sondy zależy od instalacji skilla: skill w projekcie → `/.claude/skills/budowa/scripts/sprawdz-strone-przegladarka.js`; **skill zainstalowany poza projektem (plugin)** → serwer go nie widzi: skopiuj sondę Bashem z `{baseDir}/scripts/` do `<projekt>/sonda-tmp.js`, pobieraj `/sonda-tmp.js` i **usuń plik przed zamknięciem** (plik roboczy, jak zrzuty). To tylko podgląd lokalny (nic nie wychodzi z komputera). macOS 26 ma Ruby systemowy. **Nie** `launch.json`/`preview_start {name}` — proces panelu nie ma prawa czytać plików w Dokumentach (`EPERM`, sonda 17.08). Port zajęty (`lsof -i :8788`) → 8789. Na koniec sesji nic nie zabijaj na siłę; przy wznowieniu sprawdź, czy serwer żyje (`curl -sI http://localhost:8788/`) |
| panel przeglądarki | `preview_start {url: "http://localhost:8788/strona/index.html?v=<znacznik czasu>"}` (znacznik przy każdym otwarciu — cache), potem `navigate` (sieć jest rejestrowana od `navigate`, nie od `preview_start`) |
| szerokości | `resize_window {width: 320|375|768|1440, height: 812|900}` — przed każdym pomiarem; `innerWidth` = zadane dopiero po `resize_window` (panel ukryty daje 0×0) |
| pomiary DOM | `javascript_tool`: `(async()=>{await document.fonts.ready;if(document.hidden){document.querySelectorAll('.rv').forEach(e=>e.classList.add('on'))}else{for(let y=0;y<document.body.scrollHeight;y+=Math.max(200,Math.floor(innerHeight*.75))){scrollTo(0,y);await new Promise(r=>setTimeout(r,80))}scrollTo(0,document.body.scrollHeight);await new Promise(r=>setTimeout(r,200))}scrollTo(0,0);const src=await(await fetch('/.claude/skills/budowa/scripts/sprawdz-strone-przegladarka.js?v='+Date.now())).text();return(0,eval)(src)})()` — przy widocznym panelu przewija **progresywnie**, żeby IO i lazy dostały każdy ekran; przy ukrytym ręcznie ujawnia `.rv` tylko do pomiaru układu (sonda zapisze `ioZmierzono:false`). Sonda zwraca JSON; czytaj `problemy` i `pomiary`. Wynik nie zależy od końcowej pozycji przewinięcia. Przy ukrytym panelu timery są dławione do 1 s, dlatego ta gałąź nie ma oczekiwania |
| konsola / sieć | `read_console_messages {onlyErrors: true}`, `read_network_requests` — 0 błędów, 0 żądań spoza `localhost` (poza `wa.me` w `href` — to link, nie zasób) |
| interakcje | klik menu/FAQ/pauzy/wysyłki przez `javascript_tool` (`el.click()`, `dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}))`) — `computer left_click/scroll` przy ukrytym panelu wiesza się (30 s, próba 1). Sekwencja Tab: najpierw `document.querySelector('a.skip').focus()` (fokus musi być w dokumencie), potem `computer {action:"key", text:"Tab"}` i po każdym `javascript_tool` `document.activeElement` (+ `outlineStyle`, `getBoundingClientRect()`) — działa przy ukrytym panelu (zmierzone) |
| zrzuty | `computer {action: "screenshot"}`. Przy ukrytym panelu zrzut na górze strony (`scrollY = 0`) ma treść, a **po przewinięciu jest pusty/zamrożony** (próba 1). Obejście do oglądu bez przewijania: `document.body.style.transform='translateY(-<N>px)'` (kolejne ekrany co `innerHeight`; wcześniej `* { transition:none }` + `.rv` z klasą `on`, `img[loading=lazy]` → `loading='eager'` i chwila na wczytanie), zrzut, na końcu `document.body.style.transform=''`. To zmiana tylko w podglądzie (pliki nietknięte); dolny pasek `fixed` przesuwa się razem z body — oceniaj go z pierwszego zrzutu. Zrzut nadal pusty → `NIE ZMIERZONO (panel)`, `w_toku`, jedno zdanie do kursanta o otwarcie panelu |
| lint | `python3 "{baseDir}/scripts/sprawdz-strone.py" "<folder projektu>"` — **tylko po sprawdzeniu bez uruchamiania**, że Python jest prawdziwy (polecenie pod tabelą; czysty macOS: `/usr/bin/python3` to zaślepka otwierająca instalator). `PYTHON_BRAK` → ta sama lista ręcznie (§1, `grep`/`shasum`/pomiary DOM), lint zapisany jako `NIE ZMIERZONO (lint)` — to nie blokuje `zakończony`, jeśli lista ręczna przeszła i pomiary z §2 są zrobione |

Test prawdziwego Pythona (Bash, jedno polecenie — skopiuj dosłownie):

```bash
p="$(command -v python3 || true)"; if [ -n "$p" ] && { [ "$p" != /usr/bin/python3 ] || xcode-select -p >/dev/null 2>&1; }; then echo PYTHON_OK; else echo PYTHON_BRAK; fi
```

Hashe do `docs/strona.md` — licz poleceniami, nie „z pamięci" (Bash, z folderu projektu):

```bash
shasum -a 256 docs/styl.md docs/tresc.md docs/grafiki.md                       # ## Wejścia (styl, tresc, grafiki)
printf '%s' "$(cd strona/img && for f in $(LC_ALL=C ls -1); do echo "$f $(shasum -a 256 "$f" | cut -d' ' -f1)"; done)" | shasum -a 256 | cut -d' ' -f1   # ## Wejścia (img) — definicja: format-strona.md reguła 3
cd strona && find . -type f ! -name .DS_Store | sed 's|^\./||' | LC_ALL=C sort | while read -r f; do printf '| %s | %s | %s |\n' "$f" "$(stat -f%z "$f")" "$(shasum -a 256 "$f" | cut -d' ' -f1)"; done   # ## Pliki: plik | waga B | SHA-256 (rolę i właściciela dopisz)
shasum -a 256 <plik> | cut -c1-8                                               # ?v= zasobu
```

Wynik przepisujesz do `docs/strona.md` narzędziem Write (cały plik) — nigdy `>>`.

Czego sterownik A **nie potrafi** (sonda): emulować `prefers-reduced-motion`,
wyłączyć JS, odpalić IntersectionObserver przy ukrytym panelu, **zmierzyć
LCP przy ukrytym panelu** (dokument startuje jako `hidden`, więc
przeglądarka w ogóle nie emituje wpisu — sonda zwraca wtedy
`lcp.zmierzono: false`, czego **nie wolno** liczyć jako przejścia bramki).
Wagi ścieżki krytycznej nie mierz na wczytaniu z pamięci podręcznej:
`transferSize` jest wtedy zerowe i suma wychodzi zaniżona — sonda zgłasza
to jako `wiz-sciezka-z-cache`, a nie jako wynik.
Dlatego (decyzja Kacpra 17.08): reduced-motion i „treść bez JS" są
**kontrolami statycznymi lintu** + sondą awaryjną klasy `js`; IO
przy ukrytym panelu = `NIE ZMIERZONO (panel)` (nie blokuje).
Sterownik B (Playwright MCP: LAN IP zamiast `localhost`, `emulateMedia`,
kontekst bez JS, IO przy widocznym dokumencie) to harness prób kursu —
gdy jest w sesji, wolno nim mierzyć dynamicznie to, czego A nie potrafi
(IO, reduced-motion, bez JS, zrzuty `fullPage`), i zapisać to w
`## Weryfikacja` z dopiskiem „sterownik B”; kursantowi go nie każ
instalować. Jego zrzuty/pliki zapisuj poza folderem projektu (np. `/tmp`)
albo usuń zaraz po obejrzeniu — w projekcie nie zostaje nic poza
`strona/`, `docs/strona.md`, `status.md` (Playwright MCP tworzy
`.playwright-mcp/` w projekcie — usuń go na koniec).

Pułapki: **po każdym `resize_window` przeładuj stronę** (nowy `?v=`) — bez tego
`matchMedia` nie przestawia menu mobilnego i `#menu` zostaje rozwinięte,
zabierając ~200 px pierwszego ekranu; bramka `wiz-pierwszy-ekran` zgłasza
wtedy brak roli, której naprawdę nic nie brakuje (zmierzone 18.08.2026 —
kosztowało jedną pętlę poprawek w nieistniejącym defekcie).
Panel ukryty → przejścia CSS zamarzają (przed pomiarem
`opacity` wstrzyknij `* { transition: none !important }` i dodaj `.rv`
klasę `on` ręcznie do pomiaru układu); obrazy `loading="lazy"` przy
ukrytym panelu mogą zostać `complete:false` (nie błąd — sonda ich nie
flaguje; do oglądu przełącz na `eager`); autostart wideo w ukrytej karcie
Chrome wstrzymuje („background media”) — przycisk ma wtedy uczciwie
pokazywać „Wznów animację”, a start mierzy się po kliknięciu; `fullPage`
bez przewinięcia nie odpala lazy/IO; WEBrick na powtórne żądanie zakresu
MP4 z pamięci podręcznej odpowiada 304 → `video.error` — artefakt
podglądu, nie strony (świeże wczytanie z nowym `?v=` gra); stara wersja z cache → `?v=` na zasobach + nowy `?v=`
w adresie strony przy każdym otwarciu; „Nie znaleziono pliku" z lintu =
zła ścieżka, nie czytaj kodu lintu.

## 1. Kontrola UMOWY (lint) — kolejność 1

`sprawdz-strone.py` tylko flaguje (BŁĄD / OSTRZEŻENIE / NIE ZMIERZONO,
kod 1 przy błędach). Sprawdza: dosłowność po segmentach w obie strony
(`data-zrodlo` ↔ parser `tresc.md`, `<title>`/`description`, alty po
alt-kluczu, `figcaption`, placeholdery = przykłady), teksty poza
kontenerami (inwentarz `ui:` — zamknięta lista kluczy i stałych tekstów
wbudowana w lint; tabela `## Teksty interfejsu` wiąże tylko teksty zmienne,
bo pisze ją sama budowa i nie może być własnym wzorcem),
obrazy z manifestu (wymiary, SHA-256 = `## Operacje`), wideo (atrybuty,
poster, przycisk `aria-controls`, `aria-hidden`/`aria-label`), favicony,
obce hosty (`<link>/<script>/<img>/url()/@import`), emoji, `100vh` bez
`svh`, pola < 16 px, hexy poza `:root`, kontrast par tokenów
(`--tekst/--tlo`, `--tekst-2/--tlo`, `--tekst/--karta`, `--tekst-2/--karta`,
`--przycisk-tekst/--akcent` ≥ 4,5; `--obrys-pola/--tlo` ≥ 3;
`--link/--tlo` ≥ 4,5; `--akcent/--tlo` ≥ 3 jako obwódka fokusa, a ≥ 4,5
gdy arkusz pisze tekstem `--akcent` — przycisk drugorzędny), reduced-motion (blok zeruje przejścia
i pokazuje `.rv`), `.rv` tylko pod `.js`, skrypt klasy `js` w `<head>`,
skip link pierwszy, `lang`, jeden `h1`, `<main>`, `viewport`,
`aria-controls`, `?v=<hash>` każdego zasobu, fonty z manifestu + OFL,
`docs/strona.md` (schema, `## Wejścia` = hashe umów i spisu `img/`,
`## Pliki` = każdy plik z właścicielem i hashem, `## Weryfikacja`),
`wyslij.php` (marker i hash korpusu = kopia w skillu, `$DANE` JSON,
nazwy pól, stany = `tresc.md`, `formularz-konfig.php` istnieje;
odbiorca niepusty ⇒ właściciel `publikacja`). Po próbie 2 lint sprawdza
też: `## Rozliczenie kompletności` (każdy slot grafik i wymaganie
wizualne `styl.md` ↔ wiersz `użyte`/`zastrzeżenie`, zastrzeżenie
z powodem — format-strona.md reguła 12), literalne nagłówki i pola
protokołu wg szkieletu (reguła 11), marker `publikacja:canonical`
w `<head>` każdej podstrony, tokeny przycisku drugorzędnego dosłownie
ze `styl.md` (tło przezroczyste, gdy tak mówi umowa), jedną wspólną
grubość kreski ikon = `styl.md`, `@type` JSON-LD = `LocalBusiness`
lub jego podtyp ze słownika Schema.org, brak `loading="lazy"` na
kandydacie LCP oraz `srcset`/`sizes` przy plikach > 1200 px
(html-css-js.md §7).

Bez Pythona — ta sama lista ręcznie: `grep -n "https\?://" strona/*.html
strona/css/*.css` (tylko `wa.me`/`schema.org`), `grep -c "data-zrodlo"`,
porównanie kilkunastu segmentów wzrokiem, `shasum -a 256 strona/img/*`
vs `## Operacje`, `grep "100vh"`, `grep -o "#[0-9a-fA-F]\{3,6\}" css/styl.css`
poza `:root`, pomiary DOM z §2 pokrywają resztę.

**Kryterium: 0 błędów.** Ostrzeżenia zapisz w `## Weryfikacja` (wiersz
lintu) — nie blokują.

## 2. Kontrola POMIAR (przeglądarka) — kolejność 2

Na **320 / 375 / 768 / 1440 px**, każda podstrona (interakcje: 375 i 1440):

| Pomiar | Źródło | Próg / oczekiwanie | Klasa |
|---|---|---|---|
| przewijanie poziome | sonda `przewijanie` | `scrollWidth ≤ clientWidth` | twardy dynamiczny |
| elementy poza viewportem | sonda `pozaViewportem` | 0 (bez sr-only, przyciętych, `fixed`) | twardy dynamiczny |
| kontrast tekstu | sonda `kontrast` (computed, efektywne tło) | min ≥ 4,5 (duży ≥ 3); próbki na warstwie/obrazie/wideo → rachunek warstwy (html-css-js.md §7) + ogląd | twardy dynamiczny |
| cele dotykowe | sonda `celeDotykowe` | 0 poniżej 44×44 (poza linkami w tekście) | twardy dynamiczny |
| obrazy | sonda `obrazy` | `alt` obecny, `width/height` = naturalne, załadowane | twardy dynamiczny |
| wideo | sonda `wideo` | `muted loop playsinline preload=none`, poster, przycisk, `aria-hidden`/`aria-label`; po kliknięciu pauzy `paused` zmienia stan i `aria-pressed` | twardy dynamiczny |
| fonty | sonda `fonty` po `document.fonts.ready` | rodziny z umowy `loaded`, `polskieZnaki[].ok = true` | twardy dynamiczny |
| konsola / sieć | `read_console_messages`, `read_network_requests` | 0 błędów; żądania tylko `localhost` | twardy dynamiczny |
| struktura / a11y | sonda `struktura`, `menu`, `formularz` | `lang=pl`, 1 `h1`, bez przeskoku nagłówków, skip link pierwszy, `main`, `nav` z `aria-label`, `aria-current`, `aria-controls` działa, pola z etykietą, 16 px, `enctype` przy pliku | twardy dynamiczny |
| menu / FAQ / pauza | `computer` klik + `read_page` | `aria-expanded` przełącza, lista `hidden` przełącza; `<details>` `open`; Esc zamyka menu i fokus wraca na przycisk | twardy dynamiczny |
| sekwencja Tab | `computer key Tab` × N + `activeElement` | pierwszy = skip link; kolejność = kolejność widoku; obwódka widoczna (`outline-style ≠ none`); nic pod dolnym paskiem (`getBoundingClientRect().bottom ≤ innerHeight − wysokość paska`) | twardy dynamiczny |
| formularz | klik „Wyślij" z pustym telefonem; potem wypełniony | pusty: `aria-invalid`, fokus na polu, komunikat w `aria-live`; wypełniony: POST → 405 z Ruby → stan „błąd" **dosłownie z `tresc.md`** (nigdy „wysłano") | twardy dynamiczny |
| treść bez JS | lint (`.rv` pod `.js`, `<details>`, POST, menu bez `hidden` w HTML) + sonda `ujawnianie.bezJsOpacity1` | `true` | twardy **statyczny** |
| reduced-motion | lint (blok CSS) + `grep matchMedia` w JS przed `play()` | reguła obecna | twardy **statyczny** |
| ujawnianie IO | sonda `ujawnianie.rvOn` przy `hidden=false` po przewinięciu | `rvOn = rv`; panel ukryty → `NIE ZMIERZONO (panel)`, układ zmierzony z ręcznym `on` | zależny od panelu |
| ścieżka HTML/PHP formularza | — | `NIE ZMIERZONO (publikacja)` | do publikacji |

Zapis w `## Weryfikacja`: każdy wiersz `OK | BŁĄD | NIE ZMIERZONO`
z wartościami per szerokość (jak w szkielecie `format-strona.md`).
**`NIE ZMIERZONO` ≠ zaliczone.** `NIE ZMIERZONO` w klasie „twardy
dynamiczny" ⇒ `budowa: w_toku`, `punkt_wznowienia: budowa —
weryfikacja`, jedno operacyjne zdanie do kursanta (np. „otwórz panel
podglądu z boku i napisz «pokaż stronę» — dokończę sprawdzanie").
Dozwolone przy `zakończony`: `(panel)` dla IO, `(publikacja)` dla PHP,
`(lint)` gdy lista ręczna przeszła.

## 2a. Kontrola BRAMKI WIZUALNE — kolejność 3

Ta sama sonda, blok `pomiary.wizualne` i problemy z kodami `wiz-*`.
Powód istnienia: 18.08.2026 strona przeszła **wszystkie** dwadzieścia
kontroli poprawności i nie robiła żadnego wrażenia. Zestaw mierzył, czy
coś jest zepsute, i milcząco zakładał, że poprawne = dobre. Ogląd był
w procedurze, ale bez progów — więc w praktyce potwierdzał wszystko, co
nie było ewidentnie połamane.

| Kod | Co wykrywa | Próg | Blokuje |
|---|---|---|---|
| `wiz-brak-metadanych` | brak `data-rola/priorytet/archetyp/typ-zasobu` | — | tak (bez nich **nic** nie jest mierzone) |
| `wiz-brak-dominanty` | nic nie dominuje | skala ≥ 3,5 (mobil 2,5) **albo** priorytet 1 ≥ 20% ekranu (mobil 30%) | tak |
| `wiz-dekoracja-nad-dowodem` | dekoracja większa od priorytetu 1 | pole dekoracji ≤ pole priorytetu 1 | tak |
| `wiz-brak-priorytetu-1` | umowa nie wskazała dominanty | dokładnie jeden element | tak |
| `wiz-pierwszy-ekran` | brak roli „w kilka sekund" | 4/4 zadeklarowanych ról; na 768–999 px (strefa przejściowa `clamp()`) dominanta i role raportują **ostrzeżenie**, nie blokadę — bilans styl.md jest deklarowany dla 375 i 1440 | tak (poza strefą przejściową) |
| `wiz-rytm-ubogi` / `-monotonny` / `-seria` | jeden układ powtórzony | ≥ 4 archetypy przy 7 sekcjach; żaden > 50%; maks. 2 z rzędu | tak |
| `wiz-pas-nierozroznialny` | sąsiednie sekcje bez separatora | kontrast teł ≥ 1,15 **albo** linia / skok szerokości / zmiana archetypu | tak |
| `wiz-dowod-naruszony` | składanka przycięta, odbita, zniekształcona | odchylenie proporcji ≤ 1%, brak `cover`/`clip-path`/odbicia | tak |
| `wiz-nadmiar-rozdzielczosci` | plik większy niż miejsce | ≤ 1,4× **fizycznie** (krotność / `devicePixelRatio` — bez tego bramka mierzyła monitor, nie plik), wyjątek dla `data-typ-zasobu="dowod"` | tak |
| `wiz-priorytet-rozmyty` / `-logo` | więcej niż jeden `fetchpriority="high"`, logo z wysokim priorytetem | dokładnie jeden, nigdy logo | tak |
| `wiz-wideo-w-sciezce` | dekoracyjne MP4 pobierane przed LCP | brak | tak |
| `wiz-lcp-dekoracja` | największym malowanym elementem jest dekoracja | LCP = priorytet 1 | tak (gdy zmierzone) |
| `wiz-sciezka-ciezka` | waga do LCP | ≤ 750 KB | tak (gdy nie z cache) |
| `wiz-podstrona-ciezka` | zimny transfer pełnej podstrony | suma `transferSize` wszystkich zasobów podstrony **na szerokości 375** (świeże wczytanie, nowy `?v=`): `index.html` < 1 MB; pozostałe podstrony > 1 MB — ostrzeżenie | tak (index, gdy nie z cache) |
| `wiz-sciezka-z-cache` | pomiar nieważny | — | ostrzeżenie — **powtórz pomiar** |
| `wiz-brak-etykiet-pary` | składanka bez etykiet stron | 2/2 | ostrzeżenie do czasu wdrożenia etykiet w `tresc.md` |

**Bramka wizualna nie jest oceną gustu — jest testem na płaskość.**
Dlatego problem `wiz-*` blokujący **nie jest zadaniem dla ciebie**:
dominanta, archetypy, separatory i priorytety to decyzje `styl.md`.
Nie poprawiaj szablonu na własną rękę — zgłoś konflikt i wróć do kroku
stylu. Wyjątkiem są `wiz-priorytet-*`, `wiz-wideo-w-sciezce`
i `wiz-nadmiar-rozdzielczosci`, które należą odpowiednio do budowy
i do kroku grafik.

**Progi są hipotezą, nie normą.** Zostały policzone tak, żeby odrzuciły
konkretną, mdłą stronę z 18.08.2026 — to warunek konieczny, nie
wystarczający. Zanim uznasz próg za pewny, musi przejść przez co
najmniej trzy strony z tego łańcucha, w tym jedną opartą na tekście,
bez mocnych zdjęć. Bramka odrzucona w kalibracji: „udział treści
decyzyjnej w pierwszym ekranie" — mdła strona wypadała w niej **lepiej
na telefonie (57%) niż na komputerze (35%)**, bo tam wszystko układa się
w jedną kolumnę. Mierzyła gęstość tekstu, nie hierarchię.

## 3. Kontrola OGLĄD — kolejność 4

**Macierz kompletna: każda podstrona × dwie szerokości (375 i 1440)** —
przy pięciu podstronach to 10 widoków; brak dowolnego widoku ⇒ ogląd
nie jest `OK` i etap zostaje `w_toku` — pomiary DOM nie zastępują oka.
Każdy zrzut dopiero po `await document.fonts.ready` **i** po zakończeniu
animacji reveal (wszystkie `.rv` z klasą `on`, przejścia zakończone —
odczekaj `--ruch-czas` + opóźnienia) **albo** przy wymuszonym reduced
motion / wstrzykniętym `* { transition: none !important }` z ręcznym
`on`. Zrzut, na którym jakikolwiek element ma `opacity < 1`, jest
nieważny — powtórz go po ustabilizowaniu (próba 2: klatka kontaktu
zrobiona przed końcem reveal udawała zanik treści). Harness kursu
egzekwuje tę macierz mechanicznie: przed każdym zrzutem uruchamia się
sondę `kurs/testy-plugin/sonda-ogladu.js` (jej JSON to sidecar zrzutu),
a `kurs/testy-plugin/harness-ogladu.py` blokuje ogląd przy brakującym
widoku i odsyła zrzuty z `opacity < 1` na listę `DO POWTÓRKI`.

Zrzuty 375 i 1440 każdej podstrony **po przewinięciu** (góra, środek,
dół; ekran po ekranie przy dłuższych). Patrz na: hierarchię (nagłówek
otwarcia dominuje, dalej spokojnie), odstępy w rytmie ze `styl.md`,
składanki przed/po **w całości** z podpisem pod spodem, logo ostre i nie
za małe, ilustracja w polu bez rozciągnięcia i bez przycięcia, wideo
przygaszone tak, że tekst czytelny, przyciski nie zlewają się z tłem,
FAQ z pierwszą pozycją otwartą, dolny pasek nie zasłania stopki (zapas
`padding-bottom`), menu mobilne otwarte nie wypycha treści poza ekran,
brak „ciasno" (tekst przy krawędzi < 16 px), brak sierot w nagłówkach
(nie poprawiaj tekstu! — co najwyżej `max-width` kolumny). Uwaga
blokująca = wróć do kodu → kontrola 1.

## 4. Pętla, limit, zapis

Każda poprawka HTML/CSS/JS cofa do kontroli 1 (lint) — hashe `?v=`
i `## Pliki` przeliczyć. Kryterium wyjścia: lint 0 błędów, pomiar 0
naruszeń twardych, **bramki `wiz-*` bez problemów blokujących**, ogląd
bez uwag blokujących, **brak otwartego konfliktu z umową**.

**Przegląd własnych reguł** (na koniec ostatniej pętli, przed
zamknięciem): przejrzyj reguły z `SKILL.md` i `references/`, które
realnie zadziałały w tej budowie, i odpowiedz sobie, czy któraś wymusiła
gorszy wynik. Wpisz znalezione do `docs/strona.md ## Zastrzeżenia do
reguł` — jedno zdanie na regułę, z numerem sekcji podręcznika.
Powód: audyt 18.08.2026 wykazał, że cztery defekty gotowej strony
pochodziły z **tego podręcznika**, nie z umów — start wideo w ścieżce
krytycznej, mapowanie `description` w JSON-LD, sekcja formularza bez
nagłówka i milcząca zasada „dosłowność tekstu wygrywa". Żadnego nie
zgłoszono, bo pętla weryfikacji sprawdza wynik wobec umów i nigdy nie
pyta, czy reguła, którą właśnie wykonano, jest sensowna. Wpis pusty
(„nic do zgłoszenia") też jest wynikiem — ale ma być świadomy.
Trzy liczniki (definicje wiążące, te same w protokole i harnessie —
format-strona.md reguła 13): **lint pass** = jedno uruchomienie
`sprawdz-strone.py` (albo jedna pełna lista ręczna §1); **klaster
korekt** = nieprzerwana sekwencja poprawek plików między dwoma lintami;
**pełna pętla** = komplet: lint (§1) + pomiar (§2, §2a) + ogląd (§3).
**Limit 3 pełne pętle**
— potem `budowa: w_toku` z jawną listą w `## Otwarte` (co nie przeszło,
co `NIE ZMIERZONO`) i jednym operacyjnym krokiem; nigdy `zakończony`
„na słowo", nigdy pętla w nieskończoność. Wszystkie trzy liczby i listę
poprawek zapisz pod tabelą (`Pętle: 2 (linty: 3, klastry korekt: 2;
poprawki: …)`) — próba 2 zapisała „Pętle: 2" przy sześciu
uruchomieniach lintu, bo definicji nie było.

Kursant widzi Twoje zdania między wywołaniami — w trakcie pętli tylko
dokładne zdanie z zamkniętej listy w SKILL.md („sprawdzam ją na telefonie i komputerze") albo
nic. Bez „lint", „DOM", „viewport", „kontrast 4,5:1", „IntersectionObserver",
„hash", „token" w rozmowie.
