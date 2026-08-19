# Formularz — `wyslij.php` z zamrożonego korpusu + `formularz-konfig.php`

*Adaptacja `formularz-php-instrukcja.md` (skille-strona) i review projektu
budowy 17.08.2026 (uwaga 9). Budowa **nie pisze PHP** — składa plik
z korpusu skilla i bloku danych. Odbiorcy nie ustawia (nie zna go i nie
pyta) — to krok publikacji. Testy korpusu: 33/33 (`kurs/narzedzia-budowa/
formularz/testy/uruchom.php`, PHP 8.5).*

*Korpus/1.3.0 (audyt 19.08.2026, R23) jest transakcyjny: limit IP
rezerwowany w jednej transakcji `flock` (odczyt → decyzja → zapis)
**przed** `mail()` — dwa równoległe żądania nie zajmą tego samego
wolnego miejsca; kopia zgłoszeń i retencja działają pod jedną blokadą,
a log jest podmieniany atomowo (plik tymczasowy + `rename`); każdy zapis
jest sprawdzany — nieutrwalona kopia lub znacznik limitu = odpowiedź
„błąd" (500, fail-closed), nigdy „wysłano".*

## Kiedy powstaje

Tylko gdy `tresc.md` ma sekcję `### formularz` (i `styl.md` — projekt
formularza). Bez formularza: żadnego `wyslij.php`, żadnego
`formularz-konfig.php`, żadnych punktów formularza w `## Dla publikacji`.

## Trzy części pliku

1. **Blok danych `$DANE`** (góra pliku, generowany) — JSON w nowdoc
   `<<<'JSON'` (cudzysłowy w tekstach nie psują składni): pola,
   honeypot, teksty stanów, temat, tokeny kolorów strony odpowiedzi HTML.
2. **`require formularz-konfig.php`** (w korpusie: `@include`, brak pliku
   = wartości domyślne z pustym odbiorcą) — `ODBIORCA`, `NADAWCA`,
   `NAZWA_NADAWCY`, `KOPIA_KATALOG`, `LIMIT_ZALACZNIKA_B`, `RETENCJA_DNI`.
   **Właściciel: publikacja.** Budowa tworzy plik ze
   `scripts/formularz/formularz-konfig.php.szablon` (`cp`) **tylko gdy
   nie istnieje**; istniejący — nietykalny (nawet gdy „wygląda na
   pusty"; nawet przy odświeżeniu). Pusty `ODBIORCA` ⇒ korpus zawsze
   odpowiada „błąd" (503) — nigdy fałszywe „wysłano".
3. **Korpus** (od linii `// ===== KORPUS wyslij.php` do końca) —
   zamrożony; lint porównuje SHA-256 z `scripts/formularz/wyslij.php.korpus`.
   Nigdy nie edytuj (także „drobnych" zmian limitów) — poprawki korpusu
   to zmiana skilla, nie strony.

## Jak złożyć (etap „php" budowy)

1. Zbuduj JSON danych (przykład: `kurs/narzedzia-budowa/formularz/
   dane-przyklad-pawel.json`) — **z segmentów `tresc.md`**:

```json
{
  "pola": [
    {"nazwa": "imie",     "etykieta": "{pole imię — etykieta}",     "typ": "text",     "wymagane": false, "klucz": "tresc:kontakt.html#formularz.pole.imię"},
    {"nazwa": "telefon",  "etykieta": "{pole telefon — etykieta}",  "typ": "tel",      "wymagane": true,  "klucz": "…pole.telefon"},
    {"nazwa": "wiadomosc","etykieta": "{…}",                        "typ": "textarea", "wymagane": false, "klucz": "…pole.wiadomość"},
    {"nazwa": "zdjecie",  "etykieta": "{…}",                        "typ": "file",     "wymagane": false, "klucz": "…pole.zdjęcie"}
  ],
  "honeypot": "firma_www",
  "teksty": {
    "wyslano": "{stan „wysłano” dosłownie}", "blad": "{stan „błąd” dosłownie}",
    "405": "Ta strona przyjmuje tylko wysyłkę formularza.",
    "tytul_wyslano": "Wiadomość wysłana", "tytul_blad": "Nie udało się wysłać", "powrot": "Wróć na stronę"
  },
  "temat": "Nowe zgłoszenie z formularza — {wspolne:nazwa}",
  "naglowek_wiadomosci": "Nowe zgłoszenie z formularza — {wspolne:nazwa}",
  "powrot": "kontakt.html#formularz",
  "tokeny": {"tlo": "{--tlo}", "tekst": "{--tekst}", "akcent": "{--akcent-ciemny lub --akcent}", "font": "{stos tekstu}"}
}
```

   Reguły: `nazwa` pola = ASCII bez spacji i diakrytyków (`imie`, nie
   `Imię`; PHP zamienia spacje w kluczach POST na `_`), takie same
   `name` w HTML; `typ` ∈ `text|tel|email|textarea|file`; pole
   wymagane = to, które `styl.md`/`tresc.md` oznacza jako wymagane
   (telefon u Pawła); teksty stanów **dosłownie** z `tresc.md`
   (lint porównuje); teksty `405/tytul_*/powrot` z inwentarza `ui:`
   (`html-css-js.md` §1) i wpisane do `docs/strona.md ## Teksty
   interfejsu`; `temat` z nazwy firmy (to nagłówek e-maila, nie tekst
   strony). Pole `email` w `pola` tylko, gdy `tresc.md` ma pole e-mail
   (wtedy korpus ustawia `Reply-To`).
2. Uruchom generator z JSON-em na standardowym wejściu — **bez pliku
   tymczasowego w projekcie** (budowa nie tworzy plików poza `strona/`,
   `docs/strona.md` i `status.md`); jedno wywołanie Bash:

```bash
cd "<folder projektu>" && python3 "{baseDir}/scripts/formularz/generuj-wyslij.py" - strona/wyslij.php <<'DANE'
{ …JSON jak wyżej… }
DANE
```

   (zapis atomowy `.tmp` → `mv`; generator odrzuca nazwy pól ze spacją
   i brak tekstów). Bez prawdziwego Pythona (`PYTHON_BRAK`,
   weryfikacja.md §0) złóż plik ręcznie tym samym wzorem — nagłówek
   z `generuj-wyslij.py` (`<?php`, `declare(strict_types=1);`, komentarz,
   `$DANE = json_decode(<<<'JSON'` … `JSON, true, 512, JSON_THROW_ON_ERROR);`,
   pusta linia) i **bajt w bajt** korpus:

```bash
cd "<folder projektu>" && { cat <<'NAGLOWEK'
<?php
declare(strict_types=1);
// ===== BLOK DANYCH — generowany przez krok budowy z tresc.md/styl.md =====
$DANE = json_decode(<<<'JSON'
{ …JSON… }
JSON, true, 512, JSON_THROW_ON_ERROR);

NAGLOWEK
cat "{baseDir}/scripts/formularz/wyslij.php.korpus"; } > strona/wyslij.php.tmp && mv strona/wyslij.php.tmp strona/wyslij.php
```

   (heredoc jest tu dozwolony — to plik `.php`, nie `.md`). Potem
   `python3 … --sprawdz strona/wyslij.php` (gdy Python) albo porównaj
   `shasum -a 256` części od markera z korpusem w skillu.
3. `[ -f strona/formularz-konfig.php ] || cp
   "{baseDir}/scripts/formularz/formularz-konfig.php.szablon"
   strona/formularz-konfig.php`.
4. `php -l strona/wyslij.php`, jeśli `php` jest w systemie (`command -v
   php`); brak → `NIE ZMIERZONO (php -l)` w `## Weryfikacja` (nie
   blokuje — składnię gwarantuje generator + zamrożony korpus).
5. `docs/strona.md ## Pliki`: `wyslij.php` (właściciel `budowa`, rola
   „formularz: korpus szablonu + blok danych"), `formularz-konfig.php`
   (właściciel `budowa`, gdy pusty; **`publikacja`**, gdy ma
   niepusty `ODBIORCA` — wtedy przepisz wiersz bez zmian z poprzedniego
   protokołu). Pod tabelą: „Korpus `wyslij.php`: SHA-256 <hash od
   markera> = kopia w skillu budowy korpus/1.3.0".

## Formularz w HTML (para do korpusu)

`<form data-formularz method="post" action="wyslij.php"
enctype="multipart/form-data" novalidate>` (enctype tylko przy polu
pliku; `novalidate`, bo komunikaty walidacji piszemy sami z inwentarza
i `tresc.md`, a natywne dymki przeglądarki są w języku systemu):

- każde pole: `<label for="pole-<nazwa>" data-zrodlo="tresc:kontakt.html
  #formularz.pole.<nazwa jak w tresc.md>.etykieta">` + `<input id="pole-
  <nazwa>" name="<nazwa ASCII>" …>`; `imie`: `type="text" autocomplete=
  "name"`; `telefon`: `type="tel" inputmode="tel" autocomplete="tel"
  required`; `wiadomosc`: `<textarea rows="4">`; `zdjecie`: `type="file"
  accept="image/*"`; `placeholder` = „przykład w polu" z `tresc.md`
  (dosłownie; `—` = bez placeholdera); etykiety **zawsze widoczne**;
- `<input type="hidden" name="_ts">` (znacznik JS) i honeypot `<input
  name="firma_www" class="honeypot" tabindex="-1" autocomplete="off"
  aria-hidden="true">` (poza ekranem, nie `display:none` — boty
  wypełniają, ludzie nie widzą);
- przycisk `<button type="submit" class="przycisk" data-zrodlo="tresc:
  kontakt.html#formularz.wyslij">`;
- kontener stanu `#formularz-stan` z `data-wyslano`/`data-blad`/
  `data-brak-telefonu` (`html-css-js.md` §5), po nim nic więcej.

## Odpowiedzi korpusu (do `## Dla publikacji` i sond)

| Sytuacja | Kod | Treść |
|---|---|---|
| `GET` | 405 | `405` z `$DANE` (HTML w stylu strony) |
| pusty `ODBIORCA` | 503 | stan „błąd" |
| honeypot wypełniony | 200 | stan „wysłano" (cicho) |
| `post_max_size` przekroczone / pusty POST | 413 | „błąd" |
| brak wymaganego pola / zły telefon / zły e-mail | 422 | „błąd" |
| załącznik: `UPLOAD_ERR_*`, za duży, nierozpoznany MIME (HEIC jako octet-stream) | 413 / 415 | „błąd" |
| za szybko (`_ts`) / limit 5 na godzinę z IP | 429 | „błąd" |
| CR/LF/NUL w polu jednoliniowym | 400 | „błąd" |
| `mail()` false (kopia lokalna to zabezpieczenie, nie substytut) | 500 | „błąd" |
| skonfigurowany `KOPIA_KATALOG` niezapisywalny | 500 | „błąd" (bez cichego zapisu do `/tmp`) |
| zapis kopii lub znacznika limitu nieutrwalony (błąd dysku) | 500 | „błąd" (fail-closed — nawet gdy `mail()` przyjęło) |
| wysłane | 200 | stan „wysłano" (JSON `{ok:true, komunikat}` przy `Accept: application/json`, inaczej HTML) |

`mail()=true` nie dowodzi doręczenia. **Bramka publikacji**: sondy po
wgraniu (`GET` = 405 `text/html` — dowód, że PHP się wykonuje i źródło
nie wycieka; POST JSON z błędnym polem; CRLF w polu jednoliniowym;
POST > limit) + **jedno prawdziwe doręczenie** za zgodą kursanta;
`SPF` domeny; `KOPIA_KATALOG` poza `strona/` (deploy zastępuje katalog),
retencja 60 dni. Lokalny podgląd (Ruby) **nie wykonuje PHP** — ścieżka
HTML/PHP = `NIE ZMIERZONO (publikacja)`; ścieżka JS mierzona: POST →
405 WEBrick → stan „błąd" z `tresc.md`.

Kursantowi w zamknięciu: „formularz wyśle wiadomości dopiero po
publikacji — wtedy ustawimy Twoją skrzynkę; do tego czasu pokazuje
uczciwie, że wysyłka jeszcze nie działa, i podaje telefon".
