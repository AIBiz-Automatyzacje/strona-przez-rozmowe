# Narzędzia rdzenia — obróbka bez instalacji

*Stan na 16.08.2026. macOS zmierzony (sonda w `kurs/narzedzia-grafiki/SONDA.md`),
Windows przygotowany, ale **niezweryfikowany na prawdziwej maszynie** —
mów o nim „gałąź przygotowana", nigdy „działa".*

Wszystkie polecenia uruchamiaj **z katalogu głównego projektu kursanta**
(tego, w którym leżą `docs/` i `strona/`). `{baseDir}` = katalog tego
skilla. Ścieżki wejść/wyjść podawaj względem katalogu projektu albo
absolutne — lint rozwiązuje je względem projektu.

## 1. Wykrycie systemu (bez opowiadania kursantowi)

```bash
uname -s 2>/dev/null || echo WINDOWS
```

- `Darwin` → gałąź **macOS**: `osascript -l JavaScript` + AppKit/ImageIO
  (wbudowane, zero instalacji, zero pytań systemu o zgodę).
- inaczej → gałąź **Windows**: `powershell.exe` (Windows PowerShell 5.1,
  wbudowany) + System.Drawing (.NET Framework, wbudowany).
- brak obu → NIE improwizuj (`sips`, ImageMagick, Python) — etap zostaje
  `w_toku` z jednym zdaniem do kursanta i punktem wznowienia.

Opcjonalnie sprawdź `python3`/`python` **tylko wtedy, gdy kursant wybrał
dodatek** — rdzeń Pythona nie potrzebuje. W rdzeniu `python3` wolno
wywołać wyłącznie dla lintu (§5) i tylko po sprawdzeniu bez uruchamiania,
że nie jest zaślepką (§5, `PYTHON_OK`). **Pliki `.md`
(opisy.md, firma.md, status.md, manifest) zmieniasz wyłącznie narzędziami
Edit / Write — nigdy `python3 -`, `sed -i` ani `cat >>`, w żadnej fazie**
(także checkpointy i dodatki). Na czystym macOS bez narzędzi
deweloperskich `python3` jest zaślepką, która otwiera systemowe okno
instalacji, a doklejanie tekstem psuje tabele.

## 2. Jedyna droga obróbki: wrapper z audytem

Zdjęcia-dowody, logo i favicon przechodzą **wyłącznie** przez wrapper.
Nie wywołuj `sips -c/-f/-r`, ImageMagicka, jednorazowych skryptów ani
edycji „ręcznie". Wrapper zna tylko dozwolone operacje, sam pisze rekord
audytu (`docs/grafiki/.audyt/<id>.json`, SHA-256 wejścia i wyjścia,
parametry, wersja, wynik kontroli) i **odmawia** wszystkiego innego —
nie ma flagi odbicia ani obrotu użytkowego.

Co robi każdy przebieg (kolejność stała): odczyt tagu orientacji EXIF
i fizyczna normalizacja → wyznaczenie jednego końcowego kadru brzegów
z dokładnych czterech wartości oraz granic przezroczystej treści (gdy
trim jest zlecony; wrapper łączy oba ograniczenia) → zmniejszenie do
`max-long` (nigdy powiększanie) → świeży raster bez metadanych →
konwersja profilu do sRGB → zapis JPEG (jakość) albo PNG (alfa) atomowo
→ weryfikacja (magic bytes, brak prywatnych metadanych, orientacja 1,
brak powiększenia) → rekord JSON. Ostatnia linia stdout to ten rekord.

### macOS

```bash
osascript -l JavaScript "{baseDir}/scripts/obrobka-macos.js" \
  --input "docs/grafiki/<zrodlo>" --output "strona/img/<wynik>" \
  --record "docs/grafiki/.audyt/<id>.json" \
  [--max-long 1200] [--quality 78] [--crop G,P,D,L] [--trim-alpha 8] \
  [--canvas-square N] \
  [--source-name <nazwa-zrodlowa>] [--overwrite]
```

- format wyniku wynika z **rozszerzenia `--output`** (`.jpg` → JPEG
  z `--quality`, `.png` → PNG z alfą);
- `--crop` = góra,prawo,dół,lewo w px, kadr **wyłącznie brzegów**;
- `--trim-alpha n` = przycięcie przezroczystych marginesów z zapasem n px
  (logo, favicon); pełnorozdzielczy skan alfy;
- `--canvas-square n` = po skalowaniu wycentruj treść na przezroczystym
  PNG `n×n`; nie skaluje treści w górę i jest tylko dla logo/favicon;
- `--max-long 0` = bez skalowania;
- `--overwrite` tylko dla wcześniej rozpoznanego wyniku tego samego slotu
  (odświeżenie), nigdy „na wszelki wypadek"; wrapper nie nadpisze źródła
  (także przez alias/symlink).

Kontrola metadanych wyniku (niezależna od wrappera):

```bash
osascript -l JavaScript "{baseDir}/scripts/sprawdz-metadane-macos.js" \
  "strona/img/<wynik>" --require-clean
```

Oczekiwane: `privateKeys=[]`, `clean=true`, `orientation=1`,
`profile="sRGB IEC61966-2.1"`.

WebP został sprawdzony przez dekoder systemowy. HEIC nie został
potwierdzony w sondzie: spróbuj przez wrapper, a jeśli AppKit odmówi,
poproś po ludzku o eksport JPEG/PNG. Wynik zawsze jest JPEG/PNG.

### Windows (gałąź przygotowana, niezweryfikowana)

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "{baseDir}\scripts\obrobka-windows.ps1" `
  -InputPath "docs\grafiki\<zrodlo>" -OutputPath "strona\img\<wynik>" `
  -RecordPath "docs\grafiki\.audyt\<id>.json" `
  [-MaxLong 1200] [-Quality 78] [-CropTop 0 -CropRight 0 -CropBottom 0 -CropLeft 0] `
  [-TrimAlphaPadding 8] [-CanvasSquare N] [-SourceName <nazwa>] [-Overwrite]
```

`-ExecutionPolicy Bypass` dotyczy tylko tego procesu (Mark-of-the-Web na
pobranym pluginie), nie zmienia ustawień kursanta. Rekord ma wersję
`obrobka-windows/1.1.0-untested` — lint zgłasza `windowsAcceptance=PENDING`;
do zaliczenia macierzy z SONDA.md nie mów kursantowi, że Windows jest
sprawdzony. HEIC/WebP/SVG na Windows **nie są obiecane**: poproś o eksport
JPEG/PNG z telefonu albo zastosuj legalny „bez obrazu".

## 3. Wymiary docelowe i wagi

Treść strony ma maks. 1100 px (styl.md), pod ekrany Retina ×2:

| Rola (slot) | `max-long` | Format | Waga — **limit blokujący** |
|---|---|---|---|
| zdjęcie otwarcia (hero, kandydat LCP) | 1600 | JPEG q78 | ≤ 200 KB |
| galeria 2 kolumny | 1200 | JPEG q78 | ≤ 350 KB (dowód) |
| skróty, karty, cennik | 900 | JPEG q78 | ≤ 250 KB (dowód) |
| logo (poziome) | **2× rozmiar renderowany ze `styl.md`**, maks. 800 szer. | PNG (alfa) | **≤ 40 KB** |
| dekoracja rastrowa (ilustracja, tło) | jak slot | JPEG/PNG/WebP | **≤ 150 KB** |
| favicon | 32 / 180 / 512 (osobne wyniki) | PNG | — |
| poster wideo | jak slot | JPEG/PNG | ≤ 200 KB |
| wideo odtwarzane automatycznie | jak slot | MP4 | **≤ 1 MB** (większe tylko odroczone albo na żądanie) |

**Budżet zależy od roli i od rozmiaru renderowanego, nie od kategorii
pliku.** Do 18.08.2026 logo o wadze 161 KB przechodziło jako
„ostrzeżenie", choć miało **8,7× większą szerokość naturalną niż miejsce,
w którym się wyświetlało** (1312 px pliku na element 151 px), a ilustracja
dekoracyjna 534 KB mieściła się w ogólnym budżecie projektu. Generator
oceniał plik według kategorii, nie według pracy, którą plik wykonuje.

Twarda reguła nadmiaru: **żaden raster nie może być szerszy niż 2,5×
największego rozmiaru, w jakim jest renderowany** (wymiary bierz ze
`styl.md`, nie z oglądu). Wyjątek — i tylko on — przysługuje zdjęciom
w roli **dowodu**: tam czytelność plam jest ważniejsza niż bajty, a
wyjątek istnieje wyłącznie jako wiersz sekcji `## Wyjątki` manifestu
(ID wyniku, reguła, zmierzona wartość, uzasadnienie —
format-grafiki.md); adnotacja w uwadze mapy wyjątkiem nie jest.
Logo i dekoracja z wyjątku wagowego i nadmiaru nie korzystają nigdy;
logo za małe (naturalny wymiar poniżej 2× renderu z kolumny `Render px`)
to błąd, chyba że większy oryginał po prostu nie istnieje — wtedy
jawny wiersz `logo-2x` w `## Wyjątki`.

**Proporcja slotu jest wiążąca.** `styl.md` zapisuje proporcję każdego
slotu; rozjazd większy niż 5% wobec proporcji pliku zgłaszasz **zanim**
plik powstanie albo zostanie obrobiony. Slot 3:2 wypełniony plikiem 2:1
daje albo naklejkę zawieszoną w pustce (`contain`), albo przycięty
materiał (`cover`, przy dowodzie zakazany).

**Zasób generowany wymaga zapisanego testu użyteczności** w `styl.md`
(sekcja `## Grafika i ikony`): jaką informację, emocję albo rozróżnienie
wnosi, czego nie daje prawdziwy materiał firmy. Brak odpowiedzi = brak
zamówienia. Nie generujesz „bo slot jest w umowie" — slot bez
uzasadnienia jest błędem umowy do zgłoszenia.

Reguły: nigdy nie powiększaj pikseli treści (869 px zostaje 869 px przy
celu 900); przezroczyste kwadratowe płótno favicony może być większe od
treści, bo nie zmienia jej pikseli. Składanki
przed/po **w całości**; jeden rozmiar per rola — jedyny wyjątek to
wariant mobilny (akapit niżej); ten sam
plik w dwóch rolach o różnych wymiarach = dwa wyniki i dwa rekordy —
wyjątek: gdy dłuższy bok źródła ≤ mniejszy z celów, oba wyniki byłyby
identyczne (bez powiększania), więc powstaje **jeden** wynik z `max-long`
większego slotu i obsadza oba sloty w mapie (Uwaga dla budowy: „ten sam
wynik, źródło mniejsze od obu celów").

**Wariant mobilny (obrazy responsywne).** Wynik o szerokości ponad
1200 px użyty w treści strony (slot inny niż `layout-*` i wideo)
dostaje drugi przebieg wrappera na **tym samym źródle**:
`--max-long 800`, wynik `<nazwa bazowa>-mobil.<roz>` (np. `hero.jpg` →
`hero-mobil.jpg`), osobny rekord audytu i osobny wiersz `## Pliki`
z tą samą wartością `Slot bazowy` co plik bazowy oraz `Wariant` =
`mobilny` (format-grafiki.md, reguła 7). Budowa z tej pary składa
`srcset`/`sizes`, żeby telefon nie pobierał desktopowych pikseli
(próba 2: pełna strona główna 1,16 MB na szerokości 375). Plik ponad
1200 px w treści bez wiersza wariantu zatrzymuje budowę
(`nieaktualne: grafiki`).
Przekroczenie wagi **dowodu** blokuje kontrolę 3, dopóki manifest nie ma
wiersza `waga` w `## Wyjątki` z aktualną wagą i uzasadnieniem — dopiero
z wierszem zostaje ostrzeżenie (czytelność plam bywa ważniejsza niż
50 KB, ale tę decyzję się zapisuje, nie zakłada). Przekroczenie limitu
**logo, dekoracji, postera i wideo automatycznego blokuje** bez drogi
wyjątku: te pliki nie niosą dowodu, a odbierają pasmo temu, który go
niesie.

Favicon z logo: wyznacz jeden `--crop` do samego znaku (wartości z oglądu
i wymiarów logo), a następnie uruchom trzy osobne przebiegi
`--max-long 32/180/512` + `--trim-alpha 4` + odpowiadające
`--canvas-square 32/180/512`. **Każdy przebieg dostaje jako
`--input` oryginalne `docs/grafiki/logo.png`**, ten sam `--crop` i
`--source-name logo.png`; nie karm wrappera pośrednim „wynikiem znaku".
Dzięki temu hash wejścia, ścieżka audytu i źródło manifestu wskazują ten
sam plik. `.ico` nie powstaje.

Po wyniku logo i każdej faviconie sprawdź niezależnie realne
przezroczyste piksele (sam kanał bez przezroczystych pikseli nie wystarcza):

```bash
osascript -l JavaScript "{baseDir}/scripts/sprawdz-metadane-macos.js" \
  "strona/img/<wynik>.png" --require-clean --require-alpha
```

Oczekiwane: `realAlpha=true`. Na Windows ta kontrola pozostaje częścią
niezaliczonej bramki akceptacyjnej.

## 4. Słownik operacji (zamknięty)

Wrapper zapisuje wyłącznie: `normalizacja orientacji EXIF n→1`,
`skalowanie A→B`, `kadr brzegów: G/D/L/P px`, `przycięcie marginesów
(zapas n px)`, `osadzenie na przezroczystym płótnie N×N`, `konwersja do
jpg qNN` / `konwersja do png`, `konwersja
profilu do sRGB`, `metadane prywatne usunięte`; dla AI: `wygenerowane —
<model>`. **Ekspozycji nie ma** — nawet gdy styl.md ją „dopuszcza" (to
granica, nie zlecenie): zostaw bez zmian i odnotuj w manifeście
`bez obróbki ekspozycji` w Uwadze mapy lub podsumowaniu — **nigdy**
w kolumnie „Operacje", bo nie jest operacją wrappera. Prośba kursanta
słownika nie rozszerza.

## 5. Kontrola mechaniczna (kontrola 3)

Najpierw ustal, czy Python jest prawdziwy, **nie uruchamiając go** — na
czystym macOS `/usr/bin/python3` to zaślepka Apple, która przy pierwszym
wywołaniu otwiera systemowe okno instalacji narzędzi deweloperskich
(kursant nie wyrażał na to zgody). Prawdziwy Python jest wtedy, gdy
`command -v python3` wskazuje **coś innego niż** `/usr/bin/python3`
(np. instalacja z python.org po dodatku albo `.venv-grafiki/bin/python`)
**albo** `xcode-select -p` kończy się kodem 0 (narzędzia deweloperskie
są). Jedno polecenie:

```bash
p="$(command -v python3 || true)"; if [ -n "$p" ] && { [ "$p" != /usr/bin/python3 ] || xcode-select -p >/dev/null 2>&1; }; then echo PYTHON_OK; else echo PYTHON_BRAK; fi
```

`PYTHON_BRAK` = od razu checklista ręczna niżej, bez wywoływania
`python3`. Z Pythonem (testy kursu i każdy komputer, na którym daje
`PYTHON_OK`):

```bash
python3 "{baseDir}/scripts/sprawdz-grafiki.py" .
```

Skrypt **tylko flaguje** (BŁĄD / OSTRZEŻENIE / „nie sprawdzam"), nigdy
nie przepisuje manifestu. „Nie znaleziono pliku" = błąd ścieżki (uruchom
z katalogu projektu), nie awaria — **nie czytaj kodu lintu**, popraw
wywołanie. Trafienia oceniasz Ty; poprawka cofa plik do kontroli 1.

Bez Pythona — ta sama lista ręcznie, z rekordów audytu, listingu
`strona/img/` i `sprawdz-metadane-macos.js` (Windows: rekordy):

1. każdy plik w `strona/img/` ma wiersz w `## Pliki` i rekord audytu.
   Niezależnie policz SHA-256 źródła i wyniku (macOS:
   `shasum -a 256 "<plik>"`; Windows:
   `Get-FileHash -Algorithm SHA256 "<plik>"`) i
   porównaj z rekordem oraz `## Operacje`; `input.path` ma rozwiązać się
   dokładnie do `docs/grafiki/<Źródło>`, a `output.path` do
   `strona/img/<Wynik>`;
2. każde źródło ma w `opisy.md` status **dopuszczone**; żaden plik
   z linii „Poza stroną…" (tresc.md) ani ze statusem `nie używać`
   / `wymaga potwierdzenia` nie ma wyniku;
3. każdy slot z unii styl.md (tabele sekcji + `## Zdjęcia` + `## Logo`
   + `## Ruch` + rozstrzygnięcia układowe) ma dokładnie jeden wiersz mapy:
   wynik albo `— (bez obrazu)` z powodem; brak duplikatów slot/kolejność;
   ID slotów to konkretne nazwy ze styl.md — zakres (`galeria-1…N`)
   rozpisany na numery, nie wklejony dosłownie;
4. wymiary wyrenderowanej treści ≤ oryginał; większe może być tylko
   przezroczyste płótno zapisane w audycie; magic bytes = rozszerzenie;
   wagi wg tabeli — przekroczenie bez wiersza w `## Wyjątki` blokuje;
   wynik nie schodzi poniżej minimalnego boku z zamówienia styl.md
   (`≥ N px`); wynik ponad 1200 px w treści ma wiersz wariantu
   mobilnego ze wspólnym `Slot bazowy` (format-grafiki.md, reguła 7);
   logo ≥ 2× rozmiaru renderowanego; format favicony =
   zamówienie styl.md; favicon 32/180/512 jako trzy wiersze; logo
   i favicony przechodzą `--require-alpha`; wiersz `## Wideo`
   (dodatek W): wymiary, czas, waga i brak dźwięku
   z `sprawdz-wideo-macos.js` (kie.md), nie z pamięci;
5. operacje w `## Operacje` = dosłownie z rekordów; tylko słownik;
6. każdy wynik ma `Alt-klucz` istniejący w tabeli zdjęć tresc.md —
   brak dozwolony **tylko** razem z `nieaktualne: tresc` (nowy materiał);
7. AI nie stoi w rolach `realizacja`/`przed-po`/`dowód`/`galeria`;
   sekcje „Wygenerowane"/„Wideo" mają `Task ID` i `Plik stanu`;
8. w manifeście nie został żaden nawias szablonu (`<…>`, `[…]`).

## 6. Wykrywanie duplikatów przy imporcie

Przed skopiowaniem nowego pliku do `docs/grafiki/` policz SHA-256
(`shasum -a 256 <plik>`; Windows: `certutil -hashfile <plik> SHA256`)
i porównaj z hashami istniejących źródeł — identyczny plik pod inną
nazwą to alias: dopisz nazwę do Uwag istniejącego wpisu, **nie twórz
drugiego wpisu i nie pytaj o zgodę drugi raz**. Partie po 10 unikalnych
plików z checkpointem po każdej.
