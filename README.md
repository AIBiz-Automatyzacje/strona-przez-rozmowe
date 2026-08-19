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

## Rozwój

Źródło prawdy, historia decyzji, testy automatyczne (budowa 32/32,
formularz PHP 25/25, teksty, grafiki) i wyniki prób na żywo mieszkają
w prywatnym repozytorium roboczym kursu. Wersje skilli w tym repo są
snapshotem po audytach zamknięcia i żywej próbie publikacji
(19.08.2026).

## Licencja

MIT — z wyjątkiem plików fontów w `skills/budowa/assets/fonty/`
(SIL Open Font License 1.1, licencje dołączone przy plikach).
