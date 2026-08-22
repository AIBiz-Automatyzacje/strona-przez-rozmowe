# Format `docs/styl.md`

*Dokument roboczy kursu, 11.08.2026, zaktualizowany 12.08.2026 (rewizja:
pełny automat designu). Definiuje wynik skilla „styl" — dokument kierunku
wizualnego, z którego skill budowy generuje wygląd strony.*

## Skąd ten format

Uproszczony potomek `DESIGN.md` (format Google, użyty w `pizzeria-strona/`).
Zachowujemy jego najlepszą cechę — **tokeny plus proza tłumacząca dlaczego** —
ale wycinamy wszystko, co wymaga lintera, angielskich kluczy i wiedzy
technicznej. Kursant ma ten plik rozumieć i umieć powiedzieć „zmień kolor
akcentu na zielony".

## Zasady formatu

1. **Wartości konkretne, decyzje nazwane.** Nie „ciemny motyw", tylko
   „tło #1a1612, tekst #f2ede6". Skill budowy nie może zgadywać.
2. **Każda wartość z jednym zdaniem uzasadnienia.** To uzasadnienie jest
   pamięcią projektu — po trzech miesiącach mówi kursantowi (i Claude'owi),
   czego nie psuć.
3. **Sekcja „Inspiracje" oddziela obserwację od decyzji.** Co widzieliśmy
   na stronie-wzorcu, co z tego bierzemy, a czego świadomie nie —
   i **jak blisko wzorca idziemy**: co odwzorowujemy wiernie, co bierzemy
   tylko jako kierunek, czego świadomie nie bierzemy.
4. **Sekcja „Czego nie robimy"** — równie ważna jak reszta. Blokuje dryf
   przy późniejszych zmianach („dodaj animację" → Claude sprawdza, że
   ustaliliśmy zero animacji dekoracyjnych — i dopyta, zamiast dodać).
5. **Granica wzorca.** Kursant podaje stronę-wzorzec po to, żeby jego
   strona wyglądała podobnie — więc z cudzej strony **wolno odwzorować
   blisko oryginału**: układ i kolejność części, proporcje, siatkę,
   gęstość i sposób rozłożenia treści, kolorystykę i sposób jej użycia,
   charakter typografii (skalę, kontrast wielkości, rytm) oraz ruch
   (animacje, przejścia, zachowanie przy przewijaniu). **Nie wolno
   przenosić** — to twarda granica: tekstów (teksty pisze krok tekstów,
   z faktów o firmie kursanta), zdjęć i grafik, logo, nazwy i innych
   znaków firmowych, ani niczego, co identyfikuje tamtą firmę.
   Dostępność wygrywa z wiernością wzorca: kontrast poniżej progu bierzemy
   jako kierunek kolorystyczny, a wartości podnosimy do progu — z jednym
   zdaniem w pliku, że tak zrobiono i dlaczego. Ta zasada stoi w pliku
   jawnie.
6. **Plik mówi językiem kursanta.** Każda sekcja zaczyna się decyzją
   opisaną po polsku, bez żargonu; wartości czysto techniczne (tokeny
   ruchu, szczegóły plików fontów) stoją w krótkim podbloku „Dla budowy"
   na końcu sekcji — żargon jest dozwolony WYŁĄCZNIE tam. Kursant ma
   umieć wskazać zmianę, budowa ma dostać wartości bez zgadywania —
   obie rzeczy naraz.
7. **Zapasowy plan musi być bezpieczny.** Sekcja oparta na
   niepotwierdzonym dowodzie dostaje warunek i plan awaryjny, który NIE
   opiera się dalej na tym samym dowodzie (cytaty z pamięci właściciela
   to nie są opinie klientów — plan awaryjny buduje się z faktów
   pewnych). Zdjęcia-dowody bez manipulacji: zero odbić lustrzanych,
   retuszu i asymetrycznych korekt.
8. **Ostatnia kolumna tabeli sekcji zaczyna się od etykiety.** Wpisy
   są dwojakiego rodzaju i kolejne kroki muszą je odróżniać bez
   zgadywania: `warunek:` — sekcja ma dwa warianty treści (docelowy
   po spełnieniu warunku i bezpieczny zapasowy do tego czasu);
   `uwaga:` — sekcja jest zwykła, ale ma ograniczenie treści albo
   wskazówkę prezentacji. Brak obu rodzajów zapisuj jako `—`. Bez
   etykiet krok tekstów traktuje każdą notatkę jak warunek i tworzy
   warianty tam, gdzie nikt ich nie potrzebuje.
9. **Projekt musi ujawnić swoją makrokompozycję.** Sam zestaw tokenów
   nie jest projektem: dwie strony o identycznych kolorach i krojach
   mogą się różnić wszystkim, co decyduje o wrażeniu. Dlatego plik
   zawiera **obowiązkowo** sekcje `## Odcisk i decyzje niezamienne`
   oraz `## Dominanta i ranking`, a każda sekcja w tabeli układu ma
   **archetyp** i **formę treści**. Bez tego krok budowy zamienia każdy
   cel na ten sam szablon `nagłówek → akapit → przyciski` i wychodzi
   strona poprawna, której nikt nie zapamięta (audyt 18.08.2026).
10. **Każda para sąsiednich pasów ma nazwany separator.** „Sekcje
    odróżnia rytm, nie linie" jest decyzją dopiero wtedy, gdy powiesz,
    czym ten rytm jest widoczny. Rozróżnienie zapisane liczbowo —
    inaczej powstają tła różniące się o 1,08:1, czyli poniżej progu
    zauważalności, i strona czyta się jak jedna płachta.
11. **Zasób generowany wchodzi tylko po teście użyteczności.** Przy
    każdym slocie na grafikę lub wideo z AI stoi zapisana odpowiedź na
    pytanie: *jaką informację, emocję albo rozróżnienie wnosi, czego nie
    daje prawdziwy materiał firmy?* Brak konkretnej odpowiedzi = brak
    slotu i brak zamówienia do kroku grafik. Dodatkowo obowiązuje reguła
    twarda: **materiał dekoracyjny nigdy nie leży pod tekstem** — albo
    jest tłem bez tekstu, albo elementem obok. Wymóg kontrastu tekstu
    i widoczność dekoracji to sprzeczne wymagania w tym samym miejscu;
    przygaszenie do czytelności zabija dekorację, za którą ktoś zapłacił.
12. **Ton nazwany, środek zakazany.** `## Kierunek` wskazuje JEDEN
    nazwany ton estetyczny (np. warsztatowy/surowy, redakcyjny/
    magazynowy, elegancki/luksusowy, organiczny/naturalny, retro,
    geometryczny, miękki/pastelowy, industrialny/użytkowy) i jedno
    zdanie, czemu wynika z odcisku firmy. Liczy się intencjonalność,
    nie intensywność: dopracowany minimalizm i odważniejszy ton działają
    tak samo dobrze — nie działa „uniwersalnie i elegancko", czyli ton
    środka, który mógłby stać na dowolnej stronie (to definicja sztancy
    z testu antydomyślnego). Decyzja sprzeczna z tonem wymaga zapisanego
    powodu.
13. **Tło jest decyzją, nie domyślnością.** `## Kolory` zapisuje
    atmosferę tła: płaska barwa jest legalnym wyborem, ale nazwanym
    („płasko, bo…"); gdy ton tego chce — delikatny gradient, ziarno albo
    subtelny wzór geometryczny, wykonalne w czystym CSS (tokeny
    w „Dla budowy", zero plików z zewnętrznych hostów). Granice twarde:
    kontrast tekstu liczy się na najmniej korzystnym punkcie tła (przy
    gradiencie — na obu końcach), dekoracja nigdy pod tekstem
    (zasada 11), atmosfera nie może być animowana wbrew
    `prefers-reduced-motion`.

## Sekcje

| H2 | Co zawiera |
|---|---|
| `## Kierunek` | 2–3 zdania nastroju — jak strona ma działać na klienta; **nazwany ton estetyczny** (zasada 12) z jednym zdaniem, czemu wynika z odcisku |
| `## Odcisk i decyzje niezamienne` | **obowiązkowa**: pięć osi odcisku firmy, ≥ 3 konsekwencje wizualne z odniesieniem do id sekcji lub nazwy tokenu, ≥ 3 decyzje nie do przeniesienia na konkurenta |
| `## Inspiracje` | skąd kierunek: linki/zrzuty + jak blisko wzorca idziemy — co odwzorowujemy wiernie, co bierzemy tylko jako kierunek, czego świadomie nie bierzemy |
| `## Dominanta i ranking` | **obowiązkowa**: strategia dominanty, tabela priorytetów treści i zasobów, bilans pierwszego ekranu, tryb akcentu |
| `## Kolory` | tło, tekst, akcent, tło kart — wartości hex + dlaczego; **atmosfera tła** (zasada 13): płasko/gradient/ziarno/wzór jako nazwana decyzja |
| `## Typografia` | konkretna rodzina i wagi z manifestu skilla (nie „w duchu X"), charakter, skala, baza 16 px |
| `## Układ i rytm` | jedna strona/podstrony + tabela sekcji dla głównej I każdej podstrony (id, kolejność, cel, **archetyp**, **forma treści**, źródło, **separator**, warunek/zapasowy plan), reguła powtórzeń, projekt formularza (gdy jest), szerokość treści, skala tekstu, odstępy, zaokrąglenia, cienie, elementy przyklejone |
| `## Zdjęcia` | jak traktujemy zdjęcia: kadry, maski, filtry, co pokazujemy + zlecenia obróbki dla kroku grafik |
| `## Logo` | plan użycia logo: warianty na jasne/ciemne tło, minimalny rozmiar, margines ochronny, dopuszczalne modyfikacje, fallback tekstowy |
| `## Grafika i ikony` | ikony: własne SVG rysowane pod projekt, awaryjnie biblioteka vendorowana; grubość kreski ikon jako token (budowa przenosi 1:1); favicon: zamówienie z jednoznacznym formatem pliku; ilustracje/dekoracje: opcjonalnie generowane (Kie.ai); emoji w roli ikon — nigdy |
| `## Ruch` | poziom (spokojny/wyrazisty), narzędzie (CSS+IO / AOS / GSAP lokalnie), tokeny ruchu (czas, dystans, easing, opóźnienia), opcjonalna animacja-wideo z przyciskiem pauzy, co się rusza, a co nigdy |
| `## Czego nie robimy` | jawna lista wykluczeń |

### Sekcja `## Odcisk i decyzje niezamienne`

Zapis wyniku analizy, którą skill wykonuje w kroku „cicha analiza".
Do 12.08.2026 ta analiza działała **wyłącznie w pamięci modelu** — dobra
instrukcja bez śladu w pliku nie jest kontraktem: następne kroki nie
odróżniają decyzji wynikającej z firmy od bezpiecznej wartości domyślnej,
a sam skill może się zamknąć bez dowodu, że krytyka w ogóle się odbyła.

Trzy bloki, wszystkie obowiązkowe:

1. **Pięć osi odcisku** — główny mechanizm zaufania, emocja klienta
   przed zakupem, tempo usługi, rodzaj dowodu, relacja właściciel–klient.
   Po jednym zdaniu, z faktu z `firma.md`, nie z wyobraźni.
2. **Co najmniej trzy konsekwencje wizualne**, każda z **odniesieniem do
   id sekcji albo nazwy tokenu**. „Strona ma być spokojna" nie jest
   konsekwencją. „Mechanizm zaufania to widoczny efekt → sekcja
   `efekty-skrot` dostaje archetyp `mozaika-1+N` i priorytet 1" — jest.
3. **Co najmniej trzy decyzje niezamienne** — odpowiedź na pytanie
   „które moje decyzje NIE pasowałyby do dwóch innych firm z tej samej
   branży?". Jeśli wszystkie pasują, projektujesz sztancę: wróć do osi.

Walidacja: każda pozycja bloków 2 i 3 musi zawierać identyfikator sekcji
(`#id`) albo nazwę tokenu (`--nazwa`). Zdania bez takiego odniesienia
liczą się jako niewypełnione — to jedyny sposób, żeby rubryka nie
zamieniła się w ogólniki.

### Sekcja `## Dominanta i ranking`

Odpowiada na pytanie, którego dotąd nikt w łańcuchu nie zadawał: **co na
tej stronie jest największe i dlaczego akurat to.** Cztery elementy:

1. **Strategia dominanty** — jedna z trzech:
   - `typograficzna` — nagłówek otwarcia jest zdarzeniem; wymagany
     stosunek największego stopnia pisma do bazowego **≥ 3,5** na
     komputerze i **≥ 2,5** na telefonie (skala płynna `clamp()`, baza
     nigdy poniżej 16 px);
   - `obrazowa` — dominantą jest zasób firmy; wskazany obraz zajmuje
     **≥ 20%** pierwszego ekranu na komputerze i **≥ 30%** na telefonie,
     próg typograficzny wolno wtedy obniżyć;
   - `mieszana` — wystarczy spełnić jedno z dwóch, ale wskaż które.

   Strategia jest **wyborem projektowym**, nie wartością domyślną:
   firma, której przewagą są zdjęcia, nie ma dominanty typograficznej.
2. **Tabela priorytetów.** Wszystkie treści i zasoby podstrony w jednym
   rankingu — bez remisów:

   | Priorytet | Co | Docelowy udział powierzchni | W pierwszym ekranie |
   |---|---|---|---|
   | 1 | `<zasób lub treść>` | `<%>` | tak / nie |

   Reguła twarda: **żadna dekoracja nie może mieć w pierwszym ekranie
   większego pola niż priorytet 1.** Dziś strona Pawła łamała to
   siedmiokrotnie — wideo tła 74,5% powierzchni wobec 16% składanki
   przed/po (pomiar 18.08.2026, 1440×900).
3. **Bilans pierwszego ekranu** — lista ról, które muszą być widoczne
   „w kilka sekund", każda przypisana do konkretnego elementu:
   `usługa` · `dowód` · `cena` · `kontakt`. Obietnica ceny **nie jest**
   ceną: „cenę znasz przed przyjazdem" to `usługa`, a nie `cena`.
   Rolę `cena` zalicza wyłącznie widoczna liczba.
4. **Tryb akcentu** — `punktowy 1–4%` albo `strukturalny 4–12%`
   powierzchni, plus wskazanie **1–2 miejsc strukturalnych** (pas
   konkretów, rama dominanty, finałowe CTA). Górna granica bez trybu
   bywa czytana jak cel: kolor marki został wtedy tylko na guzikach
   i strona wyglądała jak szablon z podmienionym kolorem przycisku.

Dodatkowo, gdy `firma.md` wskazuje kanał przyjmujący zdjęcia i wycenę
ze zdjęcia — zapisz **najkrótszą ścieżkę scenariusza**: jedno CTA
pierwszego ekranu prowadzi **bezpośrednio** do tego kanału albo do
formularza na tej samej stronie. Telefon i pozostałe kanały zostają
równorzędne; przycisk prowadzący do informacji (cennik) nie zalicza się
jako droga do konwersji.

### Katalog archetypów sekcji (lista zamknięta)

Archetyp opisuje **relację i rytm**, nie estetykę: co jest szerokie, co
wąskie, gdzie idzie oko, jaki jest stosunek obrazu do tekstu. Nie wolno
wymyślać nowych pozycji — lista jest zamknięta, żeby sama nie stała się
generatorem sztancy w drugą stronę.

| Archetyp | Kompozycja | Kiedy |
|---|---|---|
| `dominanta-dowodowa` | jeden zasób dowodowy zajmuje ≥ 60% szerokości pasa i ≥ 50% jego wysokości; tekst jest podpisem, nie partnerem | sekcja, w której materiał firmy sam jest argumentem |
| `pas-konkretow` | 2–4 liczby stopniem 36–44 px z podpisami 16 px w jednym rzędzie; bez prozy | ceny „od", lata, terminy — wszędzie, gdzie liczba jest dowodem |
| `split-asymetryczny` | dwie kolumny w proporcji ok. 1:2 albo 2:1 (nie 1:1); węższa niesie tekst, szersza obraz lub odwrotnie | zestawienie argumentu z materiałem |
| `proces-krokowy` | 3–5 ponumerowanych kroków w rzędzie, numer wyróżniony akcentem | „jak to działa", przebieg usługi |
| `mozaika-1+N` | jedna pozycja wiodąca wyraźnie większa + N mniejszych w siatce | galeria, w której nie wszystkie pozycje są równie mocne |
| `argument-waski` | kolumna maks. 60 znaków, wycentrowana, dużo powietrza wokół | jedno zdanie, które ma wybrzmieć; uczciwe zastrzeżenie |
| `cta-finalowe` | pas o tle kontrastującym z resztą strony, jeden cel, maks. dwa przyciski | domknięcie podstrony |
| `pytania` | lista rozwijana albo dwie kolumny pytań | FAQ |
| `tekst-prosty` | nagłówek + proza + ewentualne przyciski | **wariant domyślny — traktuj jak koszt, nie jak wybór** |

**Reguła zmienności** (sprawdzana bramką `wiz-rytm` w kroku budowy):

- ≥ 7 sekcji na podstronie → **≥ 4 różne archetypy**; 5–6 sekcji → ≥ 3;
- żaden archetyp nie obejmuje **więcej niż połowy** sekcji podstrony;
- **maks. dwie** identyczne sekcje z rzędu;
- `tekst-prosty` na więcej niż 1/3 sekcji = sygnał, że projekt nie
  powstał — wróć do `## Dominanta i ranking`.

### Forma treści (kontrakt dla kroku tekstów)

Każda sekcja dostaje jedną z wartości: `proza` · `lista` · `kroki` ·
`liczby` · `galeria` · `pytania`. Krok tekstów dostarcza **dokładnie ten
typ segmentu**; rozjazd (umowa mówi „lista", tekst przychodzi prozą)
**zatrzymuje łańcuch i wraca do rozmowy**, zamiast być po cichu
rozstrzygany zasadą „dosłowność tekstu wygrywa". Ta cicha zasada
kosztowała nas zaplanowany rytm sekcji „teren" (audyt 18.08.2026).

Archetyp i forma muszą do siebie pasować: `pas-konkretow` wymaga
`liczby`, `proces-krokowy` wymaga `kroki`, `mozaika-1+N` i
`dominanta-dowodowa` wymagają `galeria`, `pytania` wymagają `pytania`.

### Separator pasów

Dla **każdej pary sąsiednich sekcji** zapisz, czym je widać osobno:

| Separator | Warunek zapisu |
|---|---|
| `tło` | podaj oba kolory i policzony kontrast — **≥ 1,15:1**, inaczej to nie jest separator, tylko złudzenie |
| `linia` | grubość i kolor, kontrast do obu teł ≥ 3:1 |
| `odstęp` | skok odstępu co najmniej dwukrotny wobec odstępu wewnątrz sekcji |
| `szerokość` | zmiana szerokości kolumny treści o ≥ 25% |
| `kompozycja` | zmiana archetypu na taki, który zmienia kierunek czytania (np. proza → pas liczb) |

Jeden separator na parę wystarczy; dwa wolno. Przy `tło` liczby bierz
ze skryptu `kontrast.py`, nigdy z głowy.

### Macierz kontrastów (sekcja `## Kolory`)

Kontrasty liczy wyłącznie skrypt `kontrast.py`; do pliku trafia wynik
trybu pełnej macierzy (`--macierz`): wszystkie pary tekst/tło oraz
stany interakcyjne (fokus, najechanie, obrysy) na **każdym** tle
zdefiniowanym w tokenach. Zasady:

1. **Komplet albo nic.** Zmiana dowolnego tokenu — zwłaszcza tła —
   unieważnia wszystkie stare wyniki: skrypt liczy całość na raz,
   a do pliku wkleja się komplet razem z nagłówkiem (data + hash
   tokenów). Doliczenie jednej pary „przy okazji" zostawia resztę
   liczbom z poprzedniej palety — dokładnie tak po zmianie beżu
   zostały w pliku cztery nieaktualne wartości (audyt 19.08.2026).
2. **Hash wykrywa nieaktualność.** Hash w nagłówku odpowiada dokładnie
   aktualnym tokenom; wynik z hashem innym niż policzony z bieżącej
   tabeli kolorów jest nieważny i trzeba go wymienić w komplecie.
3. **Fokus na każdym tle ≥ 3:1 (WCAG 1.4.11) — kontrola twarda.**
   Każde tło musi mieć co najmniej jeden token fokusa z progiem;
   ciemna sekcja lub pas wymaga **osobnego, jasnego tokenu fokusa** —
   bez niego skrypt zgłasza BŁĄD, nie ostrzeżenie (audyt 19.08.2026:
   fokus 2,34:1 na ciemnej sekcji przeszedł, bo nikt nie policzył
   stanów na tym tle).
4. **Pary tekst/stan są w macierzy informacyjne**: progi (4,5:1 tekst,
   3:1 UI) wiążą dla zestawień, których projekt faktycznie używa —
   `NIE` przy parze nieużywanej (np. jasny tekst na jasnym tle) nie
   jest błędem, tylko dowodem, że policzono wszystko.

### Zamówienia jednoznaczne w `## Grafika i ikony`

Dwie wartości z tej sekcji są kontraktami dla dalszych kroków:

- **Favicon — właścicielem formatu jest styl.** Zamówienie wskazuje
  jednoznacznie format pliku (np. `SVG`), nie „ikonkę strony" ogólnie.
  Krok grafik dostarcza dokładnie zamówiony format, a gdy się nie da —
  zapisuje w `grafiki.md` jawny wyjątek z powodem i zamiennikiem;
  walidator grafik sprawdza zgodność formatu z zamówieniem. Bez
  formatu w zamówieniu rozjazd (zamówiony SVG, dostarczony PNG)
  wychodzi dopiero w audycie (19.08.2026).
- **Grubość kreski ikon jest tokenem** (np. `1,75 px`), nie opisem
  („cienka kreska"). Budowa przenosi wartość 1:1 do `stroke-width`
  wszystkich ikon; bez tokenu inline SVG kończy z domyślnym 2 px
  (audyt 19.08.2026).

Sekcja `## Ruch` jest obowiązkowa — strony kursu mają robić wrażenie ruchem
(decyzja 11.08, szczegóły i drabinka narzędzi w [decyzje.md](decyzje.md)).
Reguły stałe: biblioteki vendorowane lokalnie (zero CDN), animacje wejściowe
raz, `prefers-reduced-motion` honorowane, treść widoczna bez JS. Animacja-
-wideo (opcja płatna, Kie.ai): plik lokalny w `strona/`, wyciszona pętla
z posterem, budżet ~1–2 MB, **obowiązkowy przycisk pauza/wznów** (ruch
trwający ponad 5 s musi dać się zatrzymać niezależnie od ustawień
systemowych — WCAG 2.2.2), brak autoodtwarzania przy oszczędzaniu
danych, przy reduced-motion zostaje sam poster.

Kto wypełnia ten plik (rewizja 12.08.2026): **kierunek projektuje Claude
w pełnym automacie** — kursant nie odpowiada na żadne pytanie o kolory,
fonty czy animacje; z kursantem ustalana jest tylko **struktura strony**
(jedna strona/podstrony, lista sekcji → `## Układ i rytm`) oraz zadawane
raz, na otwarciu rozmowy, pytanie o stronę-wzorzec. Gdy kursant poda
wzorzec — albo gdy linki-inspiracje są już w `firma.md` — kierunek
wychodzi od nich, tak blisko oryginału, jak pozwala granica wzorca
(zasada 5); gdy ich nie ma — od logo, branży i charakteru firmy,
a sekcja `## Inspiracje` opisuje, skąd wzięły się decyzje, zamiast
linków od kursanta. Preferencje
zgłoszone przez kursanta z własnej inicjatywy są wiążące.

## Wypełniony przykład

Ciąg dalszy przykładu z `format-firma.md` — Remonty Wojtek.

---

# Remonty Wojtek — kierunek wizualny

*Ustalone w rozmowie 11.08.2026 na podstawie dwóch stron, które podobały się
Wojtkowi, i charakteru firmy z `firma.md`. Ten plik jest umową: skill budowy
robi dokładnie to, co tu stoi. Chcesz zmienić wygląd — zmieniamy najpierw ten
plik.*

## Kierunek

Strona ma robić wrażenie **solidnej roboty, nie agencji reklamowej**. Ciemna,
spokojna, z jednym mocnym akcentem. Klient ma pomyśleć „ten człowiek wie, co
robi" — czyli: duże, wyraźne liczby (lata, opinie, widełki cen), zdjęcia
przed/po jako główny bohater, zero ozdobników.

**Ton: warsztatowy/surowy.** Wynika z odcisku: jeden człowiek z ekipą,
dowodem jest efekt roboty, nie opowieść — więc ciężka typografia liczb,
ciemny grafit i bursztyn taśmy mierniczej zamiast „uniwersalnej
elegancji", która pasowałaby każdemu.

## Odcisk i decyzje niezamienne

**Pięć osi.** Mechanizm zaufania: pokazany efekt roboty (pary przed/po
z trzech lat). Emocja przed zakupem: strach przed fuszerką i przed
ekipą, która zniknie w połowie. Tempo usługi: powolne — remont to
tygodnie, nie godziny. Rodzaj dowodu: zdjęcia własnych realizacji plus
liczby lat. Relacja: jeden człowiek z ekipą, rozmowa wprost.

**Konsekwencje wizualne.**
1. Mechanizm zaufania to widoczny efekt → sekcja `#realizacje` dostaje
   archetyp `mozaika-1+N` i priorytet 1 w rankingu.
2. Strach przed znikającą ekipą → `#dowody` idzie **przed** ofertą,
   archetyp `pas-konkretow`, liczba lat stopniem 44 px.
3. Powolne tempo usługi → token `--czas-wejscia` 400 ms i tylko jedno
   wejście na sekcję; strona nie ma się nigdzie spieszyć.

**Decyzje niezamienne** (nie pasowałyby do dwóch innych firm remontowych).
1. Ciemne tło `--tlo #1c1917` przy branży, która domyślnie robi strony
   białe — bo zdjęcia wnętrz po remoncie świecą na ciemnym.
2. `#dowody` wyżej niż `#oferta`: u konkurencji cennik jest pierwszy;
   u Wojtka pierwsze jest „nie zniknę".
3. Brak sekcji „o nas" — jeden człowiek nie potrzebuje działu; jego
   obecność niesie `#wspolpraca`.

## Inspiracje

**Wzorzec 1:** strona X (link wklejony przez Wojtka, obejrzana 11.08).
- Odwzorowujemy wiernie: kolejność części (liczby → realizacje → oferta),
  asymetryczny podział otwarcia mniej więcej 1/3 do 2/3, duży kontrast
  rozmiarów nagłówków, gęstość pasa konkretów.
- Bierzemy jako kierunek: ciemne tło z ciepłym odcieniem zamiast czystej
  czerni — u wzorca tekst pomocniczy ma na nim 3,1:1, więc bierzemy
  kierunek koloru, a wartość rozjaśniamy do `#a8a29e` (4,9:1), bo tekst
  poniżej 4,5:1 nie przechodzi granicy dostępności.
- Nie bierzemy: animacji przy przewijaniu (rozprasza i spowalnia), zdjęć
  stockowych z uśmiechniętymi modelami (u nas tylko prawdziwe realizacje),
  pięciu podstron (za mało treści, one-page wystarczy).

**Wzorzec 2:** wariant żółty pizzerii pokazany jako przykład odważnego stylu.
- Wojtek: „za krzykliwe dla mnie" — potwierdzone, zostajemy przy spokojnym.
  Bierzemy tylko jedno: grube obramowanie przycisku głównego, żeby CTA było
  nie do przeoczenia.

Z żadnego wzorca nie kopiujemy tekstów, zdjęć ani logo — układ, kolory
i rytm wolno odwzorować blisko, cudza treść i znaki firmowe zostają
u właściciela.

## Dominanta i ranking

**Strategia: obrazowa.** Przewagą Wojtka są zdjęcia realizacji, nie
sposób mówienia — dominantą jest para przed/po z otwarcia, nie nagłówek.
Nagłówek otwarcia i tak idzie w górę skali (`clamp(34px, 5.5vw, 56px)`,
stosunek 3,5 do bazy), ale próg zalicza obraz.

| Priorytet | Co | Docelowy udział powierzchni | W pierwszym ekranie |
|---|---|---|---|
| 1 | para przed/po `salon-przed-po.jpg` | 28% pierwszego ekranu | tak |
| 2 | telefon + przycisk „Zadzwoń" | 4% | tak |
| 3 | pas liczb (lata, realizacje) | 12% | częściowo |
| 4 | ceny „od" w ofercie | — | nie |
| 5 | pozostałe pary przed/po (mozaika) | — | nie |
| 6 | ikony liniowe przy krokach | < 1% | nie |

Dekoracji generowanej **nie ma** — patrz `## Grafika i ikony`.

**Bilans pierwszego ekranu:** `usługa` → nagłówek `#otwarcie`;
`dowód` → para przed/po `#otwarcie`; `cena` → widełki „od 1200 zł/m²"
w pasie `#dowody` bezpośrednio pod otwarciem; `kontakt` → przycisk
telefonu `#otwarcie`. Cztery z czterech.

**Tryb akcentu: strukturalny 4–12%.** Miejsca strukturalne: pas
`#dowody` (bursztynowe liczby na ciemnym) i `#kontakt` (pełne
bursztynowe tło pasa). Poza tym akcent tylko punktowo.

**Najkrótsza ścieżka:** `firma.md` mówi, że Wojtek wycenia z rzutu albo
zdjęcia wysłanego na WhatsApp → drugi przycisk otwarcia prowadzi
bezpośrednio do WhatsAppa, nie do cennika.

## Kolory

| Rola | Wartość | Dlaczego |
|---|---|---|
| Tło strony | `#1c1917` | ciemny ciepły grafit — „solidnie", nie „gotycko"; czysta czerń wypada zimno przy zdjęciach wnętrz |
| Tekst | `#f5f0ea` | złamana biel, kontrast do tła 15,4:1 — zapas ponad wymagane 4,5:1 |
| Akcent | `#e8a13d` | bursztyn — kolor taśmy mierniczej i wysokiej „wizówki"; tylko przycisk główny, ceny „od" i podkreślenia, maks. 10% ekranu |
| Tło kart | `#292420` | o stopień jaśniejsze od tła — sekcje odróżnia rytm, nie linie |
| Tekst na akcencie | `#1c1917` | ciemny na bursztynie, kontrast 8,0:1 |
| Obrys fokusa | `#e8a13d` | bursztyn — 8,0:1 na tle strony, 7,0:1 na kartach; na bursztynowym pasie niewidoczny, tam wariant ciemny |
| Obrys fokusa na pasie akcentu | `#1c1917` | ciemny obrys na bursztynie, 8,0:1 — każde tło musi mieć token fokusa ≥ 3:1 (WCAG 1.4.11) |

**Atmosfera tła: płaskie barwy — celowo.** Jedyną fakturą strony są
zdjęcia wnętrz; każdy gradient czy wzór konkurowałby z dowodem, a rytm
robi różnica teł `#1c1917`/`#292420` (zasada 13: płasko też jest
decyzją, więc stoi tu nazwana).

Dla budowy: komplet kontrastów policzony skryptem w trybie pełnej
macierzy (nie „na oko") i wklejony niżej; przy zmianie dowolnego tokenu
przeliczyć CAŁĄ macierz i wymienić komplet — hash w nagłówku wykrywa
nieaktualne wyniki. Pary z `NIE` to zestawienia, których projekt nie
używa (tekst główny nigdy nie leży na bursztynowym pasie); fokus musi
mieć `TAK` na każdym tle. Pary dla stanów (najechanie, linki,
obramowania pól) dojdą do macierzy, gdy te tokeny powstaną — elementy
interfejsu ≥ 3:1 (WCAG 1.4.11).

```
Macierz kontrastów — data 2026-08-11, hash tokenów 30ab90f8e9cb
Tokeny: 3 tła, 4 kolory pierwszego planu (tekst 2, stan 0, fokus 2).
Zmiana dowolnego tokenu zmienia hash: wynik ze starym hashem jest nieaktualny — przelicz i wymień komplet.

tekst glowny #f5f0ea na tlo strona #1c1917: 15.44:1 | próg >=4,5: TAK
tekst glowny #f5f0ea na tlo karty #292420: 13.55:1 | próg >=4,5: TAK
tekst glowny #f5f0ea na tlo pas-kontakt #e8a13d: 1.93:1 | próg >=4,5: NIE
tekst na-akcencie #1c1917 na tlo strona #1c1917: 1.00:1 | próg >=4,5: NIE
tekst na-akcencie #1c1917 na tlo karty #292420: 1.14:1 | próg >=4,5: NIE
tekst na-akcencie #1c1917 na tlo pas-kontakt #e8a13d: 7.99:1 | próg >=4,5: TAK
fokus jasny #e8a13d na tlo strona #1c1917: 7.99:1 | próg >=3,0: TAK
fokus jasny #e8a13d na tlo karty #292420: 7.02:1 | próg >=3,0: TAK
fokus jasny #e8a13d na tlo pas-kontakt #e8a13d: 1.00:1 | próg >=3,0: NIE
fokus ciemny #1c1917 na tlo strona #1c1917: 1.00:1 | próg >=3,0: NIE
fokus ciemny #1c1917 na tlo karty #292420: 1.14:1 | próg >=3,0: NIE
fokus ciemny #1c1917 na tlo pas-kontakt #e8a13d: 7.99:1 | próg >=3,0: TAK

Kontrola fokusa (WCAG 1.4.11 — każde tło musi mieć token fokusa >=3,0:1):
tlo strona #1c1917: OK (fokus jasny #e8a13d = 7.99:1)
tlo karty #292420: OK (fokus jasny #e8a13d = 7.02:1)
tlo pas-kontakt #e8a13d: OK (fokus ciemny #1c1917 = 7.99:1)
Wynik: OK — każde tło ma token fokusa >=3,0:1.
```

## Typografia

- **Nagłówki: Archivo Black** (waga 400; z manifestu skilla) — mocny,
  ciężki krój; komunikat „konkret", pasuje do dużych liczb.
- **Tekst: Inter** (wagi 400 i 600; z manifestu) — neutralny, bardzo
  czytelny; 16 px bazowo, także w polach formularza.
- Skala: napis otwierający wyraźnie dominuje (ok. 3× tekstu bazowego),
  dalej spokojnie. Liczby w sekcji dowodów większe niż ich podpisy.
- Dla budowy: pliki lokalne, oficjalne woff2 dostawcy w podzbiorach
  latin + latin-ext (bez CDN — RODO; bez własnego subsetowania —
  pułapka znikających znaków); poniżej 16 px w polach
  formularza Safari przybliża widok przy fokusie.

## Układ i rytm

- **Jedna przewijana strona** z odnośnikami do sekcji, w tej kolejności:

| Sekcja (id) | Cel | Archetyp | Forma treści | Źródło materiału | Separator od poprzedniej | Warunek / zapasowy plan |
|---|---|---|---|---|---|---|
| otwarcie | telefon + obietnica w 3 sekundy, para przed/po jako dominanta | `split-asymetryczny` (2:1 na rzecz zdjęcia) | proza | firma.md: cel „ma zadzwonić" | — (pierwsza) | — |
| dowody | duże liczby: lata, realizacje, widełki cen | `pas-konkretow` | liczby | firma.md: dowody | `kompozycja` (proza → liczby) + `tło` `#1c1917`/`#292420`, 1,19:1 | warunek: opinie po potwierdzeniu liczby; do tego czasu lata, realizacje i widełki |
| oferta | usługi z cenami „od" | `tekst-prosty` | lista | firma.md: oferta | `odstęp` (128 px wobec 64 px wewnątrz) | uwaga: ceny wyłącznie jako „od" — kwota ostateczna zależy od wyceny |
| realizacje | pary zdjęć przed/po | `mozaika-1+N` | galeria | grafiki/opisy.md: dopuszczone | `kompozycja` + `tło` 1,19:1 | warunek: poniżej 3 par → `dominanta-dowodowa` z jedną parą |
| wspolpraca | jak wygląda współpraca w 3 krokach | `proces-krokowy` | kroki | firma.md: proces | `kompozycja` | — |
| zastrzezenie | czego Wojtek nie robi i dlaczego | `argument-waski` | proza | firma.md: zastrzeżenia | `szerokość` (620 px wobec 1100 px) | — |
| kontakt | formularz + telefon | `cta-finalowe` | proza | decyzja: formularz TAK | `tło` bursztyn `#e8a13d`, 4,1:1 do tła strony | — |

Siedem sekcji, **sześć archetypów**, `tekst-prosty` raz — reguła
zmienności spełniona z zapasem.

- Kolejność wynika z celu „ma zadzwonić": telefon widoczny w otwarciu
  i przyklejony na dole ekranu telefonu.
- Dużo powietrza między sekcjami; wewnątrz sekcji gęsto — rytm „oddech,
  konkret, oddech".
- Zaokrąglenia małe — duże promienie robią „aplikację do medytacji".
  Zero cieni, głębię robi różnica teł.
- Dla budowy: szerokość treści maks. 1100 px; odstępy w skali 8 px
  (między sekcjami 96 px na komputerze / 64 px na telefonie); jeden
  promień zaokrągleń: 6 px.

## Zdjęcia

- Tylko prawdziwe zdjęcia z realizacji Wojtka. Żadnych stocków, żadnego AI
  w miejscach, które klient mógłby wziąć za prawdziwe wnętrze.
- Pary **przed/po** jako główny format — obok siebie na komputerze, jedno
  pod drugim na telefonie, zawsze w tej samej kolejności (przed z lewej/góry).
- Kadry proste, bez masek i filtrów — filtr na zdjęciu remontu podważa
  wiarygodność. Dopuszczenie wyrównania ekspozycji jest granicą, nie
  zleceniem: obecna wersja grafik ekspozycji nie zmienia. Dokładny kadr
  brzegów wpisuj per slot.
- Gotową składankę przed/po używaj w całości, nie tnij i nie odbijaj.
  Osobnych zdjęć nie składa krok grafik; jeśli strona ma pokazać parę
  dwóch plików, zapisz dwa osobne sloty, a układ realizuje budowa.

### Zlecenia plikowe dla grafik

Każdy obraz oczekiwany przez sekcję musi mieć stabilny slot. Ta tabela
jest wiążąca razem z tabelami sekcji; sprzeczność między nimi jest błędem.

| Slot | Podstrona / sekcja (id) | Rola / wariant | Źródło | Zapas | Proporcja slotu | Dokładna obróbka |
|---|---|---|---|---|---|---|
| otwarcie-dowod | index.html / otwarcie | przed-po, **priorytet 1** | salon-przed-po.jpg | naroznik-przed-po.jpg | 3:2 | cały plik; bez kadru; **≥ 1600 px szerokości** (dominanta obrazowa) |
| realizacje-1 | index.html / realizacje | przed-po wiodące (mozaika 1+N) | naroznik-przed-po.jpg | — | 3:2 | cały plik; bez kadru; maks. 1200 px |
| realizacje-2 | index.html / realizacje | przed-po 2 | lazienka-przed-po.jpg | bez obrazu | 3:2 | cały plik; bez kadru; maks. 1200 px |

**Proporcja slotu jest wiążąca dla kroku grafik.** Rozjazd większy niż
5% między proporcją slotu a proporcją dostarczonego pliku jest błędem
zgłaszanym **przed** wygenerowaniem albo obróbką pliku — nie po. Slot
3:2 wypełniony plikiem 2:1 daje przez `object-fit: contain` naklejkę
zawieszoną w pustce, a przez `cover` — przycięty dowód (zakazane).
Slot dominanty wymaga materiału o rozdzielczości pozwalającej go
powiększyć; jeśli jej nie ma, to jest **zamówienie do właściciela**,
a nie powód do zmiany strategii na typograficzną po cichu.

## Logo

- Logo dostarczone (poziomy znak z napisem). Na stronie: nagłówek
  i stopka, bez przeróbek kolorystycznych.
- Na ciemnym tle wyłącznie wariant jasny — nigdy ciemny napis na
  ciemnym tle.
- Minimalna wysokość 28 px, margines ochronny równy wysokości znaku;
  puste marginesy pliku przycięte (wykonanie: krok grafik).
- Zapasowo, tam gdzie znak byłby nieczytelny (bardzo małe rozmiary):
  napis „Remonty Wojtek" krojem nagłówkowym.

## Grafika i ikony

- Ikony rysowane pod tę stronę jako proste SVG liniowe (słuchawka, zegar,
  poziomica, młotek) — jedna grubość kreski: token `1,75 px`, budowa
  przenosi go 1:1 do `stroke-width`; kolor tekstu, akcent tylko
  przy przycisku głównym. Spójny zestaw robi „porządną firmę", gotowe
  klipartowe zestawy i emoji robią „stronę z generatora".
- Favicon: **SVG** (znak z logo na przezroczystym tle). Format jest
  częścią zamówienia — krok grafik dostarcza dokładnie SVG albo
  zapisuje w `grafiki.md` jawny wyjątek z powodem i zamiennikiem.
- Awaryjnie (gdyby rysowane nie wyszły): biblioteka SVG vendorowana
  lokalnie z manifestu skilla. Generowanie AI (Kie.ai) nie służy
  ikonom — ewentualnie ilustracjom i grafikom dekoracyjnym.
- **Zasoby generowane: brak.** Test użyteczności (zasada 11): *jaką
  informację, emocję albo rozróżnienie wniosłaby ilustracja AI, czego
  nie dają zdjęcia realizacji Wojtka?* Odpowiedź: żadnego — u firmy,
  której przewagą są prawdziwe wnętrza, ilustracja abstrakcyjna
  odbiera miejsce dowodowi i nic nie wnosi. Brak odpowiedzi = brak
  slotu; nie zamawiamy do kroku grafik.
- Gdyby zasób generowany kiedyś wszedł: **nigdy pod tekstem**, w slocie
  o proporcji zgodnej z plikiem, poza ścieżką krytyczną, z zapisaną
  funkcją w tej sekcji. Dekoracja bez zapisanej funkcji jest usuwana
  przez kontrolę kroku budowy, a nie negocjowana.

## Ruch

Poziom: **spokojny**. Sekcje pojawiają się miękko przy przewijaniu (raz,
przy pierwszym dojściu) — i to wszystko; liczby w sekcji dowodów stoją
od razu, bez doliczania (licznik to gadżet z reklam, dowód nie
potrzebuje animacji). Przyciski z wyraźną reakcją na najechanie
i dotyk. Ruch ma mówić „solidnie", nie „nowocześnie za wszelką cenę" —
u Wojtka wow robi para przed/po, nie efekty przy przewijaniu.

Dla budowy: narzędzie CSS + obserwator widoczności, bez bibliotek.
Tokeny wejść: przesunięcie 16 px w górę, czas 400 ms, easing ease-out,
opóźnienie między elementami 80 ms. Wejścia raz; przy systemowym
„ogranicz animacje" — zero ruchu; treść widoczna bez JS.

## Czego nie robimy

- efektów, w których tło przesuwa się inaczej niż treść (tzw. parallax),
  przypinania sekcji ani niczego ponad miękkie pojawianie się treści
- doliczających się liczników i animowanych statystyk — liczby stoją od razu
- karuzel — wszystko widać od razu, przewijanie pionowe wystarczy
- zdjęć stockowych i generowanych AI udających realizacje
- emoji w roli ikon — ikony tylko rysowane SVG
- jasnego motywu jako drugiej wersji (jedna wersja = łatwe utrzymanie)
- pop-upów jakiegokolwiek rodzaju

---

## Uwagi do przykładu

- Ten plik powstaje w rozmowie **po** wywiadzie, więc wolno mu cytować
  `firma.md` (cel „ma zadzwonić" → przyklejony telefon). To pokazuje, dlaczego
  styl jest drugi w łańcuchu, nie pierwszy.
- Nazwy krojów są konkretne, bo skill stylu wybiera z manifestu
  zatwierdzonych zasobów (references skilla) — budowa niczego nie
  dobiera, tylko vendoruje wskazane pliki. Zasada bez zmian: plik
  zawsze opisuje stan faktyczny strony.
- Tabela kolorów z policzonymi kontrastami: liczy je skill
  **deterministycznie, skryptem** — nie „na oko" (review złapał błędne
  wartości liczone z głowy) — a wynik stoi w pliku; przy zmianie
  dowolnego tokenu obowiązkowe przeliczenie pełnej macierzy
  (`kontrast.py --macierz`) i wymiana kompletu wyników — hash
  w nagłówku macierzy wykrywa nieaktualne liczby; progi 4,5:1 (tekst)
  i 3:1 (UI, fokus na każdym tle).
