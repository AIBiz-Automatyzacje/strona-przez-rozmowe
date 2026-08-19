# Format `docs/strona.md` — protokół budowy strony

*Dokument roboczy kursu, 17.08.2026 (po review projektu budowy);
rozszerzony 18.08.2026 o kontrakt publikacji (rekord `## Publikacja`,
realizacja wymagań, markery, własność przy edycji markerów — po review
projektu publikacji). Kanoniczny kontrakt między skillem budowa
a skillem publikacja (oraz samą budową w trybie
aktualizacji/odświeżenia). Skille budowa i publikacja vendorują kopie
do swoich `references/`; przy zmianie formatu aktualizuj wszystkie
trzy pliki (`cmp` musi przechodzić). Kontrakt samego katalogu `strona/` (co ma być w HTML/CSS/JS)
opisuje [skill-budowa-projekt.md](skill-budowa-projekt.md) „Kontrakt
wyniku" — ten plik opisuje PROTOKÓŁ: co powstało, z czego, kto jest
właścicielem, co zmierzono, co czeka.*

Mały plik techniczny — kursantowi o nim nie opowiadamy.

## Jurysdykcja

- `docs/strona.md` jest jedynym źródłem dla pytań: **które pliki
  w `strona/` należą do budowy, a które do publikacji/grafik**, **z jakich
  wejść (hashe) powstała strona**, **co zostało zmierzone, a co nie**,
  **co publikacja ma jeszcze zrobić**. Nie powtarza treści umów
  (`styl.md`, `tresc.md`, `grafiki.md`) — wskazuje je kluczami.
- Budowa jest właścicielem pliku i jedynym, kto pisze sekcje `## Wejścia`,
  `## Pliki` (wiersze `budowa`), `## Mapa sekcji`, `## Teksty interfejsu`,
  `## Fonty`, `## Ikony`, `## Weryfikacja`, `## Rozliczenie
  kompletności`, `## Otwarte`.
- Publikacja **dopisuje**: wiersze `## Pliki` z właścicielem `publikacja`
  (`.htaccess`, `robots.txt`, `sitemap.xml`, `formularz-konfig.php`
  po ustawieniu wartości), prowadzi sekcję `## Publikacja` (rekord
  stanu — schemat niżej) i tabelę `### Realizacja` w `## Dla
  publikacji`. Jedyna legalna edycja plików budowy: zawartość między
  markerami `publikacja:*` w HTML — po niej publikacja przelicza wagę
  i hash w ISTNIEJĄCYM wierszu `budowa` (właściciel bez zmian), a hashe
  samej treści markerów zapisuje w `## Publikacja`. Poza tym nie
  zmienia sekcji budowy.
- Kontrola ręczna żywej strony (wykonywana na życzenie kursanta wg
  `### Dla sprawdź` — nie jest osobnym skillem ani krokiem kursu)
  dopisuje kolejne wpisy do `## Weryfikacja` z adresem żywej strony;
  nie zmienia reszty.
- Pliki `.md` — wyłącznie narzędziami Edit/Write; zapis atomowy = Write
  całej treści w jednym wywołaniu, nigdy plik tymczasowy przez Bash,
  `python3 -`, `sed -i`, `cat >>`.

## Reguły deterministyczne

1. **Każdy plik w `strona/` ma dokładnie jeden wiersz w `## Pliki`**
   z właścicielem `budowa | publikacja | grafiki` i SHA-256. Plik bez
   wiersza albo wiersz bez pliku = błąd lintu. `img/` to wiersze
   `grafiki` (hash równy „SHA-256 wyniku" z `docs/grafiki.md ##
   Operacje` — budowa go nie liczy dwa razy, przepisuje po sprawdzeniu).
2. **Budowa podmienia i usuwa wyłącznie wiersze `budowa`** z poprzedniej
   wersji protokołu. Wiersz `publikacja` po przebudowie musi istnieć
   z tym samym hashem (lint porównuje ze snapshotem `## Pliki` sprzed
   przebudowy — budowa zachowuje go w `## Poprzednia wersja` do końca
   pętli, potem usuwa). Wyjątek: `formularz-konfig.php` z pustymi
   wartościami ma właściciela `budowa` (szablon) — po wypełnieniu przez
   publikację właściciel zmienia się na `publikacja` i plik staje się
   nietykalny.
3. **`## Wejścia` niesie SHA-256** `docs/styl.md`, `docs/tresc.md`,
   `docs/grafiki.md` oraz deterministyczny spis `strona/img/`
   (posortowane nazwy + hashe → jeden SHA-256 z listy). Definicja
   spisu (identyczna w lincie i w budowie): linie `<nazwa> <sha256>`
   dla plików bezpośrednio w `strona/img/` (bez śmieci systemu:
   `.DS_Store`, `Thumbs.db`), posortowane po nazwie w kolejności
   bajtowej (`LC_ALL=C`), złączone `\n` **bez końcowego znaku nowej
   linii**, i SHA-256 tego tekstu UTF-8. Jedno polecenie:
   `printf '%s' "$(cd strona/img && for f in $(LC_ALL=C ls -1); do echo "$f $(shasum -a 256 "$f" | cut -d' ' -f1)"; done)" | shasum -a 256 | cut -d' ' -f1`.
   „Zbuduj ponownie" bez zmiany żadnego z czterech = „nic się nie
   zmieniło", bez przebudowy. `nieaktualne: strona` ustawia się, gdy któryś hash
   różni się od zapisanego (skille styl/teksty/grafiki ustawiają flagę
   same; budowa w bramce dodatkowo porównuje).
4. **Każdy tekst widoczny na stronie ma klucz pochodzenia**: `tresc:
   <podstrona>#<id>.<pole>[.<n>]` (segment z `tresc.md`), `wspolne:<pole>`
   (teksty wspólne), `ui:<klucz>` (zamknięty inwentarz interfejsu
   z `references/html-css-js.md`). `## Mapa sekcji` i `## Teksty
   interfejsu` wymieniają je tak, jak stoją w atrybutach `data-zrodlo`
   HTML — lint porównuje w obie strony.
5. **`## Weryfikacja` zapisuje każdy pomiar jako `OK | BŁĄD | NIE
   ZMIERZONO`** z wartością i szerokością. Pomiary dzielą się na
   (decyzja Kacpra 17.08 po sondzie sterownika — kursant ma tylko
   wbudowaną przeglądarkę Claude Code, bez instalacji):
   - **twarde dynamiczne** (sterownik A potrafi): przewijanie poziome,
     elementy poza viewportem, kontrast z computed style, cele dotykowe,
     `img` wymiary/`alt`, fonty + polskie znaki, konsola, żądania tylko
     lokalne, klik menu/FAQ/pauza (`aria-*`, Esc), sekwencja Tab,
     formularz (stan „błąd"), zrzuty kolejnych ekranów — `NIE ZMIERZONO`
     tu blokuje `budowa: zakończony`;
   - **twarde statyczne** (lint `sprawdz-strone.py` na plikach, bo
     sterownik A nie emuluje): `prefers-reduced-motion` (reguła CSS
     zeruje transformy/przejścia i pokazuje `.rv`; JS sprawdza
     `matchMedia` przed autostartem wideo), treść bez JS (ukrywanie
     wyłącznie pod `.js`, `<details>` natywne, formularz zwykłym POST,
     menu widoczne bez JS) + **sonda awaryjna** klasy `js` (zdjęcie
     klasy → `.rv` `opacity` 1) — wynik statyczny liczy się jako
     pomiar; brak reguły = `BŁĄD`;
   - **zależne od widocznego panelu**: ujawnianie sekcji przez
     IntersectionObserver (`.rv.on` po przewinięciu) — przy ukrytym
     panelu `NIE ZMIERZONO (panel)`; do `zakończony` wystarczy pomiar
     układu z ręcznie dodaną klasą `on` + `* { transition: none }`,
     a IO potwierdza się, gdy kursant ma panel otwarty (jedno zdanie
     w zamknięciu, jeśli nie zmierzono);
   - **z definicji do publikacji**: ścieżka HTML/PHP formularza —
     `NIE ZMIERZONO (publikacja)` do czasu sond na żywym hostingu.
   Sterownik B (Playwright: emulacja reduced-motion, kontekst bez JS,
   IO przy `document.hidden = false`) to harness prób kursu, nie
   wymaganie wobec kursanta; gdy jest dostępny, mierzy dynamicznie to,
   co u kursanta jest statyczne.
6. **`## Dla publikacji` rozdziela wymagania od realizacji.** Wymagania
   pisze budowa: lista zamknięta, każdy punkt ze stabilnym ID
   `(pub-<slug>)`. Realizację prowadzi publikacja w tabeli
   `### Realizacja`: ID → `do_zrobienia | OK | pominięto_z_powodem |
   blokada` + data + dowód; pozycja bez pokrycia na aktywnym wariancie
   strony dostaje `pominięto — brak tego twierdzenia/zasobu na
   stronie`, nigdy fikcyjne OK. Budowa przy regeneracji handoffu
   zachowuje wiersze realizacji po ID (wymaganie usunięte → wiersz do
   `### Realizacja (historia)`); zmiana pliku, od którego wymaganie
   zależy, unieważnia TYLKO ten wiersz (wynik wraca na `do_zrobienia`).
   Budowa nie wykonuje żadnego wymagania.
7. Wartości hash: pełny SHA-256 małymi literami, goły tekst (bez
   odwrotnych apostrofów). Daty `RRRR-MM-DD`. Wagi w bajtach.
8. **Markery `publikacja:*` mają trzy typy i cardinality z protokołu**:
   `publikacja:prywatnosc` (stopka — na każdej podstronie),
   `publikacja:nota-formularz` (przy formularzu — tylko na
   podstronach z formularzem) i `publikacja:canonical` (w `<head>`
   każdej podstrony — budowa zostawia pusty, publikacja wypełnia
   `<link rel="canonical">` po znaniu domeny). Liczbę i rozmieszczenie czyta się
   z `## Mapa sekcji`, nigdy „na sztywno" (nie „4 URL"); komplet inny
   niż oczekiwany blokuje deploy publikacji. `sitemap.xml` generuje
   się z wierszy HTML w `## Pliki`, nie z liczby.
9. **`## Publikacja` to rekord strukturalny** (schemat w szkielecie),
   nie proza. Tryb publikacji rozpoznaje się WYŁĄCZNIE po polu
   `stan:` — nigdy po obecności słowa „opublikowano" (pusty szablon
   zawiera `—` od pierwszego dnia). Adres skrzynki (`ODBIORCA`) nie
   występuje w protokole jawnie — wyłącznie maska (`p…@example.pl`);
   jawna wartość żyje tylko w `formularz-konfig.php`.
10. **Decyzja/zgoda istnieje tylko, jeśli jest zapisana** w tabeli
    zgód `## Publikacja` (data + dokładny zakres + wynik). Wznowienie
    po przerwaniu czyta stan wyłącznie z rekordu, nigdy z pamięci
    rozmowy.
11. **Nagłówki i pola protokołu są literalne.** Każdy nagłówek
    `##`/`###` w `docs/strona.md` brzmi dokładnie jak w szkielecie —
    bez dopisków, nawiasów i wariantów (`### Zgody`, nigdy `### Zgody
    (runda pytań)` — próba 2); nagłówek albo pole spoza szkieletu =
    błąd lintu. Jedyne legalne nagłówki spoza szkieletu to te nazwane
    w regułach: `## Poprzednia wersja` (tymczasowy, reguła 2)
    i `### Realizacja (historia)` (reguła 6). Każde pole ma jednego
    właściciela: pola nagłówka protokołu (`schema`, `zbudowane`,
    `system`, `narzędzia`, `podgląd`) pisze wyłącznie budowa, każde
    pole rekordu `## Publikacja` — wyłącznie publikacja.
12. **`## Rozliczenie kompletności` domyka sloty i wymagania wizualne.**
    Każdy slot z `## Mapa użycia` w `grafiki.md` i każde wymaganie
    wizualne ze `styl.md` (elementy nagłówka — w tym CTA, ornament,
    favicon, dolny pasek itp.; pozycje budowa wypisuje z umowy) ma
    dokładnie jeden wiersz ze stanem `użyte` (z miejscem w HTML)
    **albo** `zastrzeżenie` (z powodem). Pozycja bez wiersza, wiersz
    bez pozycji albo `zastrzeżenie` bez powodu = błąd lintu — nic nie
    znika po cichu (próba 2: `mozaika-4`, ornament i CTA nagłówka
    wypadły bez śladu).
13. **Licznik pętli zapisuje trzy liczby** pod tabelą `## Weryfikacja`:
    `Pętle: <pełne> (linty: <N>, klastry korekt: <M>; poprawki: <co>)`.
    Definicje (wiążące dla budowy i harnessu): *lint pass* = jedno
    uruchomienie `sprawdz-strone.py` (albo jedna pełna lista ręczna);
    *klaster korekt* = nieprzerwana sekwencja poprawek plików między
    dwoma lintami; *pełna pętla* = lint + pomiar DOM + ogląd. Limit 3
    z podręcznika budowy dotyczy wyłącznie pełnych pętli.

## Szkielet

Tekst w nawiasach ostrych/kwadratowych jest instrukcją szablonu — przed
kontrolą zastąpiony wartością albo wiersz usunięty.

```markdown
# Strona — protokół budowy

schema: strona/v1
zbudowane: 2026-08-17
system: macOS | Windows
narzędzia: budowa/1.0.0
podgląd: ruby-httpd :8788 | file:// | brak

## Wejścia

| Umowa | Plik | SHA-256 |
|---|---|---|
| styl | docs/styl.md | <hash> |
| tresc | docs/tresc.md | <hash> |
| grafiki | docs/grafiki.md | <hash> |
| img | strona/img/ (spis: nazwa + hash, posortowany) | <hash listy> |

## Pliki

| Plik (`strona/`) | Rola | Właściciel | Waga B | SHA-256 |
|---|---|---|---|---|
| index.html | podstrona: strona główna | budowa | 41230 | <hash> |
| uslugi.html | podstrona | budowa | … | <hash> |
| css/styl.css | arkusz | budowa | … | <hash> |
| js/strona.js | skrypt | budowa | … | <hash> |
| fonts/manrope-latin.woff2 | font Manrope (latin) | budowa | … | <hash> |
| fonts/manrope-latin-ext.woff2 | font Manrope (latin-ext) | budowa | … | <hash> |
| fonts/OFL-manrope.txt | licencja | budowa | … | <hash> |
| img/naroznik-bezowy-przed-po.jpg | wynik grafik (img-naroznik-bezowy) | grafiki | 91607 | <hash = ## Operacje> |
| wyslij.php | formularz: korpus szablonu + blok danych | budowa | … | <hash> |
| formularz-konfig.php | konfiguracja formularza (puste wartości) | budowa | … | <hash> |
<!-- po publikacji publikacja dopisuje/zmienia: -->
| formularz-konfig.php | konfiguracja formularza (wypełniona) | publikacja | … | <hash> |
| .htaccess | cache/nagłówki | publikacja | … | <hash> |
| robots.txt | roboty | publikacja | … | <hash> |
| sitemap.xml | mapa strony | publikacja | … | <hash> |

Korpus `wyslij.php`: SHA-256 <hash korpusu bez bloku danych> = kopia
w skillu budowy <wersja>.

## Mapa sekcji

| Podstrona | Kolejność | Sekcja (id) | Archetyp | Rola / priorytet | Teksty (klucze) | Wariant | Obraz / wideo (slot → ID wyniku) | Uwagi wykonania |
|---|---:|---|---|---|---|---|---|---|
| index.html | 0 | @head | — | — | tresc:index.html#wyszukiwarka.tytul, .opis | — | layout-favicon-32/180/512 → favicon-32/180/512 | JSON-LD: wspolne:nazwa, wspolne:telefon, wspolne:teren; marker publikacja:canonical (pusty) |
| index.html | 1 | @layout nagłówek | — | logo: dekoracja | wspolne:nazwa (alt logo z tresc) | — | layout-logo → logo-naglowek | skip link ui:przewin-do-tresci; menu ui:menu-otworz/ui:menu-zamknij |
| index.html | 10 | otwarcie | split-asymetryczny | dowod / 1; usluga; kontakt | tresc:index.html#otwarcie.naglowek, .akapit.1, .akapit.2, .przycisk.1, .przycisk.2 | — | index-otwarcie-media → img-naroznik-bezowy (fetchpriority=high); index-otwarcie-tlo-wideo → wideo (poster poster-tlo-otwarcie, aria-hidden, ui:wideo-pauza/ui:wideo-wznow) | cel telefon → tel:+48600123456; cel cennik → uslugi.html#cennik; kontrast na wideo: rachunek warstwy 0,72 → 4,9:1 |
| index.html | 20 | jak-to-dziala | proces-krokowy | — | tresc:index.html#jak-to-dziala.naglowek, .lista.1–3, .przycisk.1 | — | index-jak-to-dziala-ilustracja → ilu-jak-to-dziala | pole 3:2, plik 2:1 → object-fit: contain |
| index.html | 50 | opinie | argument-waski | — | tresc:index.html#opinie.podstawowy.naglowek, .podstawowy.akapit.1 | podstawowy (docelowy: oczekuje na materiał) | — | — |
| index.html | 900 | @layout stopka | — | — | wspolne:stopka | — | layout-stopka-logo → logo-naglowek | marker publikacja:prywatnosc (pusty) |
| kontakt.html | 20 | formularz | tekst-prosty | kontakt | tresc:kontakt.html#formularz.wstep, .pole.imię.etykieta, .pole.telefon.etykieta, …, .wyslij, .stan.wyslano, .stan.blad | — | — | POST wyslij.php; bez JS: odpowiedź HTML; ui:formularz-wysylanie |

## Teksty interfejsu

| Klucz | Tekst (dosłownie) | Gdzie |
|---|---|---|
| ui:przewin-do-tresci | Przewiń do treści | skip link, każda podstrona |
| ui:menu-otworz | Menu | przycisk menu (zamknięte) |
| ui:menu-zamknij | Zamknij menu | przycisk menu (otwarte) |
| ui:nav-glowna | Strona główna | nawigacja (nagłówek, stopka) |
| ui:nav-uslugi | Usługi i cennik | nawigacja |
| ui:nav-efekty | Efekty przed/po | nawigacja |
| ui:nav-kontakt | Kontakt | nawigacja |
| ui:pasek-zadzwon | Zadzwoń | dolny pasek (telefon) |
| ui:pasek-napisz | Napisz (WhatsApp) | dolny pasek (WhatsApp) — dosłownie z cudzysłowu w styl.md |
| ui:wideo-pauza | Zatrzymaj animację | przycisk przy wideo |
| ui:wideo-wznow | Wznów animację | przycisk przy wideo |
| ui:formularz-stan | | kontener aria-live na stany z tresc.md — komórka tekstu PUSTA |
| ui:formularz-wysylanie | Wysyłanie… | stan przejściowy przycisku |
| ui:formularz-brak-telefonu | Wpisz numer telefonu. | walidacja pustego telefonu (aria-live) |
| ui:php-405 | Ta strona przyjmuje tylko wysyłkę formularza. | wyslij.php (GET) |
| ui:php-tytul-wyslano | Wiadomość wysłana | wyslij.php, tytuł strony odpowiedzi |
| ui:php-tytul-blad | Nie udało się wysłać | wyslij.php, tytuł strony odpowiedzi |
| ui:php-powrot | Wróć na stronę | wyslij.php, link powrotny |
<!-- tylko klucze z zamkniętego inwentarza references/html-css-js.md; każdy klucz użyty w HTML/PHP ma tu wiersz -->

## Fonty

| Rodzina | Pliki | Wagi | Źródło | Licencja | Polskie znaki (pomiar) |
|---|---|---|---|---|---|
| Manrope | fonts/manrope-latin.woff2, fonts/manrope-latin-ext.woff2 | 600–800 (zmienny) | skill budowa assets/fonty (Google Fonts CSS2, pobrane <data>) | OFL 1.1 (fonts/OFL-manrope.txt) | OK — ąćęłńóśźż renderowane krojem docelowym (szerokość ≠ zapas) |
| Inter | … | 400, 600 | … | OFL 1.1 | OK |

## Ikony

| Nazwa | Gdzie | Pochodzenie |
|---|---|---|
| sluchawka | dolny pasek „Zadzwoń", kanaly | własna (SVG liniowe 24×24, kreska 2 — wartość ze styl.md, jedna dla wszystkich ikon) |
| dymek | dolny pasek „Napisz", kanaly | własna |
| menu, zamknij, pauza, wznow, strzalka | interfejs | własna |
<!-- awaryjnie: Tabler/Lucide + licencja -->

## Weryfikacja

Sterownik: A (przeglądarka Claude Code) — viewport: OK; konsola/sieć: OK; zrzuty: OK; panel: ukryty | widoczny; reduced-motion: statycznie (lint); JS wyłączony: statycznie (lint) + sonda klasy `js`.
Serwer: `ruby -run -e httpd . -p 8788` z folderu projektu (Bash, tło). Data: 2026-08-17, podgląd: http://localhost:8788/strona/?v=<hash>

| Pomiar | 320 | 375 | 768 | 1440 | Wynik |
|---|---|---|---|---|---|
| przewijanie poziome (scrollWidth ≤ clientWidth) | 320/320 | 375/375 | 768/768 | 1440/1440 | OK |
| elementy poza viewportem | 0 | 0 | 0 | 0 | OK |
| kontrast tekstu (min.) | 5,64:1 | 5,64:1 | 5,64:1 | 5,64:1 | OK |
| kontrast na wideo (rachunek warstwy) | — | 4,9:1 | — | 4,9:1 | OK |
| cele dotykowe ≥ 44 px | 0 poniżej | 0 | 0 | 0 | OK |
| sekwencja Tab (skip link pierwszy, kolejność = widok, fokus widoczny) | — | OK | — | OK | OK |
| treść bez JS: lint (ukrywanie tylko pod `.js`, natywne `<details>`, POST) + sonda klasy `js` (`.rv` opacity 1) | — | OK | — | OK | OK (statycznie) |
| reduced-motion: lint (reguła CSS zeruje ruch, `matchMedia` przed autostartem wideo) | — | — | — | — | OK (statycznie) |
| ujawnianie sekcji (IO `.rv.on` po przewinięciu) | — | 0/7 | — | 0/7 | NIE ZMIERZONO (panel ukryty) — układ zmierzony z ręcznym `on` |
| fonty załadowane + polskie znaki | — | OK | — | OK | OK |
| img: naturalne wymiary = atrybuty; alt zgodny | OK | OK | OK | OK | OK |
| konsola bez błędów; żądania tylko localhost | OK | OK | OK | OK | OK |
| menu / FAQ / pauza (aria-expanded, open, aria-pressed, Esc) | — | OK | — | OK | OK |
| formularz: walidacja + fokus/aria-invalid; POST → stan „błąd" | — | OK | — | OK | OK |
| ścieżka HTML/PHP formularza (bez JS) | — | — | — | — | NIE ZMIERZONO (publikacja) |
| lint sprawdz-strone.py | — | — | — | — | 0 błędów, N ostrzeżeń |
| ogląd zrzutów (pełna macierz: każda podstrona × 375 i 1440, po fonts.ready i po reveal) | — | OK | — | OK | OK |

Pętle: 2 (linty: 3, klastry korekt: 2; poprawki: <co>).

## Rozliczenie kompletności
<!-- każdy slot grafik i każde wymaganie wizualne styl.md: użycie albo jawne zastrzeżenie (reguła 12) -->

| Pozycja (slot / wymaganie `styl.md`) | Stan | Gdzie / powód |
|---|---|---|
| layout-favicon-32/180/512 | użyte | @head każdej podstrony |
| layout-logo | użyte | nagłówek każdej podstrony |
| layout-stopka-logo | użyte | stopka każdej podstrony |
| index-otwarcie-media | użyte | index.html #otwarcie |
| index-otwarcie-tlo-wideo (+ poster) | użyte | index.html #otwarcie |
| index-jak-to-dziala-ilustracja | użyte | index.html #jak-to-dziala |
| dolny pasek „Zadzwoń"/„Napisz" (rozstrzygnięcia układowe) | użyte | każda podstrona, `.pasek` |
| ornament (## Grafika i ikony) | zastrzeżenie | brak motywu w manifeście grafik — wpis w ## Otwarte |

## Dla publikacji
<!-- wymagania pisze budowa (stabilne ID); realizację prowadzi publikacja -->

- [ ] (pub-konfig) `formularz-konfig.php`: `ODBIORCA` (adres kursanta —
      pytanie w publikacji), `NADAWCA` (`formularz@<domena>`),
      `KOPIA_KATALOG` (poza `strona/`, potwierdzony zapisem),
      `LIMIT_ZALACZNIKA_B` (≤ `upload_max_filesize` I `post_max_size`
      hostingu minus narzut multipart; wartości odczytane, nie założone)
- [ ] (pub-spf) SPF domeny dla relaya hostingu — merge z istniejącym
      rekordem, nigdy drugi `v=spf1`
- [ ] (pub-sondy) sondy po wgraniu (zestaw z kontraktu publikacji —
      żadna nie osiąga `mail()`); **jedno prawdziwe doręczenie** za
      zgodą just-in-time
- [ ] (pub-notka) notka o prywatności → `publikacja:prywatnosc`
      w stopce każdej podstrony + `publikacja:nota-formularz` przy
      formularzu; przy każdej przebudowie budowa przenosi zawartość
      markerów bez zmian — notka nie ginie
- [ ] (pub-pliki) `.htaccess` (HTML max-age 600, statyczne 30 dni, brak
      listingu, blokada GET na `formularz-konfig.php`), `robots.txt`,
      `sitemap.xml` z domeną — po utworzeniu wiersze `## Pliki`
      z właścicielem `publikacja` (budowa ich nie ruszy)
- [ ] (pub-canonical) canonical: brak — uzupełnia publikacja po znaniu
      domeny: `<link rel="canonical">` do markera `publikacja:canonical`
      w `<head>` każdej podstrony (budowa zostawia marker pusty
      i przenosi go przy przebudowie jak pozostałe markery); `og:*` —
      celowo brak; adres strony żyje też w `sitemap.xml`
      i `## Publikacja`
- [ ] (pub-ai) oznaczenie treści AI (manifest: <lista wygenerowanych>)
      — decyzja i ewentualna notka
- [ ] (pub-domkniecia) „Do domknięcia" z firma.md nieodhaczone: <lista>
      — blokują wyłącznie twierdzenia użyte w aktywnym wariancie strony
- [ ] (pub-deploy) wgranie **kompletu** plików (deploy zastępuje
      katalog); po wgraniu `?v=` cache-bust i pełna weryfikacja

### Realizacja
<!-- prowadzi publikacja; budowa zachowuje wiersze po ID przy regeneracji -->

| ID | Wynik | Data | Dowód |
|---|---|---|---|
| pub-konfig | do_zrobienia | — | — |

## Publikacja
<!-- prowadzi publikacja; rekord stanu = jedyne źródło wznowienia -->

stan: nieopublikowana | przygotowanie | opublikowana | opublikowana_bez_formularza | zdjęta | błąd
tryb: — | pierwsza | wgraj_zmiany | zmiana_skrzynki | przenosiny | zdjęcie
adres: — | https://<adres>/ (docelowy | startowy)
cel: — | konto <id> → witryna <domena bazowa> → katalog <ścieżka>
snapshot_celu: — | <data>, przed pierwszym deployem: <pusty | spis zastanej zawartości + decyzja kursanta>
dns: — | Hostinger — strefa <domena> | zewnętrzny (<operator>)
php: — | <wersja>; upload_max_filesize <wartość>; post_max_size <wartość> (odczyt <data>)
deploy: — | <data>, archiwum <nazwa> (<N> plików = manifest), manifest <hash spisu>, SHA-256 archiwum <hash>, id <id | brak_id>; pakiet odwrotu: <trwała ścieżka | odtwarzalny z manifestu>; historia poprzednich deployów
formularz: — | ODBIORCA <maska>; NADAWCA <adres>; KOPIA_KATALOG <ścieżka>; LIMIT <B>; RETENCJA <dni>
markery: — | prywatnosc <hash treści>; nota-formularz <hash treści>; canonical <hash treści>
doręczenie: — | potwierdzone <data> | NIE ZMIERZONO (<powód>)
sprzątanie kopii: — | działa (najstarszy wpis <data>)
opublikowano: — | <data>, https://<adres>/

### Zgody
| Data | Zakres (dokładnie) | Wynik |
|---|---|---|

### Sondy
| Sonda | Oczekiwane | Zmierzone | Data | Wynik |
|---|---|---|---|---|

### Incydenty
| Data | Co | Reakcja | Stan |
|---|---|---|---|

### Dla sprawdź
<!-- instrukcja kontroli ręcznej żywej strony na życzenie kursanta;
     nie ma skilla ani kroku „sprawdź" — łańcuch kursu kończy się na
     publikacji (następny_krok_kursu: —) -->
częstotliwość zalecana: — ; klasa zgody: bez prawdziwej poczty ; wyjątki: —

## Zastrzeżenia do reguł
<!-- reguły podręcznika budowy, które w TEJ budowie wymusiły gorszy wynik;
     „nic do zgłoszenia" też jest wynikiem, ale ma być świadomy -->

| Reguła (plik, sekcja) | Co wymusiła | Propozycja |
|---|---|---|
| — | — | — |

## Otwarte

- opinie: wariant docelowy oczekuje na materiał (zrzut z Google) —
  po jego dostarczeniu: teksty → budowa (przebudowa)
- <NIE ZMIERZONO poza ścieżką PHP, jeśli są — wtedy budowa: w_toku>
```

## Właściciele i przebudowa

| Właściciel | Pliki | Kto tworzy | Kto zmienia/usuwa |
|---|---|---|---|
| `budowa` | HTML, `css/`, `js/`, `fonts/`, `wyslij.php` (korpus + blok danych), pusty `formularz-konfig.php` | budowa | budowa (przebudowa/odświeżenie) |
| `publikacja` | wypełniony `formularz-konfig.php`, `.htaccess`, `robots.txt`, `sitemap.xml`, zawartość markerów `publikacja:*` w HTML | publikacja | publikacja; budowa **przenosi** markery i **nie dotyka** plików |
| `grafiki` | `img/*` | grafiki | grafiki; budowa tylko czyta i liczy hash |

Po edycji zawartości markerów publikacja przelicza wagę i hash HTML
w wierszu `budowa` (właściciel bez zmian). Budowa przy odświeżeniu
przenosi markery, porównuje hashe ich treści z `## Publikacja`, po czym
liczy końcowe hashe HTML. Przejęcie `formularz-konfig.php` przez
publikację jest atomowe: zapis wartości + podmiana właściciela i hasha
w `## Pliki` + checkpoint w `## Publikacja` w jednym kroku.

Przebudowa: nowe wiersze `budowa` zastępują stare; wiersze `publikacja`
i `grafiki` przepisane bez zmian (hash sprawdzony); pliki `budowa`
z poprzedniego protokołu, których nowa wersja nie ma (usunięta
podstrona), są usuwane, a `## Dla publikacji` dostaje punkt
„usunięto <plik> — zaktualizuj sitemap/przekierowanie".

## Statusy

- `budowa: w_toku | zakończony` — stan etapu. `zakończony` wymaga:
  lint 0 błędów (w tym kontrole statyczne reduced-motion / bez JS;
  bez prawdziwego Pythona — ta sama lista ręcznie bez błędów, lint
  zapisany jako `NIE ZMIERZONO (lint)`),
  `## Weryfikacja` bez `BŁĄD` i bez `NIE ZMIERZONO` w twardych
  dynamicznych (dozwolone: `(panel)` dla IO, `(publikacja)` dla PHP),
  zrzuty obejrzane, fonty z umowy (nie zapas).
- `nieaktualne: strona` — którakolwiek umowa (`## Wejścia`) ma inny
  hash niż zapisany. Artefakt istnieje, gdy istnieje `strona/index.html`.
  Zdejmuje wyłącznie budowa po pełnej pętli.
- `punkt_wznowienia: budowa — <analiza | plan | fonty | css | podstrona X
  | js | php | protokół | weryfikacja>`.

## Firma bez materiałów, bez formularza, bez telefonu

Protokół nadal kompletny: `## Pliki` bez wierszy `img/` (mapa sekcji
„bez obrazu"), bez `wyslij.php`/`formularz-konfig.php` (gdy `styl.md`
nie ma formularza — wtedy `## Dla publikacji` bez punktów formularza),
bez `ui:wideo-*`; brak telefonu = brak dolnego paska „Zadzwoń" i brak
`tel:` (kanały tylko te, które są w tekstach wspólnych). Nie generuj
plików ani wierszy „dla kompletu".
