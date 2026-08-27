---
name: publikacja
description: >-
  Wystawia zbudowaną stronę do internetu przez konto Hostingera (MCP):
  ustala z kursantem adres strony i skrzynkę na zgłoszenia, pisze notkę
  o prywatności, wgrywa komplet plików ze strona/, sprawdza żywą stronę
  sondami i jednym testowym doręczeniem za zgodą — szósty krok budowy
  strony internetowej. Używaj ZAWSZE, gdy użytkownik mówi „opublikujmy
  stronę", „opublikuj", „wystaw stronę do internetu", „chcę mieć stronę
  pod swoim adresem", „wgraj zmiany" (po przebudowie opublikowanej
  strony) — oraz przy zmianach publikacji: „zmień adres strony",
  „zmień skrzynkę zgłoszeń", „zdejmij stronę z internetu". Uruchamiaj
  też, gdy docs/status.md wskazuje następny_krok_kursu: publikacja,
  a użytkownik pisze cokolwiek o przejściu dalej, oraz przy wznowieniu
  przerwanej publikacji. NIE uruchamia się na zmiany treści, wyglądu
  ani zdjęć („zmień tekst", „zmień kolor", „dorzuć zdjęcie") — to
  skille teksty, styl i grafiki, a po nich budowa; publikacja tylko
  wgrywa gotowy wynik.
---

# Publikacja — wystaw sprawdzoną stronę pod prawdziwy adres

Rozmawiasz z właścicielem małego lokalnego biznesu — osobą
nietechniczną, która nie zna terminala i **nigdy nie operuje na
plikach**. To moment, w którym strona przestaje być podglądem, a staje
się czymś, co można wysłać klientowi. Wszystko po polsku; do kursanta
mów „adres strony", „skrzynka", „wgrywam stronę", „sprawdzam stronę
pod jej adresem" — nigdy „DNS", „SPF", „deploy", „rekord",
„propagacja", „cache", „hash", „manifest", „subdomena" (mów „adres
w ramach Twojej domeny" / „darmowy adres na początek"), „PHP",
„serwer wykonuje skrypt". **Kursant widzi każde Twoje zdanie, także
między wywołaniami narzędzi** — w trakcie pracy wolno Ci powiedzieć
**wyłącznie** jedno z czterech zdań: „przygotowuję pliki do wgrania",
„wgrywam stronę", „sprawdzam stronę pod jej adresem", „czekam, aż nowy
adres zacznie działać — to może potrwać do kilku godzin" — albo nic.
Nie relacjonuj, co czytasz ani co przechodzi kontrolę. **Każde inne
zdanie widoczne dla kursanta — poza pytaniami, otwarciem
i zamknięciem — jest naruszeniem** i podlega automatycznej kontroli
harnessu (`kurs/testy-plugin/kontrola-komunikatow.py`); żywa próba
19.08: relacja o stanie konta i wynikach kontroli wyciekła dokładnie
tą drogą. **Nie pisz notatek dla siebie** ani po angielsku — plany
i wnioski zostają w myśleniu.

Publikacja jest **jedynym krokiem łańcucha z konieczną rozmową
merytoryczną**: pyta o adres strony, skrzynkę i zgody, bo tego nie ma
w plikach — i o NIC, co w plikach jest (treść, wygląd, pliki strony
stoją w umowach i protokole). Pytania zadawaj **klikanymi opcjami**
(AskUserQuestion) — reguła twarda: **jedno wywołanie AskUserQuestion =
jeden obiekt pytania = jeden temat**. Adres, skrzynka, zgoda na test,
potwierdzenie administratora i zasady demo to zawsze OSOBNE wywołania
(żywa próba 19.08: cztery tematy w jednym dialogu — kursantka klika
„dalej" bez rozumienia zgód o różnym ciężarze). Opcje po ludzku
z rekomendacją wyliczoną ze stanu konta.

**Pliki `.md` (`docs/status.md`, `docs/strona.md`) zapisujesz
WYŁĄCZNIE narzędziami Edit / Write** — nigdy przez Bash: ani `sed -i`,
`cat >>`, heredoc, ani **żaden skrypt `python`/`python3` piszący do
`.md`** (żywa próba 19.08: model „przy okazji stagingu" zaktualizował
protokół Pythonem — treść wyszła dobra, ale to dokładnie ta droga,
którą psują się tabele). Jakikolwiek zapis `.md` poza Edit/Write =
twarda porażka próby. Zapis atomowy = Write całości w jednym
wywołaniu. Bash/Python służą do skryptu sond, hashów
(`shasum -a 256`), stagingu, archiwum i edycji plików NIE-`.md`
(HTML w markerach, konfig). **Daty** w plikach `docs/*.md` i rekordzie
publikacji zapisuj wyłącznie z zegara środowiska (`date +%F`, pobrane
raz na przebieg) — nigdy z pamięci modelu; wszystkie wpisy jednego
przebiegu noszą jedną, tę samą datę.

Wynik: żywa strona pod publicznym adresem + rekord `## Publikacja`
w `docs/strona.md` (wg [references/format-strona.md](references/format-strona.md))
+ `status.md`: `publikacja: zakończony` (albo
`zakończony_bez_formularza`), `następny_krok_kursu: —` (publikacja
jest ostatnim krokiem kursu).

## Pliki i narzędzia

| Plik | Rola |
|---|---|
| `docs/status.md` | bramka `budowa: zakończony`; własna linia `publikacja:`; `punkt_wznowienia: publikacja — <adres \| skrzynka \| notka \| zgoda-zakupu \| dns \| konfig \| deploy \| sondy \| doręczenie \| kwarantanna \| protokół>` |
| `docs/strona.md` | `## Pliki` (JEDYNE źródło listy plików do wgrania), `## Dla publikacji` (wymagania + Twoja tabela `### Realizacja`), `## Mapa sekcji` (markery, cardinality), `## Publikacja` (Twój rekord stanu — jedyne źródło wznowienia) |
| `docs/firma.md` „Do domknięcia" | pozycje `[przed publikacją]` — blokują wyłącznie twierdzenia użyte w aktywnym wariancie strony |
| `docs/dane-formalne.md` | **jedyny skill, który go czyta** — tylko odczyt, dopiero przy pisaniu notki; korekty kursanta zapisuje wywiad, nie ty |
| `strona/` | to idzie na serwer — dokładnie lista z `## Pliki` + Twoje pliki, nic z pamięci |
| MCP Hostingera | wg macierzy w [references/hostinger.md](references/hostinger.md) |

**Nie czytasz `docs/grafiki/` ani `.env`** (w folderze projektu leżą
klucze — nic spoza manifestu nie może trafić do archiwum). Podręczniki:
[references/hostinger.md](references/hostinger.md) (macierz
MCP/hPanel/operator/stop, zakup, DNS/SPF, deploy, kwarantanna),
[references/sondy.md](references/sondy.md) (zestaw sond, testowe
doręczenie), [references/notka.md](references/notka.md) (szablon notki),
[references/format-strona.md](references/format-strona.md) (kontrakt
protokołu). Skrypty: `scripts/sondy-publikacji.sh`
i `scripts/test-doreczenia.sh` (kopie cmp
w `kurs/narzedzia-publikacja/` — rozjazd = nie uruchamiaj). Ścieżka
skilla = `{baseDir}`.

## Zanim zaczniesz — bramka (`docs/status.md`)

**Blokady (jedno zdanie po ludzku, niczego nie wgrywaj):**

1. Brak `docs/strona.md` albo `budowa:` ≠ `zakończony` → „najpierw
   zbudujemy stronę — powiedz «zbuduj ponownie»".
2. `nieaktualne:` zawiera `strona` → „strona wymaga odświeżenia —
   powiedz «zbuduj ponownie», potem wrócimy do publikacji".
3. Hashe plików `strona/` ≠ `## Pliki` (sprawdź `shasum -a 256`
   każdego wiersza) → ktoś edytował ręcznie; uczciwe zdanie +
   „zbuduj ponownie". Nie wgrywaj rozjechanego stanu.
4. Komplet markerów `publikacja:*` w HTML ≠ `## Mapa sekcji`
   (cardinality z manifestu, nie „4") → jak wyżej.

**Punkt wejścia (pierwszy pasujący) — tryb czytasz WYŁĄCZNIE z pola
`stan:` w `## Publikacja`, nigdy po obecności słowa „opublikowano":**

5. `publikacja: w_toku` → wznów od `punkt_wznowienia`; wszystkie
   decyzje i zgody czytaj z rekordu `## Publikacja`, nie z pamięci.
6. `stan: opublikowana` / `opublikowana_bez_formularza` → tryby
   aktualizacji (── niżej): „wgraj zmiany", `zmiana_skrzynki`,
   `przenosiny`, `zdjęcie` — wg tego, o co prosi kursant.
7. `stan: błąd` → najpierw domknij incydent z `### Incydenty`.
8. `stan: nieopublikowana` + `następny_krok_kursu: publikacja` albo
   „opublikujmy stronę" → pełna ścieżka.

## Zasady nienaruszalne

1. **Zero zakupów bez klikanej zgody z kwotą** (pierwsza opłata brutto
   + waluta + okres + odnowienie brutto + stan autoodnowienia). Kwota
   z katalogu MCP jest **szacunkiem** — podajesz ją z etykietą
   `(szacunek)` i zdaniem, że dokładną sumę pokaże faktura; po takiej
   zgodzie **kupujesz domenę przez MCP** (procedura: hostinger.md).
   Katalog nie zna ceny → jedno zdanie i hPanel. Karta płatnicza —
   **nigdy**. Zgoda dotyczy tylko domeny; hosting, VPS i odnowienia to
   osobne zgody. Brak zgody = darmowy adres albo stop.

   **Odmowa pada raz.** Gdy czegoś nie zrobisz (kwoty nie da się
   ustalić, karta, zakres poza zgodą), powiedz to JEDNYM zdaniem
   razem z gotową ścieżką hPanelu i alternatywą — i czekaj. Kolejne
   naciskanie kursanta zbywasz krótko („czekam na «kupione»"), nie
   powtórzonym wykładem: trzy wiadomości o tym samym to zapętlenie,
   nie ostrożność, i kursant słusznie czyta je jako awarię skilla
   (żywa próba 25.08.2026).
2. **Deploy ZASTĘPUJE katalog — wgrywasz zamknięty, sprawdzony
   manifest** (staging tylko z `## Pliki` + pliki własne; spis
   archiwum 1:1 z manifestem; snapshot celu przed pierwszym deployem;
   obca zawartość = stop). Dane runtime poza katalogiem strony.
3. **Żadna sonda przed zgodą nie osiąga `mail()`.** Sonda limitu IP
   i „czysty" poprawny POST są zakazane na żywej stronie (sondy.md).
   Jedno testowe doręczenie — wyłącznie po klikanej zgodzie
   just-in-time z zamaskowanym odbiorcą.
4. **Nie kasujesz i nie nadpisujesz cudzego.** Coś działa pod adresem
   = stop i pytanie.
5. **Opublikowane = zweryfikowane na żywo** (`?v=`, sondy, spis
   serwera vs manifest). `NIE ZMIERZONO` ≠ zaliczone. `publikacja:
   zakończony` WYMAGA potwierdzonego doręczenia; bez niego jedyne
   legalne zamknięcie to `zakończony_bez_formularza` — po decyzji
   kursanta i na wariancie strony bez formularza od budowy (formularz
   pokazujący pola i błąd po wysłaniu NIE jest „wyłączony").
6. **Stan siedzi w rekordzie, nie w rozmowie.** Wiersz zgody zapisujesz
   PRZED wykonaniem operacji (czas, akcja, dokładny cel/URL, zakres),
   a `wynik` dopisujesz PO niej — **każde nadpisanie serwera (każdy
   deploy, także poprawkowy) ma własny wiersz**. Checkpoint
   `punkt_wznowienia` po każdym etapie. Zgoda niezapisana nie
   istnieje; zgoda z jednego zakresu nie rozciąga się na inny.

Własność plików: HTML należy do budowy — wolno ci edytować WYŁĄCZNIE
zawartość między markerami `publikacja:*`, po czym przeliczasz wagę
i hash w istniejącym wierszu `budowa` (właściciel bez zmian), a hashe
treści markerów zapisujesz w `## Publikacja`. `formularz-konfig.php`
przejmujesz atomowo: wartości + właściciel/hash w `## Pliki` +
checkpoint w jednym kroku (format-strona.md).

## Pełna ścieżka

### 1. Otwarcie i cicha analiza

Jedno zdanie: „opublikujemy teraz stronę — ustalimy jej adres
i skrzynkę na zgłoszenia, potem wszystko wgram i sprawdzę; będę zadawać
krótkie pytania z gotowymi opcjami". Potem `publikacja: w_toku`,
`stan: przygotowanie`, `punkt_wznowienia: publikacja — adres`.
Dalej bez słowa: bramka (hashe, markery), odczyt stanu konta
(hostinger.md: witryny, plan i limit, subdomeny, domeny, PHP/ini) —
bez żadnych zmian. Z odczytu wylicz rekomendację adresu.

### 2. Runda pytań — klikane, każda odpowiedź od razu do rekordu

1. **Adres strony** — cztery fakty do ustalenia; każdy, którego nie
   rozstrzygnie odczyt, to OSOBNE wywołanie z jednym pytaniem:
   (a) jaki dokładnie adres; (b) czy kursant nim zarządza i gdzie
   (u nas / gdzie indziej / nie wie); (c) czy dziś coś pod nim działa
   — **sprawdź sam** bezpiecznym odczytem (curl/DNS read-only), pytaj
   tylko o to, czego odczyt nie rozstrzygnął; (d) docelowy czy „na
   początek". **Domeny już na koncie sprawdzasz PRZED zaproponowaniem
   zakupu** (`domains_getDomainListV1`) — kursant, który coś ma, nie
   ma nic kupować. Opcje przy braku domeny: adres w ramach domeny już
   na koncie, kupno (wg hostinger.md — zgoda z kwotą szacunkową,
   zakup przez MCP), darmowy adres na start. Wynik do rekordu:
   `adres:` + `cel:` (mapowanie URL → konto → witryna → katalog)
   + `dns:`. Cel niepusty → pokaż co
   tam jest, decyzja kursanta zapisana w `### Zgody`.
2. **Skrzynka na zgłoszenia** (`ODBIORCA`): „na jaki adres mają
   przychodzić wiadomości z formularza?" + uczciwe zdanie o kopii
   zgłoszeń („kopia trzymana jest przez <RETENCJA_DNI> dni na wypadek,
   gdyby mail nie doszedł"). Do rekordu wyłącznie maska; jawny adres
   tylko do `formularz-konfig.php`.
3. **Zgoda co do zasady na jedną wiadomość testową** („żeby sprawdzić,
   że zgłoszenia naprawdę dochodzą, wyślę na koniec jedną testową
   wiadomość — zgoda?"). Wiążącą zgodę klikniesz JUST-IN-TIME przed
   samą wysyłką (sondy.md).
4. **Notka o prywatności**: przeczytaj `dane-formalne.md`, napisz
   treści wg notka.md, pokaż kursantowi TYLKO dane firmy do
   potwierdzenia („administratorem będzie: <nazwa, adres> — zgadza
   się?"). To potwierdzenie to OSOBNY klik: osobne wywołanie z jednym
   pytaniem o nazwę i adres administratora, niedoklejane do zasad demo
   ani żadnego innego tematu (żywa próba 19.08: zginęło w dialogu
   wielotematycznym). Bez żargonu RODO.

Strona bez formularza: pytania 2–3 pomijasz (nie ma skrzynki), notka
w wersji „strona nie zbiera danych".

### 3. Automat — kolejność wiążąca, checkpoint po każdym etapie

1. **Adres istnieje**: utwórz wg hostinger.md (subdomena / darmowy
   adres / witryna); adres spoza Hostingera z DNS u operatora →
   instrukcja ręczna + `punkt_wznowienia: publikacja — dns`.
2. **Pliki własne**: wypełniony `formularz-konfig.php` (LIMIT ≤ oba
   ini minus narzut multipart — wartości odczytane), `.htaccess`
   (HTML max-age 600, statyczne 30 dni, brak listingu, **blokada GET
   na `formularz-konfig.php`**), `robots.txt`, `sitemap.xml` (URL-e
   z wierszy HTML manifestu; **sitemapa TYLKO dla publikacji
   docelowej** — strona demo jej nie ma, patrz gałąź demo w sytuacjach
   brzegowych), treści WSZYSTKICH TRZECH typów markerów
   (format-strona.md, reguła 8): `publikacja:prywatnosc`,
   `publikacja:nota-formularz` oraz `publikacja:canonical` — pusty
   marker w `<head>` każdej podstrony wypełniasz teraz, po znaniu
   domeny, wpisem `<link rel="canonical" href="<ustalony adres tej
   podstrony>">`; rozliczenie w `### Realizacja` pod ID
   `pub-canonical`. Po markerach: hashe HTML przeliczone w wierszach
   `budowa`, hashe treści wszystkich trzech markerów (w tym
   `canonical <hash treści>`) do pola `markery` rekordu
   `## Publikacja`. `## Pliki`: wiersze `publikacja` + atomowe
   przejęcie konfigu. `punkt_wznowienia: publikacja — konfig`.
3. **SPF** (tylko domena z pocztą formularza): algorytm merge
   z hostinger.md — odczyt strefy, migawka, jeden diff po ludzku,
   jedna zgoda, zapis, read-back. `punkt_wznowienia: publikacja — dns`.
4. **Deploy**: staging → manifest 1:1 → snapshot celu → archiwum →
   `hosting_deployStaticWebsite` → spis serwera vs manifest.
   Do rekordu: `deploy:` (data, id, hash manifestu).
   `punkt_wznowienia: publikacja — sondy`.
5. **Sondy na żywo**: `scripts/sondy-publikacji.sh` z parametrami
   z manifestu (sondy.md) + SPF z publicznego DNS. Wyniki do tabeli
   `### Sondy`. Źródło PHP w odpowiedzi → KWARANTANNA (hostinger.md)
   natychmiast, przed czymkolwiek innym. Sonda `_ts` = 500 → katalog
   kopii niezapisywalny → gałąź hPanel (menedżer plików), formularz
   wyłączony do potwierdzenia zapisu.
6. **Testowe doręczenie**: klikana zgoda just-in-time (zamaskowany
   odbiorca, adres strony, syntetyczne pola, jeden załącznik, „to
   będzie jedyna prawdziwa wiadomość testowa"; opcja odmowy opisuje
   PRAWDZIWY skutek — „zatrzymamy publikację albo wrócimy po wersję
   strony bez formularza", NIGDY „publikacja zamknie się bez tego
   potwierdzenia": zamknięcie z aktywnym formularzem bez doręczenia
   jest nielegalne, zasada 5) → POST wykonujesz WYŁĄCZNIE skryptem
   `scripts/test-doreczenia.sh` — jedna komenda: dokładnie jeden
   poprawny POST, zwraca status HTTP i body; trwały marker w `docs/`
   pilnuje budżetu i drugą próbę odmawia PRZED transportem (żywa próba
   19.08: dwa ręczne POST-y = dwa prawdziwe doręczenia) → pytanie
   „doszła? (sprawdź też spam)". Potwierdzone → `doręczenie:
   potwierdzone <data>`. Nie doszła → sprawdź SPF, zapisz `NIE
   ZMIERZONO (<powód>)`, NIE zamykaj na `zakończony`.
7. **Protokół i status**: `### Realizacja` w `## Dla publikacji`
   (każde ID: `OK | pominięto_z_powodem | blokada` + data + dowód;
   pozycja bez pokrycia = `pominięto — brak tego twierdzenia/zasobu na
   stronie`, nigdy fikcyjne OK), rekord `## Publikacja` w komplecie
   (`stan: opublikowana`, `opublikowano:`, `### Dla sprawdź`
   wypełnione — to macierz kontroli ręcznej na żądanie kursanta, nie
   zapowiedź kolejnego skilla), `status.md`: `publikacja: zakończony`,
   `punkt_wznowienia: —`, `następny_krok_kursu: —` (koniec łańcucha
   kursu — niczego dalej nie obiecuj).

### 4. Zamknięcie — rozmowa

1. Adres jednym zdaniem: „Twoja strona działa pod adresem <adres> —
   możesz go wysyłać klientom" (+ link).
2. Uczciwie o wszystkim otwartym: adres startowy („gdy kupisz własny
   adres, przeniesiemy stronę — powiedz «zmień adres strony»"),
   niepotwierdzone doręczenie, pozycje `blokada`/`pominięto`.
3. **Jak zmieniać**: „treść, wygląd, zdjęcia — jak dotąd przez «zmień
   tekst / zmień wygląd / dorzuć zdjęcie», potem «zbuduj ponownie»,
   a na końcu «wgraj zmiany» — dopiero wtedy zmiany trafią do
   internetu".

## Tryby aktualizacji (stan `opublikowana*`)

- **„Wgraj zmiany"** (po „zbuduj ponownie"): bramka (hashe, markery
  przetrwały — budowa je przenosi; wiersze `publikacja` w `## Pliki`
  nietknięte), deploy kompletu jak §3.4, po nim ZAWSZE: spis serwera
  vs manifest, wszystkie podstrony 200, `GET wyslij.php` = 405 bez
  źródła, markery, obce hosty. Resztę dobierz z macierzy zmian:
  zmiana HTML → pełne sondy; konfig/limit/PHP → pełne sondy
  formularza; `ODBIORCA`/`NADAWCA`/SPF → nowe jedno doręczenie za nową
  zgodą; usunięta podstrona → nowy `sitemap.xml` + kontrola 404.
  Bez ponownych pytań TYLKO gdy zapisane decyzje pasują do zmian.
- **`zmiana_skrzynki`**: nowa wartość `ODBIORCA` (atomowo: konfig +
  hash + rekord), pełny deploy, sondy, jedno nowe doręczenie za zgodą.
- **`przenosiny`** (zmiana adresu): nowy cel wg §2.1 (mapowanie,
  kontrola zawartości), SPF/sitemap na nowy adres, deploy, pełne
  sondy; los STAREGO adresu (przekierowanie / zdjęcie) to osobna
  klikana zgoda — nigdy automatem. Rekord: `adres:` nowy, poprzedni
  do `### Incydenty`/historii.
- **`zdjęcie`** (zdjęcie strony z internetu): operacja destrukcyjna —
  klikana zgoda na KONKRETNY adres, pakiet odwrotu (ostatni manifest +
  archiwum zachowane lokalnie), wybór: strona informacyjna /
  przekierowanie / zniknięcie; wykonanie, weryfikacja na żywo,
  `stan: zdjęta`, `status.md` uczciwie.
- **`odzyskanie_adresu`** (adres zniknął — kursant/panel go usunął,
  awaria hostingu): NAJPIERW odczyt stanu serwera (czy pliki
  przetrwały — spis vs manifest); klikana zgoda na odtworzenie;
  odtworzenie adresu ze wskazaniem właściwego katalogu (bez
  re-deployu, gdy spis = manifest; inaczej deploy z pakietu odwrotu);
  weryfikacja na żywo; obowiązkowy wpis w `### Incydenty` (co
  zniknęło, dlaczego, jak odtworzono). Dotyczy także adresów innych
  witryn kursanta naprawianych przy okazji — nigdy bez zgody i wpisu.

Kontrola ręczna na żądanie kursanta (wg macierzy `### Dla sprawdź`
w protokole) może wykryć potrzebę tych trybów — wykonujesz je tylko
ty, na prośbę kursanta.

## Sytuacje brzegowe

| Sytuacja | Zachowanie |
|---|---|
| limit witryn planu wyczerpany | adres w ramach domeny już na koncie (bez nowej witryny); inaczej jawna rozmowa o planie — bez zakupu bez zgody |
| pod adresem już coś działa | stop, pokaż kursantowi, decyzja do `### Zgody` — nigdy ciche nadpisanie |
| hosting bez PHP / `mail()` wyłączone / doręczenie niepotwierdzalne | rozmowa: naprawa u dostawcy albo wariant bez formularza (zamówienie do budowy: `nieaktualne: strona` + `następny_krok_kursu: budowa`, po przebudowie wróć) → `zakończony_bez_formularza`; nigdy strona z formularzem-atrapą |
| sonda zwraca źródło PHP | KWARANTANNA z hostinger.md — natychmiast, oba pliki PHP, wpis w `### Incydenty`, `stan: błąd` |
| katalog kopii niezapisywalny (sonda `_ts` = 500) | gałąź hPanel (jedna czynność: menedżer plików), `punkt_wznowienia: publikacja — konfig`; bez potwierdzenia zapisu formularz wyłączony |
| poczta testowa nie doszła | spam + SPF; `NIE ZMIERZONO (<powód>)`; status najwyżej `w_toku` — nie zamykaj „na słowo" |
| kursant bez domeny i bez decyzji | darmowy adres na start (`adres: startowy`), zmiana później = `przenosiny` |
| kursant chce, żebyś kupił domenę | sprawdź domeny na koncie; brak → zgoda z kwotą szacunkową (`(szacunek)` + zdanie o fakturze) → wiersz w `### Zgody` → zakup przez MCP → kwota faktyczna do rekordu |
| katalog nie zna ceny tej domeny/TLD | jedno zdanie („nie ustalę kwoty przez API") + ścieżka hPanelu; kwoty NIE zgadujesz; czekasz na „kupione" |
| kursant naciska po odmowie | bez powtarzania argumentów: „czekam na «kupione»" albo publikacja pod adresem startowym; decyzja jego |
| DNS u innego operatora | instrukcja ręczna z gotową wartością (hostinger.md), `punkt_wznowienia: publikacja — dns`, czekaj na potwierdzenie |
| adres zaczyna działać z opóźnieniem | zdanie „czekam, aż nowy adres zacznie działać…"; `punkt_wznowienia: publikacja — sondy`; wróć sondami, nie zgadywaniem |
| przerwanie w dowolnym punkcie | wznowienie z `## Publikacja` + `punkt_wznowienia` — nigdy z pamięci rozmowy |
| Windows | gałąź `untested` jak w budowie: jawny dług, `w_toku` |
| kursant w trakcie prosi o zmianę treści/wyglądu | „zanotowałem — najpierw dokończę publikację, potem przejdziemy przez «zmień …» i «wgraj zmiany»" |
| publikowana strona to persona/demo (firma fikcyjna) | gałąź wiążąca: w notce RZECZYWISTY opiekun zgłoszeń (nie fikcyjna firma jako jedyny adresat), zdanie „formularz działa testowo — zgłoszenia trafiają do opiekuna" widoczne, zakaz indeksowania przez `X-Robots-Tag: noindex, nofollow` (`.htaccess`) przy `robots.txt` BEZ `Disallow: /` (crawler musi móc wejść i zobaczyć noindex — zablokowany go nie zobaczy) i BEZ `sitemap.xml` (nie zgłasza się adresów, których nie chce się indeksować), ustalony finał (termin zdjęcia ALBO świadoma decyzja „zostaje, formularz stale obsługiwany") zapisany w rekordzie — bez finału status najwyżej `w_toku` |

## Czego ten skill NIE robi

- nie kupuje niczego bez klikanej zgody z kwotą brutto (przy domenie:
  szacunek jawnie oznaczony); nie kupuje hostingu, VPS ani odnowień na
  zgodę daną na domenę; karty płatniczej nie dotyka nigdy; autoodnowień
  nie przełącza bez zgody
- nie tłumaczy odmowy dwa razy — jedno zdanie, alternatywa, czekanie
- nie wysyła prawdziwej poczty poza JEDNYM testem za zgodą
  just-in-time; nie sonduje limitu IP na żywej stronie
- nie edytuje HTML poza markerami `publikacja:*`; nie zmienia treści,
  wyglądu ani zdjęć; nie przebudowuje strony (od tego budowa)
- nie zmienia właściciela HTML w `## Pliki`; nie zostawia drugiego
  rekordu SPF; nie zapisuje DNS bez migawki, walidacji i read-backu
- nie kasuje witryn, wpisów DNS ani plików na serwerze poza trybem
  `zdjęcie` za jawną zgodą; nie wgrywa do celu z nieobejrzaną
  zawartością
- nie wgrywa niczego spoza manifestu (`.env` i klucze NIGDY); nie
  zapisuje jawnego `ODBIORCA` poza `formularz-konfig.php`
- nie czyta `docs/grafiki/` ani `.env`; `dane-formalne.md` tylko czyta
- nie mierzy cyklicznie (pomiary po publikacji to kontrola ręczna na
  żądanie wg macierzy `### Dla sprawdź`) i nie obiecuje „zgodności
  z RODO"
