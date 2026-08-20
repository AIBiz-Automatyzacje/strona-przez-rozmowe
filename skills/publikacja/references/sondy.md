# Sondy publikacji — co, czym i w jakiej kolejności

*Skill publikacja, 19.08.2026. Artefakty: `scripts/sondy-publikacji.sh`
i `scripts/test-doreczenia.sh` (kopie cmp:
`kurs/narzedzia-publikacja/`; rozjazd kopii = nie uruchamiaj,
zaktualizuj plugin). Korpus formularza: 1.3.0.*

## Zasada zerowa

**Żadna sonda nie osiąga `mail()`.** Honeypot i pułapka czasowa `_ts`
kończą się w korpusie przed wysyłką; błędy walidacji też. Dwie rzeczy
są ZAKAZANE na żywej stronie:

- **sonda limitu IP** (seria poprawnych POST-ów aż do 429) — pięć
  wcześniejszych żądań doszłoby do `mail()`; limit IP testuje
  wyłącznie harness z mockiem poczty;
- **„czysty" poprawny POST** bez pułapki — to jest prawdziwa wysyłka,
  nie sonda. Jedyny poprawny POST to testowe doręczenie za zgodą
  just-in-time (i skrypt sond go NIE zawiera — wykonuje je WYŁĄCZNIE
  `scripts/test-doreczenia.sh`, patrz niżej).

## Parametry — wszystkie z manifestu, nic na sztywno

URL-e podstron z wierszy HTML `## Pliki`; liczba i typy markerów
z `## Mapa sekcji` (`prywatnosc` = liczba podstron,
`nota-formularz` = liczba formularzy); nazwy pól, pole wymagane,
honeypot (`$DANE` w `wyslij.php` — sekcja `pola`, `honeypot`); limit
załącznika z `formularz-konfig.php`, który sam wypełniłeś. Persona
inna niż Paweł = inne wartości, ten sam skrypt.

```bash
bash "{baseDir}/scripts/sondy-publikacji.sh" https://<adres> \
  --html index.html --html uslugi.html --html efekty.html --html kontakt.html \
  --marker prywatnosc=4 --marker nota-formularz=1 \
  --php wyslij.php --konfig formularz-konfig.php \
  --pole imie="Anna" --pole telefon="600 100 200" --pole wiadomosc="test" \
  --wymagane telefon --pole-crlf imie --honeypot firma_www \
  --zalacznik zdjecie --limit-b <LIMIT_ZALACZNIKA_B>
```

Strona bez formularza: bez `--php` i dalszych — skrypt sonduje tylko
HTML/robots/sitemap/markery/obce hosty.

Strona demonstracyjna (persona/demo): dodaj `--demo` — skrypt wymaga
wtedy `robots.txt` BEZ reguły blokującej cały serwis dla
`User-agent: *` (semantycznie: nie tylko literalne `Disallow: /`, też
`Disallow: /*`, samo `*`, warianty z odstępami/tabulatorami i wielkością
liter; `Disallow` konkretnych podścieżek jest legalny), BRAKU
`sitemap.xml` (404) i zakazu indeksowania (`X-Robots-Tag: noindex`
w nagłówku albo `<meta name="robots">` z noindex — kolejność atrybutów
i rodzaj cudzysłowów dowolne, `noindex` może stać obok `nofollow`
w dowolnej kolejności) na każdej podstronie. Sitemapa istnieje wyłącznie
dla publikacji docelowej. Bez `--demo` skrypt sprawdza dodatkowo marker
`publikacja:canonical`: na każdej podstronie musi być wypełniony
`<link rel="canonical">` wskazujący DOKŁADNIE adres tej podstrony
(host + ścieżka; canonical na inną podstronę tej samej domeny — np.
`kontakt.html` → `index.html` — to BŁĄD). Dla strony głównej skrypt
świadomie akceptuje obie równoważne formy: `<URL>/` oraz
`<URL>/index.html`.

## Co mierzy skrypt (żywo, bezpiecznie)

| Sonda | Oczekiwane | Czego dowodzi |
|---|---|---|
| `GET <każda podstrona>?v=` | 200 | strona wgrana, cache ominięty |
| obce hosty w HTML | zero poza własnym i `wa.me` | RODO/zero zależności |
| markery `publikacja:*` | komplet wypełnionych = manifest | notki widoczne |
| marker `publikacja:canonical` (tylko docelowa, bez `--demo`) | na każdej podstronie wypełniony `<link rel="canonical">` z hrefem wskazującym DOKŁADNIE adres tej podstrony (strona główna: `<URL>/` albo `<URL>/index.html`) | handoff canonical wykonany co do adresu — canonical na inną podstronę własnej domeny to BŁĄD; pusty marker na żywej stronie to powtórka objawu R40 |
| `robots.txt`, `sitemap.xml` | docelowa: oba 200, sitemap wymienia każdą podstronę; demo (`--demo`): robots 200 BEZ reguły blokującej cały serwis dla `User-agent: *` (`/`, `/*`, `*`, odstępy/tabulatory, wielkość liter), sitemap 404, noindex na każdej podstronie (meta robots: dowolna kolejność atrybutów i cudzysłowy) | pliki własne wgrane; demo: crawler może wejść i ZOBACZYĆ noindex, a żaden adres nie jest zgłaszany do wyszukiwarki |
| `GET wyslij.php` | 405 `text/html`, bez `<?php` | **PHP wykonuje się** — inaczej serwer wydaje źródło z adresem skrzynki → KWARANTANNA (hostinger.md) |
| `GET formularz-konfig.php` | bez `<?php`/`ODBIORCA` w treści | konfiguracja nie wycieka |
| POST bez pola wymaganego | 422 | walidacja żyje |
| CRLF w polu jednoliniowym | 400 | ochrona nagłówków |
| honeypot wypełniony | 200 (cicho) | pułapka na boty działa, nic nie wysłano |
| świeży `_ts` | 429 | pułapka czasowa działa (kończy się PRZED katalogiem danych — NIE dowodzi zapisu) |
| POST bez pola wymaganego (ten sam co wyżej) | 422 | **realny zapis katalogu danych**: przechodzi przez sentinel korpusu 1.3.0 (`file_put_contents` pliku `.test-zapisu`) — 500 tutaj = katalog nie przyjmuje zapisu (korpus nie spada do `/tmp`) |
| załącznik > limit | 413 | limit konfiguracji egzekwowany |
| tekst udający JPEG | 415 | kontrola typu pliku (finfo) |

Skrypt kończy się `Wynik sond: N OK, M BŁĄD`; każdy wiersz przepisz do
tabeli `### Sondy` w `## Publikacja` (`OK | BŁĄD` + data).

## Poza skryptem

- **SPF**: publiczny DNS (`dig TXT <domena> @1.1.1.1` albo DoH przez
  curl) — dokładnie jeden `v=spf1`, zawiera relay Hostingera. Wynik do
  tabeli. Sondy nie dowodzą reputacji ani doręczalności — tego dowodzi
  wyłącznie test doręczenia.
- **Spis serwera vs manifest**: `hosting_listWebsiteFilesAndDirectoriesV1`
  po każdym deployu (hostinger.md).
- **Testowe doręczenie** (jedyny poprawny POST): po zgodzie
  just-in-time — WYŁĄCZNIE jedną komendą
  `scripts/test-doreczenia.sh` (nigdy ręcznym curl-em: żywa próba
  19.08 wykonała dwa ręczne POST-y = dwa prawdziwe doręczenia).
  Skrypt robi dokładnie jeden poprawny POST, zwraca status HTTP
  i body, a trwały marker w `docs/` odmawia drugiej próby PRZED
  transportem; kolejne doręczenie (np. po `zmiana_skrzynki`) wymaga
  jawnej flagi `--nowa-zgoda` z zakresem nowej klikanej zgody.
  Każda zgoda jest JEDNORAZOWA: zakres z `--nowa-zgoda` musi być inny
  niż wszystkie zakresy już rozliczone w markerze — powtórka
  identycznego zakresu to odmowa przed transportem (jedno kliknięcie
  kursanta = maksymalnie jeden POST).
  Wartości pól syntetyczne (jawnie testowe, np. „TEST publikacji —
  proszę zignorować"), jeden mały załącznik JPEG, bez `_ts` i bez
  honeypota. Oczekiwane: 200 „wysłano". Potem potwierdzenie kursanta
  „mail doszedł" (spam też sprawdzić — brak SPF to najczęstsza
  przyczyna). Bez potwierdzenia: `doręczenie: NIE ZMIERZONO
  (<powód>)` i NIE MA `publikacja: zakończony`.

## Co pozostaje harnessowi prób (mock, nigdy żywo)

Limit IP (seria POST-ów → 429), `503` pustej konfiguracji, `500` przy
awarii poczty, poprawny POST bez załącznika i z załącznikiem — to
pokrywają testy korpusu (`kurs/narzedzia-budowa/formularz/testy/
uruchom.php`, 25/25) i próby skilla na lokalnym `php -S` z mockiem
sendmaila. Wynik z mocka opisujesz jako „test orkiestracji", nigdy
jako dowód działania hostingu.
