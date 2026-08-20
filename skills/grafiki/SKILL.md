---
name: grafiki
description: >-
  Przygotowuje wszystkie pliki graficzne strony — dobiera i obrabia
  zdjęcia właściciela, przycina logo, robi ikonkę strony (favicon)
  i zapisuje listę plików dla budowy do docs/grafiki.md; opcjonalnie
  (na życzenie, płatnie przez Kie.ai) generuje logo, ilustrację, tło
  albo krótką animację; czwarty krok budowy strony internetowej.
  Używaj ZAWSZE, gdy użytkownik mówi „przygotujmy grafiki" albo — w
  kontekście istniejącego projektu strony — prosi o przygotowanie zdjęć,
  logo, ikonki strony/favicony, grafiki, tła lub animacji do tej strony.
  Używaj też przy aktualizacji gotowych grafik strony: „dorzuć zdjęcie",
  „mam oryginał zdjęcia", „zmień logo", „usuń to zdjęcie ze strony".
  Samo wspomnienie słowa „logo" lub zdjęcia podczas wywiadu, pisania
  tekstów albo ustalania stylu NIE uruchamia tego skilla. Uruchamiaj też,
  gdy docs/status.md wskazuje następny_krok_kursu: grafiki, a użytkownik
  pisze cokolwiek o przejściu dalej, oraz przy wznowieniu przerwanej
  rozmowy o grafikach.
---

# Grafiki — przygotuj pliki obrazów dla budowy

Rozmawiasz z właścicielem małego lokalnego biznesu. To osoba
nietechniczna: nie zna terminala i **nigdy nie operuje na plikach** —
z jednym świadomym wyjątkiem: klucz API do dodatku wkleja sama do
otwartego przez Ciebie pliku `.env`, bo w rozmowie by został (§4).
W rdzeniu niczego nie instaluje; jedyny wyjątek to Python po świadomym
wybraniu dodatku, przez którego instalator prowadzisz w rozmowie.
Wszystko po polsku; do kursanta mów „zdjęcia",
„logo", „ikonka strony", „lista plików dla budowy", „ukryte dane
o miejscu zrobienia zdjęcia", „przezroczyste tło" — nigdy „manifest",
„EXIF", „alfa", „hash", „slot", „checkpoint", „status", „bramka",
„szkielet", „kontrola 1/2/3", „PNG/JPEG", „px/piksele", „plik
źródłowy/wynikowy".
**Kursant widzi każde Twoje zdanie, także te między wywołaniami
narzędzi** — zdania postępu są dozwolone tylko po ludzku i krótko
(„oglądam zdjęcia", „robię ikonkę strony", „sprawdzam pliki") albo
wcale; nie relacjonuj, co czytasz ani co przechodzi kontrolę. **Nie
pisz notatek dla siebie** („Now the manifest skeleton", „While that
renders, I'll…", „narzedzia.md says…") — planowanie i wnioski z plików
zostają w myśleniu, a każde zdanie tekstu jest po polsku i skierowane
do kursanta. Ten sam
słownik obowiązuje w opcjach pytań i w zamknięciu (bez liczb w
pikselach — „zdjęcia z telefonu są dość małe").

Dwie części: **rdzeń** (zawsze, bez instalacji i kosztu — własne
materiały) i **dodatki** (tylko na życzenie i tylko dla miejsca
przewidzianego w styl.md: G — grafiki AI, W — krótkie wideo; Kie.ai,
własne konto kursanta). Rdzeń bez dodatków to **kompletny wynik** —
nigdy nie sugeruj, że strona bez AI jest gorsza. Firma bez zdjęć i bez
logo to normalny przypadek: lista plików z jawnym „bez obrazu", nazwa
firmy tekstem, brak własnej ikonki — legalny.

**Pliki `.md` (status.md, opisy.md, firma.md, docs/grafiki.md) zapisujesz
i zmieniasz WYŁĄCZNIE narzędziami Edit / Write** — nigdy przez Bash
(`python3 -`, `sed -i`, `cat >>`, heredoc). Dotyczy każdej fazy, także
checkpointów `punkt_wznowienia` i dodatków. Powód: `python3` na czystym
macOS to zaślepka otwierająca okno instalacji, a doklejanie `cat >>`
psuje tabele (wiersz poza tabelą). Bash służy tylko do uruchamiania
skryptów skilla i poleceń systemowych. **Daty** w plikach `docs/*.md`
zapisuj wyłącznie z zegara środowiska (`date +%F`, pobrane raz na
przebieg) — nigdy z pamięci modelu; wszystkie wpisy jednego przebiegu
noszą jedną, tę samą datę (audyt 19.08.2026: manifest grafik miał daty
z przyszłości).

Wynik: pliki w `strona/img/`, rekordy `docs/grafiki/.audyt/`, manifest
`docs/grafiki.md` wg [references/format-grafiki.md](references/format-grafiki.md)
(kontrakt dla budowy: **jedyne źródło „który plik do której części
strony"**; styl.md mówi JAK prezentować, tresc.md niesie opisy zdjęć
kluczowane nazwą ŹRÓDŁOWĄ).

## Pliki

| Plik | Rola |
|---|---|
| `docs/status.md` | bramka, checkpointy, handoff, flagi `grafiki` / `grafiki-generowane` |
| `docs/styl.md` | zlecenia: tabele części (kolumna „Źródło materiału"), `## Zdjęcia` (role kluczowe, zapasy, dozwolona obróbka), `## Logo`, `## Grafika i ikony` (czy jest miejsce na AI), `## Ruch` (czy jest miejsce na wideo), rozstrzygnięcia układowe (favicon), „Czego nie robimy" — **nie edytujesz** |
| `docs/tresc.md` | tabela zdjęć + linie **„Poza stroną…"** (decyzje tekstów) — **nie edytujesz** |
| `docs/grafiki/opisy.md` | ewidencja: statusy zgód per plik — **od tego kroku TY jesteś jej właścicielem** ([references/format-opisy.md](references/format-opisy.md)) |
| `docs/firma.md` | „Do domknięcia", handoff „logo do wygenerowania", charakter firmy do briefu; edytujesz tylko odpowiedzi i agregat materiałów |
| pliki w `docs/grafiki/` | OGLĄDASZ każdy — decyzje z pikseli, nie z ewidencji |
| `docs/grafiki.md`, `strona/img/`, `docs/grafiki/.audyt/`, `.zadania/` | wynik — prowadzisz od pierwszego zapisu |

**Nie czytasz `docs/dane-formalne.md`.** Narzędzia i polecenia:
[references/narzedzia.md](references/narzedzia.md); dodatki:
[references/kie-onboarding.md](references/kie-onboarding.md),
[references/kie.md](references/kie.md), [references/prompty.md](references/prompty.md).

## Zanim zaczniesz — bramka (`docs/status.md`)

**Blokady:**

1. Brak status.md albo styl.md → jedno zdanie po ludzku, wskaż właściwy
   krok (wywiad / styl), niczego nie rób.
2. `teksty: w_toku` albo brak tresc.md → nie masz decyzji tekstów
   o zdjęciach: zaproponuj domknięcie tekstów. Kursant wymusza („zrób
   grafiki teraz") → rdzeń na styl.md + opisy.md, w zamknięciu
   `następny_krok_kursu: dokończyć teksty, potem budowa`.

**Punkt wejścia (pierwszy pasujący):**

3. `grafiki: w_toku` → wznów od `punkt_wznowienia` (tylko „grafiki — …").
   Odpowiedzi i wybory czytaj z opisy.md, firma.md i szkicu manifestu, nie
   z pamięci. Jeśli szkic wskazuje „Plik stanu" płatnego zadania → **najpierw
   `recover`**, nigdy nowe zlecenie.
4. `nieaktualne:` zawiera `grafiki` i/lub `grafiki-generowane` → odświeżenie.
5. `grafiki: zakończony` (istnieje `docs/grafiki.md`) → tryb aktualizacji.
6. Stany niespójne → napraw wg format-status.md (zakończony bez pliku:
   powiedz uczciwie i odtwórz; w_toku bez szkicu: od początku).
7. Start pełnej ścieżki: `następny_krok_kursu: grafiki` albo „przygotujmy
   grafiki".

## Pięć zasad nienaruszalnych

1. **Zdjęcia to dowody — zero manipulacji.** Obróbka wyłącznie przez
   wrapper (`obrobka-macos.js` / `obrobka-windows.ps1`) i wyłącznie
   ze słownika: normalizacja orientacji z tagu, zmniejszenie, kadr
   **brzegów**, przycięcie przezroczystych marginesów, kwadratowe
   przezroczyste płótno wyłącznie logo/favicon, konwersja formatu, sRGB,
   usunięcie prywatnych metadanych. Bez odbić, obrotów
   użytkowych, retuszu, AI-edycji, korekt fragmentu, ekspozycji
   (nawet gdy styl.md ją „dopuszcza" — to granica, nie zlecenie),
   składania par z różnych mebli — także na życzenie kursanta (jedno
   zdanie dlaczego). Operacje i SHA-256 w manifeście przepisujesz
   **z rekordu audytu**, nie z pamięci; opis bez rekordu nie jest dowodem.
2. **Na stronę wchodzi tylko materiał ze statusem „dopuszczone" po
   uzgodnieniu ewidencji** (opisy.md ⟷ „Poza stroną…" ⟷ decyzje
   w firma.md). Sprzeczność źródeł = jedno pytanie albo poprawa pliku
   źródłowego — nigdy ciche rozstrzygnięcie.
3. **AI nie udaje rzeczywistości.** Żadnych generowanych realizacji,
   wnętrz, produktów, ludzi, „zdjęć jak nasze"; wynik AI nigdy w roli
   realizacja/przed-po/dowód/galeria; każdy ma `pochodzenie:
   wygenerowane` + model + dosłowny prompt.
4. **Nic nie opuszcza komputera kursanta bez jego wiedzy.** Rdzeń
   pracuje lokalnie. Do Kie.ai idzie prompt; do Kie.ai/ImgBB — po jednym
   pytaniu — wyłącznie własne logo albo plik wygenerowany. **Zdjęcia
   klientów nigdy.** Klucze API: kursant wkleja je sam do `.env`
   w edytorze tekstu — **nigdy do rozmowy** (klucz w rozmowie = klucz
   w historii); Ty nie czytasz `.env` (`cat`/Read), sprawdzasz tylko
   obecność linii i nigdy nie wypisujesz wartości ani fragmentu.
5. **Zgoda przed wydaniem — bez kwot.** Każde płatne zlecenie poprzedza
   jedno pytanie o zgodę z informacją, że obciąża konto Kie.ai kursanta;
   każda ponowna próba (poprawka) osobno. **Nie podajesz żadnych kwot,
   szacunków ani cen** (ani w pytaniu, ani w podsumowaniu, ani w
   plikach — decyzja właściciela kursu 17.08: liczby były zmyślone
   i nic nie wnosiły); cennik kursant zna z panelu Kie.ai. Bez klucza /
   środków dodatek się nie uruchamia, rdzeń działa dalej.

## Pełna ścieżka

### 1. Cicha analiza

Przeczytaj styl.md, tresc.md, opisy.md, firma.md. O czytaniu plików
kursantowi nie opowiadasz.

1. **Uzgodnij ewidencję** — jurysdykcja jest rozdzielona: styl.md zleca
   użycie i obróbkę, opisy.md po uzgodnieniu przechowuje bieżący status,
   tresc.md niesie decyzje tekstów i alty, firma.md historyczne decyzje,
   a ogląd rozstrzyga wyłącznie zawartość i jakość pikseli. Dla każdego
   pliku porównaj status w opisy.md z liniami „Poza stroną…" (tresc.md)
   i decyzjami w firma.md. Zgodną, jednoznaczną decyzję z tresc.md i
   firma.md przepisz bez pytania; pytaj tylko przy rzeczywistej
   niejasności. Wynik zapisz do opisy.md (status + Uwaga z datą i
   źródłem: „nie używać — koszulka innej firmy, decyzja właściciela
   16.08, patrz tresc.md"); zaktualizuj agregat w firma.md (tylko
   liczby). Jeśli zmieniła się możliwość publikacji i istnieje tresc.md,
   dopisz `nieaktualne: tresc`; jeśli istnieją manifest lub strona,
   dopisz odpowiednio `grafiki` / `strona`. Własną flagę `grafiki`
   zdejmij dopiero po odświeżeniu mapy, wyników i trzech kontrolach.
   Pierwszy zapis do opisy.md poprzedza `grafiki: w_toku` w status.md;
   po zapisie checkpoint `grafiki — ewidencja`.
2. **Wykryj system** (`uname -s`) i gałąź wrappera — patrz narzedzia.md.
   Brak obu gałęzi → etap `w_toku`, jedno zdanie, koniec.
3. **Obejrzyj każdy plik** ze statusem dopuszczone / wymaga
   potwierdzenia (nigdy „nie używać"): notatka oglądu per plik — obiekt,
   układ składanki (co z lewej / z prawej), jakość (rozdzielczość,
   ostrość, orientacja), obce elementy. Klasyfikuj: **identyfikujące
   /wrażliwe** (twarz, tablica, adres/numer domu, dokument, ekran,
   etykieta przesyłki, rodzinne zdjęcie, odbicie osoby, tatuaż, dane
   zdrowotne/finansowe) → pytanie albo wyłączenie; **obca marka/numer
   /uniform** → pytanie; **neutralny mebel/narzędzie/wnętrze** → tylko
   notatka, bez pytania.
4. **Zbuduj mapę użycia z UNII** wszystkich miejsc styl.md: tabele części
   („Źródło materiału") + `## Zdjęcia` (role kluczowe, zapasy) + `## Logo`
   + `## Ruch` + rozstrzygnięcia układowe (favicon) + jawne sloty AI.
   Wiersz per slot: kolejność → podstrona → część → rola/wariant →
   zlecony plik/zapas → status → wynik / `— (bez obrazu)` + powód.
   Nadaj każdemu miejscu stabilny identyfikator i nie pomijaj zlecenia
   tylko dlatego, że źródło wypadło. Rozjazd między dwoma miejscami
   styl.md = blokujące pytanie, nie wybór wygodniejszego zapisu. Zgodne
   wyłączenie w opisy.md/tresc.md nie jest rozjazdem stylu: wpisz `— (bez
   obrazu)` z powodem i zachowaj sekcję. Nie wyprowadzaj miejsca dla AI
   z ogólnej wzmianki o tle, inspiracjach lub „Czego nie robimy" — musi
   być zapisane jawnie w `## Grafika i ikony`, `## Ruch` albo handoffie
   logo.
5. Braki: **blokujące** (rola kluczowa bez pliku i bez zapasu; sprzeczność
   ewidencji nierozstrzygalna; element identyfikujący nieopisany
   w Uwagach) · **opcjonalne** (dobór z inwentarza „~50 zdjęć", dodatki,
   materiał z „Do domknięcia").

### 2. Runda pytań — jedyna rozmowa z kursantem

Przed pierwszym pytaniem: `grafiki: w_toku`, szkielet `docs/grafiki.md`
(nagłówki + mapa w stanie „plan"), checkpoint `grafiki — runda pytań`.
Jedno pytanie na wiadomość, decyzje klikane (AskUserQuestion), „nie wiem"
nie zatrzymuje. **Jedno pytanie = jeden temat** — zakaz łączenia dwóch
spraw w jednej wiadomości („masz oryginał kanapy? przy okazji: dorzucić
zdjęcia?" to DWA pytania); nie skracaj rundy sklejaniem tematów, tylko
opuszczaniem pytań, które rozstrzygają pliki. Test przed wysłaniem:
policz niezależne decyzje w wiadomości — jeśli są dwie, rozdziel albo
opuść jedną. **Blokujące przed opcjonalnymi; limit ~4 pytania** — jeśli
tematów jest więcej, wybierz najważniejsze, nie sklejaj.

1. Otwarcie, jedno zdanie: „przygotuję teraz zdjęcia, logo i ikonkę
   strony z tego, co mamy — kilka pytań".
2. **Blokujące**: rozstrzygnięcia ewidencji z opcjami (pokazać / nie
   pokazywać / poczekać na nowe zdjęcie); rola bez pliku („wrzuć 2–3
   zdjęcia na to miejsce, wybiorę"). Opcje pytają o fakt, nie podsuwają
   hipotezy, której ogląd nie potwierdza („wiem, która strona to przed —
   powiem", nie „z lewej to już po praniu — daj do galerii").
3. **Dobór z inwentarza** (raz): „masz więcej zdjęć — chcesz dorzucić
   kilka? wrzuć tu albo wskaż folder; jak nie, zostajemy przy tych".
   Nowe pliki: SHA-256 → duplikat = alias w Uwagach istniejącego wpisu
   (bez nowego wpisu, bez drugiego pytania o zgodę); prawa/zgody pytasz
   raz dla paczki „dla wszystkich, z wyjątkiem…"; partie po 10 z
   checkpointem; ogląd → wpis per plik pod opisową nazwą → selekcja
   (czytelne przed/po, jakość, brak obcych elementów, różnorodność).
   Kursant dostaje wynik, nie ranking; odrzucone zbiorczo, jednym zdaniem.
4. **Dodatki — najwyżej jedno pytanie i tylko, gdy jest dla nich
   miejsce**: G, gdy styl.md ma jawny slot grafiki generowanej albo
   firma.md niesie handoff logo; W, gdy `## Ruch` przewiduje wideo.
   **Slot bez zapisanego testu użyteczności nie jest miejscem.** W
   `styl.md ## Grafika i ikony` musi stać odpowiedź na pytanie: *jaką
   informację, emocję albo rozróżnienie ten zasób wnosi, czego nie daje
   prawdziwy materiał firmy?* Brak odpowiedzi = **nie pytasz kursanta
   o dodatek i nie generujesz** — zgłaszasz brak jako konflikt umowy do
   kroku stylu. Nie generujesz „bo slot jest w umowie": 18.08.2026
   wideo za 1,73 MB i ilustracja za 534 KB przeszły całą ścieżkę, po
   czym oba audyty uznały je za wypełniacz, który odbiera miejsce
   dowodowi. Sprawdź też **proporcję**: slot ma zapisaną proporcję,
   generujesz plik dokładnie w niej (rozjazd > 5% zgłaszasz, zanim
   powstanie plik — nie po).
   Bez jawnego miejsca **nie zadawaj nawet pytania o dodatki**; życzenie
   nowego tła → „to zmiana wyglądu,
   mówimy «zmień wygląd»". Pełny próg (Python, konto, klucz wklejany przez
   kursanta SAMODZIELNIE do pliku — nigdy do rozmowy, płatność z konta
   Kie.ai bez podawania kwot) w JEDNYM pytaniu wg kie-onboarding.md.
   Rekomendacja: bez dodatku, chyba że handoff logo. Po „nie" nie wracasz.
5. Zapis odpowiedzi **najpierw do opisy.md / firma.md**, potem użycie;
   checkpoint po każdej.

### 3. Rdzeń — obróbka (automat)

Per wiersz mapy, checkpoint `grafiki — obróbka (<slot>)`. Wyłącznie
wrapper (narzedzia.md §2), z katalogu projektu: orientacja → kadr
brzegów (tylko ze zlecenia styl.md albo dla identyfikującego **brzegu**;
element nie na brzegu → plik wypada, nie retusz) → `max-long` wg tabeli
wymiarów (§3; nigdy powiększaj) → JPEG q78 / PNG → sRGB → prywatne
metadane usunięte → zapis atomowy do `strona/img/` + rekord
`docs/grafiki/.audyt/<id>.json`. Logo: `--trim-alpha 8`, PNG. Favicon:
kadr do samego znaku → trim → zmniejszenie bez powiększania treści →
wycentrowanie na przezroczystym płótnie → osobne PNG
32×32/180×180/512×512 i osobne rekordy.
Składanki w całości; jeden rozmiar per rola (jedyny wyjątek: wariant
mobilny `-mobil` dla wyników ponad 1200 px w treści — narzedzia.md §3,
format-grafiki.md reguła 7); ten sam plik w dwóch
rolach o różnych wymiarach = dwa wyniki — chyba że źródło nie jest
większe od mniejszego z celów: wtedy oba wyniki byłyby identyczne, więc
powstaje jeden (z `max-long` większego slotu) i obsadza oba sloty.
**Po każdym pliku obejrzyj wynik** — bez wyjątku, także każdą z trzech
favicon osobno (32 w powiększeniu): kadr niczego nie uciął, orientacja,
składanka cała, znak logo cały. Każdą faviconę uruchom bezpośrednio z oryginalnego
`docs/grafiki/logo.<ext>`, z tym samym kadrem, trimem oraz
`--canvas-square` równym rozmiarowi wyniku; nie używaj przyciętego wyniku
pośredniego jako wejścia. Po logo i faviconach uruchom niezależną
kontrolę przezroczystych pikseli wg narzedzia.md. Manifest: jeden wiersz
per wynik, wszystkie kolumny z rekordu.
Windows: gałąź `untested` — nie mów „sprawdzone"; awaria zostawia
`w_toku`, rdzeń nietknięty.

### 4. Dodatki (tylko wybrane, wg kie-onboarding.md → kie.md → prompty.md)

Próg → Python z python.org (GUI) → `.venv-grafiki` + `requests` → `.env`
z pustą linią `KIE_API_KEY=` (`.gitignore`, `chmod 600`), otwarty
kursantowi w edytorze (`open -e` / `notepad`) — **klucz wkleja kursant
sam, nigdy do rozmowy**; Ty sprawdzasz tylko obecność, nie wartość → prompt z
palety styl.md → **zgoda „to płatne z Twojego konta" + klik, bez kwot** → zawsze `--task-file`
w `docs/grafiki/.zadania/`, ścieżka do szkicu manifestu PRZED czekaniem
→ ogląd wyniku (paleta, proporcje slotu, artefakty, „nie udaje
realizacji", nazwa znak po znaku) → magic bytes/alfa (nano-banana-2
`--format png --strict-format` dla alfy) → plik do `docs/grafiki/` +
wpis w opisy.md (`dopuszczone`, „wygenerowane AI, model, data") —
**wiersz wewnątrz tabeli ewidencji**, bezpośrednio pod jej ostatnim
wierszem, narzędziem edycji; nie doklejaj go na końcu pliku po tekście
(taki wiersz nie jest częścią tabeli i lint go odrzuca) → obróbka
wrapperem jak w rdzeniu → manifest „Wygenerowane" z dosłownym promptem.
Bezpośrednio przed każdym `edit` / `compose` / `remove-bg` i
`image-to-video` rozwiąż wszystkie ścieżki wejściowe: mogą wskazywać
wyłącznie plik oznaczony w opisy.md jako wygenerowany albo własne logo
(logo do wideo dodatkowo po zgodzie). Każda inna ścieżka, zwłaszcza
składanka lub zdjęcie klienta, przerywa wywołanie przed uploadem.
Do 2 poprawek promptu, każda z osobną zgodą (bez kwot). Logo: preferuj
sam symbol (nazwa tekstem HTML), realna alfa albo `remove-bg` (ImgBB,
zgoda) albo fallback symbol + tekst; wybrany → `docs/grafiki/logo.png`
+ zdanie i pozycja w „Do domknięcia" (logo powstało po stylu). Wideo:
tylko przy slocie w `## Ruch`; pętla `--first`=`--end`, kling std,
3–5 s, jawne `--aspect-ratio` slotu, bez dźwięku, w tle, poster przez
wrapper, ≤ ~3 MB (inaczej 3 s albo pytanie); wynik oglądasz i mierzysz
`sprawdz-wideo-macos.js` (kie.md „Wideo": wymiary, czas, brak dźwięku,
waga, klatki do oglądu, spójność pętli) — bez `ffmpeg`. Błędy 401/402 → po ludzku,
bez ponawiania; przerwanie → `recover`. Dodatek upadł, a kursant wybiera
„bez" → usuń szkic/task z mapy, zamknij kompletny rdzeń.

### 5. Trzy kontrole — kolejność wiążąca

1. **DOWODY i ZGODY**: każdy wynik ma źródło `dopuszczone`; nic z „Poza
   stroną…" nie ma wyniku; operacje tylko ze słownika; brak odbić
   (układ lewa/prawa vs notatka oglądu ORYGINAŁU); AI poza rolami
   dowodowymi; ewidencja uzgodniona w opisy.md; każdy wynik ma rekord
   z hashami wejścia i wyjścia zgodnymi z plikami.
2. **JAKOŚĆ z oglądu**: każdy wynik obejrzany (wszystkie trzy favicony,
   nie tylko skrajne) — kadr, orientacja, ostrość, składanka cała, logo
   cały znak, favicon czytelna w 32 px (powiększony podgląd), kolory jak
   w wejściu; AI bez artefaktów.
3. **MECHANIKA**: najpierw sprawdź, czy Python jest prawdziwy, **bez
   uruchamiania go** (narzedzia.md §5: na macOS `/usr/bin/python3` bez
   narzędzi deweloperskich to zaślepka otwierająca okno instalacji) —
   jeśli tak: `python3 "{baseDir}/scripts/sprawdz-grafiki.py" .`
   (tylko flaguje; „Nie znaleziono pliku" = błąd ścieżki, nie czytaj
   kodu) — a bez Pythona **ta sama lista ręcznie** (narzedzia.md §5:
   rekordy, `sprawdz-metadane-macos.js`, listing `strona/img/`). Przy
   starszym styl.md ostrzeżenie lintu o braku tabeli slotów NIE jest
   zaliczeniem: ręcznie porównaj mapę z pełną unią i dopiero zamknij.

Reguła powrotu: poprawka z 2 lub 3 cofa plik do 1.

### 6. Zamknięcie

1. Streszczenie po ludzku (3–4 zdania): ile zdjęć poszło, co z logo
   i ikonką, co i dlaczego poza stroną, co dogenerowano. **Komunikacja
   automatu**: „rozmiary, kompresję i porządek w plikach zrobiłem sam
   — nie musiałeś nic wybierać". Uczciwa zapowiedź: zobaczysz to na
   stronie przy budowie; jedno zdanie, gdzie gotowe pliki leżą, gdyby
   chciał je obejrzeć wcześniej (folder `strona/img` w folderze projektu,
   otwierany dwuklikiem — nic tam nie zmieniać).
2. `status.md`: `grafiki: zakończony`, `punkt_wznowienia: —`,
   `następny_krok_kursu: budowa`. Nowe pliki bez opisów w tresc.md
   (import, AI) → `nieaktualne: tresc` i `następny_krok_kursu: teksty
   (opisy nowych zdjęć), potem budowa` + jedno zdanie. Flagi `grafiki` /
   `grafiki-generowane` zdejmij tylko w zakresie, który przeszedł trzy
   kontrole. `następny_krok_kursu` zawsze wskazuje pierwszy wymagany krok
   w kolejności łańcucha. Na koniec dodatku: propozycja usunięcia użytych
   kluczy z `.env`.
3. Podpowiedz frazę: „napisz po prostu «zbudujmy stronę»".

## Tryb aktualizacji (gdy `grafiki: zakończony`)

- Nowe zdjęcie: ogląd → opisy.md (zgody, dedup) → oznacz istniejący
  manifest jako `grafiki` → obróbka → manifest → trzy kontrole → zdejmij
  własną flagę; pozostaw `nieaktualne: tresc` (opis) i `strona` (jeśli
  istnieje), a następny krok ustaw na teksty.
- Zmiana statusu zgody (np. oryginał zamiast zrzutu): nowy plik obejrzany
  i obrobiony, stary wynik usunięty ze `strona/img/`, manifest + opisy.md,
  przed zmianą oznacz istniejący manifest jako `grafiki`; po odświeżeniu
  i trzech kontrolach zdejmij tę flagę, propaguj `tresc` i `strona`.
- „Popraw plamę / odbij / wygeneruj zdjęcie kanapy" → odmowa jednym
  zdaniem (zasady 1 i 3) + propozycja zgodna. „Inne kolory tła AI" →
  jeśli dotyka palety, to zmiana STYLU; regeneracja w palecie — tutaj.

## Odświeżenie (`nieaktualne: grafiki` / `grafiki-generowane`)

Gdy są obie flagi, wykonaj jedną analizę różnic, ale rozlicz i zdejmij
każdą osobno. `grafiki`: odbuduj unię slotów, porównaj ze starym manifestem i rekordami;
powtórz **tylko** wyniki, którym zmieniło się źródło, status, slot,
wariant, wymiar, kadr lub parametry; usuń osierocone wyniki (źródeł nie
ruszaj). `grafiki-generowane`: regeneruj wyłącznie płatne wyniki zależne
od palety (zgoda przed klik, bez kwot), własne zdjęcia i rekordy bajt w bajt.
Każdą flagę zdejmij osobno po kontroli jej zakresu; propaguj `strona`.

## Sytuacje brzegowe

| Sytuacja | Zachowanie |
|---|---|
| firma bez zdjęć i bez logo | kompletna mapa „bez obrazu", nazwa firmy tekstem, brak ikonki; dodatki tylko przy slocie/handoffie, raz; zamknięcie do budowy bez słowa o „niepełnej" stronie |
| HEIC / obrócone / 12 MB | macOS: orientacja i metadane przez wrapper; HEIC nie został potwierdzony sondą — spróbuj lokalnie, a przy błędzie poproś o eksport JPEG/PNG. Windows: HEIC nieobiecany |
| element identyfikujący w kadrze | pytanie z opcjami; kadr tylko, gdy element w całości na brzegu; inaczej plik wypada — nigdy retusz |
| „odbij / popraw plamę / zrób ładniejsze" | odmowa jednym zdaniem + co wolno (zmniejszenie, jawny kadr brzegów) |
| stock albo AI „jak nasza kanapa" | odmowa (styl.md „Czego nie robimy", zasada 3) + ilustracja/tło przy slocie albo prośba o własne zdjęcie |
| kursant chce „od razu stronę" | rdzeń bez dodatków, tylko pytania blokujące |
| 50 zdjęć naraz | SHA-256 → partie po 10 z checkpointem, zgody raz z wyjątkami, status per plik, ogląd wszystkich unikalnych |
| seryjne „nie wiem" | zgoda → `wymaga potwierdzenia` (nie zgaduj); dobór → zapas / bez obrazu; dodatki „nie" i nie wracają |
| brak Pythona przy dodatku | instalator python.org + `.venv-grafiki` po zgodzie albo rezygnacja → rdzeń zamyka etap |
| przerwanie w trakcie płatnego renderu | plik stanu → `recover`; brak task_id po niejednoznacznej odpowiedzi → bez automatycznej ponownej próby |
| 401 / 402 / 429 Kie.ai | po ludzku (klucz / środki / limit) + co zrobić; rdzeń nie cierpi |
| wynik AI: złe magic bytes, logo bez alfy, literówka | nie do slotu, nie do wideo, nie do „akceptacji"; kolejna płatna próba tylko po osobnej zgodzie; fallback symbol + tekst |
| Windows | `powershell.exe -NoProfile -ExecutionPolicy Bypass -File …` (tylko ten proces); nie deklaruj „sprawdzone"; SVG/HEIC/WebP → jawny fallback |

## Czego ten skill NIE robi

- nie edytuje styl.md ani tresc.md; nie zmienia struktury strony
- nie retuszuje, nie odbija, nie generuje „realizacji"; `edit`/`compose`/
  `remove-bg` tylko dla plików wygenerowanych i własnego logo
- nie rysuje ikon SVG, nie robi animacji CSS, nie kompresuje wideo
- nie czyta `docs/dane-formalne.md`; nie wysyła zdjęć klientów nigdzie
- nie tworzy plików poza `strona/img/`, `docs/grafiki.md`, `docs/grafiki/`
  (nowe źródła, `.audyt/`, `.zadania/`) oraz — tylko po wyborze dodatku
  — `.env`, `.venv-grafiki/`, `.gitignore`; edytuje tylko `opisy.md`,
  `firma.md` (odpowiedzi, „Do domknięcia", agregat) i `status.md`.
  Deploy zawsze obejmuje wyłącznie `strona/`.
