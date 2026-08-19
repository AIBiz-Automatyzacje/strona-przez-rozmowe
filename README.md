# strona-przez-rozmowe

Plugin Claude Code z sześcioma skillami kursu **„strona przez
rozmowę"**: nietechniczny właściciel małej lokalnej firmy buduje
i publikuje swoją stronę WWW **wyłącznie rozmową z asystentem** — bez
terminala, bez instalowania czegokolwiek, bez otwierania plików.

## Łańcuch skilli

| # | Skill | Co robi | Wynik w projekcie |
|---|---|---|---|
| 1 | **wywiad** | rozmowa o firmie — fakty, usługi, ceny, materiały | `docs/firma.md` |
| 2 | **styl** | wygląd i struktura strony (automat + decyzje kursanta) | `docs/styl.md` |
| 3 | **teksty** | wszystkie teksty strony, wyłącznie z faktów | `docs/tresc.md` |
| 4 | **grafiki** | zdjęcia, logo, favicony; opcjonalnie generowanie AI | `docs/grafiki.md`, `strona/img/` |
| 5 | **budowa** | składa stronę (HTML/CSS/JS/fonty/formularz PHP) i sprawdza pomiarem | `strona/`, `docs/strona.md` |
| 6 | **publikacja** | adres, wgranie na hosting (MCP Hostingera), notka o prywatności, sondy, test doręczenia | żywa strona + rekord publikacji |

Zasada fundamentalna: **stan siedzi w plikach, nie w rozmowie** —
skille komunikują się przez pliki `docs/*.md` w folderze projektu
kursanta i można bezpiecznie przerwać oraz wznowić pracę w dowolnym
miejscu.

## Instalacja

```
/plugin marketplace add AIBiz-Automatyzacje/strona-przez-rozmowe
/plugin install strona-przez-rozmowe@strona-przez-rozmowe
```

Potem w **pustym folderze nowego projektu** wystarczy zacząć rozmowę:
„zaczynajmy" / „opowiem Ci o firmie" — skill `wywiad` poprowadzi dalej
i podpowie kolejne kroki aż do „opublikujmy stronę".

## Wymagania

- macOS (gałąź Windows istnieje jako jawnie nieprzetestowana),
- Claude Code z przeglądarką wbudowaną (weryfikacja wizualna budowy),
- do kroku 6: konto Hostinger podpięte przez MCP (deploy, subdomeny,
  DNS); do generowania grafik AI (opcja): klucz Kie.ai podany plikiem,
  nigdy w rozmowie.

## Twarde zasady wbudowane w skille

- zero obcych hostów na stronie (RODO): fonty lokalne, bez CDN
  i analityki; formularz PHP bez usług zewnętrznych,
- dostępność mierzona, nie deklarowana (kontrast, cele dotykowe,
  treść bez JS, reduced-motion),
- zero zakupów i prawdziwej poczty bez klikanej zgody; karta płatnicza
  nigdy; deploy zawsze z zamkniętego manifestu,
- teksty dosłownie z umów (kontrola `data-zrodlo` w obie strony),
- do kursanta zero żargonu — zamknięte listy zdań postępu.

## Blokada zapisu `.md` przez Bash (hook md-guard)

Plugin dostarcza hook PreToolUse (`hooks/hooks.json` +
`hooks/hook-md-guard.sh`), który blokuje komendy Bash zapisujące pliki
`.md` projektu — `sed -i`, heredoc ze skryptem piszącym do `.md`,
`python -c`/`perl -i`/`ruby -e`, przekierowania `>`/`>>`, `tee`,
`cp`/`mv` z celem `.md`. Pliki `.md` zmienia się wyłącznie narzędziami
Edit/Write — hook wymusza to technicznie; odczyt (`cat`, `grep`,
`sed -n`) i skrypty walidacyjne skilli przechodzą bez zmian. Wymaga
tylko `sh`+`awk` (działa na czystym macOS), aktywuje się automatycznie
z pluginem. Instrukcja instalacji ręcznej (bez hooków pluginu) mieszka
w repozytorium roboczym kursu (`kurs/narzedzia-hook/README-hook.md`).

## Rozwój

Źródło prawdy, historia decyzji, testy automatyczne (budowa 71,
formularz PHP 33/33, teksty 37/37, grafiki 31, hook 33/33) i wyniki
prób na żywo mieszkają w prywatnym repozytorium roboczym kursu.
Wersja 1.1.0 to snapshot po wdrożeniu planu poprawy P1–P3 z audytu
zbiorczego próby „Malwa" (19.08.2026): m.in. hook md-guard, koniec
łańcucha na publikacji (bez kroku „sprawdź"), transakcyjny korpus
formularza 1.3.0, test doręczenia jedną komendą z twardym licznikiem,
demo SEO crawlable+noindex, bramka kompletności kontraktów i pełna
macierz kontrastów.

## Licencja

MIT — z wyjątkiem plików fontów w `skills/budowa/assets/fonty/`
(SIL Open Font License 1.1, licencje dołączone przy plikach).
