# Hostinger przez MCP — macierz pokrycia i procedury

*Skill publikacja, 18.08.2026 (po review projektu). Konkretne narzędzia
MCP `plugin:hostinger` i twarde granice. Lekcje z żywego wdrożenia
`skille-strona` (CLAUDE.md repo) i `domena-hostinger-instrukcja.md`.*

## Macierz pokrycia — zawsze wiedz, w której kolumnie jesteś

| Ścieżka | Operacje |
|---|---|
| **MCP (automat)** | odczyt konta/planu/witryn, subdomena, darmowa subdomena, odczyt PHP/ini, DNS domen NA Hostingerze (migawka + walidacja + merge), deploy statyczny, spis/odczyt plików celu, zadanie cykliczne (cron) |
| **hPanel (kursant)** | karta płatnicza (ZAWSZE), zakup bez wiążącej kwoty w API, zakup hostingu współdzielonego, aktywacja bezpłatnego planu poczty, menedżer plików (katalog runtime, gdy MCP nie może) |
| **operator zewnętrzny** | DNS domeny zarządzanej poza Hostingerem — instrukcja ręczna, MCP tego nie naprawi |
| **stop** | brak pewności co do celu deployu; istniejąca zawartość pod adresem; kursant nie zarządza domeną |

Gałąź ręczna = JEDNA prosta czynność dla kursanta (bez żargonu, np.
„otwórz Hostingera → Pliki → Menedżer plików; utwórz folder obok
`public_html` o nazwie `formularz-dane` i wróć tutaj") + zapis
`punkt_wznowienia` w `status.md`. Czynność niewykonana ≠ wykonana.

## Odczyt stanu konta (cicha analiza — bez zmian)

- `hosting_listWebsitesV1` — witryny, plan, **limit witryn** (plan
  Single = 1 witryna; obejście: subdomena istniejącej domeny — lekcja
  `skille-strona`).
- `hosting_listWebsiteSubdomainsV1`, `domains_getDomainListV1`.
- `hosting_getPHPDetailsV1` / `hosting_getPHPInfoV1` — wersja PHP,
  `upload_max_filesize`, `post_max_size` (odczytane wartości do
  rekordu `## Publikacja`; limit załącznika liczony względem OBU minus
  narzut multipart ~2 KB, nigdy założony).
- `hosting_listWebsiteFilesAndDirectoriesV1` /
  `hosting_getWebsiteFileContentV1` — spis celu PRZED pierwszym
  deployem (obca zawartość = stop) i weryfikacja PO deployu
  (spis vs manifest).

## Adres strony

- Subdomena istniejącej domeny: `hosting_createWebsiteSubdomainV1`.
- Darmowa subdomena hostingu: `hosting_generateAFreeSubdomainV1`
  (ścieżka „na początek", stan `adres: startowy`).
- Nowa witryna: `hosting_createWebsiteV1` (tylko gdy plan pozwala).
- Adres zewnętrzny (poza kontem): bezpieczny odczyt HTTP/DNS
  (`curl -sSI`, publiczny DNS) — sprawdź, czy coś tam działa, ZANIM
  zapytasz kursanta o brakujący fakt.

## Zakup domeny — wiążąca kwota albo hPanel

`domains_checkDomainAvailabilityV1` → dostępność.
`billing_getCatalogItemListV1` → ceny, ale **katalog jest netto
i orientacyjny** (`domena-hostinger-instrukcja.md`): faktyczne `total`
bywa znane dopiero po zakupie. Zasada:

1. Zgoda wymaga: pierwsza opłata **brutto** + waluta + okres + cena
   odnowienia brutto z okresem + stan autoodnowienia.
2. MCP nie pokazuje wiążącej kwoty przed obciążeniem → **nie kupuj
   przez API**: poprowadź kursanta do końcowego ekranu hPanelu,
   kursant sam klika po zobaczeniu sumy; potem tylko odczytaj wynik
   (`domains_getDomainListV1`).
3. Autoodnowienia (`billing_enableAutoRenewalV1`/`disable…`) nie
   przełączaj bez osobnej zgody. WHOIS: `domains_getWHOISProfileListV1`
   / `createWHOISProfileV1` (wymagany do zakupu).

## DNS i SPF — merge, nigdy ślepy zapis

Kolejność wiążąca (dotyczy TYLKO domen z DNS na Hostingerze):

1. `DNS_getDNSSnapshotListV1` — upewnij się, że migawki istnieją;
   `DNS_getDNSRecordsV1` — odczyt CAŁEJ strefy.
2. Znajdź `v=spf1` w TXT `@`: zero albo jeden. Dwa = istniejący błąd —
   zatrzymaj się i pokaż.
3. Zbuduj JEDEN rekord SPF: istniejące mechanizmy + `include`/`ip4`
   relaya Hostingera przed końcowym `all`. Pozostałych TXT nie ruszaj.
4. `DNS_validateDNSRecordsV1` na planowanej paczce.
5. Pokaż kursantowi jeden ludzki diff („dodaję jeden wpis, żeby
   wiadomości z formularza nie wpadały do spamu") → jedna zgoda.
6. `DNS_updateDNSRecordsV1` z `overwrite` tylko dla tej pary
   nazwa+typ. Po zapisie: ponowny `DNS_getDNSRecordsV1` + publiczna
   kontrola (`dig TXT <domena> @1.1.1.1` albo curl DoH), że SPF jest
   DOKŁADNIE jeden.
7. Awaria → `DNS_restoreDNSSnapshotV1`.

DNS poza Hostingerem → kolumna „operator zewnętrzny": podaj kursantowi
gotową wartość rekordu do wklejenia u operatora, `punkt_wznowienia:
publikacja — dns`, czekaj na potwierdzenie.

## Deploy — zamknięty manifest do znanego celu

1. **Staging**: świeży katalog tymczasowy; kopiuj WYŁĄCZNIE pliki
   z `## Pliki` + pliki własne publikacji (`cp` po jednej nazwie,
   nigdy glob). Odrzuć symlinki i pliki specjalne (`[ -f ] && [ ! -L ]`),
   żadnych `..` ani ścieżek absolutnych.
2. **Manifest**: posortowany spis `nazwa sha256` staging vs `## Pliki`
   — 1:1 w obie strony; hash spisu do rekordu. Każdy nadmiarowy albo
   brakujący plik = stop.
3. **Snapshot celu** (pierwszy deploy): `hosting_listWebsiteFiles…` —
   cel pusty albo jawnie zaakceptowany przez kursanta; zapisz spis.
4. Archiwum zip ze staging → `hosting_deployStaticWebsite`
   (`removeArchive: true`). **Deploy ZASTĘPUJE katalog** — pominięty
   plik znika z serwera (potwierdzone na `skille-strona`).
5. **Po deployu ZAWSZE**: spis plików serwera vs manifest, wszystkie
   podstrony 200 z `?v=`, sondy (references/sondy.md).

## Kwarantanna wycieku źródła PHP

Sonda pokazuje źródło (`<?php`, `ODBIORCA`) w `wyslij.php` LUB
`formularz-konfig.php` — PHP nie wykonuje się, serwer wydaje pliki
jako tekst; w konfigu stoi adres skrzynki:

1. NATYCHMIAST: deploy pełnego manifestu **bez OBU plików PHP**
   (kwarantanna to też zamknięty manifest — nie „usuń plik", bo deploy
   zastępuje katalog całością).
2. Kontrola: `GET wyslij.php` i `GET formularz-konfig.php` → 403/404,
   zero fragmentów źródła.
3. Wpis w `## Publikacja ### Incydenty` (czas, co wyciekło, wynik
   kwarantanny) + `stan: błąd` + `punkt_wznowienia: publikacja —
   kwarantanna`. Dopiero POTEM diagnoza (wersja PHP przez
   `hosting_getPHPDetailsV1`, handler).
4. Kursantowi jedno zdanie bez żargonu: „strona działa, ale formularz
   na chwilę wyłączyłem, bo serwer wymaga poprawki — zajmę się tym".

## Katalog runtime (`KOPIA_KATALOG`)

Ścieżka wyprowadzona z odczytanego `DOCUMENT_ROOT` (z `hosting_
getPHPInfoV1` albo spisu plików: katalog obok `public_html`, np.
`…/domains/<domena>/formularz-dane`). Utworzenie: przez deploy nie da
się (poza webrootem) — utworzy go korpus (`mkdir` w `katalogDanych()`),
ale **potwierdzenie REALNEGO zapisu jest obowiązkowe**: korpus 1.3.0
przy każdym żądaniu przechodzącym przez katalog danych wykonuje
`file_put_contents` sentinela `.test-zapisu` i odpowiada 500, gdy się
nie uda (bez cichego `/tmp`). Dowodem zapisu jest więc KAŻDA sonda,
która dochodzi do kontroli limitu — najprościej `422` (brak pola
wymaganego). **Uwaga: `_ts=429` kończy się PRZED katalogiem danych
i niczego o zapisie nie dowodzi** (fałszywy dowód wykryty w audycie
zamknięcia 19.08.2026). Odpowiedź 500 na sondzie 422 → gałąź hPanel
(menedżer plików); bez potwierdzonego zapisu formularz zostaje
wyłączony.

## Sprzątanie retencji

Korpus 1.3.0 sprząta JSONL przy każdym zapisie, a osierocone pliki
limitera (hash IP) przy każdym żądaniu. Dodatkowe zadanie
cykliczne (`hosting_createAccountCronJobV1`) jest OPCJĄ na wypadek
zerowego ruchu — wymaga zgody, idempotentnego skryptu i zapisania ID
zadania w rekordzie; bez zgody wystarczy mechanizm korpusu + notka
mówiąca prawdę („usuwane najpóźniej przy kolejnym zgłoszeniu po
upływie okresu").

## Czego NIGDY nie robisz przez MCP

- `billing_createPurchaseOrderV1` / zakupy bez klikanej zgody
  z wiążącą kwotą; kart płatniczych nie dotykasz w żadnej formie
- `hosting_deleteWebsiteV1`, `DNS_resetDNSRecordsV1`,
  `DNS_deleteDNSRecordsV1` na cudzych wpisach — usuwanie tylko
  w trybie `zdjęcie` za jawną zgodą na konkretny URL
- wysyłka prawdziwej poczty poza jednym testowym doręczeniem za zgodą
- deploy do celu z nieobejrzaną zawartością
