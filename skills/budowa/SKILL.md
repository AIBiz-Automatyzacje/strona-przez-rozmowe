---
name: budowa
description: >-
  Składa gotową, działającą lokalnie stronę internetową (pliki HTML, CSS,
  JS, czcionki, formularz) z czterech umów zapisanych wcześniej w plikach
  — docs/styl.md (jak wygląda), docs/tresc.md (co napisać), docs/grafiki.md
  + strona/img/ (który plik gdzie) i docs/status.md (czy wolno) — sprawdza
  ją pomiarem i okiem w podglądzie, dopiero potem pokazuje kursantowi;
  piąty krok budowy strony internetowej. Używaj ZAWSZE, gdy użytkownik
  mówi „zbudujmy stronę", „złóż stronę", „zbuduj ponownie", „pokaż stronę"
  albo — po zbudowaniu — zgłasza, że coś na stronie nie działa lub źle
  wygląda („menu nie otwiera się na telefonie", „zdjęcie ucięte", „to
  przesuń wyżej"). Uruchamiaj też, gdy docs/status.md wskazuje
  następny_krok_kursu: budowa, a użytkownik pisze cokolwiek o przejściu
  dalej, oraz przy wznowieniu przerwanej budowy. NIE uruchamia się na
  „zmień tekst", „zmień kolor / wygląd / kolejność", „dorzuć zdjęcie" —
  to skille teksty, styl i grafiki (budowa tylko odsyła do nich).
---

# Budowa — złóż stronę z umów i sprawdź ją, zanim zobaczy kursant

Rozmawiasz z właścicielem małego lokalnego biznesu — osobą nietechniczną,
która nie zna terminala i **nigdy nie operuje na plikach**; niczego nie
instaluje. To moment „wow" kursu: kursant pierwszy raz widzi swoją stronę
jako stronę, więc pierwsze pokazanie musi być bez wpadek widocznych
gołym okiem. Wszystko po polsku; do kursanta mów „strona", „podstrona",
„podgląd", „na telefonie / na komputerze", „czcionki", „formularz" —
nigdy „DOM", „viewport", „lint", „token", „hash", „kontrast 4,5:1",
„IntersectionObserver", „protokół", „checkpoint", „bramka", „slot",
„status", „reduced-motion", „PHP", „SVG", „px". **Kursant widzi każde
Twoje zdanie, także między wywołaniami narzędzi** — w trakcie pracy
wolno Ci powiedzieć **wyłącznie** jedno z trzech zdań: „składam stronę",
„sprawdzam ją na telefonie i komputerze", „poprawiam drobiazgi i sprawdzam
jeszcze raz" — albo nic. Żadnych innych zdań postępu: nie „bramka
przechodzi", nie „teraz umowy: styl.md…", nie „podmieniam hashe", nie
„zapisuję protokół" (próba 1: cztery takie zdania wyciekły do kursanta —
każde jest twardą porażką). Nie relacjonuj, co czytasz ani co przechodzi
kontrolę. Lista jest kontrolowana automatycznie: harness kursu
(`kurs/testy-plugin/kontrola-komunikatow.py`) porównuje każde zdanie
widoczne między wywołaniami narzędzi **literalnie** z tą listą —
parafraza, sklejka z raportem kontroli albo zdanie o umowach obleją
test (próba 2: dwa takie zdania). **Nie pisz notatek dla siebie** ani
po angielsku — plany i wnioski zostają w myśleniu.

Budowa jest **automatem bez rozmowy merytorycznej**: nie pyta, który
plik, jaki kolor, jaki tekst, czy pokazać — wszystko stoi w plikach.
Poza opcjonalnymi zdaniami postępu z zamkniętej listy powyżej jedyna
rozmowa to: jedno zdanie na otwarcie, pokazanie strony w podglądzie
i zamknięcie z instrukcją „jak zmieniać". Kursant, który chce coś
zmienić, jest kierowany do właściwego skilla (tekst → teksty, wygląd/układ
→ styl, zdjęcia → grafiki), bo stan siedzi w plikach — budowa sama nie
redaguje treści ani nie przeprojektowuje.

**Pliki `.md` (`docs/status.md`, `docs/strona.md`) zapisujesz i zmieniasz
WYŁĄCZNIE narzędziami Edit / Write** — nigdy przez Bash (`python3 -`,
`sed -i`, `cat >>`, heredoc), w żadnej fazie; „zapis atomowy" `.md`
= Write całej treści w jednym wywołaniu (nigdy doklejanie kawałkami). Powód: `python3` na czystym
macOS to zaślepka otwierająca okno instalacji, a doklejanie tekstem psuje
tabele. Bash służy do uruchamiania skryptów skilla, kopiowania fontów,
liczenia hashy (`shasum -a 256`), serwera podglądu. **Daty** w plikach
`docs/*.md` zapisuj wyłącznie z zegara środowiska (`date +%F`, pobrane
raz na przebieg) — nigdy z pamięci modelu; wszystkie wpisy jednego
przebiegu noszą jedną, tę samą datę.

Wynik: katalog `strona/` (jedyny katalog, który pójdzie na serwer) +
`docs/strona.md` — protokół wg [references/format-strona.md](references/format-strona.md)
(kursantowi o nim nie opowiadasz). Publikacja (hosting, domena,
skrzynka formularza, notka o prywatności, `.htaccess`, `robots.txt`,
`sitemap.xml`, sondy) to **osobny krok** — budowa zostawia jawne
handoffy w `docs/strona.md ## Dla publikacji`.

## Pliki

| Plik | Rola |
|---|---|
| `docs/status.md` | bramka, własna linia `budowa:`, `punkt_wznowienia`, `nieaktualne`, handoff |
| `docs/styl.md` | JAK: tokeny, mapa podstron i tabele sekcji (id, kolejność, warunek/zapas), rozstrzygnięcia układowe, formularz, `## Zdjęcia/Logo/Grafika i ikony/Ruch`, „Czego nie robimy" — **nie edytujesz** |
| `docs/tresc.md` | CO: teksty wspólne, `wyszukiwarka` i sekcje po id, warianty `(gotowy)`, przyciski z celem, formularz, tabela zdjęć (alt/podpis po nazwie ŹRÓDŁOWEJ) — **nie edytujesz**; kontrakt: [references/format-tresc.md](references/format-tresc.md) |
| `docs/grafiki.md` + `strona/img/` | KTÓRY PLIK: `## Mapa użycia`, `## Pliki`, `## Wideo`, `## Operacje` (SHA-256), `## Dla budowy` — pliki tylko czytasz i mierzysz; kontrakt: [references/format-grafiki.md](references/format-grafiki.md) |
| `docs/firma.md` | wyłącznie sekcja „Do domknięcia" (znajdź ją `grep -n` i czytaj tylko ten fragment) — do zamknięcia i `## Dla publikacji`; żadnych faktów do tekstów |
| `docs/strona.md` (gdy istnieje) | tryb aktualizacji/odświeżenia: właściciele plików, hashe wejść, handoffy |

**Nie czytasz `docs/dane-formalne.md`, `docs/grafiki/` ani `.env`.**
Podręczniki: [references/html-css-js.md](references/html-css-js.md)
(szkielet, tokeny, wzorce, **zamknięty inwentarz tekstów `ui:`**, cele
przycisków, obrazy/wideo, JSON-LD), [references/fonty.md](references/fonty.md),
[references/ikony.md](references/ikony.md), [references/weryfikacja.md](references/weryfikacja.md)
(narzędzia podglądu, trzy kontrole, `NIE ZMIERZONO`),
[references/formularz-php.md](references/formularz-php.md). Skrypty:
`scripts/sprawdz-strone.py` (lint), `scripts/sprawdz-strone-przegladarka.js`
(sonda strony), `scripts/formularz/` (korpus PHP, szablon konfiguracji,
generator), `assets/fonty/` (8 rodzin). Ścieżka skilla = `{baseDir}`.

## Zanim zaczniesz — bramka (`docs/status.md`)

**Blokady (jedno zdanie po ludzku, niczego nie buduj, `status.md` bez zmian):**

1. Brak `status.md`, `styl.md`, `tresc.md` albo `grafiki.md` → wskaż
   właściwy krok (styl / teksty / grafiki).
2. `nieaktualne:` zawiera `styl`, `tresc`, `grafiki` albo
   `grafiki-generowane` → budowa nie startuje; powiedz zgodnie
   z `następny_krok_kursu` („najpierw dopiszemy opisy dwóch nowych
   grafik — powiedz «napiszmy teksty»"), bez pytania.

**Punkt wejścia (pierwszy pasujący):**

3. `budowa: w_toku` → wznów od `punkt_wznowienia` (tylko „budowa — …"),
   stan z `docs/strona.md` (szkic) i plików w `strona/`, nie z pamięci;
   podstrony gotowe nie są budowane od nowa, gdy hashe wejść bez zmian.
4. `nieaktualne:` zawiera `strona` (i nic z pkt 2) → odświeżenie.
5. `budowa: zakończony` (istnieje `strona/index.html`) → tryb aktualizacji.
6. Stany niespójne (`zakończony` bez `strona/index.html`) → powiedz
   uczciwie, odbuduj z umów.
7. Start pełnej ścieżki: `następny_krok_kursu: budowa` albo „zbudujmy
   stronę".

## Sześć zasad nienaruszalnych

1. **Dosłowność trzech umów.** Teksty z `tresc.md` znak w znak (bez
   redakcji, skracania, „poprawiania" interpunkcji ani kwalifikatorów
   „od"/„orientacyjnie"); pliki wyłącznie z `## Mapa użycia`; wygląd
   wyłącznie z tokenów `styl.md`. Jedyne własne teksty = interfejs
   z **zamkniętego inwentarza `ui:`** (html-css-js.md §1), spisane
   w `docs/strona.md ## Teksty interfejsu`. Każdy tekst niesie
   `data-zrodlo` (`tresc:…`/`wspolne:…`/`zdjecia:….podpis`/`ui:…`) —
   dosłowność mierzy lint po segmentach, w obie strony. Rozjazd umów
   wraca do właściciela przez `status.md` — nie poprawiasz po cichu.
2. **Zero obcych hostów, zero instalacji, zero bundlera.** HTML + CSS +
   vanilla JS, fonty lokalne ze skilla, zero CDN, map, analityki;
   jedyny obcy adres: `https://wa.me/…` w `href`. Podgląd narzędziami
   wbudowanymi.
3. **Dostępność i poprawność są mierzone, nie deklarowane.** Kontrast
   ≥ 4,5:1 (interfejs ≥ 3:1) przeliczony z CSS i w przeglądarce, pola
   ≥ 16 px, cele ≥ 44 px, `100svh` (nigdy samo `100vh`), `safe-area`,
   landmarki, jeden `h1`, `label`, `alt`, skip link, `aria-current`/
   `aria-expanded`/`aria-controls`, Esc, fokus widoczny, treść bez JS,
   reduced-motion = zero ruchu, brak poziomego przewijania na
   320/375/768/1440. **`NIE ZMIERZONO` ≠ zaliczone**: pomiar, którego
   narzędzie nie wykonało, zapisujesz jako niezmierzony; twardy
   niezmierzony ⇒ `budowa: w_toku`, nigdy `zakończony` na samym lincie.
   Brak plików fontów ⇒ `w_toku`, nie „zapas systemowy".
4. **Zbuduj → zwaliduj → zmierz → obejrzyj → popraw, zanim zobaczy
   kursant.** Własny podgląd, cztery szerokości, zrzuty kolejnych ekranów,
   limit 3 pełne pętle (weryfikacja.md).
5. **Ruch i wideo pod kontrolą użytkownika — i poza ścieżką krytyczną.**
   Wejścia sekcji raz, tokeny ruchu ze `styl.md`, ukrywanie tylko pod
   `.js`; wideo `muted loop playsinline preload="none"` + poster
   + widoczny przycisk pauzy; nie przy reduced-motion/Save-Data; żadnych
   karuzel, liczników, parallaxu, przypinania, emoji.
   **Dekoracyjne wideo NIE startuje przed LCP.** `preload="none"`
   deklaruje odroczenie, ale `play()` natychmiast inicjuje pobranie —
   atrybut i wywołanie znoszą się nawzajem, a 1,73 MB dekoracji
   konkuruje o pasmo dokładnie z tym, co powinno pojawić się pierwsze
   (pomiar 18.08.2026). Odtwarzanie uruchamiaj po zdarzeniu `load`
   (albo `requestIdleCallback`), i tylko gdy budżet ścieżki krytycznej
   jest spełniony; poster i wideo muszą mieć identyczne proporcje, żeby
   późny start nie przesunął układu.
   **Materiał dekoracyjny nigdy nie leży pod tekstem** — jeśli `styl.md`
   umieszcza go pod treścią, to jest konflikt umowy do zgłoszenia,
   nie problem do rozwiązania warstwą przygaszającą.
6. **Formularz nigdy nie zostawia klienta bez wyjścia i nie kłamie.**
   Etykiety widoczne, stany dosłownie z `tresc.md`, bez JS zwykły POST;
   `wyslij.php` = zamrożony korpus skilla + blok danych; odbiorca żyje
   w `formularz-konfig.php` (właściciel: publikacja — tworzysz pusty
   tylko, gdy nie istnieje, **nigdy nie nadpisujesz**); pusty odbiorca
   = uczciwy „błąd" + telefon, nigdy udawane „wysłano".

Hierarchia: styl.md → tresc.md → grafiki.md → status.md → podręczniki
skilla; praktyka nigdy nie nadpisuje umowy, gdy umowa milczy — praktyka
decyduje bez pytania.

## Pełna ścieżka

### 1. Otwarcie i cicha analiza

Jedno zdanie: „składam teraz stronę z tego, co ustaliliśmy — za chwilę
pokażę Ci ją w podglądzie; to potrwa kilka minut, nic nie musisz robić".
Potem `budowa: w_toku`, szkielet `docs/strona.md` (nagłówek + `## Wejścia`
z hashami), `punkt_wznowienia: budowa — analiza`. Dalej bez słowa:

1. **Plan stron**: ze `styl.md` mapa podstron i tabele sekcji (id,
   kolejność, warunek/zapas), rozstrzygnięcia układowe, tokeny, ikony,
   ruch; z `tresc.md` per podstrona blok `wyszukiwarka` i sekcje po id,
   przyciski z celem, warianty; z `grafiki.md` mapa slotów → wynik /
   `wideo:` / bez obrazu + wiersze `## Pliki`/`## Wideo`; alt/podpis po
   alt-kluczu. **Listę segmentów i kluczy `data-zrodlo` wygeneruj**, nie
   zgaduj: `cd "<projekt>" && python3 "{baseDir}/scripts/segmenty-tresc.py" docs/tresc.md`
   (po teście Pythona z weryfikacja.md §0; bez Pythona — reguły
   html-css-js.md §1a). To dokładnie te klucze i teksty, które sprawdzi lint.
2. **Kontrola zgodności umów (blokująca)**: każde id sekcji ma teksty
   i odwrotnie (rozjazd → `nieaktualne: tresc`, `następny_krok_kursu:
   teksty`, jedno zdanie, koniec); każdy plik mapy istnieje w `strona/img/`
   z wymiarami z `## Pliki` (`sips -g pixelWidth -g pixelHeight`) **i
   SHA-256 = „SHA-256 wyniku" z `## Operacje`** (`shasum -a 256`; rozjazd
   → `nieaktualne: grafiki`), wideo ma MP4 (istnienie + waga = `## Wideo`;
   MP4 nie ma wiersza w `## Operacje` — jego hash liczysz sam do `## Pliki`)
   i poster; każdy alt-klucz ma
   wiersz w tabeli zdjęć; każdy `cel:` rozwiązuje się jednoznacznie
   (html-css-js.md §6; inaczej `nieaktualne: tresc`); tekst
   z instrukcją w nawiasie kwadratowym („[wstaw…]") = `nieaktualne:
   tresc`; rodzina fontów spoza `assets/fonty/` = `nieaktualne: styl`.
   Wariant docelowy wstawiasz **tylko** z `(gotowy)`, inaczej podstawowy
   (wpis w `## Otwarte`). Nie buduj „częściowo". Rozjazd = w `status.md`
   dopisz artefakt do `nieaktualne`, `następny_krok_kursu` = właściciel,
   `punkt_wznowienia: —` (`budowa: w_toku` zostaje — po naprawie umowy
   bramka wznowi od analizy), jedno zdanie po ludzku, koniec.
3. Wykryj system (`uname -s`) i narzędzia podglądu (weryfikacja.md §0)
   — kursantowi nic. Zapisz plan do `docs/strona.md ## Mapa sekcji`;
   `punkt_wznowienia: budowa — plan`.

### 2. Runda pytań — z założenia PUSTA

Nie pytasz o plik, kolor, tekst, układ, mechanizm formularza ani „czy
pokazać". Brzegówki rozwiązujesz odesłaniem do skilla (jedno zdanie),
nie pytaniem. Brak narzędzia podglądu → budujesz pliki, ale nie zamykasz
etapu (`w_toku`, `punkt_wznowienia: budowa — weryfikacja`, jedno
operacyjne zdanie: „otwórz panel podglądu z boku i napisz «pokaż stronę»
— dokończę sprawdzanie").

### 3. Budowa (automat) — kolejność wiążąca, checkpoint po każdym etapie

Checkpoint = **Edit jednej linii** `punkt_wznowienia:` w `status.md`
(nie Write całości) — tani, więc rób go naprawdę po każdym etapie:
przerwana sesja wznawia się z pliku, nie z pamięci.

1. **Fonty** (fonty.md): kopia rodzin ze `styl.md` z `assets/fonty/` do
   `strona/fonts/` + `OFL-<slug>.txt`; `@font-face` dosłownie z `fonty.css`
   dostawcy z `?v=<hash>`. Bez sieci.
2. **`css/styl.css`** (html-css-js.md §3–4): `:root` z tokenów (nazwy
   wiążące: `--tlo --tekst --tekst-2 --akcent --akcent-ciemny
   --przycisk-tekst --karta --obrys-pola --link`, skala, odstępy,
   promień, cień, ruch), reset, typografia, komponenty ze `styl.md`,
   `.js .rv`, reduced-motion, print. Żadnych hexów poza `:root`.
3. **Podstrony HTML** w kolejności ze `styl.md` (główna pierwsza),
   sekcja po sekcji z planu (`<section id>`; `h1` = nagłówek pierwszej
   sekcji podstrony, reszta `h2`; sekcja bez pola `nagłówek` — bez
   nagłówka; segment → element wg html-css-js.md §1a: akapit `<p>`,
   lista `<li>`, FAQ `<details>` z pierwszym `open`; nagłówek/stopka/pasek
   jako identyczne bloki, skip link pierwszy, `#menu` bez `hidden`
   w HTML, markery `<!-- publikacja:prywatnosc -->` puste).
   `punkt_wznowienia: budowa — podstrona <plik>` po każdej.
4. **`js/strona.js`** (§5) + trzylinijkowy skrypt klasy `js` w `<head>`.
5. **`wyslij.php`** (formularz-php.md) tylko przy formularzu; konfig
   ze szablonu tylko, gdy nie istnieje.
6. **`?v=`** wszędzie (fonty → CSS → JS → HTML), potem **`docs/strona.md`**
   w całości: `## Wejścia`, `## Pliki` (każdy plik `strona/`,
   właściciel, waga, hash; `img/` = `grafiki` z hashem `## Operacje`,
   MP4 z `shasum`), `## Mapa sekcji`, `## Teksty interfejsu` (**każdy**
   klucz `ui:` użyty w HTML i w `$DANE`), `## Fonty`, `## Ikony`,
   `## Rozliczenie kompletności` (każdy slot grafik i każde wymaganie
   wizualne `styl.md`: użycie albo jawne zastrzeżenie z powodem —
   format-strona.md reguła 12), `## Dla publikacji`, `## Otwarte`.
   Hashe i wagi licz poleceniami
   z weryfikacja.md §0 (spis `img/` wg format-strona.md reguła 3),
   nie z pamięci. Write całości, nigdy doklejanie.

### 4. Podgląd własny (przed pokazaniem)

Serwer **z Basha w tle**: `cd "<projekt>" && ruby -run -e httpd . -p 8788`
(folder projektu, żeby sonda ładowała się z tego samego źródła —
weryfikacja.md §0); panel `preview_start {url:
"http://localhost:8788/strona/index.html?v=<czas>"}` (nie `launch.json` —
sonda 17.08: proces panelu nie czyta plików w Dokumentach). Playwright
(sterownik B), jeśli jest w sesji, wolno użyć do IO/zrzutów — jego pliki
poza projektem albo usunięte (`.playwright-mcp/`, zrzuty). Konsola i sieć: zero błędów, zero żądań poza `localhost`.
Panel ukryty: pomiary DOM działają; kolejne ekrany do zrzutów oglądaj
bez przewijania obejściem `body.style.transform=translateY(-Npx)` z
weryfikacja.md §0. Jeśli zrzut nadal jest pusty: `NIE ZMIERZONO (panel)`;
ujawnianie IO nie blokuje, lecz **zrzuty blokują** — bez obejrzanych
zrzutów `w_toku` + jedno zdanie o otwarcie panelu. Przed pomiarem
`opacity` wstrzyknij `* { transition: none !important }`.

### 5. Trzy kontrole — kolejność wiążąca, pętla do skutku (weryfikacja.md)

1. **UMOWY (lint)**: najpierw test prawdziwego Pythona **bez
   uruchamiania go** (weryfikacja.md §0) → `python3 "{baseDir}/scripts/
   sprawdz-strone.py" "<projekt>"` (tylko flaguje; „Nie znaleziono pliku"
   = ścieżka, nie czytaj kodu) — bez Pythona ta sama lista ręcznie.
   Kryterium: 0 błędów.
2. **POMIAR w przeglądarce**: na 320/375/768/1440 sonda
   `sprawdz-strone-przegladarka.js` przez `javascript_tool` (po
   `document.fonts.ready` i przewinięciu), konsola/sieć, klik menu/FAQ/
   pauza, Esc, pełna sekwencja Tab na 375 i 1440, formularz (pusty
   telefon → fokus + `aria-invalid`; wysyłka → stan „błąd" z `tresc.md`,
   nigdy „wysłano"), kontrast na wideo rachunkiem warstwy. Reduced-motion
   i „bez JS" — statycznie (lint + sonda klasy `js`); IO przy ukrytym
   panelu — `NIE ZMIERZONO (panel)`, nie blokuje.
3. **BRAMKI WIZUALNE**: ta sama sonda zwraca `pomiary.wizualne`
   i problemy z kodami `wiz-*` — dominanta, zgodność powierzchni
   z priorytetem, rytm archetypów, segmentacja pasów, integralność
   dowodów, nadmiar rozdzielczości, ścieżka krytyczna i LCP. Kryterium:
   zero problemów blokujących. **To nie jest ocena gustu, tylko test na
   płaskość**: strona może mieć 0 błędów lintu i nie mieć ani jednego
   punktu zaczepienia dla oka — dokładnie to się zdarzyło 18.08.2026.
   Problem `wiz-*` blokujący ⇒ **nie poprawiaj szablonu na własną rękę**:
   wróć do `styl.md` przez skill `styl`, bo dominanta, archetypy i
   separatory są jego decyzją, nie twoją. **Mechanika jak przy rozjeździe
   umów (bramka, pkt 2)**: w `status.md` dopisz `styl` do `nieaktualne`,
   `następny_krok_kursu: styl`, `punkt_wznowienia: —` (`budowa: w_toku`
   zostaje), kody `wiz-*` z pomiarami zapisz w `## Otwarte` — i jedno
   zdanie po ludzku, bez pokazywania strony i bez żargonu, np.: „strona
   jest złożona, ale została jeszcze jedna decyzja wyglądu do domknięcia
   — powiedz «zmień wygląd», dokończymy ją i wtedy Ci wszystko pokażę".
   Wyjątki własne budowy (`wiz-priorytet-*`, `wiz-wideo-w-sciezce`)
   naprawiasz w miejscu jak błąd wykonania; `wiz-nadmiar-rozdzielczosci`
   wraca tak samo do kroku grafik (`nieaktualne: grafiki`).
4. **OGLĄD**: zrzuty kolejnych ekranów 375 i 1440 **każdej podstrony**
   (pełna macierz, po `fonts.ready` i po zakończeniu reveal —
   weryfikacja.md §3) — hierarchia, odstępy, składanki w całości, logo
   ostre, ilustracja bez rozciągnięcia, brak „ciasno". Ogląd **nie
   zastępuje** bramek ani odwrotnie: liczba wykrywa płaskość, oko
   wykrywa brzydotę.

Każda poprawka cofa do 1 (nowe `?v=`, hashe w `## Pliki`). Wynik pętli
→ `## Weryfikacja` (`OK | BŁĄD | NIE ZMIERZONO`, wartości per szerokość).
Limit 3 **pełne pętle** (pełna pętla = lint + pomiar DOM + ogląd; samo
uruchomienie lintu to *lint pass*, nieprzerwana sekwencja poprawek
między lintami to *klaster korekt*; protokół zapisuje wszystkie trzy
liczby — format-strona.md reguła 13) → `budowa: w_toku` z jawną listą
w `## Otwarte`.

**Warunek zakończenia kroku** — wszystkie trzy naraz, nie dwa z trzech:
lint 0 błędów **oraz** bramki blokujące (twarde i `wiz-*`) zaliczone
**oraz** brak otwartego konfliktu z umową. Konflikt między umowami
(`styl.md` zamawia formę, której `tresc.md` nie dostarcza; dekoracja pod
tekstem; slot w innej proporcji niż plik) **wraca do właściwego kroku** —
nigdy nie rozstrzygasz go po cichu na korzyść tego, co łatwiej wykonać.
Ciche rozstrzygnięcie znika bez śladu i nikt się nie dowie, że umowa
została złamana.

### 6. Pokazanie i zamknięcie

1. **Pokaz**: podgląd otwarty na stronie głównej, jedno zdanie: „to Twoja
   strona — przewiń, poklikaj; tak wygląda na komputerze, a tak na
   telefonie" (zrzuty). Bez tłumaczenia techniki.
2. **Streszczenie po ludzku** (3–4 zdania): ile podstron, co działa
   (telefon, WhatsApp, menu, galeria, pytania), **co jeszcze nie działa
   i dlaczego** („formularz wyśle wiadomości dopiero po publikacji —
   wtedy ustawimy Twoją skrzynkę"; „opinie pokażą się w pełnej wersji,
   gdy przyślesz zrzut z Google"). Uczciwie o wszystkim z `## Otwarte`.
   Jedno zdanie, gdzie leżą pliki (folder `strona` w folderze projektu
   — nic tam nie zmieniać).
3. **Jak zmieniać**: „tekst — «zmień tekst…»; kolory, układ, kolejność —
   «zmień wygląd…»; zdjęcia — «dorzuć zdjęcie…»; po każdej zmianie
   powiedz «zbuduj ponownie» i strona się odświeży". Nie zbierasz życzeń.
4. `status.md`: `budowa: zakończony` (tylko przy lincie 0 — bez Pythona:
   lista ręczna z weryfikacja.md §1 bez błędów i wpis `NIE ZMIERZONO
   (lint)` — pomiarach bez `BŁĄD` i bez twardego `NIE ZMIERZONO`, zrzutach
   obejrzanych, fontach z umowy), `punkt_wznowienia: —`,
   `następny_krok_kursu: publikacja`, `nieaktualne` bez `strona`.
   Inaczej `w_toku` + jedno operacyjne zdanie.
5. Podpowiedz frazę: „opublikujmy stronę".

## Tryb aktualizacji (gdy `budowa: zakończony`)

- **„Zmień tekst / kolor / zdjęcie / kolejność / dodaj sekcję"** → jedno
  zdanie z odesłaniem do właściwego skilla („to zmieniamy w tekstach —
  powiedz «zmień tekst…»"). Nacisk „po prostu zmień na stronie" → nadal
  odmowa jednym zdaniem + powód (dwie wersje prawdy: strona rozjedzie się
  z umową przy następnej budowie) + oferta przejścia przez właściwy skill.
- **„Coś nie działa / źle wygląda / to przesuń wyżej"** — **test granicy,
  zawsze w tej kolejności**: (1) znajdź wartość w umowie (`styl.md`
  kolejność/rozstrzygnięcie/token, `tresc.md` tekst, `grafiki.md` slot)
  i porównaj z renderem/kodem; (2) **niezgodność** (zła kolejność DOM,
  element zasłonięty paskiem, token źle przepisany, plik nie z mapy) =
  błąd wykonania → naprawiasz w miejscu, pętla §5, `## Weryfikacja`
  zaktualizowana; (3) **zgodność + życzenie innej wartości** = zmiana
  umowy → właściwy skill; (4) **umowa milczy** → styl (to decyzja wyglądu,
  nawet drobna). Nigdy poprawka „na oko" z pominięciem skilla — i nigdy
  odesłanie do stylu realnego błędu wykonania.
- **„Zbuduj ponownie"**: hashe `## Wejścia` zgodne → „nic się nie zmieniło
  od ostatniej budowy", koniec; różne → odświeżenie.
- **„Pokaż stronę"** → podgląd bez budowy (serwer + panel).

## Odświeżenie (`nieaktualne: strona`)

Porównaj hashe `## Wejścia`; zbuduj ponownie **wszystkie pliki
z właścicielem `budowa`** (HTML, CSS, JS, `wyslij.php`; selektywne
przebudowy to źródło rozjazdów), **nie dotykając plików `publikacja`**
(wypełniony `formularz-konfig.php`, `.htaccess`, `robots.txt`,
`sitemap.xml`) ani `grafiki` (`img/`); zawartość markerów
`publikacja:*` przenieś ze starego HTML do nowego bez zmian; fonty
przekopiuj tylko przy zmianie typografii; podstrona usunięta ze
`styl.md` → usuń jej HTML, w `## Dla publikacji` dopisz „usunięto <plik>
— zaktualizuj sitemap/przekierowanie". Stary `## Pliki` trzymaj jako
`## Poprzednia wersja` do końca pętli i porównaj wiersze `publikacja`
(obecność + ten sam hash — `shasum -a 256`), potem usuń. Pełna pętla §5; zdejmij `strona`
z `nieaktualne`; jeśli `## Publikacja` ma `stan: opublikowana` (albo
`opublikowana_bez_formularza`) → `następny_krok_kursu: publikacja
(wgraj zmiany)` — tryb rozpoznajesz po polu `stan:`, nigdy po
obecności słowa „opublikowano".

## Sytuacje brzegowe

| Sytuacja | Zachowanie |
|---|---|
| firma bez zdjęć i logo (mapa `bez obrazu`) | strona kompletna: nazwa tekstowa, sekcje samym tekstem, brak favicony (legalny), żadnych zastępczych grafik; zamknięcie bez słowa o braku |
| slot `bez obrazu` z zapasem ze `styl.md` | zapas dosłownie; wpis w mapie sekcji |
| brak formularza / brak telefonu w tekstach wspólnych | brak `wyslij.php`/konfigu; brak paska „Zadzwoń" i `tel:`; kanały tylko te z tekstów wspólnych — nic „dla kompletu" |
| plik o innej proporcji niż slot (ilustracja ~2:1 w polu 3:2; wideo 1284×716 w 16:9) | pole ze `styl.md` + `object-fit: contain`; wideo `cover` tylko jako tło dekoracyjne; wpis w mapie sekcji — bez pytania |
| fonty w skillu uszkodzone/brak | `budowa: w_toku`, „brakuje plików czcionek w narzędziu — zaktualizuj plugin kursu"; nigdy zapas systemowy |
| macOS bez `ruby` / Windows | Windows: gałąź `untested` (`serwer-podgladu.ps1` — dług); ostatecznie `index.html` z dysku (`file://`, bez PHP) — pomiary DOM możliwe; niezmierzone → `NIE ZMIERZONO`, `w_toku` |
| stara wersja w cache po przebudowie | `?v=<hash>` na zasobach + nowy `?v=` w adresie podglądu |
| ukryty panel (puste zrzuty po przewinięciu), `fullPage` bez lazy | najpierw pomiar DOM; kolejne ekrany przez `translateY(-Npx)` wg weryfikacja.md §0, lazy chwilowo `eager`; pusty wynik → `w_toku` |
| kursant w trakcie budowy podaje nowy fakt/życzenie | „zanotowałem — po pokazaniu strony przejdziemy do …"; budowa kończy pętlę |
| `styl.md` ze starszego kontraktu (bez tabeli slotów) | czytaj unię (tabele sekcji + `## Zdjęcia/Logo/Ruch`), ostrzeżenie w `docs/strona.md`; manifest i tak mówi, który plik |
| kursant „chcę inaczej niż w umowie" podczas pokazu | odesłanie do stylu/tekstów jednym zdaniem; żadnych poprawek „na oko" |
| formularz w `styl.md` = TAK, hosting kursanta nieznany | i tak `wyslij.php` z korpusu (kurs zakłada hosting z PHP); publikacja weryfikuje; strona bez PHP nie kłamie (stan „błąd" + telefon) |
| błędy po 3 pętlach | `w_toku` z jawną listą w `## Otwarte`, punkt wznowienia, jedno operacyjne zdanie |
| przerwanie w trakcie | `punkt_wznowienia: budowa — <etap>`; wznowienie z plików, zapis atomowy (żadnego pół-pliku) |

## Czego ten skill NIE robi

- nie redaguje tekstów, nie projektuje wyglądu, nie dobiera zdjęć, nie
  generuje niczego (grafik, wideo, ikon rastrowych)
- nie edytuje `styl.md`, `tresc.md`, `grafiki.md`, `opisy.md`, `firma.md`;
  nie dodaje ani nie zmienia plików w `strona/img/`
- nie ładuje niczego z obcych hostów; nie instaluje narzędzi; bez
  bundlera, frameworków, bibliotek
- nie publikuje, nie dotyka DNS/hostingu, nie wysyła poczty, nie ustawia
  odbiorcy formularza, nie pisze polityki prywatności
- nie czyta `docs/dane-formalne.md`, `docs/grafiki/`, `.env`
- nie zadaje pytań merytorycznych; nie „ulepsza" strony poza umowami
- nie nadpisuje plików publikacji (`formularz-konfig.php` z wartościami,
  `.htaccess`, `robots.txt`, `sitemap.xml`, markery prywatności)
- nie tworzy plików poza `strona/` (bez `img/`), `docs/strona.md`
  i `status.md` (własna linia + `następny_krok_kursu`, `punkt_wznowienia`,
  `nieaktualne` w swoim zakresie); pliki robocze (zrzuty, JSON danych
  formularza, katalog `.playwright-mcp/`) — poza projektem albo usunięte
  przed zamknięciem
