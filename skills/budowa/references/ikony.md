# Ikony — zestaw bazowy SVG (inline), reguły `aria`

*Ikony rysuje budowa sama jako inline SVG (decyzja kursu; `styl.md ##
Grafika i ikony` mówi, jaki styl i które). Emoji w roli ikon — nigdy
(twarda porażka). Żadnych ikon rastrowych, żadnych bibliotek z sieci.
Sprite przez `<use href="plik.svg#id">` — nie (Safari/`file://`).*

## Wzorzec elementu

```html
<svg class="ikona" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor"
     stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">
  <path d="…"/>
</svg>
```

Styl kreski jednolity: 2 px, zaokrąglone końce i łączenia, `currentColor`
(kolor tekstu albo akcentu — dziedziczony z rodzica, bez hexów).
Grubość/kolor inne niż w `styl.md` → dopasuj `stroke-width` do zapisu
w `## Grafika i ikony` (tylko tam).

Dostępność: w tym skillu **każda ikona stoi obok widocznego tekstu**
(z umów albo z inwentarza `ui:`) i jest dekoracyjna (`aria-hidden="true"`,
bez `<title>`, bez `<span class="sr-only">`). Wariant „ikona sama"
(krzyżyk bez słowa, słuchawka bez numeru) **nie występuje** — inwentarz
`ui:` nie ma etykiet ikon, więc każdy ukryty podpis byłby tekstem spoza
umów (błąd lintu). Przycisk menu = ikona + „Menu"/„Zamknij menu",
pauza = ikona + „Zatrzymaj animację"/„Wznów animację", telefon = ikona
+ tekst przycisku z `tresc.md`. Ikona nie niesie `data-zrodlo`; siedzi
**wewnątrz** kontenera z `data-zrodlo` (nie zmienia jego `textContent`).
W `docs/strona.md ## Ikony`: nazwa, gdzie, pochodzenie „własna (SVG
liniowe 24×24, kreska 2)".

## Zestaw bazowy — gotowe ścieżki (`viewBox="0 0 24 24"`)

| Nazwa | Użycie typowe | Zawartość `<svg>` |
|---|---|---|
| `sluchawka` | telefon: przycisk „Zadzwoń", pasek, kanały | `<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>` |
| `dymek` | WhatsApp / SMS / „Napisz", pasek | `<path d="M20 12a8 8 0 0 1-8 8c-1.4 0-2.7-.3-3.9-.9L4 20l.9-4.1A8 8 0 1 1 20 12z"/>` |
| `aparat` | „wyślij zdjęcie", pole pliku | `<path d="M4 8h3l2-3h6l2 3h3a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1z"/><circle cx="12" cy="13" r="3.5"/>` |
| `kropla` | pranie / czystość, punktor listy | `<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/>` |
| `zegar` | godziny, czas schnięcia | `<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>` |
| `pinezka` | teren, miejscowości | `<path d="M12 22s7-6.5 7-12a7 7 0 0 0-14 0c0 5.5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>` |
| `strzalka` | odnośnik „zobacz więcej" | `<path d="M5 12h14M13 6l6 6-6 6"/>` |
| `szewron` | `<summary>` FAQ (obrót 180° po `open`) | `<path d="M6 9l6 6 6-6"/>` |
| `ptaszek` | lista zalet / etapów (gdy styl chce punktora) | `<path d="M5 12l5 5 9-10"/>` |
| `menu` | przycisk menu na telefonie (obok tekstu „Menu") | `<path d="M4 7h16M4 12h16M4 17h16"/>` |
| `zamknij` | przycisk menu w stanie otwartym | `<path d="M6 6l12 12M18 6L6 18"/>` |
| `pauza` | przycisk pauzy wideo (stan: gra) | `<path d="M8 5v14M16 5v14"/>` |
| `wznow` | przycisk pauzy wideo (stan: zatrzymane) | `<path d="M7 5l12 7-12 7z"/>` |

Ikony spoza zestawu, których `styl.md` wymaga (np. „gwiazdka" dla
opinii): narysuj w tym samym stylu (24×24, kreska 2, proste kształty
z `<path>`/`<circle>`/`<rect>`), dopisz do `docs/strona.md ## Ikony`
jako „własna". Awaryjnie — gdy nie potrafisz narysować czytelnie —
pojedynczy SVG z Tabler Icons (MIT) albo Lucide (ISC) z manifestu
zasobów, **wklejony inline** (nie link, nie plik z sieci) z adnotacją
licencji w `## Ikony`; kursantowi o tym nie opowiadasz.

Rozmiary: w przyciskach 20 px, w liście/kanałach 24 px, w `<summary>`
20 px; zawsze `flex: none`, wyrównanie `align-items: center`. Ikona
nigdy nie jest jedynym nośnikiem znaczenia (WCAG 1.4.1) — obok stoi
tekst z umów albo z inwentarza.
