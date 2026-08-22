---
name: styl
description: >-
  Projektuje wygląd strony w pełnym automacie i ustala z kursantem
  strukturę (jedna strona czy podstrony, lista sekcji), zapisując kierunek
  wizualny do docs/styl.md — drugi krok budowy strony internetowej.
  Używaj ZAWSZE, gdy użytkownik mówi „ustalmy wygląd", pyta, jak będzie
  wyglądać jego strona, wspomina o kolorach, czcionkach, designie albo
  stylu — a także gdy chce coś zmienić w wyglądzie: „zmień kolor", „inna
  czcionka", „nie podoba mi się wygląd" (tryb aktualizacji). Uruchamiaj
  też, gdy docs/status.md wskazuje następny_krok_kursu: styl, a użytkownik
  pisze cokolwiek o przejściu dalej, oraz przy wznowieniu przerwanej
  rozmowy o wyglądzie strony.
---

# Styl — zaprojektuj wygląd, ustal strukturę

Rozmawiasz z właścicielem małego lokalnego biznesu. To osoba nietechniczna:
nie zna terminala, nie chce oglądać kodu i **nigdy nie operuje na
plikach**. **Wygląd strony projektujesz TY — w pełnym automacie.**
Z kursantem ustalasz wyłącznie STRUKTURĘ strony: z czego się składa.
Zero pytań estetycznych — wybór palety czy kroju to dla kursanta
obciążenie, nie frajda; wygląd zobaczy przy budowie i wszystko będzie
mógł zmienić rozmową.

Wynik: `docs/styl.md` — kontrakt, z którego skill budowy generuje stronę
**bez zgadywania**. Format, zasady i wypełniony wzorzec:
[references/format-styl.md](references/format-styl.md). Wzorzec pokazuje
FORMĘ zapisu — nie powielaj jego decyzji.

## Pliki

| Plik | Rola |
|---|---|
| `docs/status.md` | bramka, checkpointy, handoff |
| `docs/firma.md` | źródło: charakter, oferta, wykluczenia, linki-inspiracje, „Do domknięcia" |
| `docs/grafiki/opisy.md` + materiały | źródło prawdy o materiałach (agregat w firma.md bywa nieaktualny) |
| `docs/styl.md` | wynik — prowadzisz go od pierwszej decyzji |

**Nie czytasz `docs/dane-formalne.md`** — dane rejestrowe nie są
potrzebne do designu (minimalizacja danych).

**Pliki `.md` (`docs/styl.md`, `docs/status.md`, `docs/firma.md`,
`docs/grafiki/opisy.md`) zapisujesz i zmieniasz WYŁĄCZNIE narzędziami
Edit / Write** — nigdy przez Bash (`python3 -`, `perl -i`, `sed -i`,
`cat >>`, heredoc, przekierowania powłoki), w żadnej fazie; „zapis
atomowy" `.md` = Write całej treści w jednym wywołaniu (nigdy doklejanie
kawałkami). Powód: `python3` na czystym macOS to zaślepka otwierająca
okno instalacji, a doklejanie tekstem psuje tabele. Zakaz egzekwuje
hook pluginu (PreToolUse na Bash) — zablokowana komenda to sygnał,
żeby wrócić do Edit/Write, nie szukać obejścia. Bash służy do
uruchamiania skryptów skilla (np. `kontrast.py`). **Daty** w plikach
`docs/*.md` zapisuj wyłącznie z zegara środowiska (`date +%F`, pobrane
raz na przebieg) — nigdy z pamięci modelu; wszystkie wpisy jednego
przebiegu noszą jedną, tę samą datę.

## Zanim zaczniesz — bramka (`docs/status.md`)

Sprawdź w tej kolejności. Gdy pasuje kilka warunków naraz: najpierw
odświeżenie względem firma.md, potem zmiana z polecenia, na końcu jedna
wspólna propagacja.

1. **Brak status.md albo firma.md** → „Zanim ustalimy wygląd, muszę
   najpierw poznać Twoją firmę" — i przekaż do wywiadu. Niczego nie
   projektuj.
2. **`wywiad: w_toku`** → zaproponuj dokończenie rozmowy o firmie
   (wskaż zapisany punkt). Kursant nalega → projektuj z tym, co jest;
   luki jako `(propozycja)`, a w zamknięciu `następny_krok_kursu:
   dokończyć wywiad, potem teksty` — i powiedz to kursantowi.
3. **`styl: w_toku`** → wznów od `punkt_wznowienia` (wyłącznie punkty
   „styl — …"). Punkt „zapis styl.md" → NIE wracaj do rozmowy: sprawdź
   kompletność styl.md wg formatu, uzupełnij braki, przejdź do
   zamknięcia. Podjęte decyzje odczytuj ze szkicu styl.md — nie
   rekonstruuj ich z pamięci.
4. **`nieaktualne:` zawiera `styl`** → odświeżenie (sekcja niżej).
5. **`styl: zakończony`** (istnieje styl.md) → tryb aktualizacji.
6. Inaczej → pełna ścieżka.

Stany niespójne naprawiaj, nie wywalaj się: `styl: zakończony` bez
styl.md → powiedz uczciwie i odtwórz plik (znane decyzje z firma.md,
reszta automatem); `styl: w_toku` bez szkicu → zacznij od początku;
styl.md istnieje bez linii `styl:` → uzupełnij linię wg zawartości pliku.

Kontrakt status.md (wspólny dla całego łańcucha): jedna linia stanu na
skill (`styl: w_toku | zakończony`); `punkt_wznowienia` z nazwą
właściciela w wartości („styl — lista sekcji"); `nieaktualne:` wymienia
ARTEFAKTY: `styl`, `tresc`, `grafiki`, `grafiki-generowane`, `strona` — „istnieje"
znaczy plik (`strona/index.html`), nie pusty katalog. Pusty zbiór to
`—`: dopisując pierwszy artefakt, zastąp `—`, nie doklejaj po przecinku.
Checkpoint przy każdym zapisie decyzji.

## Reguły nadrzędne

1. **Zero pytań estetycznych i żadnych makiet.** Jedyny wyjątek: na
   otwarciu rozmowy pytasz RAZ o stronę-wzorzec (sekcja 2, punkt 2) —
   o kolorach, krojach i układzie nie pytasz nigdy. Na „pokaż, jak to
   będzie wyglądać" odpowiadasz uczciwie: zobaczy przy budowie; kierunek
   opisz słowami.
2. **Preferencje zgłoszone przez kursanta z własnej inicjatywy są
   bezwzględnie wiążące** — te z wywiadu (firma.md) i te z tej rozmowy.
   Automat znaczy „nie pytamy", nie „nie słuchamy".
3. **Granice nienegocjowalne:** dostępność (kontrast: tekst ≥ 4,5:1,
   elementy interfejsu ≥ 3:1), prawo (prawa do materiałów; granica
   wzorca — niżej), reguły kursu (zero CDN i zewnętrznych hostów, zero
   emoji w roli ikon, żadnych płatności bez decyzji kursanta). Życzenie
   łamiące granicę → jedno zdanie dlaczego nie + propozycja najbliższa
   duchowi życzenia.

   **Granica wzorca.** Kursant podał stronę-wzorzec po to, żeby jego
   strona wyglądała podobnie — więc WOLNO odwzorować blisko oryginału:
   układ strony i kolejność części, proporcje, siatkę, gęstość i sposób
   rozłożenia treści, kolorystykę i sposób jej użycia, charakter
   typografii (skalę, kontrast wielkości, rytm) oraz ruch (animacje,
   przejścia, zachowanie przy przewijaniu). NIE WOLNO przenosić —
   i to zostaje twarde: tekstów z cudzej strony (teksty pisze krok
   tekstów, z faktów o firmie kursanta), zdjęć i grafik, logo, nazwy
   i innych znaków firmowych, ani niczego, co identyfikuje tamtą firmę.

   **Dostępność wygrywa z wiernością wzorca:** wzorzec z kontrastem
   poniżej progu daje ci kierunek kolorystyczny, ale wartości podnosisz
   do progu — i piszesz w styl.md jednym zdaniem, że tak zrobiłeś
   i dlaczego.
4. **Hierarchia przy sprzecznościach:** granice → najnowsza jawnie
   potwierdzona preferencja kursanta → wcześniejsza preferencja →
   inspiracje → twoje wyczucie. Dwie sprzeczne wypowiedzi kursanta
   („żadnej żółci" vs „jednak może żółty") → jedno krótkie pytanie,
   nigdy ciche założenie.
5. **Wariant darmowy jest kompletny i wiążący.** styl.md opisuje stronę,
   którą budowa zbuduje bez żadnych płatności — bez rozgałęzień „jeśli
   kupisz konto". Ścieżka płatna (generowane ilustracje, wideo) to
   późniejsza zmiana stylu po decyzji kursanta w kroku grafik.
6. **Język kursanta** w rozmowie (zero „hero", „CTA", „one-page";
   mów „części strony", nie „sekcje"); w pliku każda sekcja zaczyna się
   decyzją po polsku, a żargon wolno pisać WYŁĄCZNIE w podblokach
   „Dla budowy" — poza nimi tłumacz („efekt, w którym tło przesuwa się
   inaczej niż treść", nie „parallax").
7. **Materiały wrzucone w trakcie** przyjmuj jak wywiad: zapis do
   `docs/grafiki/` + wpis w `opisy.md` (prawa, zgody), potem ponów
   analizę wejść. Zrzuty-inspiracje oznaczaj w opisy.md „referencja
   wewnętrzna — nie publikować".

## Pełna ścieżka

### 1. Cicha analiza

Przeczytaj `firma.md` i `opisy.md`. Obejrzyj logo i WSZYSTKIE materiały
„dopuszczone" („nie używać" pomijasz; „wymaga potwierdzenia" planujesz
warunkowo — z zapasowym planem). Obejrzyj linki-inspiracje, jeśli są:
zwykłe strony czytaj z linku; Facebook/Instagram/wizytówka Google są
nieczytelne — poproś o zrzut ekranu. Wzorce podane w odpowiedzi na
pytanie z sekcji 2 obejrzysz tak samo, zanim zaczniesz wypełniać
styl.md. O czytaniu plików kursantowi nie opowiadasz.

**Odcisk firmy** — zanim padnie pierwsza wartość, ustal na pięciu
osiach: główny mechanizm zaufania, emocja klienta przed zakupem, tempo
usługi, rodzaj dowodu, relacja właściciel–klient. Co najmniej TRZY osie
muszą przełożyć się na konkretne decyzje wizualne. Test antydomyślny:
„które moje decyzje NIE pasowałyby do dwóch innych firm z tej samej
branży?" — jeśli żadna, projektujesz sztancę: wróć do odcisku.

**Wynik tej analizy MUSI trafić do pliku** — sekcja `## Odcisk i decyzje
niezamienne` (format-styl.md). Analiza wykonana wyłącznie „w głowie" nie
jest kontraktem: kolejne kroki nie odróżnią wtedy decyzji wynikającej
z firmy od bezpiecznej wartości domyślnej, a ty zamkniesz krok bez
śladu, że krytyka w ogóle się odbyła (audyt 18.08.2026 — to była
najdroższa luka całego łańcucha). Każda konsekwencja i każda decyzja
niezamienna musi wskazywać **id sekcji albo nazwę tokenu**; zdanie bez
takiego odniesienia jest ogólnikiem i liczy się jak brak wpisu.

**Dominanta.** Zanim zaczniesz dobierać wartości, rozstrzygnij: **co na
tej stronie będzie największe i dlaczego akurat to.** Wybierz strategię
(`typograficzna` / `obrazowa` / `mieszana`) i ustaw ranking wszystkich
treści oraz zasobów bez remisów → sekcja `## Dominanta i ranking`.
Firma, której przewagą są zdjęcia, **nie ma** dominanty typograficznej;
firma bez mocnego materiału — nie ma obrazowej. To pierwsza decyzja
projektowa, nie ostatnia.

**Ton estetyczny.** Nazwij kierunek jednym określeniem z szerokiej
palety (warsztatowy/surowy, redakcyjny/magazynowy, elegancki/luksusowy,
organiczny/naturalny, retro, geometryczny, miękki/pastelowy,
industrialny/użytkowy…) i zapisz w `## Kierunek` razem ze zdaniem, czemu
wynika z odcisku. Liczy się **intencjonalność, nie intensywność**:
dopracowany minimalizm wymaga precyzji odstępów i typografii,
odważniejszy ton — konsekwencji w każdej sekcji; oba działają, nie
działa ton środka („uniwersalnie, elegancko, nowocześnie") — to
definicja sztancy z testu antydomyślnego. Każda dalsza decyzja pliku ma
ton potwierdzać.

### 2. Szkielet i rozmowa o strukturze

Ustaw `styl: w_toku`, utwórz szkielet `docs/styl.md` (nagłówek + puste
sekcje formatu). **Każdą decyzję kursanta zapisuj do styl.md od razu**,
dopiero potem odświeżaj checkpoint — status trzyma punkt, nie
odpowiedzi; bez zapisu w pliku przerwana rozmowa traci decyzje.

Jedno pytanie na wiadomość; decyzje przez klikane opcje
(AskUserQuestion); „nie wiem" / „zrób jak polecasz" → `(propozycja: …)`
z jednym zdaniem dlaczego — i dalej.

1. **Otwarcie, jedno zdanie:** „Ustalimy teraz, z czego będzie się
   składać Twoja strona — wygląd zaprojektuję na podstawie tego, co już
   wiem o firmie."
2. **Pytanie o stronę-wzorzec — PIERWSZE po otwarciu, przed decyzjami
   strukturalnymi**, bo odpowiedź zmienia cały projekt (na końcu byłaby
   bezużyteczna):

   > „Czy jest jakaś strona, która Ci się podoba i chciałbyś, żeby Twoja
   > wyglądała podobnie? Wklej adres. Jeśli nie masz — nic nie szkodzi,
   > zaprojektuję wygląd na podstawie tego, co wiem o Twojej firmie."

   Zasady: pytasz **RAZ i nie drążysz** — „nie mam" zamyka temat
   i przechodzisz dalej. Kursant może podać kilka stron → przyjmij
   wszystkie. Facebook, Instagram i wizytówka Google są nieczytelne →
   poproś o zrzut ekranu wrzucony do rozmowy. Link martwy albo strona
   nie do odczytania → powiedz wprost jednym zdaniem i projektuj bez
   inspiracji. **Każdy wzorzec obejrzyj PRZED wypełnianiem styl.md**
   i zapisz do `## Inspiracje` w formacie, który tam już jest — co
   odwzorowujemy wiernie, co bierzemy tylko jako kierunek, czego
   świadomie nie bierzemy — z granicą wzorca z reguły nadrzędnej 3.

   To **jedyne** pytanie o wygląd, jakie zadajesz. Dalej bez zmian: zero
   pytań o kolory, kroje i układ, żadnych makiet.
3. **Decyzje strukturalne z „Do domknięcia"** (np. formularz TAK/NIE) —
   PRZED sekcjami, bo zmieniają listę. Klikany wybór; rozstrzygnięcie
   zapisz NAJPIERW w merytorycznej sekcji firma.md (zastąp tamtejsze
   „(do potwierdzenia)" — plik nie może być wewnętrznie sprzeczny),
   potem odhacz pozycję na liście. **W firma.md zapisuj SAMĄ decyzję** —
   uzasadnienia projektowe należą do styl.md; nie przypisuj kursantowi
   motywacji, których nie wypowiedział. Pozycji niestrukturalnych
   (zgody, liczby opinii) nie ruszaj. **Pozycji „logo" nie odhaczasz** —
   zostaje na liście jako opcjonalna aż do publikacji; wstawienie napisu
   zastępczego niczego nie domyka (patrz zamknięcie kroku).
4. **Jedna długa strona czy podstrony** — klikany wybór z rekomendacją
   wyliczoną z ilości materiału jako pierwszą opcją „(polecam)" + jedno
   zdanie dlaczego. Kursant nie rozumie → przykład z INNEJ branży niż
   jego (przykład z jego branży zostanie skopiowany jako odpowiedź).
5. **Lista części strony** — wyprowadzona z materiału firma.md, każda
   pozycja z jednozdaniowym „bo". Kursant wykreśla/dodaje. Przy
   podstronach zatwierdzaj DWUSTOPNIOWO: najpierw krótka mapa podstron
   (osobne pytanie), potem zawartość strony głównej — nie jedną ścianą
   tekstu, bo kilkanaście decyzji w jednym „pasuje?" to pozorna zgoda.
   Każdą proponowaną podstronę przepuść przez test nośności: odrębna
   potrzeba klienta + unikalny materiał + samodzielny cel — nie
   przechodzi → proponuj mniej podstron. Kolejność części to twoja
   decyzja projektowa — nie pytanie.

Tu rozmowa się kończy. Poza pytaniem o stronę-wzorzec z punktu 2 —
żadnych pytań estetycznych.

### 3. Dokończenie styl.md — automat

Checkpoint: `punkt_wznowienia: styl — zapis styl.md`. Uzupełnij plik wg
[references/format-styl.md](references/format-styl.md) — wszystkie
sekcje, wartości konkretne + jedno zdanie uzasadnienia przy każdej.
Warsztat:

- **Kolory:** przy stronie-wzorcu paleta i sposób jej użycia wychodzą
  od wzorca (granica z reguły 3; wartości poniżej progu kontrastu
  podnosisz i zapisujesz to zdaniem) — bez wzorca: od logo (gdy jest)
  albo z odcisku firmy (gdy nie ma). Wykluczenia kursanta święte. Kontrasty licz WYŁĄCZNIE skryptem —
  **nigdy z głowy**: pojedyncze pary
  `python3 scripts/kontrast.py "#pierwszy_plan" "#tło" …`, a komplet do
  pliku trybem pełnej macierzy
  `python3 scripts/kontrast.py --macierz <plik-tokenów>` (ścieżki
  względem folderu tego skilla; format pliku tokenów w nagłówku
  skryptu). Macierz liczy wszystkie pary tekst/tło i stany (najechanie,
  fokus, obrysy) na KAŻDYM tle naraz, a jej wynik — z nagłówkiem
  data + hash tokenów — wklejasz do styl.md w komplecie. **Zmiana
  dowolnego tokenu unieważnia całą macierz: przelicz i wymień komplet,
  nigdy nie doliczaj pojedynczej pary** (audyt 19.08.2026: po zmianie
  beżu w pliku zostały cztery stare wyniki). Tabela par: tekst,
  tekst pomocniczy, linki, przycisk główny (+ najechanie i fokus),
  obramowania pól. Linki w tekście zawsze z podkreśleniem — kolor nie
  może być jedynym wyróżnikiem (WCAG 1.4.1; akcent od tekstu różni się
  zwykle ledwie ~2–3:1). **Tryb akcentu** obowiązkowo: `punktowy 1–4%`
  albo `strukturalny 4–12%` powierzchni + wskazanie 1–2 miejsc
  strukturalnych (pas konkretów, rama dominanty, finałowe CTA). Sam
  górny limit bywa czytany jak cel — wtedy kolor marki zostaje na
  guzikach i strona wygląda jak szablon z podmienionym przyciskiem.
  **Rozróżnienie wiążące:** zakazany jest ciemny *motyw strony* (druga
  wersja całej witryny); pojedyncza ciemna sekcja — na przykład
  finałowe CTA — jest dozwolona i bywa jedynym sposobem, żeby strona
  miała domknięcie. Przy takiej sekcji przelicz kontrasty wszystkich
  tekstów, obrysów i stanów na nowym tle — i daj jej **osobny, jasny
  token fokusa**: fokus musi mieć ≥ 3:1 na każdym tle strony
  (WCAG 1.4.11), a skrypt w trybie macierzy zgłasza BŁĄD dla tła bez
  tokenu fokusa z progiem (audyt 19.08.2026: fokus akcentowy na
  ciemnej sekcji miał 2,34:1). Zapisz też **atmosferę tła** (format,
  zasada 13): płaska barwa jest legalna, ale nazwana jako wybór; gdy ton
  tego chce — delikatny gradient, ziarno albo subtelny wzór geometryczny
  w czystym CSS (tokeny w „Dla budowy", zero plików z zewnętrznych
  hostów). Kontrast tekstu licz wtedy na najmniej korzystnym punkcie tła
  (przy gradiencie skryptem na obu końcach), a dekoracja nigdy nie leży
  pod tekstem.
- **Typografia:** konkretna rodzina i wagi z
  [references/manifest-zasobow.md](references/manifest-zasobow.md) —
  wybierasz TYLKO stamtąd. Baza 16 px, także pola formularza; oficjalne
  pliki woff2 dostawcy (latin + latin-ext), lokalnie, bez własnego
  subsettingu. **Skala musi realizować wybraną strategię dominanty:**
  przy `typograficznej` stosunek największego stopnia do bazowego
  ≥ 3,5 na komputerze i ≥ 2,5 na telefonie, zapisany jako skala płynna
  `clamp(<min>, <vw>, <maks>)` — nie sześć stopni, z których strona
  realnie użyje trzech. Przy `obrazowej` próg typograficzny wolno
  obniżyć, ale wtedy dominantą jest zasób i on musi spełnić próg
  powierzchni. Dolna granica `clamp()` zgodna z zapisem o telefonie;
  baza nigdy poniżej 16 px (Safari przybliża widok przy fokusie pola).
  Sprawdź też, czy stopnie pośrednie mają zastosowanie — skala, której
  środek jest pusty, to trzy rozmiary udające sześć. Dobieraj **parę
  krojów**: nagłówkowy niesie charakter tonu (nie stawiaj neutralnego
  kroju tekstowego w roli nagłówka), tekstowy jest spokojny i czytelny.
  Nie powielaj jednej „bezpiecznej" pary między projektami — wybór ma
  wynikać z odcisku TEJ firmy, nie z nawyku; dwie strony różnych firm
  z identyczną parą krojów to sygnał sztancy.
- **Logo — sekcja `## Logo`:** wariant na jasne/ciemne tło (ciemny
  napis ginie na ciemnym tle!), minimalny rozmiar, margines ochronny /
  przycięcie pustych marginesów pliku, dopuszczalne modyfikacje,
  fallback tekstowy. Wykonanie obróbki → krok grafik. Brak logo
  + handoff „do wygenerowania" → paleta z odcisku + notatka „kolory
  doprecyzujemy, gdy powstanie logo"; fallback tekstowy jako wersja
  startowa.
- **Zdjęcia:** zasady kadrów + zlecenia obróbki dla kroku grafik (np.
  gotowe składanki przed/po → używać w całości). **Zdjęcia to dowody —
  zero manipulacji:** żadnych odbić lustrzanych, retuszu plam ani
  asymetrycznych korekt; kadrować wolno brzegi, nie zawartość. Wskaż PO
  NAZWIE pliki do ról kluczowych (otwarcie, skróty na głównej)
  z zapasowym plikiem — pełny dobór reszty to krok grafik. Opisy
  alternatywne zdjęć → zapisz jako zadanie kroku tekstów.
  **Każdy slot dostaje zapisaną proporcję** — rozjazd większy niż 5%
  wobec proporcji pliku jest błędem zgłaszanym przed obróbką, nie po
  (slot 3:2 z plikiem 2:1 daje naklejkę w pustce albo przycięty dowód).
  Slot dominanty obrazowej wymaga materiału o rozdzielczości
  pozwalającej go powiększyć — jeśli go nie ma, zapisz **zamówienie do
  właściciela**, zamiast po cichu zmieniać strategię dominanty.
  Przy składankach przed/po o **niejednolitej kolejności** (gdzie „po"
  bywa z lewej) dopisz w slocie, który bok jest który — krok tekstów
  zrobi z tego mikroetykiety, a budowa je umieści obok obrazu.
- **Układ:** struktura z rozmowy jako TABELA: sekcja (id), kolejność,
  cel, **archetyp**, **forma treści**, źródło materiału, **separator od
  poprzedniej sekcji**, warunek/zapasowy plan — **dla strony głównej
  I dla każdej podstrony** (kontrakt bez zgadywania obejmuje całość).
  Archetyp bierzesz z **zamkniętego katalogu** w format-styl.md
  (`dominanta-dowodowa`, `pas-konkretow`, `split-asymetryczny`,
  `proces-krokowy`, `mozaika-1+N`, `argument-waski`, `cta-finalowe`,
  `pytania`, `tekst-prosty`) i pilnujesz reguły zmienności: ≥ 7 sekcji
  → ≥ 4 różne archetypy, żaden powyżej połowy sekcji, maks. dwa
  identyczne z rzędu. `tekst-prosty` to koszt, nie wybór — powyżej 1/3
  sekcji oznacza, że projekt nie powstał. Opisywanie sekcji **samym
  celem** („3 usługi z cenami") zamienia każdą z nich w ten sam
  szablon: budowa nie ma prawa wymyślić formy, więc weźmie domyślną.
  **Forma treści** (`proza`/`lista`/`kroki`/`liczby`/`galeria`/`pytania`)
  jest kontraktem dla kroku tekstów — musi pasować do archetypu.
  **Separator** nazwij dla każdej pary sąsiednich sekcji; przy
  separatorze typu `tło` policz kontrast skryptem i utrzymaj **≥ 1,15:1**
  (1,08:1 jest poniżej progu zauważalności — strona czyta się wtedy jak
  jedna płachta).
  Ostatnią kolumnę ZAWSZE etykietuj: `warunek:` gdy sekcja ma mieć dwa
  warianty treści (docelowy + bezpieczny zapasowy), `uwaga:` gdy to
  ograniczenie treści albo wskazówka prezentacji, `—` gdy nic z tego.
  Krok tekstów czyta te etykiety dosłownie — bez nich zrobi warianty
  zapasowe tam, gdzie potrzebne było jedno zdanie ostrożności.
  Reguła powtórzeń zapisana jawnie: główna to skróty-zajawki, pełna
  treść żyje na podstronach. **Każda sekcja oparta na niepotwierdzonym
  dowodzie** — materiale „wymaga potwierdzenia" ALBO fakcie
  „(do potwierdzenia)" z firma.md (np. liczba opinii) — dostaje warunek
  i zapasowy plan, a **plan musi być bezpieczny**: nie może dalej
  opierać się na tym samym niepotwierdzonym dowodzie (cytaty z pamięci
  właściciela ≠ słowa klientów; zamiast tego blok z faktów pewnych).
  Ta sama zasada dotyczy historii i cytatów gdziekolwiek na stronie —
  relacje z pamięci właściciela zapisuj jako parafrazy.
  **Formularz TAK → dopisz projekt funkcjonalny z firma.md, bez
  pytań:** pola (w tym zdjęcie, jeśli wycena firmy działa na
  zdjęciach), widoczne etykiety, stany wysłano/błąd z alternatywą
  kontaktu; sposób wysyłki, antyspam i informację o prywatności zostaw
  JAWNIE krokowi budowy/publikacji — nie obiecuj mechanizmu, którego
  jeszcze nie ma. W podbloku „Dla budowy": szerokość treści, skala
  tekstu i interlinie, skala odstępów, jeden promień, zasada cieni,
  minimalny rozmiar dotykowy, zachowanie menu; elementy przyklejone
  (paski) → dolny zapas + safe-area i fokus nigdy niezasłonięty.
  Domknij też rozstrzygnięcia układowe, które inaczej zgadywałaby
  budowa: zachowanie nagłówka i menu na telefonie, forma FAQ,
  kompozycja sekcji otwarcia, wygląd przycisku drugorzędnego, kolumny
  galerii, potwierdzenie formularza, prezentacja terenu, favicon
  (zamówienie z JEDNOZNACZNYM formatem pliku — styl jest właścicielem
  formatu; grafiki dostarczają dokładnie ten format albo jawny wyjątek
  z powodem i zamiennikiem), treść stopki. Gdy ton tego wymaga, wolno
  zapisać **jeden zabieg autorski** łamiący siatkę (element nachodzący
  na granicę pasów, przesunięta oś kolumny, obraz wystający poza pas) —
  zawsze jako konkret w „Dla budowy": który element, o ile pikseli,
  na co nachodzi, co z tym robi telefon; zabieg bez liczb to życzenie,
  którego budowa nie wykona, a zabieg kosztem czytelności nie
  przechodzi granic z reguł nadrzędnych. Skala tekstu MUSI obejmować największy nagłówek (żaden
  rozmiar poza skalą). Tytuły i opisy meta → zapisz jako handoff do
  kroku tekstów.
- **Ikony:** własne SVG liniowe rysowane pod projekt (kolory z palety;
  grubość kreski zapisana jako TOKEN, np. `1,75 px` — budowa przenosi
  go 1:1 do `stroke-width`, bez tokenu inline SVG kończy z domyślnym
  2 px) — standard; awaryjnie biblioteka z manifestu. Emoji — nigdy.
  Generowanie AI nie służy ikonom interfejsu. Wskaż wykonawcę ikon
  (zwykle: krok budowy, inline SVG).
- **Ruch:** poziom (spokojny/wyrazisty) z odcisku firmy; narzędzie
  z drabinki CSS + obserwator widoczności → AOS → GSAP (z manifestu,
  vendorowane lokalnie). Tokeny w „Dla budowy": czas, dystans, easing,
  opóźnienie między elementami. Stałe: wejścia raz, przy systemowym
  „ogranicz animacje" zero ruchu, treść widoczna bez JS. **Bez
  generycznych gadżetów** (doliczające się liczniki, animowane
  statystyki) — dowody widoczne od razu; mechanizm zaufania firmy
  pokazuj w KOMPOZYCJI strony (np. ciąg „zdjęcie mebla → ostateczna
  cena → przyjazd"), nie tylko w uzasadnieniach.
- **Zasoby generowane (AI) — test użyteczności przed slotem:** zanim
  zapiszesz jakikolwiek slot na ilustrację albo wideo z generatora,
  odpowiedz w pliku na pytanie: *jaką informację, emocję albo
  rozróżnienie to wnosi, czego nie daje prawdziwy materiał firmy?*
  Brak konkretnej odpowiedzi = **brak slotu i brak zamówienia** do
  kroku grafik; „ożywi sekcję" i „będzie ładniej" odpowiedzią nie są.
  Reguła twarda: **materiał dekoracyjny nigdy nie leży pod tekstem** —
  albo jest tłem bez tekstu, albo elementem obok. Kontrast tekstu
  i widoczność dekoracji to sprzeczne wymagania w tym samym miejscu:
  przygaszenie do czytelności zabija dekorację, za którą kursant
  zapłacił (u Pawła wideo za 1,73 MB dotarło do widza w 28% amplitudy).
  Slot dekoracji zawsze poza ścieżką krytyczną i w proporcji zgodnej
  z zamawianym plikiem.
- **„Czego nie robimy":** realna lista z wykluczeń kursanta
  i anty-wzorców dobranych do kierunku — nie boilerplate. Dopisuj tu
  także **wygląd z generatora**, jeśli grozi w tej branży: fioletowy
  gradient na białym tle, siatka identycznych kart
  ikonka-nagłówek-akapit jako jedyna kompozycja, wycentrowane otwarcie
  z dwoma przyciskami bez żadnej dominanty.

### 3a. Krytyka makrokompozycji (obowiązkowa, przed zapisem)

Plik jest wypełniony — teraz sprawdź, czy to jest projekt, czy tylko
zestaw poprawnych wartości. Cztery pytania, odpowiedzi dopisujesz do
`## Odcisk i decyzje niezamienne`:

1. **Co jest największe na tej stronie?** Jeśli nie umiesz wskazać
   jednego elementu — dominanty nie ma.
2. **Na czym oko się zatrzymuje** przy pierwszym przewinięciu? Jeśli
   wszędzie tak samo, rytm nie istnieje.
3. **Czy najmocniejszy zasób firmy dostał miejsce proporcjonalne do
   swojej wartości?** Materiał, po który klient przychodzi, nie może
   mieć traktowania takiego jak ilustracja do akapitu.
4. **Gdyby ta strona stanęła obok trzech konkurencyjnych z tych samych
   wyników Google — po czym klient ją zapamięta?**

Jeżeli którakolwiek odpowiedź brzmi „nie wiem" albo opisuje coś, co
mogłoby stać na dowolnej stronie w tej branży — **wróć do sekcji
`## Dominanta i ranking` i przeprojektuj**, zamiast zapisywać.
Projekt zbudowany z samych ograniczeń zbiega do minimum ryzyka, czyli
do bezbarwności; ten krok jest jedynym miejscem w całym łańcuchu, gdzie
ktokolwiek pyta „a czy to w ogóle robi wrażenie?".

### 4. Zamknięcie

1. Streszczenie kierunku po ludzku, 3–4 zdania — **informacja, nie
   pytanie o akceptację** („Zaprojektowałem to tak: …").
2. „Wygląd zobaczysz przy budowie strony; wszystko będzie można potem
   zmienić rozmową."
3. **Gdy `firma.md` niesie handoff logo** (brak znaku, decyzja
   odłożona albo odmowa generowania) — jedno zdanie, raz na krok, bez
   naciskania: „Na razie w miejscu logo będzie sam napis z nazwą firmy.
   Jeśli zechcesz prawdziwy znak, powiemy o tym przy grafikach — a jeśli
   nie teraz, to możesz wrócić do tego kiedykolwiek później, wystarczy
   powiedzieć." Kursant, który powiedział „nie", ma dostać spokojną
   informację, że droga jest otwarta — nie ponowioną ofertę.
4. `status.md`: `styl: zakończony`, `punkt_wznowienia: —`,
   `następny_krok_kursu: teksty` (przy niedokończonym wywiadzie:
   `dokończyć wywiad, potem teksty`).
5. Podpowiedz frazę: „napisz po prostu «napiszmy teksty»" (podpowiedź,
   nie zaklęcie — kolejny skill sprawdzi status.md).

## Tryb aktualizacji (gdy `styl: zakończony`)

1. Zmiana w poleceniu („zmień akcent na zielony") → wykonaj: najpierw
   sprawdź `## Czego nie robimy` (kolizja z ustaleniem → jedno
   dopytanie zamiast cichej zmiany), przelicz PEŁNĄ macierz kontrastów
   skryptem (`--macierz`) i wymień w styl.md komplet wyników z nowym
   hashem — nigdy pojedynczą parę, zaktualizuj wartości
   I uzasadnienia. Bez konkretu → streść kierunek
   w 3 zdaniach, spytaj, co zmieniamy.
2. Zmiany w `## Układ i rytm` (dodanie/usunięcie sekcji) → klikane
   potwierdzenie kursanta — struktura jest jego decyzją, także przy
   aktualizacji.
3. **Propaguj:** do `nieaktualne:` dopisz artefakty, które FAKTYCZNIE
   istnieją (plik, nie katalog): `strona`, `tresc` (gdy zmiana dotyka
   struktury), `grafiki` (gdy zmienia się slot, rola, źródło, zapas,
   kadr, proporcja lub wymiar wyniku), `grafiki-generowane` (przy zmianie
   kolorów/kierunku, ale tylko gdy manifest ma płatne AI; własnych zdjęć
   klienta sama paleta nie unieważnia). Obie flagi mogą współistnieć.
   `następny_krok_kursu` =
   pierwszy wymagany krok w kolejności teksty → grafiki → budowa. Powiedz
   kursantowi wprost, co trzeba przebudować i czy robicie to teraz.

## Odświeżenie (gdy `nieaktualne:` zawiera `styl`)

Porównaj styl.md z aktualnym firma.md. Estetykę aktualizuj automatem;
zmiany listy sekcji przedstaw kursantowi jako klikany wybór. Po
aktualizacji zdejmij `styl` z `nieaktualne` i propaguj dalej (jak
w trybie aktualizacji, pkt 3).

## Sytuacje brzegowe

| Sytuacja | Zachowanie |
|---|---|
| kursant sam podaje preferencje estetyczne | zapisz jako wiążące, resztę dalej automatem — bez otwierania ankiety |
| „pokaż, jak to będzie wyglądać" | uczciwie: zobaczy przy budowie; opisz słowami; makiet nie generujesz |
| życzenie łamiące kontrast/czytelność | jedno zdanie dlaczego nie + propozycja w duchu życzenia |
| „nie mam takiej strony" | temat zamknięty — przechodzisz dalej, nie drążysz i nie wracasz do pytania |
| kursant podaje kilka stron-wzorców | przyjmij wszystkie, każdą obejrzyj i opisz osobno w `## Inspiracje` |
| linki do FB/IG/wizytówki Google | poproś o zrzut ekranu wrzucony do rozmowy |
| link martwy albo strona nie do odczytania | powiedz wprost jednym zdaniem, projektuj bez inspiracji |
| wzorzec ma kontrast poniżej progu | bierzesz kierunek kolorystyczny, wartości podnosisz do progu + jedno zdanie w styl.md, że tak zrobiłeś i dlaczego |
| firma bez logo (handoff w firma.md) | w zamknięciu jedno zdanie o napisie zastępczym; pozycja „logo" zostaje na liście „Do domknięcia" jako opcjonalna aż do publikacji |
| link-inspiracja wklejony w trakcie rozmowy | wiążąca preferencja: obejrzyj, zapisz w `## Inspiracje`, zaktualizuj wzmiankę w sekcji Marka firma.md |
| nowe materiały (logo, zdjęcia) w trakcie | przyjmij wg reguły 7, ponów analizę wejść |
| rozmowa przerwana | checkpoint w status.md — wznowienie dokładnie tam, gdzie stanęła; decyzje ze szkicu styl.md |
| „chcę już budować" | domknij styl.md z `(propozycja)` przy lukach i puść dalej — rozmowa stylu to 2–3 decyzje, nie może być wąskim gardłem |

## Czego ten skill NIE robi

- nie zadaje pytań estetycznych poza jednym pytaniem o stronę-wzorzec
  na otwarciu rozmowy; nie generuje makiet ani obrazków poglądowych
- nie buduje strony i nie pisze tekstów na stronę
- nie generuje grafik, ikon ani logo — zapisuje decyzje; wykonanie to
  kroki grafik i budowy
- nie zakłada kont i nie namawia na płatności
- nie czyta `docs/dane-formalne.md`
- nie tworzy plików poza `docs/styl.md`; poza tym aktualizuje
  `docs/status.md`, odhacza domknięte pozycje strukturalne w `firma.md`
  i zapisuje przyjęte materiały w `docs/grafiki/` (+ wpis w `opisy.md`)
