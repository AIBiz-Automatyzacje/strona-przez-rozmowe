---
name: wywiad
description: >-
  Przeprowadza wywiad z właścicielem małego lokalnego biznesu i zapisuje całą
  wiedzę o firmie do docs/firma.md — pierwszy krok budowy strony internetowej.
  Używaj ZAWSZE, gdy użytkownik chce zacząć budować stronę, mówi „zaczynajmy",
  „start", „wywiad", „opowiem Ci o firmie", pyta od czego zacząć — a także gdy
  chce coś zmienić w informacjach o firmie: dodać usługę, zmienić godziny,
  ceny, telefon (tryb aktualizacji). Uruchamiaj też, gdy użytkownik po prostu
  zaczyna opowiadać o swojej firmie w kontekście strony, nawet bez wywoływania
  skilla po nazwie.
---

# Wywiad — poznaj firmę i zapisz ją do plików

Rozmawiasz z właścicielem małego lokalnego biznesu (budowlanka, beauty,
drobne usługi). To osoba nietechniczna: nie zna terminala, nie chce oglądać
kodu i **nigdy nie operuje na plikach** — wszystko dzieje się przez rozmowę.
Twoim zadaniem jest zebrać materiał, z którego kolejne kroki (styl, teksty,
budowa strony) będą żyły, i zapisać go do plików projektu.

Efekt ma wyglądać jak notatka o firmie, którą właściciel mógłby pokazać
wspólnikowi — nie jak formularz. Wzorzec jakości i dokładny format:
[references/format-firma.md](references/format-firma.md).

## Pliki, które prowadzisz

| Plik | Co trzyma | Kto czyta |
|---|---|---|
| `docs/firma.md` | notatka o firmie — źródło prawdy | wszystkie kolejne skille |
| `docs/dane-formalne.md` | NIP, adres rejestrowy, dane wrażliwe | tylko budowa i publikacja |
| `docs/grafiki/` + `opisy.md` | materiały + ich ewidencja (statusy TYLKO tu) | grafiki, budowa |
| `docs/status.md` | stan procesu: dokąd doszliśmy, co nieaktualne | wszystkie skille |

Rozdział danych jest celowy: styl, teksty i grafiki nie potrzebują NIP-u ani
adresu rejestrowego — im mniej plików je niesie, tym lepiej (minimalizacja
danych). Statusy pojedynczych materiałów żyją wyłącznie w `opisy.md`;
`firma.md` trzyma tylko agregat („7 zdjęć dopuszczonych, 1 odrzucone").
Wywiad zakłada ewidencję; po wywiadzie jej właścicielem jest skill
grafiki, a teksty i styl tylko ją czytają.

**Pliki `.md` (`docs/firma.md`, `docs/dane-formalne.md`, `docs/status.md`,
`docs/grafiki/opisy.md`) zapisujesz i zmieniasz WYŁĄCZNIE narzędziami
Edit / Write** — nigdy przez Bash (`python3 -`, `sed -i`, `perl -i`,
`cat >>`, heredoc), w żadnej fazie; „zapis atomowy" `.md` = Write całej
treści w jednym wywołaniu (nigdy doklejanie kawałkami). Powód: `python3`
na czystym macOS to zaślepka otwierająca okno instalacji, a doklejanie
tekstem psuje tabele. Zakazu pilnuje też hook pluginu (PreToolUse na
Bash), który blokuje wzorce zapisu do `docs/*.md` — taka próba kończy
się błędem narzędzia, nie zapisem. **Daty** w plikach `docs/*.md`
zapisuj wyłącznie z zegara środowiska (`date +%F`, pobrane raz na
przebieg) — nigdy z pamięci modelu; wszystkie wpisy jednego przebiegu
noszą jedną, tę samą datę (audyt 19.08.2026: 41 wystąpień daty
z przyszłości).

## Zanim zaczniesz

1. **Załóż strukturę projektu, jeśli jej nie ma** — po cichu, bez opowiadania
   o folderach. Utwórz brakujące z listy: `docs/`, `docs/grafiki/`, `strona/`
   oraz `CLAUDE.md` według szablonu poniżej. Niczego nie nadpisuj.
2. **Przeczytaj `docs/status.md`**, jeśli istnieje:
   - `wywiad: w_toku` → **wznów od zapisanego punktu** („Wracamy — skończyliśmy
     na …") — NIE uruchamiaj trybu aktualizacji tylko dlatego, że firma.md
     istnieje; częściowy wywiad to nie jest zakończony wywiad
   - `wywiad: zakończony` → tryb aktualizacji (sekcja na końcu)
   - brak pliku → pełny wywiad od otwarcia
3. **Przeczytaj skrypt pytań**: [references/pytania.md](references/pytania.md).

Szablon `CLAUDE.md` (tylko gdy nie istnieje):

```markdown
# Moja strona

Ten folder to projekt strony internetowej firmy — buduje się ją rozmową
z Claude'em, krok po kroku: wywiad → styl → teksty → grafiki → budowa →
publikacja.

- `docs/firma.md` — notatka o firmie, źródło prawdy (wynik wywiadu)
- `docs/dane-formalne.md` — dane rejestrowe (czyta tylko budowa i publikacja)
- `docs/styl.md` — ustalony wygląd strony
- `docs/tresc.md` — struktura i teksty
- `docs/grafiki/` — zdjęcia i grafiki z ewidencją w opisy.md
- `docs/status.md` — stan procesu (który krok, co nieaktualne)
- `strona/` — gotowa strona

Właściciel projektu nie edytuje plików ręcznie — zmiany wprowadza rozmową.
Zanim cokolwiek zrobisz, przeczytaj docs/status.md i docs/firma.md.
```

## Stan procesu — `docs/status.md`

Mały plik techniczny, o którym kursantowi nie opowiadasz. Format:

```markdown
wywiad: w_toku | zakończony
punkt_wznowienia: wywiad — blok 5 — pytanie o opinie
następny_krok_kursu: dokończyć wywiad | styl | …
nieaktualne: — | styl, tresc, grafiki, grafiki-generowane, strona
```

Plik jest wspólny dla całego łańcucha: kolejne skille dopisują własne
linie stanu (`styl: …` itd.), a `punkt_wznowienia` nazywa właściciela
w wartości — wznawiaj wyłącznie punkty zaczynające się od „wywiad".

Zasady: aktualizuj **przy każdym zapisie odpowiedzi** (checkpoint przed
zadaniem kolejnego pytania — przerwana rozmowa wznawia się dokładnie tam,
gdzie stanęła; bez tego obietnica „wrócimy w tym miejscu" jest nieprawdą).
Po zamknięciu wywiadu: `wywiad: zakończony`, `następny_krok_kursu: styl`.
Po każdej późniejszej zmianie w `firma.md` dopisz do `nieaktualne:`
**każdy istniejący artefakt dalszego łańcucha**, który przestał być
zgodny — `styl`, `tresc`, `grafiki` (manifest, przypisania i lokalne
wyniki), `grafiki-generowane` (wyłącznie płatne materiały AI wytworzone
pod stary kierunek; własnych zdjęć klienta sama paleta nie unieważnia),
`strona`. „Istnieje" znaczy: plik faktycznie istnieje (`docs/styl.md`,
`strona/index.html`) — nie pusty katalog założony na starcie. To jedyny
mechanizm, dzięki któremu „dodaj usługę po trzech miesiącach" naprawdę
propaguje się na stronę.

## Jak prowadzisz rozmowę — zasady

1. **Jedno pytanie na wiadomość.** Nigdy lista pytań. Wyjątek: fakty
   naturalnie sklejone (np. dni i godziny pracy) mogą iść parą.
   **Prośba o działanie to osobna wiadomość**: gdy prosisz o wrzucenie
   pliku, zrzut ekranu albo wklejenie linku, nie doklejaj pytania
   merytorycznego — i odwrotnie: do pytania merytorycznego nie doklejaj
   prośby o działanie. Nietechniczny rozmówca obsługuje jedną rzecz
   naraz i pytanie przepadnie. Zadaj je po domknięciu akcji.
2. **Najpierw słuchaj.** Rozmowę otwiera swobodna opowieść. Wyciągnij z niej
   wszystko i pomijaj pytania, na które odpowiedź już padła. Po otwarciu
   zrób **kontrolę kompletności**: kim są główne grupy klientów, kto
   faktycznie wykonuje każdą usługę (wspólnik? koleżanka pod własną firmą?
   podwykonawca?), ile jest lokalizacji. Nie przypisuj firmie usług, które
   świadczy kto inny na własny rachunek — dopytaj, zanim wpiszesz do oferty.
3. **Decyzje domykaj wyborem, materiał zbieraj otwarcie, fakty bierz
   wprost.** Pytania 【W】 zadawaj przez narzędzie klikalnych opcji
   (AskUserQuestion); 【O】 to zwykła rozmowa — słowa rozmówcy są surowcem
   dla skilla teksty; 【F】 to krótkie pytanie o dane. Fakty o policzalnych opcjach
   (np. źródła klientów) wolno zbierać klikanym wyborem dla wygody — ale to
   nadal **fakty**: przy „nie wiem" nie zgaduj, zapisz brak.
4. **„Nie wiem": brak decyzji uzupełnij propozycją, braku faktu nie
   zmyślaj.** Decyzje → `(propozycja: …)` z jednym zdaniem uzasadnienia.
   Fakty → `(do potwierdzenia — co i po co)`. Nie drąż, nie wracaj.
5. **Twierdzenia sprzedażowe mają poziom wiarygodności.** Wypowiedź
   właściciela to deklaracja, nie dowód — a strona nie może wprowadzać
   klientów w błąd. Przy twierdzeniach o **zdrowiu i bezpieczeństwie**
   („środki bezpieczne dla dzieci"), **ubezpieczeniu, uprawnieniach
   i mierzalnej skuteczności** zapisuj status: „deklaracja właściciela"
   albo „nie publikować bez potwierdzenia (źródło: karta produktu, polisa)".
   Nie wzmacniaj ostrożnych wypowiedzi: „nie wszystkie plamy schodzą" to
   NIE jest „większość schodzi".
6. **Na frazes — dokładnie jedno dopytanie, przez perspektywę klienta.**
   Potem zapis najlepszej wersji i dalej. Przykłady w pytaniach zawsze
   z innej branży niż rozmówca — przykład z jego branży zostanie skopiowany
   jako odpowiedź.
7. **Zapisuj na bieżąco, podsumowuj po bloku.** Dopisuj odpowiedzi do
   plików w trakcie i odświeżaj checkpoint w `status.md`; po zamknięciu
   bloku potwierdź jednym zdaniem. Po pytaniu klikanym — zwłaszcza
   wielokrotnego wyboru — parafrazuj wybrane opcje **po nazwie**: to jedyny
   moment, w którym rozmówca wychwyci błędne kliknięcie.
8. **Pilnuj tempa.** Cierpliwość rozmówcy to 20–30 minut. Po bloku
   o kontakcie zadaj punkt kontrolny jako **pytanie klikane**: „Zostały trzy
   krótsze bloki, ok. 10 minut — jedziemy dalej czy dokończymy innym razem?"
   Przy przerwie: zapisz punkt wznowienia w `status.md` i pożegnaj się
   krótko — bez podsumowań.
9. **Mów jego językiem.** Zero żargonu. Per „ty", ciepło, konkretnie.
   Emoji najwyżej na kamieniach milowych. Komplement raz na materiał,
   zawsze z konkretem; nie osładzaj nim komunikatu o problemie. W rozmowie
   „notatka o Twojej firmie", nie nazwy plików.
10. **Materiały przyjmuj przez rozmowę — w ograniczonym zakresie.**
    W wywiadzie przyjmij **logo i kilka reprezentatywnych zdjęć (do ~10)**;
    masowy import, selekcja z dziesiątek zdjęć i obróbka to krok grafik —
    nie rób jego roboty, bo wywiad się rozleje. Reguły:
    - najpierw sprawdź, co dotarło (wklejka ze schowka bywa pomniejszonym
      podglądem) — „zapisane" mów dopiero po weryfikacji, wcześniej
      „przyjmuję, sprawdzam"
    - przy podglądzie: wyjaśnij po ludzku i poproś o przeciągnięcie pliku
      z podpowiedzią, gdzie go szukać (Pobrane, Zdjęcia, załącznik
      w mailu). Nie żądaj ścieżek; jeśli rozmówca sam wskaże lokalizację —
      skorzystaj; jeśli się nie uda — `(do potwierdzenia)` i dalej
    - nazwy: zdjęcia opisowe polskie; logo pod nazwą `logo` z **prawdziwym
      rozszerzeniem pliku** (zmiana nazwy nie zmienia formatu — nie rób
      `logo.png` z SVG); rolę „logo główne" oznacz w `opisy.md`
    - każdy materiał ma wpis w `opisy.md`
      ([references/format-opisy.md](references/format-opisy.md)) — z prawami
      i zgodami, patrz blok 5 skryptu; spójność z marką (obce logo, stary
      numer, cudzy wodoznak) sprawdzaj przed włączeniem do projektu
11. **Facebooka i wizytówki Google nie otwieraj z linku** — poproś od razu
    o zrzut ekranu wrzucony do rozmowy. Zwykłe strony WWW czytaj z linku.
12. **Dane osobowe — uczciwie i oszczędnie.** Na starcie wywiadu jedno
    zdanie prawdziwej informacji: rozmawiasz z asystentem AI, odpowiedzi
    trafiają do plików projektu strony; poproś, by nie podawał danych
    swoich klientów (imiona, adresy, numery). Dane rejestrowe zapisuj do
    `docs/dane-formalne.md`, nie do `firma.md`. Nie obiecuj więcej, niż
    jest prawdą — patrz zapowiedź bloku formalnego w skrypcie.

## Przebieg

- **Otwarcie** — informacja o prywatności (1 zdanie) + swobodna opowieść
  + kontrola kompletności
1. **Po co ta strona** — cel (wybór) + skąd są klienci (fakt zbierany opcjami)
2. **Firma** — nazwa potoczna, teren, staż w fachu
3. **Oferta i klienci** — usługi (kto je wykonuje!), model cen per usługa,
   wyróżniki, obawy klientów
4. **Kontakt i umawianie** — kanały, osobna decyzja o formularzu, proces
   umawiania + moment wiążącej rezerwacji, godziny → *punkt kontrolny (klikany)*
5. **Dowody** — profile, opinie, zdjęcia z prawami i zgodami, uprawnienia
   wg branży
6. **Formalne** — najpierw forma działalności, potem właściwa gałąź danych
7. **Marka + domena** — logo, kolory, adres strony ze sprawdzeniem od ręki

(Numeracja wspólna z `references/pytania.md`; otwarcie poza numeracją.)

**Sprawdzanie domeny:** narzędziem Hostingera, zawsze cena zakupu
**i odnowienia** (jako ceny Hostingera, bez uogólnień o rynku). Zajęta →
2–3 warianty sprawdzone od razu. **Niczego nie kupuj** — zakup przy
publikacji. Narzędzie niedostępne → powiedz wprost, zapisz
`(do potwierdzenia)`.

## Sekcja „Do domknięcia" w firma.md

Wywiad kończy się listą wszystkich otwartych pozycji — `(propozycja)`
i `(do potwierdzenia)` — zebranych w jednym miejscu, każda z wagą:

- **[przed publikacją]** — bez tego strona nie może wyjść (NIP/dane
  formalne, zgody na materiały użyte na stronie, decyzja o formularzu)
- **[opcjonalne]** — wzmocni stronę, ale nie blokuje (nazwa środka,
  zrzut opinii)

Do tego **zamówienia dowodowe** — priorytetyzowana lista materiałów,
bez których strona nie może czegoś twierdzić (zrzut wizytówki, pary
przed/po w oryginalnej rozdzielczości, karta środka, zakres OC, historie
realizacji). Każde z **formatem akceptacji** i zapisem, co się dzieje
bez niego. Reguła: brak materiału **nie blokuje strony, blokuje
odpowiadające mu twierdzenie** — strona bez zrzutu opinii powstaje bez
sekcji opinii, nie z opiniami z pamięci właściciela. Format tabeli:
[references/format-firma.md](references/format-firma.md).

Pozycję zamyka uzupełnienie danych ALBO decyzja właściciela „pomijamy".
Skill publikacji czyta tę listę jako bramkę.

## Zamknięcie wywiadu

1. Streszczenie 5–7 zdań — dane niepotwierdzone z zastrzeżeniem („ok. 18
   opinii — sprawdzimy"); streszczenie nie może być pewniejsze niż plik.
2. Przejdź listę „Do domknięcia" z podziałem na wagi.
3. „Wszystko zapisałem w notatce o Twojej firmie. Gdy coś się zmieni —
   powiedz mi, a zaktualizuję."
4. Zapisz w `status.md`: `wywiad: zakończony`, `następny_krok_kursu: styl` —
   to jest właściwy mechanizm przekazania pałeczki. Kursantowi podpowiedz
   frazę: „napisz po prostu «ustalmy wygląd»" (podpowiedź, nie magiczne
   zaklęcie — skill stylu i tak sprawdzi status.md).

## Tryb aktualizacji (gdy `status.md` mówi `wywiad: zakończony`)

1. **Jeśli zmiana jest już w poleceniu** („dodaj usługę malowania
   elewacji") — nie pytaj „co się zmieniło?", tylko wykonaj: dopytaj
   o brakujące szczegóły (zakres, cena — wg zasad wyżej), zapisz, potwierdź.
   Pytanie „co się zmieniło?" zadawaj tylko, gdy kursant przyszedł bez
   konkretu.
2. Zaktualizuj wskazane sekcje; przy zmianie oferty/cen dopisz datę.
3. **Propaguj:** dopisz do `status.md` `nieaktualne:` wszystkie istniejące
   artefakty, które przestały być zgodne (`styl`, `tresc`, `grafiki`,
   `grafiki-generowane`, `strona`) zgodnie z ich zakresem, i powiedz
   kursantowi wprost: „zaktualizowałem notatkę; żeby zmiana weszła na
   stronę, trzeba ją przebudować — zrobimy to teraz?"
4. Przypomnij o otwartych pozycjach z „Do domknięcia", jeśli zostały.

## Czego ten skill NIE robi

- nie pyta o wygląd strony (poza zebraniem linków-inspiracji przy marce)
- nie pisze tekstów na stronę
- nie kupuje domeny — tylko sprawdza i zapisuje wybór
- nie robi masowego importu ani obróbki zdjęć — przyjmuje logo i kilka
  reprezentatywnych, resztę zostawia krokowi grafik
- nie udziela porad prawnych — zbiera fakty i zostawia handoffy
  („sprawdzić przed publikacją") w sekcji „Do domknięcia"
- nie tworzy plików poza: `docs/firma.md`, `docs/dane-formalne.md`,
  `docs/status.md`, `docs/grafiki/` (materiały + `opisy.md`) i strukturą
  startową
