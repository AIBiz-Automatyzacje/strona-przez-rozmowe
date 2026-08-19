# Format docs/firma.md

Plik ma wyglądać jak **notatka o firmie**, nie jak formularz: pełne zdania,
zero pól technicznych, zero YAML-a. „Wyróżnia nas jakość" jest bezużyteczne —
„Wojtek osobiście robi wycenę na miejscu w 24 h i zostawia ją na piśmie"
to jest materiał na stronę. Braki zapisuj jawnie („nie ma logo" to też
informacja — strona nie zarezerwuje na nie miejsca).

## Szkielet

Nagłówek H1 z nazwą firmy + kursywa z datą i instrukcją, potem siedem
sekcji H2 w stałej kolejności (skille czytają plik po nagłówkach):

```markdown
# [Nazwa firmy] — notatka o firmie

*Spisane w rozmowie [data]. To jest notatka o Twojej firmie — możesz do niej
zaglądać, kiedy chcesz. Gdy coś się zmieni albo się nie zgadza, powiedz
o tym Claude'owi, a on ją zaktualizuje. Pozycje oznaczone (propozycja) to
sugestie z miejsc, gdzie padło „nie wiem", a (do potwierdzenia) to fakty
i materiały, których jeszcze nie mamy — przejdziemy przez jedne i drugie
razem przed publikacją strony.*

## Po co ta strona
## O firmie
## Oferta
## Kontakt i umawianie
## Dowody
## Dane formalne
## Marka
## Do domknięcia
```

Sekcja „Dane formalne" w firma.md zawiera tylko wzmiankę „dane formalne
zebrane" (+ ewentualnie forma działalności) — konkrety (NIP, adresy) żyją
w `docs/dane-formalne.md`, którego nie czytają styl, copy ani grafiki.
Publiczny e-mail kontaktowy to co innego: jawny fakt jak telefon — stoi
w sekcji „Kontakt i umawianie", z zaznaczeniem, że to adres świadomie
publikowany na stronie. Teksty biorą e-mail wyłącznie stamtąd.

Sekcja „Do domknięcia" to zebrane w jednym miejscu wszystkie otwarte
pozycje — każda z wagą:

```markdown
## Do domknięcia

Przed publikacją (bez tego strona nie wychodzi):
- [ ] NIP i pełna nazwa — właściciel sprawdzi w CEIDG
- [ ] zgody na publikację 3 zdjęć oznaczonych „wymaga potwierdzenia"
- [ ] decyzja: formularz TAK/NIE

Opcjonalne (wzmocni stronę, nie blokuje):
- [ ] zrzut ekranu z 2–3 opiniami Google
- [ ] nazwa środka czyszczącego (do sekcji pytań)

Zamówienia dowodowe (materiał, bez którego strona nie może twierdzić):
| Materiał | Po co | Format akceptacji | Bez niego |
|---|---|---|---|
| zrzut wizytówki Google | sekcja opinii | widoczne źródło i data, czytelne nazwiska można zamazać | sekcja pokazuje wyłącznie fakty pewne |
| pary przed/po w oryginalnej rozdzielczości z telefonu | dominanta obrazowa otwarcia | ≥ 1600 px dłuższy bok, bez retuszu | dominanta wychodzi miękka albo trzeba zmienić strategię |
| karta używanego środka | twierdzenie o bezpieczeństwie | zdjęcie etykiety albo karta produktu | opisujemy wyłącznie proces, bez obietnic |
| zakres polisy OC | argument „mam ubezpieczenie" | numer i suma gwarancyjna | twierdzenie nie pada |
| 3–5 historii realizacji | drugi poziom zaufania po zdjęciach | problem → co zrobił → rezultat, własnymi słowami | zostają same zdjęcia |
```

**Brak materiału nie blokuje strony — blokuje odpowiadające mu
twierdzenie.** To rozróżnienie jest sednem: strona bez zrzutu opinii
powstaje bez sekcji opinii, a nie z opiniami „z pamięci właściciela".

Zamówienia zapisuj **priorytetowo** — najpierw to, co domyka największą
lukę w porównaniu z konkurencją. Przy dokumentach obowiązuje
minimalizacja: do repozytorium trafia tylko to, co faktycznie pójdzie na
stronę; numeru polisy ani danych osobowych klientów nie zbierasz „na
zapas".

Pozycję zamyka uzupełnienie danych ALBO decyzja właściciela „pomijamy".

Zawartość sekcji odpowiada blokom wywiadu (cel+źródła klientów → firma →
oferta+wyróżniki+obawy klientów → kontakt → dowody → formalne → marka+domena).

## Znaczniki

Kanoniczne są DOKŁADNIE dwa — tryb aktualizacji wyszukuje je literalnie,
więc synonimy („do uzupełnienia", „do dorzucenia", „do sprawdzenia") są
zakazane; brak zapisany synonimem może nie zostać domknięty przed publikacją:

- `(propozycja: …)` — **tylko decyzje i sformułowania**, które zgadłeś przy
  „nie wiem"; najlepiej z krótkim uzasadnieniem, żeby właściciel wiedział,
  jak myślałeś. Kolejne skille używają propozycji, ale ich nie eksponują.
- `(do potwierdzenia — co i po co)` — brakujące **fakty** (godziny, ceny,
  teren, NIP) **oraz brakujące materiały** (zrzut opinii, oryginał zdjęcia,
  link do wizytówki, plik logo). Faktów nigdy nie zmyślaj. Wszystkie
  pozycje trzeba domknąć przed publikacją.

## Adnotacje dla kolejnych kroków

Wolno wskazywać surowiec: „materiał na sekcję pytań i odpowiedzi", „cytat
klienta", „mocny przykład do usługi X". Nie wolno wydawać dyrektyw
przesądzających robotę kroku tekstów („teksty mają…", „podkreślać, nie
ukrywać") — decyzje redakcyjne należą do skilla copy. Zamiast dyrektywy
zapisz obserwację: „klienci przychodzą z konkretnym wstydem i terminem —
mocny punkt zaczepienia".

Sekcja „Kontakt i umawianie" musi zawierać **jednoznaczną decyzję:
formularz na stronie TAK/NIE** — skill budowy nie może tego zgadywać.

**Poziomy wiarygodności twierdzeń.** Wypowiedź właściciela to deklaracja,
nie dowód. Twierdzenia o zdrowiu i bezpieczeństwie, ubezpieczeniu,
uprawnieniach i mierzalnej skuteczności zapisuj ze statusem: „deklaracja
właściciela" albo „nie publikować bez potwierdzenia (źródło: karta
produktu / polisa)". Nie wzmacniaj ostrożnych wypowiedzi („nie wszystkie
plamy schodzą" ≠ „większość schodzi") — na stronę pójdzie dokładnie to,
co tu stoi, a za wprowadzenie klienta w błąd odpowiada właściciel.

**Statusy pojedynczych materiałów (zdjęć, logo) żyją wyłącznie
w `docs/grafiki/opisy.md`** — firma.md trzyma tylko agregat („7 zdjęć
dopuszczonych, 1 odrzucone"). Jedno źródło prawdy na jeden typ informacji.

## Wzorzec poziomu szczegółowości

To przykład **poziomu szczegółowości, nie sformułowań** — języka wzorca nie
przenoś do prawdziwej notatki. Uzasadnienia decyzji zapisuj tylko wtedy,
gdy padły od rozmówcy; własne uzasadnienie oznaczaj `(propozycja: …)`.

Fragment sekcji „Oferta" na docelowym poziomie (fikcyjna firma remontowa):

```markdown
## Oferta

Pokazujemy ceny orientacyjne „od" — klienci i tak pytają o nie w pierwszej
wiadomości, a widełki odsiewają łowców okazji.

1. **Kompleksowy remont łazienki** — od skucia po biały montaż, typowo 2–3
   tygodnie. Od 18 000 zł robocizna przy standardowej łazience ok. 4 m².
2. **Malowanie i gładzie** — najczęstsze zlecenie. Od 45 zł/m² gładź
   z malowaniem dwukrotnym.

Czym wygrywa z konkurencją:

- **Wycena na piśmie w 24 h od oględzin.** Klient dostaje rozpiskę
  pozycjami, nie jedną kwotę z sufitu.
- **Zdjęcia z każdego dnia roboty** wysyłane na WhatsAppa — klient nie musi
  przyjeżdżać sprawdzać.
- **Terminy, które się trzymają**: jedna robota naraz, nie trzy budowy.
  (Dlatego czeka się 3–6 tygodni — wada, którą obracamy w dowód jakości.)
```

Zwróć uwagę: wady firmy też zapisujemy (długi termin, brak logo, mail na
Gmailu). Wywiad zbiera prawdę — dopiero krok tekstów zdecyduje, co obrócić
w atut, a co pominąć. Nie lukruj.

Każde zdanie w przyszłych tekstach strony będzie musiało mieć pokrycie
w fakcie z tego pliku — dlatego zapisuj konkrety i język właściciela
(jego sformułowania, cytaty z opinii), nie parafrazy na gładko.
