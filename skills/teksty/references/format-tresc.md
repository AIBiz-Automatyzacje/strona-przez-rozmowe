# Format `docs/tresc.md`

*Dokument roboczy kursu, 14.08.2026 (zrewidowany po review skilla —
jedno miejsce na formularz, blok tekstów wspólnych). Kanoniczna
definicja pliku tekstów strony — kontrakt między skillem teksty
a skillem budowy. Skill teksty vendoruje kopię do swoich references;
przy zmianie formatu aktualizuj oba pliki.*

## Czym jest ten plik

`docs/tresc.md` to **umowa**: skill budowy wstawia te teksty na stronę
dosłownie — nie redaguje ich, nie skraca, nie dopisuje. Chcesz zmienić
tekst na stronie — zmieniasz najpierw ten plik (rozmową, przez skill
teksty).

Zasady nadrzędne:

- **Tylko treści.** Struktura, kolejność sekcji, warunki i zapasowe
  plany żyją w `styl.md` — tresc.md ich nie powtarza i nie zmienia
  (jedyny wyjątek: pole `warunek:` sekcji warunkowej — techniczne pole
  schematu, przepisane dosłownie, żeby budowa nie musiała sięgać do
  styl.md). Identyfikatory sekcji są kanoniczne: każdy nagłówek sekcji
  w tresc.md odpowiada id z tabel `## Układ i rytm` styl.md; id spoza
  styl.md nie mają prawa istnieć.
- **Jeden tekst ma jedno ŹRÓDŁO.** Każdy fragment widoczny na stronie
  stoi dokładnie raz: pod swoim id, w tekstach wspólnych albo w tabeli
  zdjęć. Dwa miejsca na ten sam tekst to dwie wersje prawdy — budowa
  nie wie, którą wstawić. Chodzi o jedno źródło wartości, nie jedno
  wystąpienie na stronie: telefon czy nazwa mogą pojawiać się w wielu
  sekcjach, ale zawsze dosłownie z tekstów wspólnych.
- **Każde twierdzenie o firmie ma pokrycie w `firma.md`.**
  Kwalifikatory pewności („od", „zwykle", „orientacyjnie") są częścią
  faktu — budowa ich nie usuwa, kolejne edycje też nie.
- **Dane kontaktowe w jednej formie** (blok tekstów wspólnych); reszta
  pliku używa jej dosłownie, bez wariacji zapisu.
- **Gotowych sformułowań ze styl.md nie duplikuj** — gdy styl.md
  ustala tekst elementu (np. etykiety dolnego paska), wpisz „wg
  styl.md" zamiast przepisywać.
- Zakazy z `## Czego nie robimy` styl.md obowiązują także treści.

## Schemat

```markdown
# <Nazwa firmy> — teksty strony

*Napisane <data> na podstawie firma.md (fakty), styl.md (struktura
i ton) oraz oglądu zdjęć. Ten plik jest umową: budowa wstawia te
teksty dosłownie. Zmiany — najpierw tutaj.*

## Teksty wspólne

Wartości widoczne na każdej podstronie — jedna forma zapisu, używana
dosłownie wszędzie indziej.

- nazwa: …
- telefon: …               ← zapis widoczny dla człowieka
- teren: …                 ← krótka forma do nagłówków i stopki
- godziny: …
- e-mail: …                ← publiczny e-mail z sekcji „Kontakt
                             i umawianie" firma.md, tylko gdy tam
                             potwierdzony; inaczej: „—”
- profile: …               ← adresy wizytówki/profilu, gdy potwierdzone;
                             inaczej „—” (bez zgadywania adresów)
- stopka: …                ← zdanie/linia stopki wg wymagań styl.md

## Podstrona: <plik ze styl.md, np. index.html>

### wyszukiwarka
- tytuł: …
- opis: …

### <id sekcji, np. otwarcie>
- forma: …                 ← przepisana ze styl.md: proza | lista |
                             kroki | liczby | galeria | pytania
- nagłówek: …
- treść: …                 ← struktura MUSI odpowiadać polu `forma`
                             (patrz „Typy segmentów" niżej)
- przycisk: „…" → cel: …   ← cel SEMANTYCZNY (telefon, WhatsApp,
                             cennik, galeria); adres ustala budowa
- fakt: …                  ← 2–4 krótkie fakty (pasek faktów) — TYLKO
                             gdy styl.md zamawia pasek w tej sekcji;
                             każdy z cytatem w firma.md, kwalifikatory
                             („zwykle", „orientacyjnie") zostają

### <id sekcji z formą `liczby`>
- forma: liczby
- nagłówek: …
- liczba: <wartość> | podpis: <co to jest>   ← 2–4 wiersze
- zastrzeżenie: …          ← obowiązkowe przy cenach „od": jedno zdanie
                             o tym, od czego zależy kwota ostateczna

### <id sekcji z etykietą `warunek:` w styl.md>
- warunek: …               ← przepisany dosłownie ze styl.md
- wariant podstawowy (gotowy):
  - nagłówek: … / treść: … ← z faktów pewnych; kompletny
- wariant docelowy (gotowy):
  - nagłówek: … / treść: … ← tylko gdy materiał JEST i tekst da się
                             napisać w całości
  ALBO, gdy materiału jeszcze nie ma:
- wariant docelowy: oczekuje na materiał — po spełnieniu warunku
  uruchom teksty ponownie

### formularz            ← teksty formularza stoją TU, nie osobno
- nagłówek: …              ← OBOWIĄZKOWY: sekcja bez nagłówka jest
                             nienazwanym przystankiem dla osoby
                             nawigującej po nagłówkach
- wstęp: …                 ← jeśli sekcja go potrzebuje
- pole <nazwa>: etykieta „…" (przykład w polu: „…")
- oznaczenie wymagane: „…" ← tekst przy polach obowiązkowych, np.
                             „(wymagane)"; bez tego użytkownik dowiaduje
                             się o wymaganiu dopiero po błędzie
- pomoc pola <nazwa>: „…"  ← przy polu pliku OBOWIĄZKOWA: jakie typy
                             i jaki rozmiar przejdą
- nota prywatności: —      ← slot przed przyciskiem; treść dostarcza
                             krok publikacji, tu zostaje „—”
- przycisk wysyłki: „…"
- stan „wysłano": …
- stan „błąd": …           ← zawsze z potwierdzonym kanałem z firma.md
                             jako drogą awaryjną (telefon, WhatsApp,
                             e-mail albo wizyta w lokalu — nie wymyślaj)

## Zdjęcia — opisy i podpisy

| Plik (istniejąca nazwa) | Opis dla niewidzących | Podpis | Etykieta lewa | Etykieta prawa |
|---|---|---|---|---|
| … | … | … | … | … |
| <składanka przed/po> | … | … | PRZED | PO |
| <ozdobne> | "" | — | — | — |

ALBO, gdy nie ma ani jednego materiału używanego na stronie:

Brak materiałów graficznych: tak
```

## Typy segmentów — kontrakt ze `styl.md`

Każda sekcja w `styl.md` ma pole **forma treści**. Przepisujesz je do
`tresc.md` jako `- forma:` i **dostarczasz dokładnie ten typ struktury**:

| Forma | Co musi się znaleźć | Czego nie wolno |
|---|---|---|
| `proza` | akapity | — |
| `lista` | ≥ 2 elementy listy (`-`) | akapitów zamiast listy |
| `kroki` | ≥ 3 ponumerowane kroki, każdy z własnym zdaniem | zlania kroków w akapit |
| `liczby` | 2–4 wiersze `liczba: … \| podpis: …` + `zastrzeżenie:` | liczb ukrytych w prozie |
| `galeria` | wiersze w tabeli zdjęć z podpisami; przy składankach także etykiety stron; gdy styl.md zamawia blok liczb przy mozaice — dodatkowo wiersze `liczba:` | odesłania „zdjęcia poniżej" |
| `pytania` | ≥ 2 pary pytanie/odpowiedź | prozy z pytaniami retorycznymi |

**Rozjazd zatrzymuje łańcuch.** Jeśli forma zamówiona w `styl.md` nie
pasuje do materiału z `firma.md` — nie dostarczaj innego typu po cichu.
Zgłoś konflikt kursantowi jednym zdaniem i wróć z nim do kroku `styl`.
Do 18.08.2026 rozstrzygała to milcząca zasada „dosłowność tekstu
wygrywa": umowa rezerwowała listę miejscowości, teksty przysyłały dwa
akapity prozy, budowa poprawnie wybierała dosłowność — i zaplanowany
rytm sekcji znikał bez śladu w żadnym protokole.

**Liczba w prozie nie jest liczbą.** Zdanie „cenę znasz przed
przyjazdem" to obietnica, a nie cena; kwota widoczna w pierwszym ekranie
wymaga formy `liczby`. Materiał jest zwykle ten sam — zmienia się
wyłącznie struktura, a nie treść uzgodniona z właścicielem.

## Mikrotreści interfejsu

Krótkie napisy, które nie są treścią merytoryczną, ale bez których
kompozycja nie działa. **Dostarcza je ten skill**, nie budowa — budowa
ma zamknięty inwentarz własnych tekstów i nie wolno jej dopisać ani
jednego widocznego słowa spoza umów. Ta zasada jest fundamentem
łańcucha i nie zmieniamy jej; zmieniamy to, co umowa potrafi wyrazić.

| Mikrotreść | Gdzie | Reguła |
|---|---|---|
| `etykieta lewa` / `etykieta prawa` | składanki przed/po | **obowiązkowe**, gdy w manifeście grafik kolejność połówek nie jest jednakowa we wszystkich parach; wynikają z opisu zasobu, nie z domysłu |
| `oznaczenie wymagane` | pola obowiązkowe formularza | jedno brzmienie na całą stronę |
| `pomoc pola` | pole pliku, pola o nieoczywistym formacie | mówi, co przejdzie, nie obiecuje, co się stanie z plikiem |
| `nagłówek` sekcji | każda semantyczna sekcja | brak nagłówka = budowa użyje neutralnego `<div>`, nie nienazwanej `<section>` |

Etykiety składanki trafiają jako **plakietki w górnych rogach obrazu**
(decyzja 18.08.2026; limity w podręczniku budowy: tylko róg, ≤ 10%
wysokości, nigdy na osi składanki) — plakietka jest nakładką na
renderze, plik-dowód zostaje w całości, bez cięcia, odbicia i retuszu.
Czytelnik skanuje obraz przed przeczytaniem podpisu — bez etykiet przy
parze, w której „po" jest z lewej, domyśli się odwrotnie, a dowód
wymagający wysiłku przestaje być dowodem.

## Reguły szczegółowe

- **Pola niepuste.** Każda sekcja ma co najmniej nagłówek i treść (albo
  elementy właściwe jej celowi: pozycje cennika, pytania FAQ, pola
  formularza). Pusta wartość to brak tekstu, nie „do uzupełnienia
  później".
- **Nagłówek obowiązkowy dla każdej sekcji**, łącznie z formularzem.
  Świadoma rezygnacja z nagłówka jest decyzją do zapisania — wtedy
  budowa użyje `<div>` zamiast `<section>`.
- **Podział ról: opis dla niewidzących ≠ podpis.** Opis alternatywny
  mówi, **co widać i co się zmieniło** (przy składankach: także którą
  stroną jest „przed", gdy kolejność jest nietypowa). Podpis daje
  **kontekst realizacji** — czego dotyczyła, ile trwała, co było
  trudne. Powtórzenie tej samej informacji dwa razy pod rząd zwiększa
  koszt odsłuchu galerii pięciu par. To ostrzeżenie jakościowe, nie
  limit długości: nigdy nie skracaj opisu do „zdjęcie kanapy".
- **Blok `wyszukiwarka`**: `tytuł` i `opis` unikalne per podstrona,
  prawdziwe, **bez cudzysłowów** (także polskich — wyszukiwarki potrafią
  ucinać opis na cudzysłowie); z tytułu widać temat i miejsce.
  Długości (tytuł ~50–60, opis ~130–155 znaków) to ostrzeżenia
  redakcyjne, nie bramki błędu.
- **Wariant wolno oznaczyć `(gotowy)` tylko wtedy, gdy zawiera
  DOSŁOWNY tekst do wstawienia.** Nawias kwadratowy z instrukcją
  („[wstaw 2–3 cytaty…]") gotowym wariantem nie jest — budowa
  opublikowałaby wtedy polecenie zamiast treści. Gdy materiału jeszcze
  nie ma, zapisz jedną linię: `wariant docelowy: oczekuje na materiał
  — po spełnieniu warunku uruchom teksty ponownie`. Budowa wybiera
  wyłącznie warianty oznaczone `(gotowy)`.
- **Wariant podstawowy jest ZAWSZE gotowy** — to on trafia na stronę
  do czasu spełnienia warunku, więc nigdy nie może czekać na materiał.
- Sekcje z etykietą `uwaga:` są zwykłe: ograniczenie ze styl.md
  respektujesz w treści, ale wariantów NIE tworzysz.
- **Cele przycisków są semantyczne** (`cel: telefon`, `cel: WhatsApp`,
  `cel: cennik`) — adresy, numery techniczne i nazwy plików HTML
  ustala budowa. Tekst przycisku widoczny dla człowieka piszesz Ty.
  **Słownik celów jest zamknięty** (doprecyzowanie 17.08.2026 po review
  budowy): albo **akcja** — `telefon`, `WhatsApp`, `e-mail` (ostatnie
  tylko, gdy teksty wspólne mają e-mail) — albo **miejsce na stronie**:
  nazwa **id sekcji** z tabel `styl.md` (`cennik`, `galeria`, `formularz`)
  lub **nazwa podstrony** bez `.html` (`usługi`, `kontakt`, `efekty`;
  polskie znaki dozwolone — budowa normalizuje). Cel, którego nie ma
  ani wśród akcji, ani wśród id/podstron w `styl.md`, jest błędem
  (lint tekstów ostrzega; budowa zatrzymuje się i wraca do tekstów).
- **Podpis to tekst, który zobaczy klient — nigdy polecenie dla
  wykonawcy.** Budowa wstawia tę kolumnę dosłownie, więc „NIE
  PUBLIKOWAĆ" albo „czeka na potwierdzenie" wylądowałoby pod zdjęciem
  na stronie. Zdjęcie wstrzymane warunkiem dostaje podpis `—`,
  a warunek zapisujesz w linii pod tabelą:
  `Poza stroną do czasu spełnienia warunku: <plik> — <warunek>`.
- **Zdjęcia**: klucz = istniejąca nazwa pliku z `opisy.md` (żadnych
  propozycji przemianowania). Wpis dla każdego materiału użytego na
  stronie — także logo, ale tylko gdy ono istnieje i będzie użyte.
  Firma bez zdjęć i bez logo zapisuje zamiast pustej tabeli dokładną
  linię `Brak materiałów graficznych: tak`; to kompletny, legalny wynik,
  nie powód do generowania ani pytania. Alt opisuje to, co
  widać (dla par przed/po — rezultat,
  jeśli kadr go rzeczywiście pokazuje; element kadru przeczący
  podpisowi nazwij, nie przemilczaj); zdjęcie czysto ozdobne dostaje
  jawnie `""`, żeby było widać, że to decyzja, a nie przeoczenie.
  Podpis zgodny z faktycznym układem składanki. Tabela ma DOKŁADNIE
  trzy kolumny; zdjęcie „wymaga potwierdzenia" dostaje wpis, a jego
  warunek zapisujesz w linii pod tabelą (patrz wyżej) — ta linia jest
  „dopiskiem warunku", nie czwarta kolumna ani tekst w podpisie.
- **Formularz**: bez informacji o prywatności (krok publikacji) i bez
  opisu mechanizmu wysyłki (krok budowy).

## Czego w tresc.md NIE ma

- struktury stron i sekcji, kolejności, uzasadnień decyzji (styl.md)
- adresów podstron, nazw plików, danych strukturalnych, znaczników
  (budowa)
- polityki prywatności i tekstów prawnych (publikacja)
- danych z `dane-formalne.md` (NIP, adres rejestrowy)
- notatek roboczych skilla (mapa pochodzenia zostaje w rozmowie)

## Wzorzec formy (fragment fikcyjny — „Remonty Wojtek"; FORMA, nie treść do powielania)

```markdown
## Teksty wspólne
- nazwa: Remonty Wojtek
- telefon: 500 600 700
- teren: Pułtusk i okolice
- godziny: pn–pt 7–17, sob. po umówieniu
- e-mail: —
- profile: —
- stopka: Remonty Wojtek · 500 600 700 · Pułtusk i okolice · pn–pt 7–17

### otwarcie
- nagłówek: Remonty łazienek w Pułtusku — od projektu po fugi
- treść: Wojtek prowadzi remonty sam, od 11 lat. Umawia jeden remont
  naraz, dlatego na budowie zastajesz zawsze tego samego człowieka.
  Wycena po obejrzeniu łazienki jest ostateczna.
- przycisk: „Zadzwoń: 500 600 700" → cel: telefon

### opinie
- warunek: cytaty tylko po zrzucie z wizytówki Google
- wariant podstawowy (gotowy):
  - nagłówek: Po czym poznasz solidną robotę
  - treść: 11 lat remontów w jednym mieście. Jeden remont naraz, bez
    podwykonawców. Wycena nie rośnie w trakcie prac.
- wariant docelowy: oczekuje na materiał — po spełnieniu warunku
  uruchom teksty ponownie
```

Gdyby zrzut opinii już był, wariant docelowy wyglądałby tak:

```markdown
- wariant docelowy (gotowy):
  - nagłówek: Co mówią klienci
  - treść: „Przyjechał w umówionej godzinie, po remoncie posprzątał."
    — opinia z Google. „Cena się nie zmieniła ani o złotówkę."
    — opinia z Google. Ocena 4,9 z 27 opinii (stan na 14.08.2026).
```
