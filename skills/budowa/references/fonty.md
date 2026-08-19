# Fonty — kopiowanie ze skilla, `@font-face`, pomiar polskich znaków

*Budowa nie pobiera niczego z sieci. Osiem rodzin manifestu zasobów
(`.claude/skills/styl/references/manifest-zasobow.md`) leży w skillu:
`assets/fonty/<slug>/` — oficjalne pliki Google Fonts w podzbiorach
`latin` + `latin-ext` (bez własnego subsettingu — pułapka znikających
znaków), po dwa `woff2` na rodzinę, `fonty.css` z deklaracjami dostawcy
(`unicode-range`, `font-weight` jako zakres osi zmiennej), `OFL.txt`,
`ZRODLO.txt` (zapytanie, data, hashe). Razem 482 736 B; para Manrope +
Inter = 173 520 B. Sonda 17.08.2026 (`kurs/narzedzia-budowa/SONDA.md`).*

| Rodzina (jak w `styl.md`) | Katalog `assets/fonty/` | Wagi w pliku |
|---|---|---|
| Archivo Black | `archivo-black` | 400 |
| Anton | `anton` | 400 |
| Space Grotesk | `space-grotesk` | 500–700 (zmienny) |
| Manrope | `manrope` | 600–800 (zmienny) |
| Fraunces | `fraunces` | 500–700 (zmienny) |
| Playfair Display | `playfair-display` | 600–700 (zmienny) |
| Inter | `inter` | 400–600 (zmienny) |
| Source Sans 3 | `source-sans-3` | 400–600 (zmienny) |

## Procedura (etap „fonty" budowy)

1. Rodziny czytaj z `styl.md ## Typografia` (`**Nagłówki: X**`,
   `**Tekst: Y**`). Rodzina spoza tabeli wyżej = błąd kontraktu stylu →
   `nieaktualne: styl`, jedno zdanie, budowa się nie zaczyna. Waga
   spoza zakresu pliku (np. Manrope 300) → też błąd stylu (nie „zapas").
2. Skopiuj **wszystkie** `*.woff2` rodziny do `strona/fonts/` (nazwy bez
   zmian) i `OFL.txt` jako `strona/fonts/OFL-<slug>.txt`. Kopiowanie
   `cp`; po skopiowaniu porównaj SHA-256 z `ZRODLO.txt` (`shasum -a 256`).
   Rozjazd albo brak katalogu = uszkodzony skill → `budowa: w_toku`,
   jedno zdanie do kursanta („brakuje plików czcionek w narzędziu —
   zaktualizuj plugin kursu"); **nigdy** zamknięcie na zapasie
   systemowym, nigdy pobieranie z sieci.
3. Do `css/styl.css` przepisz bloki `@font-face` z `fonty.css` rodziny
   **dosłownie** (te same `unicode-range`, `font-weight` zakres,
   `font-display: swap`), zmieniając tylko ścieżkę: `url(../fonts/<plik>?v=<8
   znaków SHA-256 pliku>)`. Kolejność: najpierw `latin-ext`, potem
   `latin` (jak u dostawcy).
4. `font-family` w regułach: `Manrope, system-ui, sans-serif` — stos
   systemowy to tylko zapas na czas ładowania (`swap`), nie „wynik".
   Szeryfowe (Fraunces, Playfair Display) → `…, Georgia, serif`.
5. `docs/strona.md ## Fonty`: rodzina, pliki, wagi, źródło („skill budowa
   assets/fonty, Google Fonts CSS2, pobrane <data z ZRODLO.txt>"),
   licencja (`fonts/OFL-<slug>.txt`), wynik pomiaru.

## Pomiar po zbudowaniu (kontrola 2)

Sonda strony (`sprawdz-strone-przegladarka.js`, sekcja 5) zwraca
`fonty.zaladowane` (z `document.fonts`, status `loaded`) i `polskieZnaki`
per rodzina: szerokość ciągu `ąćęłńóśźżĄĆĘŁŃÓŚŹŻ` w kroju docelowym
vs w zapasie (`serif` i `sans-serif`) — `ok: true` = polskie znaki
renderują się krojem docelowym. Wcześniej wymuś załadowanie:
`await document.fonts.ready` (albo przewiń przez tekst z polskimi
znakami; `unicode-range` ładuje `latin-ext` dopiero przy pierwszym
użyciu — dlatego pomiar robi się **po** wyrenderowaniu strony,
a nie na pustym dokumencie). `ok: false` dla którejkolwiek rodziny =
`BŁĄD` w `## Weryfikacja` (sprawdź ścieżkę `url()`, `?v=`, `unicode-range`
i czy `latin-ext` faktycznie skopiowany).

Bez podglądu pomiar nie istnieje → `NIE ZMIERZONO`, `budowa: w_toku`.

## Aktualizacja zasobów skilla (nie krok budowy)

`kurs/narzedzia-budowa/pobierz-fonty.py <katalog>` — CSS2 API z nagłówkiem
Chrome, filtr bloków `latin`/`latin-ext`, OFL przez `gh api` (raw GitHub
daje 429). Uruchamia autor kursu; po odświeżeniu kopiuje katalog 1:1 do
`assets/fonty/` i aktualizuje `RAPORT.json`.
