# Notka o prywatności — szablon i zasady

*Skill publikacja, 18.08.2026 (po review projektu — uwaga 14). Dwie
treści: `publikacja:prywatnosc` (stopka każdej podstrony)
i `publikacja:nota-formularz` (krótka, przy formularzu). Piszesz je
sam z `docs/dane-formalne.md` (jedyny skill, który go czyta — dopiero
teraz, nie na starcie) i mechaniki formularza; kursant tylko
potwierdza dane firmy. W rozmowie zero żargonu RODO.*

## Czego szablon MUSI dotknąć (formularz aktywny)

1. **Administrator**: nazwa firmy, adres, kontakt (z `dane-formalne.md`
   — kursant potwierdza, że aktualne).
2. **Jakie dane**: pola formularza po nazwach (imię, telefon,
   wiadomość), **opcjonalne zdjęcie** oraz **adres IP** (limit
   zgłoszeń) — nic więcej, bo strona nie ma analityki ani cookies
   (zero obcych hostów — to zdanie też może paść w notce).
3. **Po co**: odpowiedź na zapytanie i przygotowanie wyceny.
4. **Pola wymagane/opcjonalne** i skutek niepodania (bez telefonu nie
   da się wysłać zgłoszenia).
5. **Kto jeszcze widzi**: dostawca hostingu (serwer strony) i dostawca
   skrzynki pocztowej właściciela — jako podmioty przetwarzające.
6. **Jak długo — DWA OSOBNE okresy**: kopia na serwerze usuwana po
   `RETENCJA_DNI` (mechanizm korpusu — usuwana najpóźniej przy
   kolejnym zgłoszeniu po upływie okresu; obiecuj dokładnie tyle, ile
   mechanizm robi); wiadomość w skrzynce właściciela (w tym zdjęcie) —
   tak długo, jak właściciel ją trzyma. Nigdy nie pisz „wszystkie
   kopie znikają po X dniach".
7. **Prawa**: dostęp, sprostowanie, usunięcie, ograniczenie, sprzeciw
   — realizowane przez kontakt z administratorem; skarga do Prezesa
   UODO.
8. **Brak profilowania** — tylko jeśli prawdziwe (jest).

## Czego NIE robisz

- Nie obiecujesz „strona jest zgodna z RODO".
- Nie dobierasz podstawy prawnej za właściciela — jeśli szablon jej
  potrzebuje, użyj neutralnego „dane przetwarzamy, aby odpowiedzieć na
  Twoje zapytanie", a wątpliwość zapisz w `## Publikacja` jako
  „potrzebna konsultacja" (i jedno uczciwe zdanie do kursanta).
- Nie wpisujesz adresu skrzynki (`ODBIORCA`) do notki ani do
  protokołu — notka mówi „na naszą skrzynkę", nie podaje adresu.
- Nie edytujesz HTML poza markerami; styl notki dziedziczy z arkusza
  (klasa drobnego tekstu stopki). Jedyny dozwolony własny `style=""`:
  JEDEN div opakowujący całą notkę z układem
  `grid-column: 1 / -1; max-width: 72ch` — stopka bywa siatką
  wielokolumnową i bez tego akapity notki wpadają do osobnych kolumn
  (zmierzone na żywej próbie 19.08.2026). Żadnych kolorów, fontów ani
  innych deklaracji.

## `publikacja:nota-formularz` (krótka, nad przyciskiem)

Jedno–dwa zdania: kto jest administratorem + po co dane + link/odesłanie
do pełnej notki w stopce. Wzór:

> Wysłane dane (imię, telefon, wiadomość, opcjonalne zdjęcie) trafiają
> do [nazwa firmy] i służą wyłącznie odpowiedzi na Twoje zapytanie.
> Szczegóły w informacji o prywatności na dole strony.

## `publikacja:prywatnosc` (stopka — pełna notka)

Zwięzły akapit/lista pokrywająca punkty 1–8. Ta sama treść na każdej
podstronie (jeden tekst, N markerów). Po wpisaniu: hash treści każdego
typu markera do `## Publikacja` (`markery:`), przeliczenie wagi i hasha
HTML w wierszach `budowa` w `## Pliki` (właściciel bez zmian —
format-strona.md).

## Strona demonstracyjna (persona fikcyjna) — gałąź wiążąca

Gdy publikowana firma nie istnieje (próby kursu, demo): linia demo
w markerze MUSI mówić dwie rzeczy — (1) „firma i dane są przykładowe",
(2) **„formularz działa testowo: zgłoszenia trafiają do opiekuna
kursu, nie do prawdziwej firmy"** — a notka przy danych fikcyjnego
administratora dodaje w nawiasie, że zgłoszeniami opiekuje się opiekun
testu. Fikcyjna firma jako JEDYNY wskazany adresat zgłoszeń =
wprowadzenie odwiedzającego w błąd (twarda porażka). Do tego zakaz
indeksowania: `X-Robots-Tag: noindex, nofollow` (`.htaccess`) przy
`robots.txt` BEZ `Disallow: /` (crawler musi móc wejść i zobaczyć
noindex) i BEZ `sitemap.xml` — oraz zapisany w rekordzie finał demo
(termin zdjęcia albo decyzja „zostaje").

## Strona bez formularza

Notka krótsza: strona nie zbiera danych (zero formularzy, cookies,
analityki); zostaje administrator + kontakt. `nota-formularz` nie
istnieje (marker też nie — cardinality z manifestu = 0).

## Wariant `zakończony_bez_formularza`

Notka NIE może opisywać działającego formularza, którego nie ma.
Wariant strony bez formularza dostarcza budowa (zamówienie przez
`nieaktualne`/`następny_krok_kursu`); dopiero na nim piszesz notkę.
