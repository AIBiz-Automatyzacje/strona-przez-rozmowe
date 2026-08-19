# Manifest zatwierdzonych zasobów

*Skill stylu wybiera fonty i biblioteki WYŁĄCZNIE z tej listy — dzięki
temu styl.md wskazuje rzeczy, które budowa na pewno zdoła zvendorować
legalnie i z polskimi znakami. Rozszerzenie listy to zmiana kursu, nie
decyzja pojedynczej sesji.*

## Fonty

Wszystkie z Google Fonts, licencja **SIL OFL 1.1** (plik `OFL.txt`
z `github.com/google/fonts`), zestaw znaków **latin + latin-ext**
(polskie znaki: ą ć ę ł ń ó ś ź ż — budowa weryfikuje render).
Zasady kursu (doprecyzowane 17.08.2026): **oficjalne pliki woff2
dostawcy w podzbiorach latin + latin-ext, bez własnego subsettingu**,
zvendorowane w skillu budowy i hostowane lokalnie w `strona/fonts/`;
zero CDN dla odwiedzających.

### Nagłówkowe (różne charaktery — dobieraj z odcisku firmy)

| Rodzina | Wagi | Charakter |
|---|---|---|
| Archivo Black | 400 | ciężki, konkretny — rzemiosło, liczby, „solidna robota" |
| Anton | 400 | kondensowany, plakatowy — mocny krzyk, odważne firmy |
| Space Grotesk | 500–700 | techniczny, nowoczesny — usługi „precyzyjne" |
| Manrope | 600–800 | miękki, przyjazny — opieka, beauty, rodzinnie |
| Fraunces | 500–700 | szeryfowy z charakterem, ciepły — gastronomia, rzemiosło z tradycją |
| Playfair Display | 600–700 | elegancki, klasyczny — premium, salony |

### Tekstowe

| Rodzina | Wagi | Charakter |
|---|---|---|
| Inter | 400, 600 | neutralny, bardzo czytelny — domyślny wybór |
| Source Sans 3 | 400, 600 | cieplejszy od Inter, nadal neutralny |

## Biblioteki ikon (fallback — standardem są SVG rysowane pod projekt)

| Biblioteka | Licencja | Uwagi |
|---|---|---|
| Tabler Icons | MIT | pojedyncze pliki SVG kopiowane lokalnie |
| Lucide | ISC | pojedyncze pliki SVG kopiowane lokalnie |

Emoji w roli ikon: nigdy. Generowanie AI (raster) nie służy ikonom
interfejsu.

## Biblioteki ruchu (drabinka)

| Narzędzie | Licencja | Kiedy |
|---|---|---|
| CSS + IntersectionObserver | — (zero zależności) | domyślne: miękkie wejścia sekcji, liczniki |
| AOS 2.3.x | MIT | gdy potrzeba wygody atrybutów `data-aos` |
| GSAP 3.x + ScrollTrigger | darmowa licencja GSAP (Webflow) | pełna liga: przypinanie, timeline'y, parallax |

Zawsze: pliki vendorowane lokalnie do `strona/`, zero CDN;
`prefers-reduced-motion` = zero ruchu; treść widoczna bez JS.
