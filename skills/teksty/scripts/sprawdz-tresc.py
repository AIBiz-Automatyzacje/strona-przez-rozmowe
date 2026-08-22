#!/usr/bin/env python3
"""Kontrola mechaniczna docs/tresc.md — WYŁĄCZNIE flaguje, nigdy nie poprawia.

Użycie (z korzenia projektu):
  python3 .claude/skills/teksty/scripts/sprawdz-tresc.py \\
      docs/tresc.md docs/styl.md docs/grafiki/opisy.md docs/firma.md

Sprawdza to, co da się sprawdzić deterministycznie: komplet części
strony i ich pól wobec kontraktu styl.md, kompletność wariantów części
warunkowych, pola formularza, opisy zdjęć wobec ewidencji, unikalność
tytułów i opisów dla wyszukiwarki, teksty wspólne i jedną formę danych
kontaktowych, polskie cudzysłowy, powtórzone zdania i mały słownik
frazesów. Z czwartą ścieżką (docs/firma.md) dodatkowo: modalność
obietnic (niepewne twierdzenie źródła nie może stać się gwarancją)
i fakty cennika (każda kwota z tresc.md musi istnieć w firma.md w tym
samym kontekście usługi; zakres dopłaty nie może się poszerzyć).

Czego skrypt NIE potrafi i nie udaje, że potrafi: ocenić, czy zdanie
wynika z faktów, czy „zwykle" jest uzasadnione, czy opis zdjęcia
zgadza się z pikselami i czy tekst brzmi jak człowiek. Polska fleksja
sprawia, że dosłowne dopasowania łapią tylko część frazesów — reszta
należy do przebiegu redakcyjnego (references/anty-ai.md).

BŁĄD = złamany kontrakt (kod wyjścia 1). OSTRZEŻENIE = sygnał do
samodzielnej oceny, nie wyrok.
"""
import re
import sys
import unicodedata
from pathlib import Path

ROZSZERZENIA = r"(?:png|jpe?g|webp|svg|gif|avif|heic|heif)"
# Formy treści zamawiane przez styl.md (kontrakt archetypów, 18.08.2026).
FORMY = {"proza", "lista", "kroki", "liczby", "galeria", "pytania"}
# Nazwa pliku w WOLNYM tekście (styl.md, linia warunku pod tabelą) nie może
# mieć spacji — nie da się odróżnić słów zdania od nazwy. W KOMÓRCE tabeli
# nazwą jest cała komórka, więc spacje i nawiasy są dozwolone (zdjęcia
# prosto z telefonu: „metamorfoza (1).jpeg", „IMG.123.jpg").
OBRAZ = re.compile(r"[\w.()\[\]-]+\." + ROZSZERZENIA + r"\b", re.IGNORECASE)
OBRAZ_KOMORKA = re.compile(r"^`?(.+?\." + ROZSZERZENIA + r")`?$", re.IGNORECASE)
WYGLADA_JAK_PLIK = re.compile(r"\.\w{2,5}$")


def nazwa_z_komorki(komorka: str) -> str | None:
    """Cała komórka tabeli jako nazwa pliku (małymi literami) albo None.

    Adnotację w nawiasie NA POCZĄTKU komórki („(niekopiowane) plik.jpg" —
    tak zapisuje ewidencja) pomijamy; nawias wewnątrz nazwy
    („metamorfoza (1).jpeg") zostaje jej częścią.
    """
    czysta = re.sub(r"^\([^)]*\)\s*", "", komorka.strip())
    dopasowanie = OBRAZ_KOMORKA.match(czysta)
    return dopasowanie.group(1).strip().lower() if dopasowanie else None


# Numer telefonu: dziewięć cyfr, ale nie fragment dłuższego ciągu (daty
# w nazwach plików potrafią udawać numer).
TELEFON = re.compile(r"(?<![\w+])(?:\+48[\s-]?)?\d(?:[\s-]?\d){8}(?![\w-])")
ZDANIE = re.compile(r"[^.!?…]+[.!?…]")
ETYKIETA = re.compile(r"^[^:\n]{1,24}:\s*")
# Markdown dopuszcza do trzech spacji wcięcia przed nagłówkiem i tabelą —
# parser musi czytać kontrakt, nie jeden sposób pisania.
H2 = re.compile(r"^\s{0,3}##\s+(.*)$")
H3 = re.compile(r"^\s{0,3}###\s+(.*)$")
PODSTRONA = re.compile(r"^\s{0,3}##\s+Podstrona:\s*(\S+)", re.M)
POLE = re.compile(r"^(\s*)[-*]\s*([^:]{1,40}):\s*(.*)$")
WIERSZ_TABELI = re.compile(r"^\s{0,3}\|")
INSTRUKCJA = re.compile(r"\[[^\]]{10,}\]")
PUSTE = {"", "…", "...", "todo", "-", "—", "[]", "[do uzupelnienia]", "tbd"}

# Pauzy: flagujemy je w treści strony (ślad generatora), ale nie w zakresach
# liczbowych, gdzie są poprawne („150–200 zł", „1,5–2 godziny").
PAUZA = re.compile(r"[–—]")
ZAKRES_PAUZA = re.compile(r"\d[\d\s.,]*[–—][\d\s.,]*\d")

WYMAGANE_WSPOLNE = ["nazwa", "telefon", "teren", "godziny", "stopka"]
OPCJONALNE_WSPOLNE = ["e-mail", "profile"]
OCZEKIWANIE = "oczekuje na material"


def bez_ogonkow(tekst: str) -> str:
    """Normalizacja do porównań: małe litery bez znaków diakrytycznych.

    Uwaga na „ł": w przeciwieństwie do ą, ć, ę, ń, ó, ś, ź, ż litera ta nie
    ma dekompozycji NFKD (to osobny znak, nie l + kreska), więc trzeba ją
    podmienić ręcznie — inaczej stemy z „ł" nigdy nie trafiają.
    """
    rozlozony = unicodedata.normalize("NFKD", tekst.lower().replace("ł", "l"))
    return "".join(z for z in rozlozony if not unicodedata.combining(z))


FRAZESY = [
    ("szeroka gam", "frazes: „szeroka gama…”"),
    ("szerok wachlarz", "frazes: „szeroki wachlarz…”"),
    ("kompleksow rozwiaz", "frazes: „kompleksowe rozwiązania”"),
    ("wychodzimy naprzeciw", "frazes: „wychodzimy naprzeciw oczekiwaniom”"),
    ("indywidualne podejscie", "frazes: „indywidualne podejście”"),
    ("najwyzsz jakosc", "frazes bez pokrycia: „najwyższa jakość”"),
    ("zadowolenie klienta", "frazes: „zadowolenie klienta priorytetem”"),
    ("konkurencyjne ceny", "frazes: „konkurencyjne ceny” bez kwoty"),
    ("profesjonalizm i doswiadczenie", "frazes: para pustych rzeczowników"),
    ("w dzisiejszych czasach", "otwarcie rodem z generatora"),
    ("warto zauwazyc", "pusty zwrot: „warto zauważyć”"),
    ("nalezy podkreslic", "pusty zwrot: „należy podkreślić”"),
    ("istotne jest, aby", "pusty zwrot: „istotne jest, aby”"),
    ("kluczowa role", "kalka: „odgrywa kluczową rolę”"),
    ("kluczowe znaczenie", "kalka: „kluczowe znaczenie ma”"),
    ("nie sposob przecenic", "puste podkreślenie ważności"),
    ("podsumowujac", "klamra zakończenia — na stronie zbędna"),
    ("reasumujac", "klamra zakończenia — na stronie zbędna"),
    ("ogolnie rzecz biorac", "klamra zakończenia — na stronie zbędna"),
    ("pelni role", "kalka „serves as” — napisz „jest”/„robi”"),
    ("stanowi fundament", "kalka „forms the foundation”"),
    ("nowoczesny sprzet", "ogólnik — nazwij sprzęt albo skutek"),
    ("lider w ", "sztuczny autorytet lokalny"),
    ("numer jeden", "sztuczny autorytet lokalny"),
    ("100% zadowolenia", "obietnica poza kontrolą firmy"),
    ("juz dzis!", "sztuczna pilność"),
    ("ostatnie wolne miejsca", "sztuczna pilność"),
    ("nasz zespol", "fikcyjna skala — sprawdź, czy firma to nie jedna osoba"),
    ("nasi specjalisci", "fikcyjna skala — sprawdź liczebność firmy"),
]


def pusta_wartosc(wartosc: str) -> bool:
    return bez_ogonkow(wartosc.strip()).strip('"„”') in PUSTE


class Raport:
    def __init__(self) -> None:
        self.bledy: list[str] = []
        self.ostrzezenia: list[str] = []

    def blad(self, tresc: str) -> None:
        self.bledy.append(tresc)

    def ostrzez(self, tresc: str) -> None:
        self.ostrzezenia.append(tresc)

    def wypisz(self) -> int:
        if self.bledy:
            print(f"BŁĘDY ({len(self.bledy)}) — złamany kontrakt:")
            for pozycja in self.bledy:
                print(f"  • {pozycja}")
            print()
        if self.ostrzezenia:
            print(f"OSTRZEŻENIA ({len(self.ostrzezenia)}) — sprawdź samodzielnie:")
            for pozycja in self.ostrzezenia:
                print(f"  • {pozycja}")
            print()
        if not self.bledy and not self.ostrzezenia:
            print("Kontrola mechaniczna bez uwag.")
            print()
        print(
            "Skrypt niczego nie poprawił i nie ocenia prawdziwości zdań ani "
            "brzmienia — to zadanie kontroli faktów i przebiegu redakcyjnego."
        )
        return 1 if self.bledy else 0


def czytaj(sciezka: str) -> str:
    plik = Path(sciezka)
    if not plik.is_file():
        print(f"Nie znaleziono pliku: {sciezka}")
        sys.exit(2)
    return plik.read_text(encoding="utf-8")


def pola(ciało: str) -> list[tuple[str, str, list[tuple[str, str]]]]:
    """Parsuje pola sekcji z zachowaniem zagnieżdżenia.

    Zwraca [(klucz, wartość, [(podklucz, podwartość), …]), …] — dzięki temu
    da się sprawdzić, czy wariant faktycznie ma nagłówek i treść, zamiast
    szukać w tekście samego napisu „wariant podstawowy".
    """
    wynik: list[tuple[str, str, list[tuple[str, str]]]] = []
    for linia in ciało.splitlines():
        dopasowanie = POLE.match(linia)
        if not dopasowanie:
            continue
        wciecie, klucz, wartosc = dopasowanie.groups()
        pozycja = (klucz.strip(), wartosc.strip())
        if len(wciecie) >= 2 and wynik:
            wynik[-1][2].append(pozycja)
        else:
            wynik.append((pozycja[0], pozycja[1], []))
    return wynik


def podstrony_ze_stylu(styl: str, raport: "Raport") -> dict[str, list[tuple[str, bool]]]:
    """Zwraca {plik podstrony: [(id sekcji, czy warunkowa), …]}.

    Warunkowość rozpoznajemy WYŁĄCZNIE po etykiecie `warunek:` w ostatniej
    kolumnie. Sam fakt, że komórka zawiera tekst, nic nie znaczy — bywa tam
    zwykła uwaga o ograniczeniu treści (etykieta `uwaga:`).
    """
    uklad = re.search(
        r"^\s{0,3}##\s+Układ i rytm\s*$(.*?)(?=^\s{0,3}##\s+|\Z)", styl, re.M | re.S
    )
    if not uklad:
        raport.blad(
            "Nie odczytano sekcji „Układ i rytm” w styl.md — bez niej NIE MA jak "
            "sprawdzić kompletu części strony. Napraw nagłówek w styl.md."
        )
        return {}
    wynik: dict[str, list[tuple[str, bool]]] = {}
    biezaca = None
    widziano_h3 = False
    for linia in uklad.group(1).splitlines():
        naglowek = H3.match(linia)
        if naglowek:
            widziano_h3 = True
            tytul = naglowek.group(1)
            plik = re.search(r"`([\w.-]+\.html)`", tytul)
            if plik:
                biezaca = plik.group(1)
            elif "główna" in tytul.lower():
                biezaca = "index.html"
            else:
                biezaca = None
            if biezaca:
                wynik.setdefault(biezaca, [])
            continue
        if not WIERSZ_TABELI.match(linia):
            continue
        komorki = [k.strip() for k in linia.strip().strip("|").split("|")]
        if len(komorki) < 2 or set(komorki[0]) <= set("-: "):
            continue
        identyfikator = komorki[0].strip("`")
        if not re.fullmatch(r"[a-z0-9-]+", identyfikator):
            continue  # wiersz nagłówka tabeli
        # Strona-jedynka: kontrakt stylu zapisuje wtedy JEDNĄ tabelę
        # bezpośrednio pod nagłówkiem sekcji, bez „### Strona główna".
        # Tabela przed pierwszym H3 należy więc do index.html.
        if biezaca is None and not widziano_h3:
            biezaca = "index.html"
            wynik.setdefault(biezaca, [])
        if biezaca is None:
            continue  # tabela pod H3 spoza mapy stron (np. projekt formularza)
        # Etykieta stoi w OSTATNIEJ kolumnie — tabele styl.md bywają 4- albo
        # 5-kolumnowe (rozjazd opisu w skillu styl), więc nie licz na indeks.
        ostatnia = bez_ogonkow(komorki[-1]) if len(komorki) >= 4 else ""
        warunkowa = ostatnia.startswith("warunek:")
        if ostatnia and not warunkowa and not ostatnia.startswith("uwaga:") and ostatnia not in ("—", "-"):
            raport.ostrzez(
                f"styl.md: komórka przy „{identyfikator}” nie ma etykiety "
                "`warunek:` ani `uwaga:` — traktuję ją jako uwagę."
            )
        wynik[biezaca].append((identyfikator, warunkowa))
    if not any(wynik.values()):
        # Cisza byłaby najgorsza: pusty kontrakt wyłącza całą kontrolę
        # kompletu części, a wynik wyglądałby na czysty.
        raport.blad(
            "W sekcji „Układ i rytm” styl.md nie odczytałem ŻADNEJ tabeli części "
            "strony — NIE sprawdzam kompletu części. Tabela ma stać pod „### Strona "
            "główna” / „### … (`plik.html`)” albo — dla strony-jedynki — "
            "bezpośrednio pod nagłówkiem sekcji, z id w pierwszej kolumnie."
        )
        return {}
    return wynik


def formy_ze_stylu(styl: str) -> dict[str, dict[str, str]]:
    """Zwraca {plik podstrony: {id sekcji: forma treści}} z tabel styl.md.

    Kolumnę „forma treści" znajdujemy po nagłówku tabeli, nie po indeksie —
    tabele bywają różnej szerokości, a kolumny dochodziły do nich w kolejnych
    rewizjach formatu. Brak kolumny (umowa sprzed 18.08.2026) daje pusty
    wynik i wyłącza kontrolę, zamiast sypać fałszywymi błędami.
    """
    uklad = re.search(
        r"^\s{0,3}##\s+Układ i rytm\s*$(.*?)(?=^\s{0,3}##\s+|\Z)", styl, re.M | re.S
    )
    if not uklad:
        return {}
    wynik: dict[str, dict[str, str]] = {}
    biezaca = None
    widziano_h3 = False
    kolumna = None
    for linia in uklad.group(1).splitlines():
        naglowek = H3.match(linia)
        if naglowek:
            widziano_h3 = True
            tytul = naglowek.group(1)
            plik = re.search(r"`([\w.-]+\.html)`", tytul)
            if plik:
                biezaca = plik.group(1)
            elif "główna" in tytul.lower():
                biezaca = "index.html"
            else:
                biezaca = None
            kolumna = None
            continue
        if not WIERSZ_TABELI.match(linia):
            continue
        komorki = [k.strip() for k in linia.strip().strip("|").split("|")]
        if len(komorki) < 2 or set(komorki[0]) <= set("-: "):
            continue
        naglowki = [bez_ogonkow(k) for k in komorki]
        if any(n.startswith("forma") for n in naglowki):
            kolumna = next(i for i, n in enumerate(naglowki) if n.startswith("forma"))
            continue
        identyfikator = komorki[0].strip("`")
        if not re.fullmatch(r"[a-z0-9-]+", identyfikator):
            continue
        if biezaca is None and not widziano_h3:
            biezaca = "index.html"
        if biezaca is None or kolumna is None or kolumna >= len(komorki):
            continue
        forma = bez_ogonkow(komorki[kolumna]).strip("`")
        if forma in FORMY:
            wynik.setdefault(biezaca, {})[identyfikator] = forma
    return wynik


def sprawdz_forme(raport: Raport, styl: str, tresc: str) -> None:
    """Forma zamówiona w styl.md vs forma i struktura dostarczona w tresc.md.

    Powód istnienia tej kontroli: do 18.08.2026 rozjazd rozstrzygała milcząca
    zasada „dosłowność tekstu wygrywa". Umowa rezerwowała listę miejscowości,
    teksty przysyłały prozę, budowa poprawnie wybierała dosłowność — i
    zaplanowany archetyp sekcji znikał, nie zostawiając śladu w protokole.
    """
    zamowione = formy_ze_stylu(styl)
    if not zamowione:
        return
    dostarczone = podstrony_z_tresci(tresc)
    for plik, sekcje in zamowione.items():
        for identyfikator, forma in sekcje.items():
            cialo = dostarczone.get(plik, {}).get(identyfikator)
            if cialo is None:
                continue  # brak sekcji zgłasza sprawdz_sekcje
            gdzie = f"{plik} / {identyfikator}"
            zadeklarowana = None
            for klucz, wartosc, _ in pola(cialo):
                if bez_ogonkow(klucz) == "forma":
                    zadeklarowana = bez_ogonkow(wartosc).strip("`")
                    break
            if zadeklarowana is None:
                raport.blad(
                    f"{gdzie}: styl.md zamawia formę „{forma}”, a w tresc.md nie ma "
                    "pola „- forma:”. Przepisz je z umowy."
                )
            elif zadeklarowana != forma:
                raport.blad(
                    f"{gdzie}: styl.md zamawia formę „{forma}”, tresc.md deklaruje "
                    f"„{zadeklarowana}”. Konflikt rozstrzyga rozmowa i krok stylu, "
                    "nie cicha zamiana typu."
                )
            brak = struktura_niezgodna(forma, cialo)
            if brak:
                raport.blad(
                    f"{gdzie}: forma „{forma}” wymaga {brak} — dostarczona treść "
                    "tego nie ma. Nie zamieniaj typu po cichu: zgłoś konflikt."
                )


def struktura_niezgodna(forma: str, cialo: str) -> str | None:
    """Zwraca opis brakującej struktury albo None, gdy treść pasuje do formy."""
    pozycje = pola(cialo)
    tresci = "\n".join(w for k, w, pod in pozycje
                       if bez_ogonkow(k) in ("treść", "tresc")
                       for w in [w] + [p[1] for p in pod])
    # Treść bywa blokiem pod polem „- treść:” — bierzemy całe ciało sekcji,
    # bo listy i kroki zapisuje się wcięciem, nie osobnym polem.
    caly = cialo
    if forma == "lista":
        if len(re.findall(r"^\s*[-*]\s+\S", caly, re.M)) < 4:
            return "co najmniej dwóch elementów listy"
    elif forma == "kroki":
        if len(re.findall(r"^\s*\d+[.)]\s+\S", caly, re.M)) < 3:
            return "co najmniej trzech ponumerowanych kroków"
    elif forma == "liczby":
        wiersze = re.findall(r"^\s*[-*]\s*liczba\s*:", caly, re.M | re.I)
        if len(wiersze) < 2:
            return "co najmniej dwóch wierszy „liczba: … | podpis: …”"
        if not re.search(r"^\s*[-*]\s*zastrze", caly, re.M | re.I):
            return "pola „zastrzeżenie:” (kwoty „od” bez niego wprowadzają w błąd)"
    elif forma == "pytania":
        if len(re.findall(r"\?", caly)) < 2:
            return "co najmniej dwóch pytań"
    elif forma == "galeria":
        if not tresci and not re.search(r"podpis|zdj", caly, re.I):
            return "odwołania do zdjęć z podpisami"
    return None


def sprawdz_mikrotresci(raport: Raport, tresc: str, opisy: str) -> None:
    """Mikrotreści interfejsu — dostarcza je ten skill, budowa nie ma prawa.

    Etykiety stron składanki są obowiązkowe dopiero wtedy, gdy kolejność
    połówek NIE jest jednakowa we wszystkich parach: wtedy czytelnik nie ma
    z czego wywnioskować, która połowa jest którą, a przy jednej parze
    domyśli się odwrotnie.
    """
    formularze = re.findall(
        r"^###\s+formularz\s*$(.*?)(?=^#{2,3}\s+|\Z)", tresc, re.M | re.S
    )
    for cialo in formularze:
        klucze = {bez_ogonkow(k) for k, _, _ in pola(cialo)}
        if not any(k.startswith("nagłówek") or k.startswith("naglowek") for k in klucze):
            raport.blad(
                "formularz: brak pola „nagłówek:”. Sekcja bez nagłówka jest "
                "nienazwanym przystankiem przy nawigacji po nagłówkach."
            )
        if not any(k.startswith("oznaczenie wymagane") for k in klucze):
            raport.ostrzez(
                "formularz: brak „oznaczenie wymagane:” — o obowiązku wypełnienia "
                "pola użytkownik dowie się dopiero po błędzie."
            )
        if re.search(r"^\s*[-*]\s*pole\s+zdj", cialo, re.M | re.I) and not any(
            k.startswith("pomoc pola") for k in klucze
        ):
            raport.ostrzez(
                "formularz: pole pliku bez „pomoc pola …:” — nie wiadomo, jakie "
                "typy i rozmiary przejdą."
            )
    # Etykiety stron składanek
    tabela = re.search(
        r"^##\s+Zdjęcia — opisy i podpisy\s*$(.*?)(?=^##\s+|\Z)", tresc, re.M | re.S
    )
    if not tabela:
        return
    strony = re.findall(r"^\s*\|(.+)\|\s*$", opisy or "", re.M)
    niejednolita = bool(re.search(r"\bPO (jest )?z lewej\b", opisy or "", re.I)) or bool(
        re.search(r"\bPO (jest )?z lewej\b", tresc, re.I)
    )
    if not niejednolita:
        return
    for linia in tabela.group(1).splitlines():
        if not WIERSZ_TABELI.match(linia):
            continue
        komorki = [k.strip() for k in linia.strip().strip("|").split("|")]
        if len(komorki) < 3 or set(komorki[0]) <= set("-: "):
            continue
        nazwa = nazwa_z_komorki(komorki[0])
        if not nazwa or "przed-po" not in nazwa:
            continue
        if len(komorki) < 5 or pusta_wartosc(komorki[3]) or pusta_wartosc(komorki[4]):
            raport.blad(
                f"Zdjęcie „{nazwa}”: para przed/po bez etykiet stron, a kolejność "
                "połówek nie jest jednakowa we wszystkich parach. Uzupełnij "
                "kolumny „Etykieta lewa” i „Etykieta prawa”."
            )


def sprawdz_alt_vs_podpis(raport: Raport, tresc: str) -> None:
    """Ostrzeżenie przy wysokiej zbieżności opisu dla niewidzących i podpisu.

    Nie jest to błąd dostępności ani limit długości — opisy bywają trafne,
    a mimo to czytnik ekranu odczytuje dwa podobne komunikaty pod rząd.
    Przy galerii pięciu par to realny koszt odsłuchu.
    """
    tabela = re.search(
        r"^##\s+Zdjęcia — opisy i podpisy\s*$(.*?)(?=^##\s+|\Z)", tresc, re.M | re.S
    )
    if not tabela:
        return
    for linia in tabela.group(1).splitlines():
        if not WIERSZ_TABELI.match(linia):
            continue
        komorki = [k.strip() for k in linia.strip().strip("|").split("|")]
        if len(komorki) < 3 or set(komorki[0]) <= set("-: "):
            continue
        nazwa = nazwa_z_komorki(komorki[0])
        if not nazwa:
            continue
        opis, podpis = komorki[1], komorki[2]
        if pusta_wartosc(opis) or pusta_wartosc(podpis):
            continue
        slowa = lambda t: {w for w in re.findall(r"\w{4,}", bez_ogonkow(t))}
        a, b = slowa(opis), slowa(podpis)
        if not b:
            continue
        wspolne = len(a & b) / len(b)
        if wspolne >= 0.7:
            raport.ostrzez(
                f"Zdjęcie „{nazwa}”: podpis powtarza {round(wspolne * 100)}% słów "
                "opisu dla niewidzących. Rozdziel role — opis mówi, co widać "
                "i co się zmieniło, podpis daje kontekst realizacji. Nie skracaj "
                "opisu do „zdjęcie mebla”."
            )


def podstrony_z_tresci(tresc: str) -> dict[str, dict[str, str]]:
    """Zwraca {plik podstrony: {id sekcji: treść sekcji}} z tresc.md."""
    wynik: dict[str, dict[str, str]] = {}
    biezaca = None
    identyfikator = None
    for linia in tresc.splitlines():
        naglowek2 = H2.match(linia)
        if naglowek2:
            tytul = naglowek2.group(1)
            dopasowanie = re.match(r"Podstrona:\s*(\S+)", tytul)
            if dopasowanie:
                biezaca = dopasowanie.group(1).strip("`")
                wynik.setdefault(biezaca, {})
            else:
                biezaca = None
            identyfikator = None
            continue
        naglowek3 = H3.match(linia)
        if naglowek3 and biezaca:
            identyfikator = naglowek3.group(1).split()[0].strip("`")
            wynik[biezaca][identyfikator] = ""
            continue
        if biezaca and identyfikator:
            wynik[biezaca][identyfikator] += linia + "\n"
    return wynik


def sprawdz_duplikaty(raport: Raport, tresc: str) -> None:
    podstrony = PODSTRONA.findall(tresc)
    for nazwa in {p for p in podstrony if podstrony.count(p) > 1}:
        raport.blad(f"Podstrona „{nazwa.strip('`')}” występuje w tresc.md więcej niż raz.")
    biezaca = None
    widziane: dict[str, list[str]] = {}
    for linia in tresc.splitlines():
        naglowek2 = H2.match(linia)
        if naglowek2:
            dopasowanie = re.match(r"Podstrona:\s*(\S+)", naglowek2.group(1))
            biezaca = dopasowanie.group(1).strip("`") if dopasowanie else None
            if biezaca:
                widziane[biezaca] = []
            continue
        naglowek3 = H3.match(linia)
        if naglowek3 and biezaca:
            identyfikator = naglowek3.group(1).split()[0].strip("`")
            if identyfikator in widziane[biezaca]:
                raport.blad(f"{biezaca}: część „{identyfikator}” występuje dwa razy.")
            widziane[biezaca].append(identyfikator)


def sprawdz_wariant(raport: Raport, gdzie: str, klucz: str, wartosc: str,
                    podpola: list[tuple[str, str]], wolno_czekac: bool) -> None:
    """Wariant jest gotowy tylko wtedy, gdy ma dosłowny tekst do wstawienia."""
    czeka = OCZEKIWANIE in bez_ogonkow(wartosc)
    if czeka:
        if not wolno_czekac:
            raport.blad(
                f"{gdzie}: {klucz} nie może czekać na materiał — to on trafia "
                "na stronę do czasu spełnienia warunku."
            )
        return
    if "(gotowy)" not in klucz.lower() and "gotowy" not in bez_ogonkow(wartosc):
        raport.blad(
            f"{gdzie}: {klucz} bez oznaczenia „(gotowy)” — budowa wstawia "
            "wyłącznie warianty oznaczone jako gotowe."
        )
    wartosci = {bez_ogonkow(k): w for k, w in podpola}
    for wymagane in ("naglowek", "tresc"):
        wartosc_pola = wartosci.get(wymagane, "")
        if pusta_wartosc(wartosc_pola):
            raport.blad(f"{gdzie}: {klucz} — brak wartości „{wymagane}”.")
        elif INSTRUKCJA.search(wartosc_pola):
            raport.blad(
                f"{gdzie}: {klucz} zawiera instrukcję w nawiasie kwadratowym "
                "zamiast gotowego tekstu — budowa opublikowałaby polecenie."
            )


def sprawdz_sekcje(raport: Raport, styl: str, tresc: str) -> None:
    kontrakt = podstrony_ze_stylu(styl, raport)
    napisane = podstrony_z_tresci(tresc)
    if not kontrakt:
        return
    for plik, sekcje in kontrakt.items():
        if plik not in napisane:
            raport.blad(f"Brak w tresc.md całej podstrony „{plik}” z kontraktu styl.md.")
            continue
        obecne = napisane[plik]
        for identyfikator, warunkowa in sekcje:
            if identyfikator not in obecne:
                raport.blad(f"{plik}: brak części „{identyfikator}” wymaganej przez styl.md.")
                continue
            gdzie = f"{plik}/{identyfikator}"
            ciało = obecne[identyfikator]
            zebrane = pola(ciało)
            if not zebrane:
                raport.blad(f"{gdzie}: część nie ma żadnych pól z treścią.")
                continue
            for klucz, wartosc, podpola in zebrane:
                # „nota prywatności" to slot zarezerwowany dla kroku publikacji:
                # wartość „—" jest tu POPRAWNA i oznacza „treści jeszcze nie ma".
                # Wpisanie w to miejsce instrukcji dla wykonawcy kończy się tym,
                # że instrukcja ląduje na stronie (zdarzyło się 18.08.2026).
                if bez_ogonkow(klucz) in ("nota prywatnosci",):
                    continue
                # „treść:" bywa nagłówkiem bloku, a wartość stoi pod spodem jako
                # wcięta lista albo ponumerowane kroki (forma `lista` / `kroki`).
                # Pusta wartość w tej samej linii nie znaczy wtedy braku treści.
                if bez_ogonkow(klucz) in ("tresc",) and re.search(
                        r"^\s+(?:[-*]|\d+[.)])\s+\S", ciało, re.M):
                    continue
                if pusta_wartosc(wartosc) and not podpola and not klucz.lower().startswith("wariant"):
                    raport.blad(f"{gdzie}: pole „{klucz}” jest puste.")
            klucze = {bez_ogonkow(k) for k, _, _ in zebrane}
            if warunkowa:
                warunek = next((w for k, w, _ in zebrane if bez_ogonkow(k) == "warunek"), None)
                if warunek is None or pusta_wartosc(warunek):
                    raport.blad(f"{gdzie}: brak warunku przepisanego ze styl.md.")
                for etykieta, wolno_czekac in (
                    ("wariant podstawowy", False),
                    ("wariant docelowy", True),
                ):
                    znaleziony = [
                        (k, w, p) for k, w, p in zebrane
                        if bez_ogonkow(k).startswith(etykieta)
                    ]
                    if not znaleziony:
                        raport.blad(f"{gdzie}: brak pozycji „{etykieta}”.")
                        continue
                    klucz, wartosc, podpola = znaleziony[0]
                    sprawdz_wariant(raport, gdzie, klucz, wartosc, podpola, wolno_czekac)
            elif any(k.startswith("wariant") for k in klucze):
                raport.ostrzez(
                    f"{gdzie}: warianty w części, która w styl.md nie ma etykiety "
                    "`warunek:` — sprawdź, czy są potrzebne."
                )
            # Formularz poznajemy po treści, nie po magicznym id: kontrakt
            # stylu może umieścić pola pod „kontakt" albo „formularz-wyceny".
            jest_formularzem = (
                "formularz" in identyfikator
                or any(k.startswith("pole ") for k in klucze)
            )
            if jest_formularzem:
                if not any(k.startswith("pole ") for k in klucze):
                    raport.blad(f"{gdzie}: formularz bez ani jednego pola („pole …:”).")
                for wymagane, opis in (
                    ("przycisk wysylki", "przycisku wysyłki"),
                    ("stan „wyslano”", "stanu „wysłano”"),
                    ("stan „blad”", "stanu „błąd”"),
                ):
                    if not any(bez_ogonkow(k).startswith(bez_ogonkow(wymagane).split("„")[0].strip())
                               and bez_ogonkow(wymagane).split("„")[-1].strip("”") in bez_ogonkow(k)
                               for k in klucze) and bez_ogonkow(wymagane) not in bez_ogonkow(ciało):
                        raport.blad(f"{gdzie}: brak {opis}.")
        if "wyszukiwarka" not in obecne:
            raport.blad(f"{plik}: brak bloku „wyszukiwarka” (tytuł i opis dla Google).")
        nadmiarowe = set(obecne) - {i for i, _ in sekcje} - {"wyszukiwarka"}
        for identyfikator in sorted(nadmiarowe):
            raport.blad(
                f"{plik}: część „{identyfikator}” nie występuje w styl.md — "
                "struktura należy do kroku wyglądu."
            )
    for plik in sorted(set(napisane) - set(kontrakt)):
        raport.blad(f"tresc.md opisuje podstronę „{plik}”, której nie ma w styl.md.")


def rdzenie_miejscowosci(teren: str) -> dict[str, str]:
    """{rdzeń do porównań: słowo z terenu} dla słów pisanych wielką literą.

    Teren nie musi zaczynać się nazwą miasta („sprzedaż stacjonarna —
    Kraków", „okolice Radomia"), a nazwa w tytule bywa odmieniona
    („w Warszawie", „w Białej Podlaskiej"). Dlatego kandydatem jest KAŻDE
    słowo z wielkiej litery, a porównujemy rdzeń bez końcówki (Warszaw-,
    Krak-, Bial-), nie całe słowo. To heurystyka — stąd trafienie daje
    ostrzeżenie do oceny, nie wyrok.
    """
    wynik: dict[str, str] = {}
    for slowo in re.findall(r"[^\W\d_]+", teren):
        if not slowo[0].isupper() or len(slowo) < 3:
            continue
        znorm = bez_ogonkow(slowo)
        wynik[znorm[: max(4, len(znorm) - 2)]] = slowo
    return wynik


def sprawdz_wyszukiwarke(raport: Raport, tresc: str, wspolne: dict) -> None:
    # Z tytułu ma być widać temat i MIEJSCE — każda podstrona bywa wejściem
    # z wyszukiwarki. Kandydatów na miejscowość bierzemy z terenu w tekstach
    # wspólnych (patrz rdzenie_miejscowosci).
    teren = wspolne.get("teren", "") if wspolne else ""
    rdzenie = rdzenie_miejscowosci(teren)
    if teren and not rdzenie:
        raport.ostrzez(
            f"Teren („{teren}”) nie zawiera słowa z wielkiej litery — NIE sprawdzam, "
            "czy tytuły dla wyszukiwarki zawierają miejscowość. Sprawdź to sam."
        )
    tytuly: dict[str, str] = {}
    opisy: dict[str, str] = {}
    for plik, sekcje in podstrony_z_tresci(tresc).items():
        blok = sekcje.get("wyszukiwarka", "")
        wartosci = {bez_ogonkow(k): w for k, w, _ in pola(blok)}
        for klucz, zbior, nazwa, limit in (
            ("tytul", tytuly, "tytuł", 65),
            ("opis", opisy, "opis", 165),
        ):
            wartosc = wartosci.get(klucz, "")
            if pusta_wartosc(wartosc):
                raport.blad(f"{plik}: brak wartości „{nazwa}” w bloku wyszukiwarka.")
                continue
            if wartosc in zbior.values():
                raport.blad(f"{plik}: {nazwa} powtarza się z inną podstroną — musi być unikalny.")
            zbior[plik] = wartosc
            if len(wartosc) > limit:
                raport.ostrzez(f"{plik}: {nazwa} ma {len(wartosc)} znaków — w wynikach może zostać ucięty.")
            if any(znak in wartosc for znak in '"„”'):
                raport.blad(f"{plik}: cudzysłów w polu „{nazwa}” — kontrakt zabrania go tutaj.")
            if (klucz == "tytul" and rdzenie
                    and not any(r in bez_ogonkow(wartosc) for r in rdzenie)):
                raport.ostrzez(
                    f"{plik}: tytuł nie zawiera miejscowości z terenu "
                    f"({', '.join(sorted(set(rdzenie.values())))}) — z tytułu w wynikach "
                    "Google ma być widać temat I miejsce (twarda zasada). Jeśli "
                    "miejsce stoi tam w innej formie (dzielnica, region), odrzuć "
                    "ten alarm jednym zdaniem; jeśli nie — dopisz je."
                )


def sprawdz_zdjecia(raport: Raport, styl: str, tresc: str, opisy: str) -> None:
    ewidencja: dict[str, str] = {}
    for linia in opisy.splitlines():
        if not WIERSZ_TABELI.match(linia):
            continue
        komorki = [k.strip() for k in linia.strip().strip("|").split("|")]
        nazwa = nazwa_z_komorki(komorki[0]) if komorki else None
        if not nazwa:
            continue
        niski = bez_ogonkow(linia)
        if "nie uzywac" in niski:
            status = "nie używać"
        elif "wymaga potwierdzenia" in niski:
            status = "wymaga potwierdzenia"
        else:
            status = "dopuszczone"
        ewidencja[nazwa] = status
    wymienione_w_stylu = {n.lower() for n in OBRAZ.findall(styl)}
    sa_materialy = bool(ewidencja) or bool(wymienione_w_stylu)

    tabela = re.search(r"^\s{0,3}##\s+Zdjęcia.*?$(.*?)(?=^\s{0,3}##\s+|\Z)", tresc, re.M | re.S)
    wpisy: dict[str, tuple[str, str, str]] = {}
    # Kanoniczny zapis warunku to LINIA POD TABELĄ („Poza stroną do czasu
    # spełnienia warunku: <plik> — …") — zbieramy ją, żeby nie żądać słowa
    # „warunek" w wierszu, którego format tam nie przewiduje.
    warunki_pod_tabela: set[str] = set()
    szerokosc_zgloszona = False
    nierozpoznane: list[str] = []
    if tabela:
        for linia in tabela.group(1).splitlines():
            if not WIERSZ_TABELI.match(linia):
                niski = bez_ogonkow(linia)
                if "warunk" in niski or "poza strona" in niski:
                    for nazwa in OBRAZ.findall(linia):
                        warunki_pod_tabela.add(nazwa.lower())
                    # nazwa ze spacją: między dwukropkiem a myślnikiem
                    po_dwukropku = re.search(r":\s*(.+?)\s+[—–-]\s", linia)
                    if po_dwukropku:
                        nazwa = nazwa_z_komorki(po_dwukropku.group(1))
                        if nazwa:
                            warunki_pod_tabela.add(nazwa)
                continue
            komorki = [k.strip() for k in linia.strip().strip("|").split("|")]
            if not komorki or set(komorki[0]) <= set("-: "):
                continue
            nazwa = nazwa_z_komorki(komorki[0])
            if not nazwa:
                if WYGLADA_JAK_PLIK.search(komorki[0]):
                    nierozpoznane.append(komorki[0])
                continue
            nazwy = [nazwa]
            # 3 kolumny = format sprzed 18.08.2026; 5 = z etykietami stron
            # składanki przed/po (format-tresc.md „Mikrotreści interfejsu")
            if len(komorki) not in (3, 5) and not szerokosc_zgloszona:
                szerokosc_zgloszona = True
                raport.blad(
                    f"Tabela zdjęć ma {len(komorki)} kolumny — kontrakt przewiduje "
                    "trzy (plik, opis dla niewidzących, podpis) albo pięć (plus "
                    "etykieta lewa i prawa dla składanek); warunek zapisuj w linii "
                    "pod tabelą, nie w dodatkowej kolumnie."
                )
            wpisy[nazwy[0].lower()] = (
                komorki[1] if len(komorki) > 1 else "",
                komorki[2] if len(komorki) > 2 else "",
                " ".join(komorki[1:]) if len(komorki) > 1 else "",
            )
    elif sa_materialy:
        raport.blad(
            "Brak sekcji „## Zdjęcia” w tresc.md, a ewidencja lub styl.md wymieniają "
            "materiały — opisy użytych zdjęć są obowiązkowe."
        )
    else:
        raport.ostrzez(
            "Brak sekcji „## Zdjęcia” i brak materiałów w ewidencji — nie sprawdzam "
            "zdjęć. Jeśli firma nie ma żadnych zdjęć ani logo, to poprawne."
        )
    for komorka in nierozpoznane:
        raport.ostrzez(
            f"Tabela zdjęć: nie rozpoznaję rozszerzenia w „{komorka}” — NIE sprawdzam "
            "tego materiału (obsługuję: png, jpg, jpeg, webp, svg, gif, avif, heic)."
        )
    ze_spacja = sorted(n for n in wpisy if re.search(r"\s", n))
    if ze_spacja:
        raport.ostrzez(
            "Nazwy plików ze spacją (" + ", ".join(f"„{n}”" for n in ze_spacja) + ") — "
            "ich obecności w styl.md nie sprawdzam po nazwie; krok grafik może je "
            "przemianować, wtedy zaktualizuj klucze."
        )

    for nazwa in sorted(wymienione_w_stylu - set(wpisy)):
        if "logo" in nazwa:
            raport.ostrzez(
                f"Logo „{nazwa}” bez wpisu w tresc.md — opisem logo jest zwykle "
                "sama nazwa firmy; dopisz, jeśli budowa ma go skądś wziąć."
            )
        else:
            raport.blad(
                f"Zdjęcie „{nazwa}” wskazane po nazwie w styl.md nie ma wpisu "
                "w tresc.md (opis dla niewidzących)."
            )
    for nazwa, (alt, podpis, caly_wiersz) in sorted(wpisy.items()):
        status = ewidencja.get(nazwa)
        if status is None:
            raport.blad(
                f"Zdjęcie „{nazwa}” z tresc.md nie występuje w ewidencji opisy.md — "
                "sprawdź nazwę pliku."
            )
            continue
        if status == "nie używać":
            raport.blad(f"Zdjęcie „{nazwa}” ma status „nie używać”, a występuje w tresc.md.")
        if (status == "wymaga potwierdzenia"
                and "warunk" not in bez_ogonkow(caly_wiersz)
                and nazwa not in warunki_pod_tabela):
            raport.blad(
                f"Zdjęcie „{nazwa}” wymaga potwierdzenia, a jego wpis nie mówi "
                "o warunku — zapisz linię „Poza stroną do czasu spełnienia "
                "warunku: …” pod tabelą, inaczej budowa może opublikować "
                "materiał bez zgody."
            )
        if POLECENIE.search(podpis):
            raport.blad(
                f"Zdjęcie „{nazwa}”: w kolumnie podpisu stoi polecenie dla "
                "wykonawcy, a nie tekst dla klienta — budowa wstawia podpisy "
                "dosłownie. Wpisz „—”, a warunek zapisz w linii pod tabelą."
            )
        if alt.strip() in ("", "…"):
            raport.blad(
                f"Zdjęcie „{nazwa}”: pusty opis dla niewidzących. Obraz ozdobny "
                'zapisz jawnie jako "" — inaczej nie widać, czy to decyzja.'
            )
    brakujace = [
        n for n, s in ewidencja.items()
        if s == "dopuszczone" and n not in wpisy and "logo" not in n
    ]
    for nazwa in sorted(brakujace):
        raport.ostrzez(
            f"Dopuszczone zdjęcie „{nazwa}” nie ma wpisu w tresc.md — sprawdź, czy "
            "część galerii nie powinna go objąć."
        )


def sprawdz_teksty_wspolne(raport: Raport, tresc: str) -> dict:
    blok = re.search(r"^\s{0,3}##\s+Teksty wspólne.*?$(.*?)(?=^\s{0,3}##\s+|\Z)", tresc, re.M | re.S)
    if not blok:
        raport.blad(
            "Brak bloku „## Teksty wspólne” — bez niego nie ma jednej formy nazwy, "
            "telefonu, terenu i stopki dla całej strony."
        )
        return {}
    wartosci = {bez_ogonkow(k): w for k, w, _ in pola(blok.group(1))}
    for klucz in WYMAGANE_WSPOLNE:
        if pusta_wartosc(wartosci.get(bez_ogonkow(klucz), "")):
            raport.blad(f"Teksty wspólne: brak wartości „{klucz}”.")
    for klucz in OPCJONALNE_WSPOLNE:
        if bez_ogonkow(klucz) not in wartosci:
            raport.ostrzez(
                f"Teksty wspólne: brak pozycji „{klucz}” — wpisz „—”, jeśli nie ma "
                "potwierdzonej wartości (żeby było widać, że to decyzja)."
            )
    return wartosci


def sprawdz_dane_kontaktowe(raport: Raport, tresc: str, wspolne: dict) -> None:
    # Kontrolujemy dane WIDOCZNE dla człowieka. Pomijamy przykłady w polach
    # formularza oraz semantyczne cele przycisków.
    linie = [
        linia for linia in tresc.splitlines()
        if "przyklad w polu" not in bez_ogonkow(linia)
    ]
    istotne = re.sub(r"(?:→|->)\s*cel:[^\n]*", " ", "\n".join(linie))

    numery = {re.sub(r"\D", "", n)[-9:] for n in TELEFON.findall(istotne)}
    numery = {n for n in numery if len(n) == 9}
    if len(numery) > 1:
        raport.blad(f"Różne numery telefonu w tresc.md: {', '.join(sorted(numery))}.")
    zapisy = {n.strip() for n in TELEFON.findall(istotne)}
    if len(zapisy) > 1 and len(numery) == 1:
        raport.blad(
            "Ten sam numer zapisany na różne sposoby: "
            + "; ".join(sorted(zapisy))
            + " — kontrakt wymaga jednej formy."
        )
    if not wspolne:
        return
    kanoniczny = wspolne.get("telefon", "")
    if kanoniczny and zapisy and kanoniczny.strip() not in zapisy:
        raport.blad(
            f"Telefon w tekstach („{sorted(zapisy)[0]}”) nie zgadza się z formą "
            f"kanoniczną z tekstów wspólnych („{kanoniczny}”)."
        )
    stopka = wspolne.get("stopka", "")
    for klucz, opis in (("nazwa", "nazwa firmy"), ("teren", "teren działania")):
        wartosc = wspolne.get(klucz, "")
        if wartosc and stopka and bez_ogonkow(wartosc) not in bez_ogonkow(stopka):
            raport.blad(
                f"Stopka nie zawiera pozycji „{klucz}” w formie kanonicznej "
                f"({opis}: „{wartosc}”) — dane muszą się zgadzać we wszystkich miejscach."
            )
    nazwa = wspolne.get("nazwa", "")
    if nazwa:
        tytuly = re.findall(r"^\s*[-*]\s*tytuł:\s*(.+)$", tresc, re.M | re.I)
        if tytuly and not any(bez_ogonkow(nazwa) in bez_ogonkow(t) for t in tytuly):
            raport.ostrzez(
                f"Nazwa firmy („{nazwa}”) nie pojawia się w żadnym tytule dla "
                "wyszukiwarki — sprawdź, czy to zamierzone."
            )


def sprawdz_typografie(raport: Raport, tresc: str) -> None:
    for numer, linia in enumerate(tresc.splitlines(), 1):
        if "`" in linia:
            continue
        do_sprawdzenia = linia
        if WIERSZ_TABELI.match(linia):
            do_sprawdzenia = " ".join(linia.strip().strip("|").split("|"))
        if '"' in do_sprawdzenia and not re.search(r'^\s*""\s*$|\s""\s', do_sprawdzenia):
            raport.ostrzez(f"linia {numer}: prosty cudzysłów \" — po polsku „tak”.")


def sprawdz_pauzy(raport: Raport, tresc: str) -> None:
    """Flaguje pauzy (— i –) w treści strony.

    Pauza wstawiona w środek zdania to najczęstszy ślad generatora
    w polskim tekście — czyta się ją gorzej niż przecinek, kropkę czy
    dwukropek, a model sięga po nią odruchowo. Wyjątki, których NIE
    flagujemy, bo tam pauza jest poprawna: zakresy liczbowe
    („150–200 zł", „1,5–2 godziny") oraz pojedyncza pauza jako
    oznaczenie pustej wartości (patrz PUSTE).
    """
    for numer, linia in enumerate(tresc.splitlines(), 1):
        if "`" in linia:
            continue
        if linia.strip() in PUSTE:
            continue

        if WIERSZ_TABELI.match(linia):
            komorki = [k.strip() for k in linia.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", k) for k in komorki if k):
                continue  # linia rozdzielająca nagłówek tabeli
            do_sprawdzenia = " ".join(k for k in komorki if k not in PUSTE)
        else:
            pole = POLE.match(linia)
            if pole and pole.group(3).strip() in PUSTE:
                continue
            do_sprawdzenia = linia

        bez_zakresow = ZAKRES_PAUZA.sub(" ", do_sprawdzenia)
        if PAUZA.search(bez_zakresow):
            raport.ostrzez(
                f"linia {numer}: pauza — albo – w tekście strony; "
                "przepisz na przecinek, kropkę, dwukropek albo nawias "
                "(zakresy liczbowe typu „150–200 zł” są w porządku)."
            )


def sprawdz_powtorzenia(raport: Raport, tresc: str) -> None:
    """Szuka refrenu: tego samego ZDANIA powtórzonego w kilku miejscach.

    Powtórzenie faktu bywa wymagane przez styl.md (np. cena „od" w kilku
    częściach) — dlatego porównujemy całe zdania, nie fakty.
    """
    # Tekst w tresc.md jest zawijany, więc jedno zdanie potrafi zająć trzy
    # linie. Szukanie linia po linii przepuszcza refren rozbity wierszami —
    # dlatego najpierw sklejamy zawinięcia w ciągły tekst.
    sklejone: list[str] = []
    for linia in tresc.splitlines():
        czysta = linia.strip()
        if czysta.startswith(("#", "|")):
            sklejone.append("")
            continue
        if POLE.match(linia) or not czysta:
            sklejone.append(ETYKIETA.sub("", czysta.lstrip(" -*\t")))
        elif sklejone:
            sklejone[-1] += " " + czysta
        else:
            sklejone.append(czysta)

    zdania: dict[str, int] = {}
    for czysta in sklejone:
        for zdanie in ZDANIE.findall(czysta):
            klucz = bez_ogonkow(re.sub(r"\s+", " ", zdanie)).strip()
            if len(klucz) < 40:
                continue
            zdania[klucz] = zdania.get(klucz, 0) + 1
    for klucz, ile in zdania.items():
        if ile > 1:
            raport.ostrzez(
                f"To samo zdanie powtórzone {ile}× (refren?): „{klucz[:60]}…” — "
                "fakt może wrócić, identyczne zdanie nie."
            )

    # Refren bywa przeklejony jako KAWAŁEK zdania — „…nie poprawiam plam"
    # raz kończy dłuższe zdanie, raz stoi samodzielnie. Porównanie całych
    # zdań tego nie widzi, więc sprawdzamy jeszcze zawieranie.
    lista = [k for k, ile in zdania.items() if ile == 1]
    zgloszone: set[str] = set()
    for krotsze in lista:
        for dluzsze in lista:
            if krotsze is dluzsze or len(krotsze) < 45 or len(krotsze) >= len(dluzsze):
                continue
            if krotsze.strip(" .") in dluzsze and krotsze not in zgloszone:
                zgloszone.add(krotsze)
                raport.ostrzez(
                    f"Ten sam fragment wraca w dwóch miejscach: „{krotsze[:60]}…” "
                    "— raz samodzielnie, raz w dłuższym zdaniu (refren)."
                )


def sprawdz_refren_glownej(raport: Raport, tresc: str, wspolne: dict) -> None:
    """Prawie-dosłowny refren główna ↔ podstrona.

    Porównanie całych zdań przepuszcza przeklejkę z podmienionym jednym
    słowem — dlatego szukamy wspólnych ciągów co najmniej 7 słów (po
    normalizacji) między index.html a każdą podstroną. Próg 7, nie mniej:
    złoty wzorzec pokazał, że 6 łapie naturalne kolokacje („robione przed
    praniem i po nim") i wspólny wzorzec tytułów z nazwą firmy; realne
    refreny z prób miały 8–12 słów. Teksty wspólne (telefon, stopka…) są
    używane dosłownie z kontraktu — nie liczą się; tak samo pola
    `warunek:` i kanoniczna linia „oczekuje na materiał".
    """
    podstrony = podstrony_z_tresci(tresc)
    glowna = podstrony.get("index.html")
    if not glowna or len(podstrony) < 2:
        return
    wyjatki = [bez_ogonkow(w) for w in (wspolne or {}).values() if w and len(w) >= 8]

    def slowa(sekcje: dict[str, str]) -> list[str]:
        wynik: list[str] = []
        for cialo in sekcje.values():
            for linia in cialo.splitlines():
                czysta = linia.strip().lstrip("-* \t")
                if re.match(r"warunek\s*:", czysta, re.IGNORECASE):
                    continue
                if OCZEKIWANIE in bez_ogonkow(czysta):
                    continue
                czysta = ETYKIETA.sub("", czysta)
                czysta = re.sub(r"(?:→|->)\s*cel:.*$", " ", czysta)
                wynik.extend(re.findall(r"[a-z0-9]+", bez_ogonkow(czysta)))
        return wynik

    N = 7  # minimalna długość wspólnego ciągu w słowach

    def shingle(lista: list[str]) -> set[str]:
        return {" ".join(lista[i:i + N]) for i in range(len(lista) - N + 1)}

    sl_glownej = slowa(glowna)
    zgloszone: set[str] = set()
    for plik, sekcje in sorted(podstrony.items()):
        if plik == "index.html":
            continue
        s_pod = shingle(slowa(sekcje))
        if not s_pod:
            continue
        i, n = 0, len(sl_glownej)
        while i <= n - N:
            if " ".join(sl_glownej[i:i + N]) in s_pod:
                j = i + N
                while j < n and " ".join(sl_glownej[j - N + 1:j + 1]) in s_pod:
                    j += 1
                tokeny = sl_glownej[i:j]
                ciag = " ".join(tokeny)
                # Ciągi zdominowane przez liczby to wracające FAKTY (cennik,
                # godziny) — fakt ma prawo wrócić, prozy to nie dotyczy.
                liczbowe = sum(1 for t in tokeny if t.isdigit() or t == "zl")
                if (ciag not in zgloszone
                        and liczbowe * 3 < len(tokeny)
                        and not any(ciag in w for w in wyjatki)):
                    zgloszone.add(ciag)
                    raport.ostrzez(
                        f"Główna i {plik}: wspólny ciąg słów „{ciag[:70]}…” — "
                        "zajawka ma mówić własnymi, krótszymi słowami (refren, "
                        "także prawie-dosłowny)."
                    )
                i = j
            else:
                i += 1


# Polecenia dla wykonawcy, które nie mogą trafić do podpisu zdjęcia —
# budowa wstawia tę kolumnę dosłownie, więc klient przeczytałby instrukcję.
POLECENIE = re.compile(
    r"NIE PUBLIKOWAĆ|DO UZUPEŁNIENIA|TODO|\bczeka na\b|\bwymaga potwierdzenia\b|"
    r"\bnie używać\b|\bdo sprawdzenia\b",
    re.IGNORECASE,
)
# Prefiks przed kwotą: „od" to kwalifikator widełek (część faktu), „do"
# oznacza koniec zakresu („od 40 do 60 zł") i nie podlega kontroli „od".
# Ogon jako lookahead — zwykła grupa POŁYKAŁA „od" następnej kwoty
# w wyliczance („od 150 zł, narożnik od 220 zł…") i robiła z niej gołą.
# Okno ogona zatrzymuje się też PRZED następną kwotą — inaczej jednostka
# sąsiada („materac od 120 zł za stronę") liczyła się poprzedniej cenie.
# Kwota: także z groszami („8,50 zł") i jednocyfrowa („2 zł" za bułkę) —
# zamknięty zakres 2–5 cyfr gubił ceny piekarni i drobnych usług.
LICZBA = r"\d{1,5}(?:[,.]\d{1,2})?"
KWOTA = re.compile(
    r"\b((?:od|do)\s+)?(" + LICZBA + r")\s*zł(?=((?:(?!" + LICZBA + r"\s*zł)[^.;\n]){0,32}))",
    re.IGNORECASE,
)
# Jednostka ceny to MIARA (strona, osoba, godzina, kg, m², doba…), nie
# przedmiot sprzedaży: „od 150 zł za kanapę" mówi to samo co „kanapa od
# 150 zł", więc „za kanapę" jednostką nie jest — otwarte „za <cokolwiek>"
# dawało fałszywe alarmy. Lista miar celowo przekrojowa (usługi, gastronomia,
# noclegi, korepetycje), plus zapis ukośnikiem („45 zł/kg", „80 zł/h").
JEDNOSTKA = re.compile(
    r"(?:\bza\s+(?:\d+\s+)?(?:jedn|stron|sztuk|szt\b|par[eęy]\b|osob|godzin|godz\b|"
    r"minut|metr|m2|m²|mb\b|kilogram|kg\b|gram|litr|porcj|dzie[nń]|dob[eęy]\b|"
    r"noc\b|tydzie[nń]|tygodn|miesi[aą]c|kilometr|km\b|punkt)"
    r"|/\s*(?:szt|os|h|godz|kg|g|m2|m²|mb|km|dzie[nń]|dob[eęy]|noc|str)\b)",
    re.IGNORECASE,
)
# Zapisy ceny, których skrypt nie porównuje — mówimy o tym wprost.
KWOTA_OBCA = re.compile(r"\d[\d,.]*\s*(?:PLN|złotych|złote|złoty)\b", re.IGNORECASE)
ABSOLUTY = [
    ("kazdemu", "absolut „każdemu” — czy fakt w firma.md jest bezwarunkowy?"),
    ("kazdego klienta", "absolut „każdego klienta” — sprawdź pokrycie"),
    ("wszystkim klientom", "absolut „wszystkim” — sprawdź pokrycie"),
    ("zawsze ", "„zawsze” — czy źródło nie mówi „zwykle”?"),
    ("nigdy nie ", "„nigdy” — sprawdź, czy źródło jest tak kategoryczne"),
    ("przy pierwszej rozmowie", "obietnica, kiedy padnie cena — sprawdź pokrycie"),
    ("natychmiast", "obietnica czasu — sprawdź pokrycie"),
    ("niezwlocznie", "obietnica czasu — sprawdź pokrycie"),
    ("gwarantuj", "gwarancja — wolno tylko z pokryciem w firma.md"),
]
# Oświadczenia o obróbce zdjęć — klasa, która wracała w trzech próbach
# z rzędu („bez poprawiania w komputerze", „nie poprawiam plam", „bez
# poprawek"): tekst wyrzeka się czegoś, co styl.md może DOPUSZCZAĆ
# w kroku grafik (wyrównanie ekspozycji, kadr). Reguła w SKILL.md nie
# wystarczyła, więc pilnuje tego skrypt.
# „Retusz" celowo poza listą: styl.md sam zakazuje retuszu plam, więc
# „plam nie retuszuję" jest formą bezpieczną — tę skrypt poleca.
OBROBKA = re.compile(
    r"bez poprawek|bez poprawiania|bez obrobki|nie poprawiam|niczego nie poprawia|"
    r"nie obrabiam|w komputerze|bez filtr|bez fotoszop|bez photoshop"
)


def sprawdz_spojnosc_cen(raport: Raport, tresc: str) -> None:
    """Ta sama kwota raz z jednostką, raz bez, to zmiana znaczenia.

    „120 zł za jedną stronę" i „materac od 120 zł" to dla klienta dwie
    różne obietnice — kwalifikator jest częścią faktu, nie ozdobnikiem.
    """
    obce = sorted({o.strip() for o in KWOTA_OBCA.findall(tresc)})
    if obce:
        raport.ostrzez(
            "Ceny zapisane jako " + ", ".join(f"„{o}”" for o in obce) + " — NIE "
            "sprawdzam ich spójności; skrypt porównuje tylko zapis „X zł”. Ujednolić?"
        )
    konteksty: dict[str, list[tuple[str, str]]] = {}
    for prefiks, kwota, ogon in KWOTA.findall(tresc):
        konteksty.setdefault(kwota, []).append((prefiks.strip().lower(), ogon))
    # Ta sama kwota w kilku miejscach może być JEDNYM faktem (cena kanapy
    # w cenniku, skrócie i opisie do Google) albo DWIEMA różnymi pozycjami
    # (strzyżenie 50 zł, pasemka od 50 zł za pasmo). Skrypt tego nie
    # rozróżni — dlatego komunikaty każą to rozstrzygnąć, nie zgadują.
    dwie_pozycje = (
        " Jeśli to dwie różne pozycje o tej samej kwocie, odrzuć ten alarm "
        "jednym zdaniem."
    )
    for kwota, wystapienia in konteksty.items():
        if len(wystapienia) < 2:
            continue
        ogony = [o for _, o in wystapienia]
        z_jednostka = [o for o in ogony if JEDNOSTKA.search(o)]
        if z_jednostka and len(z_jednostka) != len(ogony):
            raport.blad(
                f"Kwota {kwota} zł raz ma jednostkę (np. „{z_jednostka[0].strip()}”), "
                "a raz nie — kwalifikator ceny jest częścią faktu i musi wracać "
                "wszędzie, także w opisie dla wyszukiwarki." + dwie_pozycje
            )
        # „do" (koniec zakresu) nie wchodzi do porównania — liczy się tylko
        # rozjazd między „od X zł" a gołym „X zł".
        bez_zakresu = [p for p, _ in wystapienia if p != "do"]
        z_od = [p for p in bez_zakresu if p == "od"]
        if z_od and len(z_od) != len(bez_zakresu):
            raport.blad(
                f"Kwota {kwota} zł raz występuje z „od”, a raz bez — zgubione "
                "„od” zamienia widełki w cenę ostateczną; kwalifikator musi "
                "wracać we wszystkich wystąpieniach." + dwie_pozycje
            )


# „od razu" bywa faktem („mówię o tym od razu przy wycenie" — tak mówi
# właściciel), ale w parze z czasownikiem odpowiedzi staje się obietnicą
# tempa. Czasownik stoi PO „od razu" („od razu podam cenę") albo PRZED
# („cenę dostaniesz od razu") — łapiemy oba szyki.
TEMPO = re.compile(
    r"od razu\s+(dostan\w*|dostac|podam|podaj\w*|powiem?\w*|dowie\w*|dam\b|damy\b|"
    r"odpisz\w*|oddzwon\w*|odezw\w*|przedstaw\w*|przesl\w*|napisz\w*|"
    r"wycen\w*|z cen\w*|otrzym\w*|wysl\w*)"
)
TEMPO_ODWROTNE = re.compile(
    r"\b(dostan|otrzym|dowie|odpisz|oddzwon|odezw|wysl|przesl|podam|powiem|wyceni)\w*"
    r"[^.!?…\n]{0,30}?\bod razu\b"
)


def sprawdz_absoluty(raport: Raport, tresc: str) -> None:
    niski = bez_ogonkow(tresc)
    for stem, opis in ABSOLUTY:
        if stem in niski:
            raport.ostrzez(f"{opis} — trafienie na „{stem.strip()}”.")
    for dopasowanie in set(TEMPO.findall(niski)):
        raport.ostrzez(
            f"„od razu {dopasowanie}…” — obietnica tempa odpowiedzi; sprawdź, "
            "czy firma.md zna taki termin."
        )
    for dopasowanie in set(TEMPO_ODWROTNE.findall(niski)):
        raport.ostrzez(
            f"„{dopasowanie}… od razu” — obietnica tempa odpowiedzi; sprawdź, "
            "czy firma.md zna taki termin."
        )
    for dopasowanie in sorted(set(OBROBKA.findall(niski))):
        raport.ostrzez(
            f"„{dopasowanie}” — oświadczenie o obróbce zdjęć. Sprawdź w styl.md "
            "(„## Zdjęcia”), co krok grafik ma prawo zrobić (np. wyrównać "
            "ekspozycję, skadrować) — zdanie nie może się wyrzekać tego, co "
            "styl.md dopuszcza. Bezpieczna forma to zwykle „plam nie retuszuję”."
        )


def sprawdz_frazesy(raport: Raport, tresc: str) -> None:
    niski = bez_ogonkow(tresc)
    for stem, opis in FRAZESY:
        if stem in niski:
            raport.ostrzez(f"{opis} — trafienie na „{stem}”.")


# ── Modalność obietnic i fakty cennika wobec firma.md (czwarta ścieżka) ──
# Powód istnienia (próba z 19.08.2026): ostrożne „jak pamiętam — SMS
# z przypomnieniem" stało się na stronie gwarancją „dostaniesz SMS",
# a „dopłata do hybrydy" rozrosła się do „dopłaty do stylizacji".
# Mechanika celowo prosta — dopasowanie rdzeni słów, nie rozumienie
# zdań: BŁĄD pada tylko tam, gdzie rozjazd jest mechanicznie
# jednoznaczny; resztę zgłaszają ostrzeżenia do samodzielnej oceny.

NIEPEWNOSC = [
    "jak pamietam", "o ile pamietam", "o ile dobrze pamietam",
    "nie pamietam", "chyba", "do potwierdzenia",
    "nie jestem pewien", "nie jestem pewna", "musze sprawdzic",
]
GWARANCJA = re.compile(
    r"\b(dostanie(?:sz|cie)?|dostana|otrzyma(?:sz|cie|ja)?|gwarantuj\w*|"
    r"na pewno|z pewnoscia|zawsze)\b"
)
# Słowa funkcyjne i generyczne cennika — bez nich każde dwa zdania
# o cenach wyglądałyby na pokrewne (fałszywe dopasowania kontekstu).
STOP_KONTEKSTU = {
    "ktory", "ktora", "ktore", "ktorych", "ktorym",
    "tego", "temu", "taki", "taka", "takie",
    "jest", "byla", "bylo", "beda", "bedzie",
    "przed", "przez", "obok", "oraz", "albo", "tylko", "takze",
    "jeszcze", "jesli", "kiedy", "gdzie", "ciagu", "mnie",
    "zwykle", "najczesciej", "czasem", "okolo", "orientacyjnie",
    "jeden", "jedna", "jedno", "jedne", "jednej", "jednym",
    "cena", "ceny", "cene", "cenie", "kwota", "kwoty", "kwote",
    "koszt", "kosztuje", "pozycja", "pozycje",
    "doplata", "doplaty", "doplate", "doplat",
    "zloty", "zlote", "zlotych",
}
KWOTA_PROSTA = re.compile(r"(?<![\d,.])(" + LICZBA + r")\s*zł", re.IGNORECASE)
ZAKRES_KWOT = re.compile(
    r"(?<![\d,.])(" + LICZBA + r")\s*[–—-]\s*(" + LICZBA + r")\s*zł",
    re.IGNORECASE,
)
# Cel dopłaty: słowa po „dopłata do/za …", zanim zacznie się kwota albo
# kwalifikator („od", „zwykle") — to on niesie ZAKRES dopłaty.
CEL_DOPLATY = re.compile(
    r"doplat\w*\s+(?:do|za)\s+"
    r"((?:(?!od\b|zwykle\b|najczesciej\b|okolo\b)[a-z]+\s*){1,3})"
)


def jednostki_tekstu(tekst: str) -> list[str]:
    """Skleja zawinięte linie w jednostki: pole listy, akapit, wiersz tabeli.

    Tekst w plikach umów jest zawijany, więc jedno zdanie potrafi zająć
    trzy linie; wiersz tabeli staje się jedną jednostką (komórki
    rozdzielone spacją), bo fakty cennika w firma.md żyją też w tabelach.
    Etykietę pola („treść:", „pozycja 1:") zdejmujemy — to nie treść.
    """
    wynik: list[str] = []
    for linia in tekst.splitlines():
        czysta = linia.strip()
        if not czysta or czysta.startswith("#"):
            wynik.append("")
            continue
        if czysta.startswith("|"):
            komorki = [k.strip() for k in czysta.strip("|").split("|")]
            if not komorki or set(komorki[0]) <= set("-: "):
                wynik.append("")
                continue
            wynik.append(" ".join(komorki))
            continue
        if POLE.match(linia) or re.match(r"^\s*(?:[-*]|\d+[.)])\s+", linia):
            wynik.append(ETYKIETA.sub("", czysta.lstrip("-*0123456789.) \t")))
        elif wynik and wynik[-1]:
            wynik[-1] += " " + czysta
        else:
            wynik.append(czysta)
    return [w for w in wynik if w]


def zdania_z_tekstu(tekst: str) -> list[str]:
    wynik: list[str] = []
    for jednostka in jednostki_tekstu(tekst):
        wynik.extend(z.strip() for z in ZDANIE.findall(jednostka))
        ogon = ZDANIE.sub("", jednostka).strip()
        if ogon:
            wynik.append(ogon)
    return wynik


def slowa_znaczace(zdanie: str) -> set[str]:
    """Rdzenie słów niosących treść: 5 pierwszych znaków po normalizacji.

    Pięć znaków skleja polską odmianę (kanapa/kanapę → „kanap",
    hybrydy/hybrydowy → „hybry"); słowa funkcyjne, generyczne słowa
    cennika i gołe liczby odpadają.
    """
    wynik: set[str] = set()
    for slowo in re.findall(r"[a-z0-9]{4,}", bez_ogonkow(zdanie)):
        if slowo in STOP_KONTEKSTU or slowo.isdigit():
            continue
        wynik.add(slowo[:5])
    return wynik


def sprawdz_modalnosc(raport: Raport, tresc: str, firma: str) -> None:
    """Niepewne twierdzenie firma.md nie może w tresc.md stać się gwarancją.

    Parujemy zdania po wspólnych rdzeniach słów (≥ 2), więc łapiemy tylko
    gwarancje o TYM SAMYM fakcie — gwarancję bez niepewnego odpowiednika
    zgłaszają już ostrzeżenia z listy ABSOLUTY.
    """
    niepewne: list[tuple[str, str, set[str]]] = []
    for zdanie in zdania_z_tekstu(firma):
        niski = bez_ogonkow(zdanie)
        marker = next((m for m in NIEPEWNOSC if m in niski), None)
        if marker:
            niepewne.append((marker, zdanie, slowa_znaczace(zdanie)))
    if not niepewne:
        return
    zgloszone: set[str] = set()
    for zdanie in zdania_z_tekstu(tresc):
        dopasowanie = GWARANCJA.search(bez_ogonkow(zdanie))
        if not dopasowanie:
            continue
        tokeny = slowa_znaczace(zdanie)
        for marker, zrodlo, tokeny_zrodla in niepewne:
            if len(tokeny & tokeny_zrodla) >= 2 and zdanie[:60] not in zgloszone:
                zgloszone.add(zdanie[:60])
                raport.blad(
                    f"Modalność wzmocniona: „{zdanie[:70]}…” brzmi jak gwarancja "
                    f"(„{dopasowanie.group(0)}”), a pokrewne twierdzenie w firma.md "
                    f"jest niepewne („{marker}”: „{zrodlo[:70]}…”). Obietnica nie "
                    "może być mocniejsza niż źródło — złagodź zdanie albo potwierdź "
                    "fakt z kursantem."
                )
                break


def kwoty_ze_zdania(zdanie: str) -> dict[float, str]:
    """{wartość kanoniczna: zapis} dla kwot „X zł” i zakresów „X–Y zł”."""
    kanony: dict[float, str] = {}
    for zapis in KWOTA_PROSTA.findall(zdanie):
        kanony[float(zapis.replace(",", "."))] = zapis
    for poczatek, koniec in ZAKRES_KWOT.findall(zdanie):
        kanony[float(poczatek.replace(",", "."))] = poczatek
        kanony[float(koniec.replace(",", "."))] = koniec
    return kanony


def cel_doplaty(zdanie: str) -> tuple[set[str], str]:
    """(rdzenie celu dopłaty, dosłowny zapis) albo (set(), \"\")."""
    dopasowanie = CEL_DOPLATY.search(bez_ogonkow(zdanie))
    if not dopasowanie:
        return set(), ""
    zapis = dopasowanie.group(1).strip()
    rdzenie = {
        s[:5] for s in zapis.split()
        if len(s) >= 4 and s not in STOP_KONTEKSTU
    }
    return rdzenie, zapis


def sprawdz_fakty_cennika(raport: Raport, tresc: str, firma: str) -> None:
    """Kwoty w tresc.md muszą istnieć w firma.md w kontekście tej samej usługi.

    Trzy poziomy: kwota nieobecna w firma.md = BŁĄD (ceny pochodzą
    wyłącznie z faktów); kwota obecna, ale bez wspólnego słowa kontekstu
    = OSTRZEŻENIE (heurystyka — może to inna pozycja o tej samej kwocie);
    rozszerzony cel dopłaty („do hybrydy" → „do stylizacji") = BŁĄD,
    bo zakres dopłaty jest częścią faktu.
    """
    firma_konteksty: dict[float, set[str]] = {}
    firma_cele: dict[float, set[str]] = {}
    firma_cele_zapis: dict[float, str] = {}
    for zdanie in zdania_z_tekstu(firma):
        kanony = kwoty_ze_zdania(zdanie)
        if not kanony:
            continue
        tokeny = slowa_znaczace(zdanie)
        cel, zapis_celu = cel_doplaty(zdanie)
        for kanon in kanony:
            firma_konteksty.setdefault(kanon, set()).update(tokeny)
            if cel:
                firma_cele.setdefault(kanon, set()).update(cel)
                firma_cele_zapis.setdefault(kanon, zapis_celu)
    zgloszone: set = set()
    for zdanie in zdania_z_tekstu(tresc):
        if "przyklad w polu" in bez_ogonkow(zdanie):
            continue
        kanony = kwoty_ze_zdania(zdanie)
        if not kanony:
            continue
        tokeny = slowa_znaczace(zdanie)
        cel, zapis_celu = cel_doplaty(zdanie)
        for kanon, zapis in kanony.items():
            if kanon not in firma_konteksty:
                if ("brak", kanon) not in zgloszone:
                    zgloszone.add(("brak", kanon))
                    raport.blad(
                        f"Kwota {zapis} zł z tresc.md nie występuje w firma.md — "
                        "ceny pochodzą wyłącznie z faktów; nowy fakt zapisz "
                        "najpierw do firma.md (wg zasad wywiadu)."
                    )
                continue
            znane = firma_konteksty[kanon]
            if tokeny and znane and not (tokeny & znane) \
                    and ("kontekst", kanon) not in zgloszone:
                zgloszone.add(("kontekst", kanon))
                raport.ostrzez(
                    f"Kwota {zapis} zł stoi w tresc.md w innym kontekście usługi "
                    f"niż w firma.md („{zdanie[:60]}…”) — jeśli to ta sama pozycja "
                    "cennika, odrzuć alarm jednym zdaniem; jeśli nie, popraw."
                )
            if not cel:
                continue
            cele_zrodla = firma_cele.get(kanon, set())
            klucz = ("doplata", kanon, tuple(sorted(cel)))
            if cele_zrodla and not (cel & cele_zrodla) and klucz not in zgloszone:
                zgloszone.add(klucz)
                raport.blad(
                    f"Zakres dopłaty rozszerzony przy kwocie {zapis} zł: tresc.md "
                    f"wiąże dopłatę z „{zapis_celu}”, a firma.md z "
                    f"„{firma_cele_zapis.get(kanon, '')}” — zakres dopłaty jest "
                    "częścią faktu; nie wolno go poszerzać."
                )
            elif not cele_zrodla and ("cel-bez-zrodla", kanon) not in zgloszone:
                zgloszone.add(("cel-bez-zrodla", kanon))
                raport.ostrzez(
                    f"tresc.md wiąże kwotę {zapis} zł z dopłatą („{zdanie[:60]}…”), "
                    "a firma.md nie zapisuje zakresu tej dopłaty — potwierdź zakres, "
                    "zanim trafi na stronę."
                )


def main() -> int:
    if len(sys.argv) not in (4, 5):
        print(__doc__)
        return 2
    tresc = czytaj(sys.argv[1])
    styl = czytaj(sys.argv[2])
    raport = Raport()
    # Ewidencja zdjęć bywa nieobecna (firma bez materiałów) — to nie
    # awaria skryptu, tylko sygnał, że kontroli zgód nie będzie.
    if Path(sys.argv[3]).is_file():
        opisy = czytaj(sys.argv[3])
    else:
        opisy = ""
        raport.ostrzez(
            f"Brak ewidencji zdjęć ({sys.argv[3]}) — NIE sprawdzam zgód ani "
            "statusów materiałów. Poprawne tylko wtedy, gdy firma nie ma zdjęć."
        )
    # Źródło faktów: bez niego kontrola modalności i cennika nie działa —
    # milczenie byłoby gorsze, więc mówimy o tym wprost.
    firma = ""
    if len(sys.argv) == 5:
        if Path(sys.argv[4]).is_file():
            firma = czytaj(sys.argv[4])
        else:
            raport.ostrzez(
                f"Brak pliku firma.md ({sys.argv[4]}) — NIE sprawdzam modalności "
                "obietnic ani pokrycia cen w źródle faktów. Popraw ścieżkę "
                "wywołania."
            )
    else:
        raport.ostrzez(
            "Wywołanie bez czwartej ścieżki (docs/firma.md) — NIE sprawdzam "
            "modalności obietnic ani pokrycia cen w źródle faktów."
        )

    wspolne = sprawdz_teksty_wspolne(raport, tresc)
    sprawdz_duplikaty(raport, tresc)
    sprawdz_sekcje(raport, styl, tresc)
    sprawdz_forme(raport, styl, tresc)
    sprawdz_mikrotresci(raport, tresc, opisy)
    sprawdz_alt_vs_podpis(raport, tresc)
    sprawdz_wyszukiwarke(raport, tresc, wspolne)
    sprawdz_zdjecia(raport, styl, tresc, opisy)
    sprawdz_dane_kontaktowe(raport, tresc, wspolne)
    sprawdz_typografie(raport, tresc)
    sprawdz_pauzy(raport, tresc)
    sprawdz_powtorzenia(raport, tresc)
    sprawdz_refren_glownej(raport, tresc, wspolne)
    sprawdz_spojnosc_cen(raport, tresc)
    sprawdz_absoluty(raport, tresc)
    sprawdz_frazesy(raport, tresc)
    if firma:
        sprawdz_modalnosc(raport, tresc, firma)
        sprawdz_fakty_cennika(raport, tresc, firma)
    return raport.wypisz()


if __name__ == "__main__":
    sys.exit(main())
