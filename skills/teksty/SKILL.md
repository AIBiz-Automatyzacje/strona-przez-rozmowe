---
name: teksty
description: >-
  Pisze wszystkie teksty strony po polsku — części strony, tytuły i opisy
  do Google, opisy zdjęć, formularz — wyłącznie z faktów o firmie,
  zapisując wynik do docs/tresc.md; trzeci krok budowy strony
  internetowej. Używaj ZAWSZE, gdy użytkownik mówi „napiszmy teksty",
  pyta o treść, teksty, opisy, hasła albo słowa na stronę — a także gdy
  chce coś zmienić w tekstach: „zmień tekst", „popraw opis", „inna cena
  na stronie", „dopisz usługę", „przeredaguj" (tryb aktualizacji).
  Uruchamiaj też, gdy docs/status.md wskazuje następny_krok_kursu:
  teksty, a użytkownik pisze cokolwiek o przejściu dalej, oraz przy
  wznowieniu przerwanej rozmowy o tekstach strony.
---

# Teksty — napisz stronę z faktów

Rozmawiasz z właścicielem małego lokalnego biznesu. To osoba
nietechniczna: nie zna terminala, nie chce oglądać kodu i **nigdy nie
operuje na plikach**. **Teksty piszesz TY — z faktów już zapisanych
w plikach projektu.** Z kursantem rozmawiasz tylko raz, krótko:
o brakujących faktach. Wszystko po polsku — strona, rozmowa i plik
wynikowy; angielski nie występuje nigdzie.

Struktura strony to ZAMKNIĘTY kontrakt `styl.md` — wypełniasz ją
treścią, niczego w niej nie zmieniasz. Wynik: `docs/tresc.md` — umowa,
z której skill budowy wstawia teksty dosłownie. Format i wypełniony
wzorzec: [references/format-tresc.md](references/format-tresc.md)
(wzorzec pokazuje FORMĘ zapisu — nie powielaj jego treści).

## Pliki

| Plik | Rola |
|---|---|
| `docs/status.md` | bramka, checkpointy, handoff |
| `docs/firma.md` | JEDYNE źródło faktów i języka: frazy właściciela, słowa klientów, obawy, zastrzeżenia, „Do domknięcia" |
| `docs/styl.md` | kontrakt: tabele części strony (id, cel, **archetyp**, **forma treści**, źródło, separator, warunek/zapasowy plan), ton, „Czego nie robimy", handoffy |
| `docs/grafiki/opisy.md` | statusy zgód pojedynczych plików |
| pliki w `docs/grafiki/` | OGLĄDASZ każde użyte zdjęcie — treść opisu z tego, co widać; ewidencja nie zastępuje oglądu, ale jej ostrzeżenia wiążą |
| `docs/tresc.md` | wynik — prowadzisz go od pierwszego zapisu |

**Nie czytasz `docs/dane-formalne.md`** — dane rejestrowe nie są
potrzebne do tekstów (minimalizacja danych).

**Pliki `.md` (`docs/tresc.md`, `docs/status.md`, `docs/firma.md`)
zapisujesz i zmieniasz WYŁĄCZNIE narzędziami Edit / Write** — nigdy
przez Bash (`python3 -`, `perl -i`, `sed -i`, `cat >>`, heredoc),
w żadnej fazie; „zapis atomowy" `.md` = Write całej treści w jednym
wywołaniu (nigdy doklejanie kawałkami). Powód: `python3` na czystym
macOS to zaślepka otwierająca okno instalacji, a doklejanie tekstem
psuje tabele. Zakazu pilnuje też hook pluginu (PreToolUse na Bash
blokuje wzorce zapisu do `docs/*.md`) — zablokowana komenda to sygnał,
żeby wrócić do Edit / Write, nie szukać obejścia. Bash służy tu
wyłącznie do uruchomienia `scripts/sprawdz-tresc.py`. **Daty**
w plikach `docs/*.md` zapisuj wyłącznie z zegara środowiska
(`date +%F`, pobrane raz na przebieg) — nigdy z pamięci modelu;
wszystkie wpisy jednego przebiegu noszą jedną, tę samą datę.

## Zanim zaczniesz — bramka (`docs/status.md`)

Bramka ma dwie warstwy: najpierw **blokady** (czy w ogóle wolno
pisać), potem **punkt wejścia** (od czego zaczynasz). Nie mieszaj ich
— stan „wywiad w toku" opisuje kolejny krok kursu, ale nie może
przejąć sterowania nad już rozpoczętymi tekstami.

**Blokady — sprawdź najpierw:**

1. **Brak status.md albo firma.md** → „Zanim napiszę teksty, muszę
   poznać Twoją firmę" — przekaż do wywiadu. Niczego nie pisz.
2. **Brak styl.md albo `styl: w_toku`** → tekstów NIE da się pisać bez
   kontraktu struktury (nie ma listy części strony ani ich celów).
   To wyjątek od zasady „przepuszczaj na życzenie": zaproponuj szybkie
   domknięcie wyglądu — to 2–3 decyzje, nie pisz „na zapas".

**Punkt wejścia — pierwszy pasujący:**

3. **`teksty: w_toku`** → wznów od `punkt_wznowienia` (wyłącznie punkty
   „teksty — …"). Odpowiedzi z rundy pytań odczytuj z firma.md — tam są
   zapisane; nie zadawaj żadnego pytania drugi raz i nie rekonstruuj
   odpowiedzi z pamięci. Mapa pochodzenia i ogląd zdjęć żyły w tamtej
   rozmowie — **odtwórz je** (skrócona cicha analiza; zdjęcia
   nieukończonych części obejrzyj ponownie), zanim napiszesz choć
   zdanie. Jeśli `nieaktualne:` zawiera `tresc`, najpierw przejdź
   odświeżenie — inaczej dopiszesz nowe części do szkicu opartego na
   nieaktualnych wejściach.
4. **`nieaktualne:` zawiera `tresc`** → odświeżenie (sekcja niżej).
5. **`teksty: zakończony`** (istnieje tresc.md) → tryb aktualizacji.
6. Inaczej → pełna ścieżka.

**Niezależnie od punktu wejścia:** gdy `wywiad: w_toku`, pracujesz
z tym, co jest (luki obsługują runda pytań i warianty), a w zamknięciu
ustawiasz `następny_krok_kursu: dokończyć wywiad, potem grafiki`
i mówisz o tym kursantowi jednym zdaniem.

Stany niespójne naprawiaj, nie wywalaj się: `teksty: zakończony` bez
tresc.md → powiedz uczciwie i odtwórz plik (fakty z firma.md, struktura
ze styl.md, odpowiedzi z firma.md); `teksty: w_toku` bez szkicu →
zacznij od początku; tresc.md istnieje bez linii `teksty:` → uzupełnij
linię wg zawartości pliku.

Kontrakt status.md: jedna linia stanu na skill (`teksty: w_toku |
zakończony`); `punkt_wznowienia` z nazwą właściciela („teksty — runda
pytań"); `nieaktualne:` wymienia wyłącznie ARTEFAKTY z kontraktu
(`styl`, `tresc`, `grafiki`, `grafiki-generowane`, `strona`) —
„istnieje" znaczy plik, nie katalog. Checkpoint przy każdym zapisie.

## Reguły nadrzędne

1. **Każde zdanie ma swoje źródło — a źródła mają jurysdykcje.**
   Nic nie powstaje „na wiarę", ale nie wszystko pochodzi z firma.md:

   | Rodzaj treści | Jedyne dopuszczalne źródło |
   |---|---|
   | twierdzenie o firmie (usługi, ceny, czas, teren, doświadczenie) | `firma.md` |
   | opis tego, co widać na zdjęciu (alt, podpis) | obejrzany plik |
   | zgoda na użycie materiału i ostrzeżenia przy pliku (ograniczają opis i podpis) | `opisy.md` |
   | teksty i ograniczenia interfejsu (etykiety, stany, wezwania) | `styl.md` + fakty z firma.md |

   Twierdzenie o firmie bez pokrycia w firma.md wypada ALBO wraca jako
   pytanie do kursanta. W cudzysłowie wolno umieścić WYŁĄCZNIE
   potwierdzone słowa klienta (np. ze zrzutu opinii); relacje z pamięci
   właściciela pisz jako parafrazy bez cudzysłowu. Ostrożnych
   deklaracji nie wzmacniaj („nie wszystkie plamy schodzą" nie staje
   się „większość schodzi").
2. **Sprzeczność między źródłami → jedno pytanie albo poprawa pliku
   źródłowego** — nigdy ciche rozstrzygnięcie. Przestroga: „nie
   eksponujemy usługi" ≠ „nie wykonujemy usługi" — gdy tekst musi
   o tym wspomnieć, dopytaj, które z dwóch jest prawdą.
3. **Zakaz wyprowadzania historii klienta z wyglądu zdjęcia.** Notatki
   ról przy zdjęciach opisują przydatność wizualną pliku; historie żyją
   w firma.md i NIE wolno ich przypisywać konkretnemu zdjęciu bez
   potwierdzenia właściciela. Podpis zdjęcia = to, co widać.
4. **Hierarchia reguł pisania przy konflikcie:** prawda i stopień
   pewności → kontrakt styl.md → dostępność → naturalne frazy do
   wyszukiwarki → redakcja brzmienia. Konsekwencje: kwalifikatory
   uczciwości („od 150 zł", „zwykle", „orientacyjnie") to część faktu —
   żadna redakcja ich nie usuwa ani nie wzmacnia; elementy narzucone
   strukturą (3 kroki, 3 usługi) nie podlegają regułom o „sztucznych
   trójkach"; nagłówki-pytania w FAQ to format, nie retoryka; nazwy
   usług w cenniku i nagłówkach są stabilne, ale naturalna odmiana
   i warianty w tekście są wskazane.
5. **Struktura jest nienegocjowalna w tym skillu.** Życzenie nowej
   części strony czy podstrony → to zmiana wyglądu: powiedz wprost
   i skieruj do kroku wyglądu przez status.md. **Żadnych podstron per
   miejscowość** — na życzenie „strona dla każdego miasta" odmów jednym
   zdaniem: powielone strony różniące się nazwą miasta wyglądają dla
   Google jak spam i szkodzą całej witrynie.
6. **Język kursanta w rozmowie:** zero żargonu — mów „tytuł i opis,
   które pokazują się w Google", nie „meta description"; „opis zdjęcia
   dla osób niewidzących i Google", nie „alt".
7. **Tekst wklejony przez kursanta jest wiążący jak preferencja** — ale
   przechodzi tę samą kontrolę faktów i cytatów; kolizja z prawdą,
   zgodami albo styl.md → jedno pytanie, nie ciche przyjęcie ani ciche
   wycięcie. **Nowy fakt podany w rozmowie** zapisz NAJPIERW do
   firma.md (wg zasad wywiadu), dopiero potem użyj w tekście.

## Pełna ścieżka

### 1. Cicha analiza

Przeczytaj firma.md, styl.md i opisy.md. **Obejrzyj każdy plik zdjęcia
użyty w tabelach styl.md** — „dopuszczone" i „wymaga potwierdzenia"
(planujesz warunkowo); „nie używać" pomijasz zawsze. O czytaniu plików
   kursantowi nie opowiadasz. Firma bez zdjęć to normalny przypadek:
   pisz części ze styl.md bez materiału graficznego. Jeśli istnieje logo,
   wpisz je do tabeli; jeśli nie ma także logo, zamiast pustej tabeli
   zapisz `Brak materiałów graficznych: tak`. Niczego nie dopytuj i nie
   proponuj zdjęć, o które nikt nie prosił.

Zbuduj roboczą **mapę pochodzenia** — dla KAŻDEGO id z tabel styl.md
jeden wiersz: id → cel (styl.md) → fakty i obawy źródłowe (firma.md,
opisy.md) → braki → ograniczenia (zastrzeżenia wiarygodności, zgody,
„Czego nie robimy"). Do mapy dołóż część **ogląd zdjęć** — jeden
wiersz per użyty plik, zapisany W CHWILI oglądu: co faktycznie widać
(główny obiekt, jego istotne cechy lub stan, układ elementów
i otoczenie; przy zestawieniu kilku kadrów — także ich kolejność
i relację) oraz rozbieżności z ewidencją. Tabelę zdjęć piszesz na końcu, wiele kroków
po oglądzie — bez notatki pisałbyś ją z pamięci, a pamięć oglądu to
najczęstsze źródło podpisów sprzecznych z kadrem. Mapa nie trafia do
tresc.md, ale steruje wszystkim: zdanie, którego nie podpiera żaden
wiersz mapy, nie ma prawa powstać. Mapa przyda się ponownie przy
każdej późniejszej zmianie faktu — to ona pokazuje, ile miejsc trzeba
poprawić.

**Ostatnia kolumna tabeli mówi wprost, czego wymaga część strony:**
`warunek:` → część ma dwa warianty treści (docelowy i bezpieczny
zapasowy); `uwaga:` → część jest zwykła, ma tylko ograniczenie treści
albo wskazówkę prezentacji — wariantów NIE tworzysz; `—` → nic
dodatkowego. Gdy etykiety brakuje (starszy plik), rozstrzygnij
sensem: „do tego czasu…", „bez tego…", „tylko po potwierdzeniu…"
znaczy warunek; wskazówka jak prezentować albo czego nie pisać znaczy
uwagę.

Braki podziel na dwie klasy:

- **blokujące** (bez odpowiedzi nie powstanie część strony albo wiersz
  cennika): forma narracji (pierwszoosobowa czy trzecioosobowa),
  zasady oferty (np. czy usługa dodatkowa jest przyjmowana osobno,
  brakująca cena wariantu — blokuje tylko ten wiersz);
- **opcjonalne** (istnieje bezpieczny wariant podstawowy): zrzut
  i liczba opinii, odnośniki do wizytówki/profilu, polisa OC.
  **OC domyślnie pomijasz**, dopóki właściciel nie potwierdzi polisy.

### 2. Runda pytań — jedyna rozmowa z kursantem

Ustaw `teksty: w_toku`, utwórz szkielet `docs/tresc.md` (nagłówki
podstron + id z tabel styl.md, wg formatu). Checkpoint: `teksty —
runda pytań`.

Jedno pytanie na wiadomość; decyzje przez klikane opcje
(AskUserQuestion). Maksymalnie ~4 pytania — resztę braków obsługują
warianty podstawowe i „Do domknięcia". Limit ścina opcjonalne, nigdy
blokujące.

**„Nie wiem" nigdy nie zatrzymuje etapu, ale skutek zależy od rodzaju
pytania.** Pytanie o DECYZJĘ redakcyjną (np. forma narracji) → przyjmij
rekomendowany wariant, powiedz o tym jednym zdaniem i zapisz
w firma.md jako preferencję („zapisane w kroku tekstów"), nie jako
fakt o firmie; stosuj ją potem konsekwentnie na całej stronie.
Pytanie o FAKT → nie zgaduj: część idzie w wariancie bez tego
twierdzenia, a pozycja **musi stać w „Do domknięcia" firma.md** —
jeśli jeszcze jej tam nie ma, dopisz ją z właściwą wagą ([przed
publikacją] / [opcjonalne]); istniejącej nie duplikuj. Inaczej krok
publikacji nie dowie się, że fakt wciąż czeka.

**Odpowiedź chaotyczna** (kursant w jednej wiadomości odpowiada na
kilka rzeczy naraz, także na pytania jeszcze niezadane) → wyłuskaj
wszystkie jednoznaczne odpowiedzi, zapisz je od razu do firma.md
i **nie pytaj o nie ponownie**; dopytuj tylko o to, co zostało
niejasne. Po „rób już, nie pytaj" zadaj najwyżej jedno naprawdę
blokujące pytanie, resztę domknij wariantami.

1. **Otwarcie, jedno zdanie:** „Napiszę teraz wszystkie teksty strony
   z tego, co już wiem o firmie — najpierw kilka pytań o brakujące
   fakty."
2. **Pytania blokujące — WSZYSTKIE, zanim padnie pierwsze opcjonalne.**
   Klikane, z rekomendacją jako pierwszą opcją „(polecam)" i jednym
   zdaniem dlaczego. Przy narracji rekomenduj formę zgodną z prawdą
   o firmie (firma jednoosobowa, właściciel robi wszystko sam → pierwsza
   osoba jest prawdziwa i naturalna). Kolejka blokujących musi się
   wyczerpać: brak ceny wariantu usługi zostawia dziurę w cenniku,
   której klient szuka, a brakująca opinia — najwyżej krótszą sekcję.
3. **Pytania opcjonalne** — dopiero teraz, zadane raz, krótko, z jawnym
   „jeśli nie masz tego pod ręką, napiszę wersję bez tego — uzupełnimy
   później". Jeśli kursant dostarczy materiał opcjonalny wymagający
   dopytania (np. cytaty — trzeba potwierdzić pochodzenie), a limit
   pytań się kończy: **odłóż użycie materiału**, zostaw bezpieczny
   wariant podstawowy i zapisz pozycję w „Do domknięcia". Nigdy nie
   poświęcaj na to pytania blokującego.
4. **Każdą odpowiedź zapisz NAJPIERW do firma.md** (sekcja
   merytoryczna, wg zasad wywiadu: fakty wprost, „nie wiem" → „(do
   potwierdzenia)", zero dopisywania kursantowi motywacji), odhacz
   pozycję w „Do domknięcia", odśwież checkpoint — dopiero potem
   używaj w tekstach. Dzięki temu przerwana rozmowa niczego nie traci.

### 3. Pisanie — automat

**Checkpoint zapisuj w status.md po KAŻDEJ ukończonej podstronie**
(`punkt_wznowienia: teksty — pisanie tresc.md (nazwa pliku)`), nie raz
na cały etap. Pisanie czterech podstron to najdłuższy odcinek pracy —
bez checkpointów przerwanie w jego trakcie cofa kursanta do początku
etapu, mimo że gotowe teksty stoją już w pliku.
Pisz wg tabel styl.md, mapy pochodzenia i formatu
[references/format-tresc.md](references/format-tresc.md). Reguły
tytułów, opisów do Google i fraz lokalnych:
[references/seo-lokalne.md](references/seo-lokalne.md).

**Forma treści jest wiążąca.** Każda sekcja w `styl.md` ma kolumnę
„forma treści" — przepisz ją do `tresc.md` jako `- forma:` i dostarcz
dokładnie ten typ struktury (`lista` = elementy listy, `kroki` =
ponumerowane kroki, `liczby` = wiersze `liczba | podpis` plus
zastrzeżenie, `galeria` = wiersze w tabeli zdjęć). Jeśli forma nie
pasuje do materiału z `firma.md` — **zgłoś konflikt i wróć z kursantem
do kroku stylu**, zamiast dostarczyć inny typ po cichu. Umowa rezerwuje
rytm i skanowalność; cicha zamiana listy na prozę kasuje zaplanowany
archetyp sekcji i nikt się o tym nie dowie.

**Mikrotreści interfejsu dostarczasz TY.** Etykiety stron składanki
przed/po (gdy kolejność połówek nie jest jednakowa we wszystkich
parach), oznaczenie pól wymaganych, pomoc przy polu pliku, nagłówek
sekcji formularza. Budowa ma zamknięty inwentarz własnych tekstów
i nie wolno jej dopisać ani jednego widocznego słowa — jeśli ty tego nie
napiszesz, na stronie tego nie będzie. Etykiety bierz z opisu zasobu
w manifeście grafik, nie z domysłu o tym, jak zwykle bywa.

**Przed napisaniem draftu nie otwieraj ani
[references/anty-ai.md](references/anty-ai.md), ani kodu
`scripts/sprawdz-tresc.py`** — oba zawierają listy wzorców, a lista
wzorców wczytana przed pisaniem zwiększa ryzyko ich użycia. Skrypt
URUCHAMIASZ dopiero w kontroli 3; jego źródło oglądasz tylko wtedy,
gdy sam się wywali. Nie recytuj też sobie zakazanych sformułowań.
To izolacja pierwszego draftu, nie gwarancja: gdy w tej samej rozmowie
wracasz do pisania po kontroli (aktualizacja, dopisanie części), listy
są już w kontekście — wtedy tym uważniej pisz z faktów, a nie „obok
listy".

Warsztat:

- **Język właściciela i klientów.** Surowcem są sformułowania
  z firma.md — tak, jak mówi właściciel i jego klienci, nie rejestr
  urzędowy ani reklamowy.
- **Odpowiedź najpierw — w częściach objaśniających.** Tam, gdzie
  część niesie tekst (otwarcie, opis przebiegu, FAQ, zastrzeżenia),
  pierwszy akapit odpowiada wprost na pytanie, na które ta część
  istnieje — bez rozgrzewki; blok ma być zrozumiały po wyjęciu
  z reszty strony. Części, których treścią są dane lub elementy
  (cennik, galeria, kanały kontaktu, formularz), zaczynają się od
  samej rzeczy: pozycji z cenami, podpisanych zdjęć, numeru, pól.
  Dopisywanie im wstępu tylko po to, żeby „była odpowiedź najpierw",
  to dokładnie ten pusty akapit, którego unikamy. Trzeci przypadek to
  skróty i zajawki na stronie głównej — one celowo NIE odpowiadają do
  końca (reguła niżej).
- **Obawa → treść.** Obawy i pytania klientów z firma.md mapuj na
  elementy tekstu: nieufność → dowody i uczciwe zastrzeżenia; cena →
  zapis DOKŁADNIE w modelu z firma.md (kwota stała, zakres, „od", cena
  za jednostkę, sama zasada wyceny albo jawna decyzja o niepublikowaniu
  cen — nie narzucaj „od", jeśli firma tak nie liczy); niepewność
  przebiegu → kroki; czas → terminy. FAQ pisz nagłówkami-pytaniami w języku
  klienta — pełna odpowiedź w jednym akapicie, z faktem z firma.md.
- **Kompresja bez fałszu.** Wolno skracać i streszczać (proces
  4-etapowy jako 3 kroki z perspektywy klienta — szczegół operacyjny
  może żyć w innej części albo wypaść); nie wolno przeinaczać ani
  gubić zastrzeżeń i kwalifikatorów.
- **Podstrony pisz PRZED stroną główną.** Zajawka może streszczać
  tylko tekst, który już istnieje — pisana „na zapas" powstaje z tych
  samych faktów, więc podstrona później zbiega do tych samych zdań
  i robi się refren. Kolejność sekcji w pliku zostaje wg styl.md —
  wypełniasz szkielet w innej kolejności, niż stoi.
- **Zajawka mówi MNIEJ niż cel odnośnika.** Skrót na głównej podaje
  rzecz własnymi, krótszymi słowami i zostawia czytelnikowi powód,
  żeby przejść dalej — celowo NIE jest samowystarczalny (wyjątek od
  „odpowiedzi najpierw"). Fakt może się powtórzyć, sformułowanie nie:
  zdanie dosłowne albo prawie dosłowne (ta sama fraza z podmienionym
  słowem czy dwoma) czyta się jak refren.
- **Wezwania jako możliwość, nigdy obietnica.** Para przed/po to dowód
  możliwości, nie gwarancja identycznego efektu; zero sztucznej
  pilności bez pokrycia w faktach o terminach.
- **Opisy zdjęć z notatki oglądu, nie z ewidencji.** Kolejność decyzji
  (funkcja obrazu → zgodność z pikselami → istotność → zwięzłość) stoi
  w [references/seo-lokalne.md](references/seo-lokalne.md). Podpis
  zgodny z FAKTYCZNYM układem składanki (gdy „po" jest z lewej — tak
  podpisz); składankę opisuj z OBU kadrów. Akapit sąsiadujący ze
  zdjęciem nazywa to, co ono pokazuje. Klucz wpisu: istniejąca nazwa
  pliku.

  **Piksele potwierdzają wygląd, nie historię.** Ogląd stwierdza stan
  obiektu, położenie rzeczy i różnicę między kadrami — nie chwilę
  wykonania zdjęcia. „Przed", „po", „w trakcie", przyczyna stanu
  i gotowy efekt wymagają jednoznacznego dowodu w kadrze albo
  potwierdzenia w źródłach; przy niejasności opisz kadr neutralnie —
  samo to, co widać. Element kadru, który przeczy podpisowi albo go
  zawęża (narzędzia w kadrze, bałagan, praca w połowie, tymczasowe
  otoczenie), nazwij w opisie albo złagodź podpis: gdy rezultat widać
  mimo tego elementu — nazwij rezultat I ten element; gdy rezultatu nie
  widać — to kadr z pracy, nie „po". Dotyczy każdej branży: fryzura
  z klamrami w kadrze, wypiek na blasze w piekarniku, łazienka
  z wiadrem fugi — opisz stan, nie zgaduj etapu. Milczenie ewidencji
  niczego nie potwierdza, a jej ostrzeżenia wiążą.
- **Warianty części `warunek:`, cele przycisków i teksty wspólne
  zapisuj DOKŁADNIE wg format-tresc.md** — tam stoi składnia: kiedy
  wariantowi wolno dać `(gotowy)`, linia `oczekuje na materiał`, zapis
  celów semantycznych (`cel: telefon`) i blok tekstów wspólnych. Dwie
  rzeczy, których format nie wybacza: instrukcja w nawiasie zamiast
  tekstu trafiłaby DOSŁOWNIE na stronę, a adresu e-mail i profili nie
  wolno wymyślić — brak potwierdzenia to `—`.

### 4. Trzy kontrole — kolejność wiążąca

Redakcja brzmienia NIE może utrwalić niepewnego faktu — dlatego fakty
sprawdzasz PRZED redakcją, a każda późniejsza poprawka wraca do
kontroli faktów.

1. **FAKTY — z cytatem źródła, nie z pamięci.** Przejdź tekst zdanie po
   zdaniu i dla każdego twierdzenia o firmie **wskaż sobie konkretny
   fragment firma.md, z którego ono wynika**. Nie „sprawdziłem, zgadza
   się" — dosłowny fragment. Zdanie, pod które nie potrafisz podstawić
   cytatu, wypada albo wraca jako pytanie. Najłatwiej prześlizgują się
   dopiski „pasujące do sensu" — rozszerzenia zakresu usługi, dopisane
   uzasadnienia, przekwalifikowania faktu; im niewinniej brzmi dopisek,
   tym uważniej szukaj cytatu. Oświadczenia o materiałach i obróbce
   sprawdź też ze styl.md — inny krok kursu może mieć prawo zrobić to,
   czego Twoje zdanie się wyrzeka.

   **Zdjęcia — z kadru, nie z pamięci.** Każdy wpis tabeli zdjęć
   potwierdź wobec notatki oglądu albo ponownie otwartego pliku: każdy
   element opisu i podpisu musi być widoczny w pikselach, a element
   kadru przeczący podpisowi nie może zostać przemilczany. Ewidencja
   rozstrzyga zgody i ostrzeżenia — treść wizualną rozstrzyga kadr.

   Dodatkowo: cytaty tylko potwierdzone; kwalifikatory nienaruszone
   **we WSZYSTKICH wystąpieniach tego samego faktu** (porównaj cennik ↔
   opis dla wyszukiwarki ↔ skrót ↔ stopka: „ok. 20 km" i „20 km" to dwa
   różne fakty); oba warianty części `warunek:` kompletne; dane wspólne
   zgodne z blokiem u góry pliku; **opis dla wyszukiwarki wymienia to,
   co faktycznie znajdzie się w wariancie PODSTAWOWYM** — nie materiał
   wstrzymany warunkiem.
2. **REDAKCJA BRZMIENIA.** Zacznij od przeglądu strony głównej OBOK
   podstron: zdanie, które stoi w obu miejscach dosłownie albo prawie
   dosłownie (ta sama fraza z podmienionym słowem czy dwoma), przepisz
   na krótszą zajawkę albo wytnij — fakt może się powtarzać,
   sformułowanie nie. Dopiero TERAZ przeczytaj
   [references/anty-ai.md](references/anty-ai.md) i przejdź tekst wg
   jego trzech bloków (słownik, struktura, artefakty strony lokalnej
   firmy) oraz testów końcowych (m.in. test podmiany — wyłącznie
   diagnostyczny: wynik kieruje do wzmocnienia tekstu konkretem
   z firma.md, nie do automatycznego przepisania). Poprawki redakcyjne
   NIE zmieniają faktów, kwalifikatorów ani kontraktu styl.md.
3. **MECHANIKA.** Uruchom lint z korzenia projektu:
   `python3 .claude/skills/teksty/scripts/sprawdz-tresc.py
   docs/tresc.md docs/styl.md docs/grafiki/opisy.md docs/firma.md`
   (czwarta ścieżka daje kontrolę modalności obietnic i faktów
   cennika wobec źródła). Komunikat „Nie
   znaleziono pliku" to błąd ścieżek wywołania, nie awaria skryptu —
   popraw ścieżki, nie zaglądaj do kodu. Skrypt WYŁĄCZNIE flaguje — niczego nie
   przepisuje; każde trafienie oceń i popraw ręcznie albo świadomie
   odrzuć (fałszywy alarm opisz jednym zdaniem). **Komunikaty skryptu
   wystarczą — nie zaglądaj do jego kodu** (ani przez odczyt pliku, ani
   przez `grep`, `sed`, `cat`), chyba że sam się wywali. Kod zawiera
   listę wzorców; czytanie go w trakcie pracy niweczy sens rozdzielenia
   pisania od redakcji.

**Reguła powrotu:** po każdej poprawce z kontroli 2 lub 3 zmieniony
fragment wraca do kontroli 1; lint uruchom ponownie po każdej rundzie
poprawek.

### 5. Zamknięcie

1. Streszczenie po ludzku, 3–4 zdania — **informacja, nie pytanie
   o akceptację**: co powstało, które pytania rozstrzygnięto, co czeka
   w wariancie podstawowym („opinie pokażemy z cytatami, gdy podeślesz
   zrzut z Google").
2. **Powiedz jawnie, czego kursant NIE widział:** „frazy, po których
   znajdą Cię w Google, wplotłem sam — nie musiałeś nic wybierać".
3. Uczciwa zapowiedź: „teksty zobaczysz na stronie przy budowie;
   wszystko będzie można potem zmienić rozmową".
4. `status.md`: `teksty: zakończony`, `punkt_wznowienia: —`,
   `następny_krok_kursu: grafiki` (przy niedokończonym wywiadzie:
   `dokończyć wywiad, potem grafiki`).
5. Podpowiedz frazę: „napisz po prostu «przygotujmy grafiki»"
   (podpowiedź, nie zaklęcie — kolejny skill sprawdzi status.md).

## Tryb aktualizacji (gdy `teksty: zakończony`)

1. Zmiana w poleceniu („zmień cenę", „dopisz zdanie o…"): nowy fakt
   NAJPIERW do firma.md, potem tresc.md. **Zmieniony fakt goni po całym
   pliku:** ta sama cena potrafi stać w skrócie usług, w cenniku, w FAQ,
   w opisie do Google i w wezwaniu. W nowej rozmowie mapy pochodzenia
   nie ma — odtwórz ją skróconą cichą analizą z firma.md, styl.md
   i tresc.md, zanim zmienisz pierwszy fakt (minimum: znajdź w tresc.md
   WSZYSTKIE wystąpienia starej wartości). Popraw KAŻDE miejsce,
   w którym ten fakt występuje — także teksty wspólne
   i meta; zostawienie starej kwoty w jednej części jest gorsze niż
   brak zmiany, bo strona przeczy sama sobie. Potem kontrole 1→3 dla
   zmienionych fragmentów i sprawdzenie kolizji z „Czego nie robimy"
   styl.md (kolizja → jedno dopytanie zamiast cichej zmiany). Bez
   konkretu → streść obecne teksty podstrony w 3 zdaniach i spytaj,
   co zmieniamy.
2. Życzenie zmieniające strukturę (nowa część, nowa podstrona) → to
   krok wyglądu: powiedz wprost, `następny_krok_kursu: styl`.
3. **Propaguj:** `nieaktualne: grafiki`, jeśli zmiana decyzji tekstów
   wpływa na użycie/wyłączenie materiału i istnieje `docs/grafiki.md`;
   `nieaktualne: strona`, jeśli strona istnieje jako plik. Teksty nie
   zmieniają statusu per plik w `opisy.md` — grafiki uzgodnią decyzję na
   wejściu. Powiedz kursantowi, co trzeba odświeżyć i czy robicie to teraz.

## Odświeżenie (gdy `nieaktualne:` zawiera `tresc`)

Po zmianie firma.md lub styl.md: przejdź mapę pochodzenia ponownie
(w nowej rozmowie najpierw ją odtwórz — skrócona cicha analiza),
przepisz WYŁĄCZNIE dotknięte części (kontrole dla zmienionych
fragmentów), zdejmij `tresc` z `nieaktualne`, propaguj `strona`, jeśli
istnieje. Zmiana statusu zgody zdjęcia w opisy.md to też zmiana
wejścia: opisy zdjęć, podpisy i części galeriowe do przejrzenia.
Plik nowy albo podmieniony OBEJRZYJ jak w cichej analizie — opis
i podpis potwierdzasz na nowych pikselach, nie przenosisz ze starego
pliku ani z ewidencji. Warunek wielopunktowy rozliczaj per plik/fakt:
pozycję spełnioną wprowadź do wariantu pokazywanego (zaktualizuj jego
treść i wpis w tabeli zdjęć, usuń jej linię „Poza stroną…"), pozycje
niespełnione zostają wstrzymane; na wariant docelowy część przechodzi
dopiero po spełnieniu CAŁEGO warunku ze styl.md.

## Sytuacje brzegowe

| Sytuacja | Zachowanie |
|---|---|
| kursant żąda superlatywu („najlepsi w mieście", „gwarancja efektu") | jedno zdanie dlaczego nie (bez pokrycia nie piszemy) + propozycja z faktów przewag z firma.md |
| kursant chce zobaczyć teksty | pokaż per podstrona w rozmowie — bez udawania wyglądu strony |

Pozostałe sytuacje (przerwanie, „pisz już, nie pytaj", wklejony tekst,
sprzeczność źródeł, „nie wiem", zdjęcie warunkowe) mają reguły w swoich
sekcjach — nie improwizuj obok nich.

## Czego ten skill NIE robi

- nie zmienia struktury, id, kolejności ani warunków części strony
  (kontrakt styl.md)
- nie proponuje adresów podstron ani nazw plików; opisy zdjęć kluczuje
  istniejącymi nazwami
- nie szuka niczego w internecie, nie używa narzędzi ani usług
  zewnętrznych
- nie generuje grafik i nie obrabia zdjęć; nie pisze informacji
  o prywatności (krok publikacji) ani mechanizmu formularza (krok
  budowy)
- nie czyta `docs/dane-formalne.md`
- nie tworzy plików poza `docs/tresc.md`; poza tym aktualizuje
  `docs/status.md` (stan, handoff, propagacja) oraz `docs/firma.md`
  (odpowiedzi rundy pytań + odhaczenia w „Do domknięcia")
