# Format `docs/grafiki/opisy.md` — ewidencja materiałów

*Kanoniczny kontrakt kursu, 16.08.2026, po review skilla grafiki.
Skille wywiadu i grafiki vendorują identyczne kopie do swoich
`references/format-opisy.md`.*

Każdy przyjęty materiał (zdjęcie, logo, skan, grafika AI) ma wpis.
`opisy.md` jest **jedynym źródłem aktualnego statusu pojedynczego pliku**.
`firma.md` może zawierać agregat i historyczną decyzję właściciela, a
`tresc.md` linię „Poza stroną…”, ale nie zastępują aktualnego statusu.

## Właściciel i uzgadnianie

- Wywiad tworzy ewidencję i zapisuje pierwsze prawa/zgody.
- Po wywiadzie właścicielem statusów per plik jest skill grafiki. Teksty
  tylko czytają statusy i zapisują własne konsekwencje w `tresc.md`.
- Na starcie grafiki porównują ewidencję z decyzjami w `firma.md` oraz
  liniami „Poza stroną…” w `tresc.md`. Rozstrzygalną decyzję właściciela
  przepisują do `opisy.md` ze źródłem i datą; niejasność wraca jako jedno
  pytanie. Po zapisie `opisy.md` znów jest bieżącą prawdą.
- Jeśli uzgodnienie zmienia możliwość publikacji pliku, istniejące
  `tresc.md` dostaje `nieaktualne: tresc`; istniejący manifest dostaje
  `nieaktualne: grafiki`; zbudowana strona dostaje `nieaktualne: strona`.
  Skill, który w tej samej sesji od razu odświeży własny artefakt, nie
  zostawia jego flagi po skutecznym odświeżeniu.
- Po uzgodnieniu grafiki aktualizują agregat liczbowy w `firma.md`.
  Agregat nie ma statusów ani decyzji per plik.

## Szkielet

```markdown
# Zdjęcia i materiały — ewidencja

Źródło: [wrzucone do rozmowy / lokalizacja wskazana przez właściciela], [data].
Autor materiałów: [kto robił zdjęcia — autor = prawa do użycia].
Zgody (ogólnie): [co właściciel potwierdził; wyjątki są per plik].

| Plik | Rola / co przedstawia | Status | Uwagi |
|---|---|---|---|
| logo.png | logo główne | dopuszczone | przezroczyste tło; autor: właściciel |
| naroznik-przed-po.jpg | składanka przed/po | dopuszczone | PO po lewej, PRZED po prawej — zachować układ, podpisać zgodnie z pikselami |
| dlonie-tatuaz.jpg | efekt na dłoni klientki | wymaga potwierdzenia | zgoda była tylko na Instagram; zapytać o stronę |
| ekipa-stara-koszulka.jpg | zdjęcie zaplecza | nie używać | obca nazwa i numer; decyzja właściciela 2026-08-12 |
| tlo-kropla.png | dekoracyjne tło AI | dopuszczone | wygenerowane; model …; 2026-08-16; nie jest realizacją |
```

## Statusy

Dokładnie trzy: **dopuszczone** · **wymaga potwierdzenia** (czego —
w Uwagach) · **nie używać** (dlaczego i skąd decyzja — w Uwagach).
Na stronę wolno brać wyłącznie `dopuszczone` po uzgodnieniu.

## Prawa, zgody i prywatność

1. Rozdziel: autor/prawo użycia, zgoda na wykonanie zdjęcia i zgoda na
   publikację w konkretnym kanale. Wątpliwość w dowolnym punkcie daje
   `wymaga potwierdzenia`.
2. **Zawsze zatrzymaj lub zapytaj** przy: rozpoznawalnej twarzy, tablicy
   rejestracyjnej, adresie/numerze domu, dokumencie, ekranie, etykiecie
   przesyłki, rodzinnej fotografii, odbiciu osoby, tatuażu/unikalnym
   identyfikatorze, danych zdrowotnych/finansowych albo treści prywatnej.
3. Obca marka, numer telefonu, uniform lub element sugerujący inną firmę
   wymaga decyzji właściciela; nie retuszuj go.
4. Neutralny fragment wnętrza, narzędzie lub mebel bez identyfikatora nie
   wymaga osobnego pytania tylko dlatego, że jest kontekstem. Zapisz go
   w Uwagach. Zasada ma chronić prywatność, nie blokować normalnych zdjęć.
5. Przy paczce materiałów wolno potwierdzić prawa i zgody raz zdaniem:
   „Czy dla wszystkich tych zdjęć, poza wskazanymi wyjątkami, masz prawa
   i zgodę na publikację na stronie?”. Status nadal zapisuj per plik.

## Pliki i duplikaty

- Nazwy zdjęć są opisowe; logo to `logo` z prawdziwym rozszerzeniem.
  Sama zmiana nazwy nie konwertuje SVG/JPEG/PNG.
- Nie odbijaj zdjęcia, by zmienić kolejność przed/po. Zapisz faktyczny
  układ i dopilnuj poprawnego podpisu.
- Uwagi niosą: faktyczny układ składanki, niską rozdzielczość, status
  oryginału vs zrzutu, widoczne identyfikatory, duplikat i źródło decyzji.
- Dla nowego importu policz SHA-256 przed kopiowaniem. Identyczny hash pod
  inną nazwą to jeden materiał: nie twórz drugiej kopii ani drugiego
  pytania; dopisz alias w Uwagach.
- Odrzucone materiały zostają w ewidencji, aby decyzja nie zniknęła.
- Ścieżki do źródeł poza projektem żyją tylko tutaj, nigdy w `firma.md`.

## Brak materiałów i import masowy

Brak zdjęć i logo jest legalny: plik może zawierać nagłówek, dane o
prawach i linię `Brak materiałów: tak`, bez sztucznego wiersza tabeli.
Wywiad przyjmuje logo i do około 10 reprezentatywnych zdjęć. Dla np. 50
plików zapisuje inwentarz i zgody ogólne; grafiki robią partiami ogląd,
deduplikację i wpis per przyjęty plik. Każda partia ma checkpoint, aby po
przerwaniu nie oglądać ani nie pytać drugi raz.
