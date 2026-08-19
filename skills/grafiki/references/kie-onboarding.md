# Dodatki AI — próg wejścia i konfiguracja (tylko po wyborze dodatku)

*Adaptacja ONBOARDING.md skilla `kie-generate` (plugin aibiz) pod
kursanta bez terminala. Uruchamiasz WYŁĄCZNIE po tym, jak kursant
świadomie wybrał dodatek G albo W. Rdzeń nigdy nie wchodzi tutaj.*

## 0. Pełny próg — powiedziany PRZED wyborem, w jednym pytaniu

Zanim kursant kliknie „tak", słyszy całość (nie po kawałku):

> Możemy zostać przy własnych materiałach — wynik jest kompletny.
> Opcjonalnie mogę przygotować [legalne opcje: logo / grafikę do
> wskazanego miejsca / krótką animację]. To wymaga: sprawdzenia Pythona
> i — jeśli go nie ma — jednorazowej instalacji darmowego programu
> z python.org (poprowadzę), konta na
> kie.ai z doładowanym saldem (każde generowanie jest płatne z tego
> salda; ceny znajdziesz w panelu kie.ai) i klucza, który wkleisz
> SAM do pliku z ustawieniami w Twoim folderze (otworzę Ci go
> w edytorze; klucza nie wklejaj do rozmowy — to jak hasło). Animacja
> trwa kilka minut. Robimy dodatek czy zostajemy przy wersji bez kosztu?

**Nie podawaj kwot, cen ani szacunków kosztu** — ani tu, ani przy
zgodzie na pojedyncze zlecenie, ani w podsumowaniu (decyzja właściciela
kursu 17.08). Wystarczy: „to płatne z Twojego konta kie.ai — robimy?".

Rekomendacja domyślna: **bez dodatku** — chyba że firma.md niesie
handoff „logo do wygenerowania w kroku grafik". Pytanie pada raz;
po „nie" nie wraca. Dodatek jest legalny tylko dla **istniejącego slotu**
w styl.md (`## Grafika i ikony`, `## Ruch`) albo handoffu logo — bez
slotu nie proponuj; życzenie nowego tła kieruj do aktualizacji stylu.

## 1. Python 3

Sprawdź cicho: `python3 --version || python --version` (Windows: uwaga na
stub ze Sklepu Microsoft — `python3` może otworzyć sklep; sprawdź
`python --version`).

- jest ≥ 3.8 → dalej;
- nie ma → **instalator GUI z python.org** (macOS: `.pkg`; Windows:
  `.exe`, zaznaczyć „Add python.exe to PATH"). Nie zakładaj i nie
  instaluj Homebrew. Poprowadź po ludzku: „pobierz, kliknij Dalej, wróć
  i napisz «gotowe»". Odmowa albo błąd → **wracasz do rdzenia bez
  dodatku**, bez słowa o gorszej stronie.

## 2. Izolowane środowisko i `requests`

Po zgodzie kursanta, w katalogu projektu:

```bash
python3 -m venv .venv-grafiki && .venv-grafiki/bin/python -m pip install -q requests
```

Windows PowerShell: `python -m venv .venv-grafiki`, potem
`& ".venv-grafiki\Scripts\python.exe" -m pip install -q requests`.
Dalej wywołuj skrypty tym interpreterem (`.venv-grafiki/bin/python`
/ `.venv-grafiki\Scripts\python.exe`). Nic nie instalujesz globalnie.

## 3. Konto Kie.ai i klucz — kursant wkleja go SAM do pliku, nigdy do rozmowy

Instrukcja dla kursanta (po polsku, krótko): kie.ai → Sign up → Dashboard
→ API Keys → Create API Key → doładowanie salda (kwoty i ceny kursant
sprawdza sam w panelu; Ty ich nie podajesz). **Klucz to hasło: nie wkleja się go
do rozmowy z asystentem** (zostałby w historii). Zamiast tego TY
przygotowujesz plik, a kursant wkleja klucz do niego w zwykłym edytorze
tekstu — to jedyny moment kursu, w którym kursant dotyka pliku, i robi
to świadomie ze względu na bezpieczeństwo. Reguły twarde:

1. przed przygotowaniem pliku upewnij się, że w katalogu projektu jest
   `.gitignore` z liniami `.env`, `.venv-grafiki/`,
   `docs/grafiki/.zadania/`, `.DS_Store` (utwórz/uzupełnij — wzorzec:
   `kurs/gitignore-projektu-wzorzec`);
2. `.env` w **katalogu głównym projektu** (obok `docs/`, poza `strona/`
   — deploy nigdy go nie obejmuje). Odrzuć istniejący `.env`, jeśli jest
   symlinkiem. Jeśli pliku nie ma — utwórz go z samą linią `KIE_API_KEY=`
   (bez wartości) i od razu ustaw prywatne uprawnienia: macOS
   `chmod 600 .env`; Windows PowerShell `$account =
   "$env:USERDOMAIN\$env:USERNAME"`, potem `icacls .env /inheritance:r
   /grant:r "${account}:(F)"`. Jeśli plik istnieje, dopisz brakującą linię
   `KIE_API_KEY=` na końcu (bez czytania ani wypisywania reszty);
3. otwórz plik kursantowi w edytorze tekstu: macOS `open -e .env`
   (TextEdit), Windows `notepad .env` — i powiedz po ludzku: „otworzyłem
   plik z ustawieniami; wklej klucz zaraz po znaku `=` w linii
   `KIE_API_KEY=`, bez spacji i cudzysłowów, zapisz (Cmd+S / Ctrl+S),
   zamknij edytor i napisz «gotowe». Nie wklejaj klucza tutaj, do
   rozmowy";
4. po „gotowe" sprawdzasz **tylko obecność**, nigdy wartość: macOS
   `grep -qE "^KIE_API_KEY=.+" .env`; Windows PowerShell `Select-String
   -Quiet -Pattern '^KIE_API_KEY=.+' .env`. Nie wykonuj `cat .env`, nie
   otwieraj go narzędziem Read, nie logujesz treści. Brak wartości →
   jedno zdanie („w pliku nadal nie ma klucza — otwórz go jeszcze raz")
   i ponowne `open -e` / `notepad`; po drugiej porażce → dodatek
   odpuszczony, rdzeń zamyka etap;
5. **jeśli kursant mimo to wklei klucz do rozmowy** — nie zapisuj go,
   nie powtarzaj go, powiedz jednym zdaniem, że klucz w rozmowie jest
   jak hasło na kartce: niech go unieważni w panelu Kie.ai, utworzy nowy
   i wklei do pliku jak wyżej;
6. **nigdy nie wypisuj klucza ani jego fragmentu** — także przy
   wznowieniu (sprawdzasz obecność jak w pkt 4);
7. na końcu dodatku zaproponuj usunięcie z pliku obu użytych kluczy
   (podmieniasz linie na `KIE_API_KEY=` / `IMGBB_API_KEY=` bez wartości,
   bez czytania reszty na głos) oraz przypomnij o unieważnieniu ich
   w panelach Kie.ai / ImgBB. Nie usuwaj bez zgody.

Bez realnego wywołania „na próbę" — klucz weryfikuje się przy pierwszym
płatnym zleceniu (401 → „klucz nieprawidłowy", 402 → „brak środków").

## 4. ImgBB (drugi darmowy klucz) — dopiero gdy potrzebny

Potrzebny **wyłącznie** do `edit`/`compose`/`remove-bg` (np. zdjęcie
białego tła spod wygenerowanego logo). `generate` i wideo go nie używają.
Proś dopiero przy pierwszej takiej potrzebie: imgbb.com → Sign up →
api.imgbb.com → „Get API key". Zapis dokładnie jak w §3: dopisujesz do
`.env` linię `IMGBB_API_KEY=` (bez wartości), otwierasz plik kursantowi
(`open -e .env` / `notepad .env`), on wkleja klucz po `=`, zapisuje
i pisze „gotowe"; Ty sprawdzasz tylko obecność (`grep -qE
"^IMGBB_API_KEY=.+" .env`). Nigdy do rozmowy.

Granica bezwzględna: przez ImgBB (plik leży publicznie ~1 h) idą **tylko
pliki wygenerowane i własne logo kursanta** — po jednym zdaniu, że plik
trafia na chwilę na zewnętrzny serwer. **Zdjęcia klientów nigdy.**

## 5. Czego nie robić

- nie instaluj niczego globalnie i niczego bez zgody;
- nie twórz konta za kursanta, nie wpisuj hasła, nie klikaj płatności;
- nie wykonuj płatnego wywołania „testowego";
- nie prowadź dialogu o „brandzie" — paleta i charakter są w styl.md;
- nie zostawiaj `w_toku` po porażce instalacji: kursant wybiera „bez
  dodatku" → rdzeń zamyka etap kompletnie.
