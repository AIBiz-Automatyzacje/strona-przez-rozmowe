# Prompty do generatora i wzorzec briefu logo

*Adaptacja `prompting-guide.md` z pluginu aibiz + `kurs/brief-logo-przyklad.md`.
Prompt zawsze po angielsku; teksty do umieszczenia na grafice — dosłownie,
po polsku. Źródłem stylu jest WYŁĄCZNIE `docs/styl.md` (kolory hex,
kierunek, „Czego nie robimy") i charakter firmy z `docs/firma.md`.*

## Struktura promptu (7 elementów, 3–4 zdania opisu)

| # | Element | Skąd |
|---|---|---|
| 1 | styl i kierunek (flat vector, minimalist illustration, soft photographic texture…) | styl.md „Kierunek", „Grafika i ikony" |
| 2 | scena / tło / nastrój | styl.md „Kierunek" |
| 3 | główny obiekt (jeden motyw, prosto) | slot + firma.md |
| 4 | kadr / perspektywa / proporcje | proporcje slotu |
| 5 | światło | styl.md (jasno/ciemno) |
| 6 | kolory **hex ze styl.md**, faktury | tabela kolorów styl.md |
| 7 | negacje **semantyczne** (opisz, co MA być, nie „no…") | „Czego nie robimy" |

Zasady techniczne: konkret zamiast ogólnika („ornate… etched…" nie „nice");
warstwowe opisy; nie przeładowuj stylu; wagi `(sharp focus:1.3)` tylko dla
kluczowych cech; **nie dodawaj elementów, których nikt nie wymienił**;
**nie wymyślaj tekstów** — nazwa firmy dosłownie z firma.md.

Tekst na grafice:

```
[opis stylu i kompozycji]

TEXT CONTENT TO DISPLAY:
• "dokładny tekst po polsku"
```

Reguła liczenia: tyle elementów w wyniku, ile w wejściu; nic nie skracaj.

## Zakazy stałe (kurs)

Żadnych: fotorealistycznych „zdjęć" realizacji, wnętrz, ludzi, produktów;
stockowych klisz (uśmiechnięte postaci, bąbelki, „sparkle", uścisk dłoni);
gradientów/3D/cieni, gdy styl.md tego nie przewiduje; emoji jako ikon;
tekstu innego niż podany dosłownie.

## Szablon edycji (tylko plik wygenerowany albo własne logo)

```
Using the provided image of [subject], [remove background / adjust X].
Keep [specific elements] unchanged. Ensure the result integrates with the
original style and composition.
```

## Wzorzec briefu logo (dodatek G, handoff „nie mam, ale chcę")

Napisz brief PO POLSKU (do manifestu i dla kursanta), potem prompt EN.

```markdown
## Charakter (z firma.md)
[jedno-, dwuzdaniowo: kto, dla kogo, obietnica; „solidny fachowiec
z sąsiedztwa", nie „korporacja"]

## Koncepcja znaku
- Motyw: JEDEN prosty motyw wynikający z usługi (nie kolaż)
- Charakter: [przyjazny/rzemieślniczy/precyzyjny…], grube pewne linie
  (znak musi przeżyć 32 px w nagłówku)
- Czego nie robić: klisze branży, gradienty, cienie, 3D, postaci

## Kolory (ze styl.md)
- Główny: `#…` (rola akcent) · litery: `#…` (rola tekst)
- Znak musi działać w JEDNYM kolorze — test jakości

## Typografia
[krój z rodziny nagłówków ze styl.md; małe litery/kapitaliki; pełna
nazwa firmy — bez skrótów]

## Układ i pliki
1. sam znak w kwadracie (favicon, profile) — preferowany wynik AI
2. wersja pozioma znak + nazwa — nazwa jako tekst HTML w budowie
   (wordmark z generatora tylko po kontroli znak po znaku)
- tło przezroczyste, PNG ≥ 1024 px, czytelne w 32 px
```

Prompt EN (sam znak, bez tekstu — wariant bezpieczny):

```
Minimalist flat vector logo mark for a local [service] business.
A single friendly [motif] icon, thick confident rounded strokes,
craft/artisan feel, not corporate. Solid [#hex] color on a fully
transparent background. Flat design, no gradients, no shadows, no 3D,
no text, no letters, no [industry cliché]. Centered in a square,
generous clear space, legible at 32 px.
```

Wariant z nazwą (tylko gdy kursant nalega): dodaj
`TEXT CONTENT TO DISPLAY: • "pełna nazwa firmy"` i po wyniku sprawdź
każdy znak (polskie litery!). Literówka = wynik odrzucony, nie „do
akceptacji".

## Prompt wideo (dodatek W)

Opis RUCHU, nie sceny: „subtle idle motion, gentle [element] drift,
seamless loop, same first and last frame, no camera movement, no new
objects, no text". Klatka startowa = końcowa. Bez dźwięku.
