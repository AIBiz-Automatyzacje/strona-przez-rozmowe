# Format `docs/grafiki.md` — manifest grafik strony

*Dokument roboczy kursu, 16.08.2026, po review drugiej pary oczu.
Kanoniczny kontrakt między skillem grafiki a skillem budowy. Budowa
wybiera pliki wyłącznie z tego manifestu i nigdy z `docs/grafiki/`.*

## Jurysdykcja

- `styl.md` definiuje sloty, role, kolejność, zapas i sposób prezentacji
  (proporcje miejsca, maska, wysokość logo, ruch). Nadal jest kontraktem
  budowy dla pytania **jak ma wyglądać** strona.
- `grafiki.md` rozlicza każdy slot ze stylu i jest jedynym źródłem dla
  pytania **który gotowy plik wstawić**. Może wskazać zapas albo jawne
  `bez obrazu` z powodem, ale nie zmienia struktury ani stylu.
- `tresc.md` jest jedynym źródłem altów i podpisów. Kluczem jest nazwa
  źródłowa z `docs/grafiki/`, także po zmianie formatu pliku wynikowego.
  Dla nowego materiału powstałego po tekstach klucz może przejściowo nie
  istnieć tylko razem z `nieaktualne: tresc`; budowa jest wtedy
  zablokowana do odświeżenia tekstów.
- `opisy.md` jest jedynym źródłem aktualnego statusu zgody pojedynczego
  materiału. Plik ze statusem innym niż `dopuszczone` nie może mieć
  wyniku używanego przez stronę.

## Reguły deterministyczne

1. Każdy slot obrazu lub wideo z unii: tabel sekcji `styl.md`, `## Zdjęcia`,
   `## Logo`, `## Ruch` i rozstrzygnięć układowych ma dokładnie jeden
   wiersz w `## Mapa użycia`: ID obrazu, `wideo:<slot>`, zapas albo
   `— (bez obrazu)` z powodem. Nazwy slotów w mapie są **konkretne**
   i pochodzą z wiążącej mapy slotów `styl.md` (`### Zlecenia plikowe
   dla grafik`): zakres w rodzaju `mozaika-2…4` albo `galeria-1…N`
   rozpisuje się na kolejne numery (`mozaika-2`, `mozaika-3`,
   `mozaika-4`), nigdy nie wkleja dosłownie; ID spoza zleceń — poza
   slotami `layout-*` i wideo — jest błędem lintu.
2. Jeden wiersz `## Pliki` opisuje dokładnie jeden plik wynikowy. Trzy
   favicony to trzy wiersze. Jeden plik źródłowy użyty w dwóch rolach
   o różnych wymiarach daje dwa wyniki i dwa rekordy audytu; gdy jednak
   źródło nie jest większe od mniejszego z celów, wyniki byłyby
   identyczne (bez powiększania), więc powstaje jeden wynik z większym
   `max-long`. Ten sam
   gotowy wynik może obsadzić kilka slotów — wtedy występuje raz w
   `## Pliki`, a kilka razy w `## Mapa użycia`.
3. Każdy wynik ma stabilny `slot`, wariant, kolejność, dokładne wymiary,
   **rozmiar renderowany**, wagę, pochodzenie, klucz altu i rekord audytu.
   Nazwy `[5 plików]`, `wg stylu` i listy plików w jednej komórce są błędem.
   Kolumna `Render px` to rozmiar, w jakim plik faktycznie się wyświetla
   (ze `styl.md`, nie z oglądu) — bez niej nie da się ocenić, czy plik
   nie jest wielokrotnie większy niż jego miejsce na stronie. Budżet wagi
   zależy od **roli** pliku, nie od jego formatu: logo ≤ 40 KB, dekoracja
   rastrowa ≤ 150 KB, kandydat LCP i poster ≤ 200 KB, wideo odtwarzane
   automatycznie ≤ 1 MB. Wymiary i wagę rozlicza się z pliku
   **wynikowego**, nie z materiału wejściowego: wynik poniżej
   minimalnego boku zamówionego w `styl.md` (`≥ N px`) jest błędem,
   a logo musi mieć naturalny wymiar ≥ 2× rozmiaru renderowanego
   (kolumna `Render px`) — mniejszego znaku nie ratuje ekran Retina.
   Wyjątek jakościowy przysługuje wyłącznie zdjęciom w rolach
   dowodowych (dowód, kandydat LCP) — poza regułami `format`
   i `logo-2x`, które dotyczą favicony i logo — i istnieje **tylko**
   jako wiersz sekcji `## Wyjątki`; adnotacja w „Uwadze dla budowy”
   wyjątkiem nie jest i lint jej nie honoruje.
4. Obróbkę wolno wykonać wyłącznie dostarczonym wrapperem
   `obrobka-macos.js` albo `obrobka-windows.ps1`. Rekord JSON zawiera
   SHA-256 wejścia i wyjścia, parametry, wersję narzędzia oraz wynik
   kontroli. Sam opis operacji w Markdown nie jest dowodem.
5. Budowa nie obrabia obrazów i nie czyta rekordów audytu: liczy
   SHA-256 każdego pliku w `strona/img/` i porównuje z kolumną
   „SHA-256 wyniku” w `## Operacje` (doprecyzowanie 17.08.2026 po review
   budowy); rozjazd plik–manifest blokuje budowę (`nieaktualne:
   grafiki`). Zgodność manifest–rekord audytu jest obowiązkiem grafik
   i ich lintu.
6. AI nigdy nie zajmuje roli `realizacja`, `przed-po`, `dowód`, `galeria
   realizacji` ani postera sugerującego realną usługę. Pochodzenie jest
   jawne per plik.
7. **Wariant mobilny.** Wynik o szerokości ponad 1200 px użyty w treści
   strony (slot z `## Mapa użycia` inny niż `layout-*` i wideo) ma
   dodatkowo wariant mobilny: osobny wiersz `## Pliki` z **tą samą
   wartością `Slot bazowy`** co plik bazowy — po wspólnym `Slot bazowy`
   budowa rozpoznaje parę i składa `srcset`/`sizes` (html-css-js.md §7).
   `ID wyniku` = `<ID bazowe>-mobil`, `Wariant` = `mobilny`, plik
   wynikowy z przyrostkiem `-mobil` (np. `hero.jpg` → `hero-mobil.jpg`),
   szerokość 800 px (te same proporcje, to samo źródło, ten sam klucz
   altu i pochodzenie). Wariant powstaje wrapperem jak każdy wynik
   (reguła 4) i ma własny wiersz `## Operacje` oraz rekord audytu.
   Plik ponad 1200 px w treści bez wiersza wariantu zatrzyma budowę
   (`nieaktualne: grafiki`).

## Szkielet

Tekst w nawiasach ostrych/kwadratowych jest instrukcją szablonu: przed
kontrolą musi zostać zastąpiony pełną wartością albo cały nieużywany
wiersz usunięty. Nie jest legalną wartością manifestu. Hashe i listy
operacji wpisuj jako goły tekst, bez odwrotnych apostrofów — lint
porównuje komórkę z rekordem audytu znak po znaku i toleruje jedynie
apostrofy obejmujące całą wartość.

```markdown
# Grafiki strony — manifest

schema: grafiki/v1
przygotowane: 2026-08-16
system: macOS | Windows
narzędzia: obrobka-macos/1.1.0 | obrobka-windows/1.1.0-untested
zakres: rdzeń | rdzeń + G | rdzeń + W | rdzeń + G + W

## Podsumowanie

[3–5 zdań po ludzku: ile zdjęć użyto, co z logo i faviconą, co jest
poza stroną i dlaczego, czy powstało AI/wideo. Brak dodatków nie jest
opisywany jako brak jakości ani nieukończenie.]

## Pliki

| ID wyniku | Slot bazowy | Wariant | Źródło (`docs/grafiki/`) | Wynik (`strona/img/`) | Wymiary px | Render px | Waga B | Alt-klucz (`tresc.md`) | Pochodzenie | Audyt |
|---|---|---|---|---|---:|---:|---:|---|---|---|
| img-lezanka-karta | index-efekty-1 | karta | lezanka-bezowa-przed-po.jpg | lezanka-bezowa-przed-po-900.jpg | 900×767 | 506×431 | 182304 | lezanka-bezowa-przed-po.jpg | własne | docs/grafiki/.audyt/img-lezanka-karta.json |
| logo-naglowek | layout-logo | poziomy | logo.png | logo.png | 1312×312 | 151×36 | 74321 | logo.png | własne | docs/grafiki/.audyt/logo-naglowek.json |
| favicon-32 | layout-favicon-32 | 32 | logo.png | favicon-32.png | 32×32 | 32×32 | 1842 | logo.png | własne | docs/grafiki/.audyt/favicon-32.json |
| favicon-180 | layout-favicon-180 | 180 | logo.png | favicon-180.png | 180×180 | 180×180 | 9112 | logo.png | własne | docs/grafiki/.audyt/favicon-180.json |
| favicon-512 | layout-favicon-512 | 512 | logo.png | favicon-512.png | 512×512 | 512×512 | 28113 | logo.png | własne | docs/grafiki/.audyt/favicon-512.json |

## Mapa użycia

| Slot | Kolejność | Podstrona | Sekcja (id) | Rola | ID wyniku / bez obrazu | Źródło decyzji | Uwaga dla budowy |
|---|---:|---|---|---|---|---|---|
| index-otwarcie-media | 10 | index.html | otwarcie | zdjęcie kluczowe | img-lezanka-karta | styl.md `## Zdjęcia` | ten sam gotowy wynik może obsadzić dwa sloty |
| index-efekty-1 | 20 | index.html | efekty-skrot | karta 1 | img-lezanka-karta | styl.md `## Zdjęcia` | — |
| uslugi-przebieg-media | 30 | uslugi.html | przebieg | zdjęcie sprzętu | — (bez obrazu) | opisy.md: `nie używać` | zapasu brak; zachowaj sekcję bez obrazu |
| layout-logo | 900 | wszystkie | @layout | logo | logo-naglowek | styl.md `## Logo` | wysokość i pozycja nadal wg styl.md |
| layout-favicon-32 | 910 | wszystkie | @layout | favicon 32 | favicon-32 | rozstrzygnięcia układowe styl.md | `<link rel="icon">` |
| layout-favicon-180 | 920 | wszystkie | @layout | apple-touch-icon | favicon-180 | rozstrzygnięcia układowe styl.md | `<link rel="apple-touch-icon">` |
| layout-favicon-512 | 930 | wszystkie | @layout | favicon 512 | favicon-512 | rozstrzygnięcia układowe styl.md | ikona wysokiej rozdzielczości |

## Operacje

| ID wyniku | Operacje (dokładnie jak w rekordzie audytu) | SHA-256 wejścia | SHA-256 wyniku | Kontrola |
|---|---|---|---|---|
| img-lezanka-karta | skalowanie 917→900; konwersja do jpg q78; konwersja profilu do sRGB; metadane prywatne usunięte | <pełny SHA-256 wejścia> | <pełny SHA-256 wyniku> | OK || 506×431 
| logo-naglowek | przycięcie marginesów (zapas 8 px); kadr brzegów: 346/366/124/100 px; konwersja do png; konwersja profilu do sRGB; metadane prywatne usunięte | <pełny SHA-256 wejścia> | <pełny SHA-256 wyniku> | OK || 151×36 
| favicon-32 | <dokładna lista z audytu> | <pełny SHA-256 wejścia> | <pełny SHA-256 wyniku> | OK || 32×32 
| favicon-180 | <dokładna lista z audytu> | <pełny SHA-256 wejścia> | <pełny SHA-256 wyniku> | OK || 180×180 
| favicon-512 | <dokładna lista z audytu> | <pełny SHA-256 wejścia> | <pełny SHA-256 wyniku> | OK || 512×512 

## Poza stroną

| Plik źródłowy | Aktualny status (`opisy.md`) | Powód | Źródło decyzji |
|---|---|---|---|
| sprzet-lokal.jpg | nie używać | obca nazwa i numer na koszulce | decyzja właściciela 16.08, uzgodniona w opisy.md |

## Wyjątki

Jedyne miejsce, w którym odstępstwo od budżetu albo zamówienia istnieje.
Reguły (słownik zamknięty): `waga` (budżet wagi; tylko rola dowodu/LCP),
`wymiar` (wynik poniżej minimalnego boku z zamówienia `styl.md`),
`nadmiar` (plik ponad 2,5× szerszy niż render; tylko rola dowodu/LCP),
`format` (format inny niż zamówiony w `styl.md`; Wartość nazywa
zamówienie i zamiennik), `logo-2x` (logo poniżej 2× rozmiaru
renderowanego). „Wartość” cytuje aktualny pomiar — lint porównuje ją
z plikiem i nieaktualny wpis blokuje; „Uzasadnienie” mówi, dlaczego
odstępstwo służy stronie. Bez wiersza przekroczenie jest błędem.

| ID wyniku | Reguła | Wartość | Uzasadnienie |
|---|---|---|---|
<!-- bez wiersza, jeśli nie ma wyjątków -->

## Wygenerowane

Kolumny „Koszt zaakceptowany” i „Koszt” (w `## Wideo`) niosą **dokładnie**
`zgoda właściciela DD.MM.RRRR` i nic więcej — **bez kwot ani szacunków**
(decyzja 17.08.2026); lint odrzuca każdą inną wartość oraz każdą walutę,
„kredyt”, „ok.”, „≈” w całej sekcji `## Wygenerowane` i `## Wideo`, także
w notatkach pod tabelą. Warianty niewybrane i poprawki (task ID, plik
stanu, że były za osobną zgodą) opisujesz **jednym zdaniem pod tabelą**,
nie w kolumnie zgody.

| ID wyniku | Slot | Model | Prompt (dosłownie) | Proporcje | Koszt zaakceptowany | Task ID | Plik stanu | Ograniczenie użycia |
|---|---|---|---|---|---|---|---|---|
<!-- bez wiersza, jeśli nic nie wygenerowano -->

## Wideo

| Slot | Kolejność | Podstrona | Sekcja | MP4 | Poster (ID wyniku) | Wymiary px | Czas s | Waga B | Model | Prompt | Koszt | Task ID | Plik stanu |
|---|---:|---|---|---|---|---:|---:|---:|---|---|---|---|---|
<!-- bez wiersza, jeśli wideo nie powstało -->

## Dla budowy

- Wstawiaj wyłącznie `ID wyniku` wskazane w `## Mapa użycia`, w rosnącej
  kolejności. Sposób prezentacji bierz ze `styl.md`. Nie zaczynaj budowy,
  jeśli `status.md` ma `nieaktualne: styl`, `tresc`, `grafiki` albo
  `grafiki-generowane`. Flaga `strona` jest natomiast zleceniem dla
  budowy do odświeżenia istniejącej strony.
- Dla `<img>` przepisz `width` i `height` z `## Pliki`; `loading="lazy"`
  poza pierwszym obrazem otwarcia, który ma `fetchpriority="high"` i nie
  ma lazy loadingu. Alt i podpis pobierz z `tresc.md` po `Alt-klucz`.
- Składanki przed/po wstawiaj jako jeden plik; nie dziel ich CSS-em.
- **Proporcje pliku ≠ proporcje slotu w `styl.md` to nie konflikt i nie
  pytanie.** Kolumna „Uwaga dla budowy” w mapie **informuje** (np.
  „plik ~2:1, nie rozciągać”), nigdy nie zleca zmiany geometrii sekcji
  („dopasować miejsce do pliku” jest błędem redakcyjnym manifestu). Proporcja ze `styl.md` opisuje pole zarezerwowane w układzie;
  plik z `## Pliki` (np. ilustracja bez tła po przycięciu przezroczystych
  marginesów, ~2:1 zamiast 3:2) siedzi w tym polu w całości, wyśrodkowany,
  bez rozciągania i bez kadrowania (`object-fit: contain` albo pole
  o wysokości z pliku). Manifest nie zmienia geometrii sekcji — mówi
  tylko, jaki plik i „nie rozciągać”; budowa nie regeneruje pliku i nie
  poprawia `styl.md`.
- Logo bez wyniku: użyj tekstowej nazwy firmy z `tresc.md`. Favicon bez
  wyniku: nie twórz zastępczej ikony i nie pytaj — brak własnej favicony
  jest legalny. `.ico` nie powstaje.
- Wideo wskazane w mapie jako `wideo:<slot>`: `muted loop playsinline`,
  `preload="none"`, podany poster,
  widoczny przycisk pauzy; przy `prefers-reduced-motion` nie uruchamiaj
  MP4, pokaż poster. Brak wideo = zwykły obraz/poster albo brak obrazu
  zgodnie z mapą.
```

## Firma bez zdjęć i bez logo

Manifest nadal jest kompletny. `## Pliki` zawiera linię
`Brak plików wynikowych: tak`, a `## Mapa użycia` rozlicza każdy slot jako
`— (bez obrazu)` z zapasem ze stylu lub powodem. Dla `layout-logo` wpisuje
fallback tekstowy, dla `layout-favicon` legalny brak ikony. Nie generuj
pliku tylko po to, by tabela nie była pusta.

## Słownik operacji (zamknięty)

| Operacja | Zapis | Dowody własnych realizacji |
|---|---|---|
| normalizacja orientacji zapisanej przez aparat | `normalizacja orientacji EXIF n→1` | tak; tylko z odczytanego tagu 2–8, przez wrapper |
| zmniejszenie | `skalowanie A→B` | tak; B ≤ A, nigdy powiększanie |
| kadr brzegów | `kadr brzegów: góra/dół/lewo/prawo px` | tak; tylko brzegi, nie zawartość |
| przycięcie przezroczystych marginesów | `przycięcie marginesów (zapas n px)` | tylko logo/grafiki; zdjęcie wyłącznie po jawnym zleceniu jednolitego brzegu |
| kwadratowe płótno ikony | `osadzenie na przezroczystym płótnie N×N` | tylko PNG logo/favicon; centruje piksele bez ich powiększania |
| konwersja formatu | `konwersja do jpg qNN` albo `konwersja do png` | tak |
| normalizacja koloru | `konwersja profilu do sRGB` | tak; macOS sprawdza osadzony profil, Windows czeka na test akceptacyjny |
| usunięcie danych prywatnych | `metadane prywatne usunięte` | tak; GPS/IPTC/XMP i prywatne EXIF/TIFF, techniczne wymiary/ColorSpace mogą zostać odtworzone przez enkoder |
| generacja od zera | `wygenerowane — <model>` | nie dotyczy; nigdy rola dowodowa |

**Nie ma operacji ekspozycji**, dopóki obie gałęzie systemowe nie mają
zmierzonej, równoważnej implementacji. Zapis stylu „dozwolone wyrównanie
ekspozycji” jest granicą, nie zleceniem: skill pozostawia ekspozycję bez
zmian. Faktyczne zlecenie takiej korekty oznacza `bez obróbki ekspozycji`
i jawne ostrzeżenie w Uwadze mapy albo podsumowaniu — nigdy w sekcji
`## Operacje`, bo nie jest to operacja wykonana przez wrapper — a nie surowe
wywołanie innego narzędzia.

Poza słownikiem są m.in.: ręczne `sips -f`, odbicie lustrzane inne niż
normalizacja tagu orientacji, dowolny obrót użytkowy, retusz/klonowanie,
AI-edit, filtry, korekty części kadru, usuwanie/dorysowanie elementów,
składanie nowych par przed/po. Prośba właściciela nie rozszerza słownika.

## Rekord audytu i odtwarzalność

Każdy wynik ma osobny JSON `docs/grafiki/.audyt/<id>.json` utworzony przez
wrapper. Minimalne pola: `schema`, `tool`, `sourceName`, `input.path`,
`input.sha256`, wymiary i orientacja wejścia, `output.path`, hash/format/
wymiary wyniku, komplet `parameters`, lista `operations` i `verification`.
Przy kwadratowym płótnie rekord zachowuje także wymiary wyrenderowanej
treści; kontrola „bez powiększania" dotyczy treści, nie dodanych
przezroczystych pikseli płótna.
Lint porównuje rekord z plikiem i manifestem. Zmiana źródła, parametrów,
wersji narzędzia albo wyniku wymaga ponownego przetworzenia; ręczna edycja
tekstu operacji nie przechodzi kontroli.

## Nazwy i formaty

- Wyniki: małe litery, cyfry i myślniki, bez diakrytyków. Zachowaj rdzeń
  opisowej nazwy źródłowej; wariant rozmiaru/roli dopisz, gdy jedno źródło
  ma kilka wyników.
- Źródła `IMG_1234` dostają opisową nazwę przy przyjęciu do ewidencji;
  `opisy.md` i handoff `nieaktualne: tresc` aktualizuje się w tym samym
  checkpointcie.
- Rdzeń: prawdziwy JPEG lub PNG. Magic bytes muszą zgadzać się z
  rozszerzeniem. WebP może być wejściem na sprawdzonym macOS; HEIC wolno
  najpierw spróbować lokalnie, ale sonda go nie potwierdziła. Żaden z nich
  nie jest formatem wyniku.
- Format favicony zamawia `styl.md` i jest właścicielem tej decyzji.
  Grafiki dostarczają dokładnie zamówiony format; gdy to niewykonalne
  (np. SVG — poza słownikiem operacji wrappera), zapisują wyjątek
  `format` z powodem i zamiennikiem, a lint porównuje wynik
  z zamówieniem.

## Statusy

- `grafiki: w_toku | zakończony` to stan etapu.
- `nieaktualne: grafiki` oznacza niezgodny manifest albo lokalne wyniki
  (zmiana slotu, roli, pliku, kadru, wymiaru, statusu zgody). Artefakt
  istnieje, gdy istnieje `docs/grafiki.md`.
- `nieaktualne: grafiki-generowane` oznacza wyłącznie płatne pliki AI
  niezgodne z kierunkiem wizualnym. Istnieje, gdy manifest ma co najmniej
  jeden wynik `wygenerowane`. Ta flaga nie unieważnia własnych zdjęć.
- Obie wartości mogą wystąpić jednocześnie. Odświeżenie usuwa tylko flagę,
  której zakres faktycznie doprowadzono do zgodności.
