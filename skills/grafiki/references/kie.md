# Kie.ai — grafiki (dodatek G) i wideo (dodatek W)

*Adaptacja SKILL.md skilla `kie-generate` (plugin aibiz, commit
`cbcdf49`) do kursu. Skrypty w `{baseDir}/scripts/`: `kie_image.py`,
`kie_video.py`, `env_loader.py` — self-contained, czytają `.env`
z katalogu projektu (idą w górę od bieżącego katalogu; uruchamiaj
z katalogu projektu). Interpreter: `.venv-grafiki/bin/python`
(Windows `.venv-grafiki\Scripts\python.exe`) — patrz kie-onboarding.md.*

## Zasady wspólne (nienegocjowalne)

1. **Zgoda przed wydaniem, bez kwot**: każde płatne zlecenie poprzedza
   jedno zdanie „to płatne z Twojego konta kie.ai" i klik „tak". Każda
   ponowna próba (poprawka promptu) = osobna zgoda. **Żadnych kwot,
   cen ani szacunków** w rozmowie, podsumowaniu i manifeście — w kolumnie
   „Koszt zaakceptowany"/„Koszt" wpisujesz **dokładnie** `zgoda właściciela
   DD.MM.RRRR` i nic więcej (lint odrzuca inną wartość i każdą walutę,
   „kredyt", „ok.", „≈" w całej sekcji). Warianty niewybrane i poprawki
   (task ID, plik stanu, osobna zgoda) — jednym zdaniem **pod tabelą**.
2. **Zawsze `--task-file`**: `docs/grafiki/.zadania/<slot>-<n>.json`.
   Skrypt zapisuje tam task_id atomowo **przed** pollingiem. Ścieżkę
   wpisujesz do szkicu manifestu (kolumna „Plik stanu") **zanim** zaczniesz
   czekać. Przerwanie → `recover`, nigdy drugie `generate`.
3. **Do Kie.ai idzie tylko prompt** — plus, po jednym pytaniu, własne logo
   kursanta (klatka wideo, referencja `edit`) albo plik wygenerowany.
   Zdjęcia klientów **nigdy** (audyt: w argumentach skryptów nie ma
   ścieżek do składanek). Tryby `edit`/`compose`/`remove-bg` wymagają
   ImgBB (plik publiczny ~1 h) — wolno tylko dla wygenerowanych i logo.
4. **AI nie udaje rzeczywistości**: żadnych „zdjęć" realizacji, wnętrz,
   ludzi, produktów „jak nasze". Wynik AI nigdy nie obsadza slotu
   `realizacja`/`przed-po`/`dowód`/`galeria realizacji`.
5. **Format sprawdza skrypt, nie nazwa pliku**: po pobraniu magic bytes
   decydują o rozszerzeniu; `--strict-format` przerywa bez zapisu przy
   rozjeździe. PNG z alfą (logo, klatka wideo) → model `nano-banana-2`
   + `--format png --strict-format` (GPT Image-2 ignoruje `--format`).
6. Po wyniku **ogląd** (Read): paleta ze styl.md, proporcje slotu, brak
   artefaktów tekstu/dłoni, brak „udawania realizacji"; wordmark tylko po
   kontroli polskiej nazwy znak po znaku. Wynik niepoprawny → nie do slotu,
   nie do wideo, nie do „akceptacji" kursanta.
7. Błędy: `401` klucz nieprawidłowy, `402` brak środków, `429` limit —
   powiedz po ludzku, **nie ponawiaj** 401/402; 429/5xx tylko przed
   utworzeniem taska albo jako polling istniejącego ID. Brak task_id po
   niejednoznacznej odpowiedzi → bez automatycznej ponownej próby;
   sprawdź historię zadań w panelu kie.ai.
8. **Kontrola ścieżek tuż przed uploadem**: dla każdego `--image`,
   wejścia `remove-bg`, `--first` i `--end` rozwiąż ścieżkę i sprawdź jej
   wpis w opisy.md. Dozwolony jest tylko plik oznaczony jako wygenerowany
   albo własne logo (logo do wideo po zgodzie). Składanka, realizacja lub
   inne zdjęcie klienta → przerwij przed uruchomieniem skryptu. Nie ufaj
   samej nazwie pliku ani wcześniejszej notatce w rozmowie.

## Prompt

Buduj **po angielsku** wg `prompty.md` (7 elementów, negacje semantyczne),
z palety hex i charakteru ze `styl.md` oraz „Czego nie robimy". Brand-rules
Akademii nie obowiązują. Konkretne teksty na grafice (nazwa firmy) —
dosłownie, w bloku `TEXT CONTENT TO DISPLAY`. Prompt zapisujesz dosłownie
w manifeście („Wygenerowane" / „Wideo").

## Grafiki — `kie_image.py`

```bash
PY=".venv-grafiki/bin/python"

# generate — text → image (bez ImgBB)
"$PY" "{baseDir}/scripts/kie_image.py" generate "<prompt>" "docs/grafiki/<nazwa>.png" \
  --model nano-banana-2 --ratio 1:1 --resolution 1K --format png --strict-format \
  --task-file "docs/grafiki/.zadania/<slot>-1.json"

# edit / compose / remove-bg — WYŁĄCZNIE wygenerowane pliki albo własne logo (ImgBB)
"$PY" "{baseDir}/scripts/kie_image.py" remove-bg "docs/grafiki/<wejscie>.png" "docs/grafiki/<wyjscie>.png" \
  --task-file "docs/grafiki/.zadania/<slot>-2.json"
"$PY" "{baseDir}/scripts/kie_image.py" edit "<instrukcja>" "docs/grafiki/<wyjscie>.png" \
  --image "docs/grafiki/<wejscie>.png" --model nano-banana-2 --format png --strict-format \
  --task-file "docs/grafiki/.zadania/<slot>-3.json"

# compose — WYŁĄCZNIE wygenerowane pliki / własne logo (każde --image osobno)
"$PY" "{baseDir}/scripts/kie_image.py" compose "<instrukcja>" "docs/grafiki/<wyjscie>.png" \
  --image "docs/grafiki/<wejscie-1>.png" --image "docs/grafiki/<wejscie-2>.png" \
  --model nano-banana-2 --format png --strict-format \
  --task-file "docs/grafiki/.zadania/<slot>-4.json"

# odzysk po przerwaniu — bez drugiej płatności
"$PY" "{baseDir}/scripts/kie_image.py" recover \
  --task-file "docs/grafiki/.zadania/<slot>-1.json"
```

Na Windows PowerShell ustaw `$PY =
".venv-grafiki\Scripts\python.exe"` i w każdej komendzie zastąp
`"$PY"` przez `& $PY`; pozostałe argumenty i cudzysłowy zostają.

| Parametr | Opcje | Uwagi |
|---|---|---|
| `--model` | `nano-banana-2` (domyślny w kursie), `nano-banana-pro`, `gpt-image-2` | GPT Image-2 ignoruje `--resolution`/`--format` i ma krótszą listę proporcji |
| `--ratio` | 1:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9, auto (+1:4, 1:8, 4:1, 8:1 tylko Nano Banana 2) | bierz z proporcji slotu w styl.md |
| `--resolution` | 1K, 2K, 4K | 1K wystarcza dla slotów ≤ 1600 px |
| `--format` | png, jpg | png dla alfy |
| `--task-file`, `--strict-format` | — | zawsze |

Wynik → `docs/grafiki/` pod
opisową nazwą → wpis w `opisy.md` (`dopuszczone`, Uwagi: „wygenerowane AI,
model, data, prompt w manifeście") — nowy **wiersz tabeli ewidencji**,
wstawiony narzędziem edycji bezpośrednio pod jej ostatnim wierszem, nie
`cat >>` na końcu pliku (wiersz po akapicie nie należy do tabeli; lint
zgłasza „poza tabelą ewidencji") → obróbka wrapperem jak w rdzeniu →
manifest „Wygenerowane" (`pochodzenie: wygenerowane`).

**Logo z briefu** (tylko handoff „nie mam, ale chcę"): brief wg
`prompty.md`; 2–3 warianty (zgoda przed klik, bez kwot); preferuj **sam
symbol bez tekstu** (nazwa jako tekst HTML w budowie); wordmark tylko po
kontroli literalnej. Wybrany plik musi mieć magic bytes PNG i **realną
alfę**, potwierdzoną `sprawdz-metadane-macos.js --require-alpha` — inaczej
`remove-bg` (ImgBB, zgoda) albo fallback symbol + nazwa
tekstowa; dopiero wtedy `docs/grafiki/logo.png`. Logo powstało PO stylu:
styl.md `## Logo` nie edytujesz; jedno zdanie do kursanta + pozycja
w „Do domknięcia" („jeśli kolory strony mają iść za logo — «zmień kolory»").

## Wideo — `kie_video.py`

Tylko gdy `## Ruch` w styl.md ma slot animacji-wideo. Poziom „spokojny"
bez takiego slotu → skill mówi, że kierunek wizualny tego nie przewiduje.

```bash
"$PY" "{baseDir}/scripts/kie_video.py" models

# pętla z klatki (własne logo za zgodą albo wynik G); ta sama klatka jako start i koniec
"$PY" "{baseDir}/scripts/kie_video.py" image-to-video "<opis ruchu, subtle, seamless loop>" \
  "strona/img/<slot>.mp4" --first "docs/grafiki/<klatka>.png" --end "docs/grafiki/<klatka>.png" \
  --model kling --mode std --duration 5 --aspect-ratio 16:9 \
  --task-file "docs/grafiki/.zadania/wideo-<slot>-1.json"

"$PY" "{baseDir}/scripts/kie_video.py" recover \
  --task-file "docs/grafiki/.zadania/wideo-<slot>-1.json"
```

`models` nie wysyła zapytania do API i nic nie kosztuje, ale obecny
skrypt sprawdza obecność `KIE_API_KEY` jeszcze przed wypisaniem listy;
uruchamiaj go dopiero po konfiguracji `.env`.

- silniki: `kling` (domyślny; `--mode std/pro/4K`, 3–15 s), `seedance`,
  `seedance25` (do 30 s), `minimax` (i2v bez `--aspect-ratio`) — w kursie
  domyślnie **kling std, 3–5 s, bez `--sound`**;
- `--aspect-ratio` **zawsze jawnie z proporcji slotu** (skrypt nie zgaduje);
- klatka = **prawdziwy JPEG/PNG** (WebP w przebraniu jest odrzucany przed
  płatnym taskiem; `ffmpeg` nie jest używany ani wymagany);
- render trwa minuty: uruchamiaj **w tle** (`run_in_background`), task_id
  jest w pliku stanu przed pollingiem; przerwanie → `recover`;
- zgoda przed klik, bez kwot; nieudane taski nie zjadają kredytów;
- waga: bez kompresji lokalnej (decyzja: bez instalacji) — akceptujemy
  ≤ ~3 MB dla 720p/3–5 s; powyżej → 3 s albo pytanie;
- poster = klatka startowa przepuszczona przez wrapper (osobny wynik);
- skrypty Kie zapisują pobrany plik z prywatnymi uprawnieniami (600, jak
  pliki stanu); wynik w `strona/img/` ustaw na zwykłe (`chmod 644
  strona/img/<slot>.mp4`) zaraz po pobraniu, przed kontrolą 3.

**Ogląd i pomiar wideo bez `ffmpeg`** (macOS, AVFoundation; Windows —
dług, wymiary czytaj z pliku stanu i obejrzyj MP4 w odtwarzaczu):

```bash
osascript -l JavaScript "{baseDir}/scripts/sprawdz-wideo-macos.js" \
  "strona/img/<slot>.mp4" --frames "<katalog-roboczy>/klatki" --count 3 \
  --require-silent --max-bytes 3000000
```

Ostatnia linia stdout to JSON: `width`/`height`/`aspect` (do kolumny
„Wymiary px" i porównania z proporcją slotu), `durationSeconds`
(„Czas s"), `sizeBytes` („Waga B"), `hasAudio` (ma być `false`),
`magicMp4`, `sha256`, `frames` (PNG start / środek / koniec — **obejrzyj
je** jak każdy wynik: paleta, artefakty, brak tekstu i obiektów) oraz
`loopDelta` (średnia różnica pierwszej i ostatniej klatki, 0–255; pętla
`--first`=`--end` daje kilka jednostek, kilkadziesiąt = widoczne cięcie
→ nie do slotu, ewentualna nowa próba za osobną zgodą). Naruszenie
`--require-silent`/`--max-bytes`/magic bytes → wyjątek i kod 1, tak jak
w `sprawdz-metadane-macos.js`. Klatki zapisuj poza `strona/img/` i
`docs/grafiki/` (katalog roboczy), żeby nie stały się „plikami bez wpisu".

Manifest „Wideo": slot, kolejność, podstrona, sekcja, MP4, poster (ID
wyniku), wymiary, czas, waga, model, prompt, zgoda (bez kwoty), Task ID, Plik stanu.
Dla budowy: `muted loop playsinline preload="none"`, poster, widoczny
przycisk pauzy, `prefers-reduced-motion` → sam poster.
