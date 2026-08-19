#!/usr/bin/env python3
"""Deterministyczny kontrast WCAG 2.x — nigdy nie licz kontrastu z głowy.

Tryb par (szybkie sprawdzenie pojedynczych zestawień):
  python3 kontrast.py "#f5f0ea" "#1c1917" ["#e8a13d" "#1c1917" ...]

Argumenty idą parami: kolor pierwszego planu, kolor tła.

Tryb pełnej macierzy (komplet wyników do docs/styl.md):
  python3 kontrast.py --macierz tokeny.txt

Plik tokenów: jedna linia = rodzaj, nazwa, kolor (puste linie i linie
zaczynające się od # są pomijane). Rodzaje: tlo, tekst, stan, fokus.

  tlo    strona         #faf7f2
  tlo    sekcja-ciemna  #2c372e
  tekst  glowny         #2c372e
  stan   najechanie     #8f3d5c
  fokus  obrys-fokusa   #a84d6f

Macierz liczy WSZYSTKO naraz: każdy token `tekst`, `stan` i `fokus` na
KAŻDYM tle `tlo`. Nagłówek wyniku zawiera datę i hash tokenów — zmiana
dowolnego tokenu zmienia hash, więc wynik ze starym hashem jest
nieaktualny i trzeba go wymienić w komplecie (nigdy nie doliczaj
pojedynczej pary do starych wyników).

Progi: tekst ≥ 4,5:1 (WCAG 1.4.3), elementy interfejsu ≥ 3:1
(WCAG 1.4.11). Pary tekst/stan są raportowane informacyjnie (wiążą tam,
gdzie projekt faktycznie ich używa). Fokus jest sprawdzany TWARDO:
każde tło musi mieć co najmniej jeden token `fokus` o kontraście
≥ 3,0:1 — inaczej skrypt kończy się BŁĘDEM (kod wyjścia 1). Ciemna
sekcja wymaga w praktyce osobnego, jasnego tokenu fokusa.
"""
import datetime
import hashlib
import sys

RODZAJE = ("tlo", "tekst", "stan", "fokus")
PROGI = {"tekst": 4.5, "stan": 3.0, "fokus": 3.0}


def normalizuj(hexcolor: str) -> str:
    h = hexcolor.strip().lstrip("#").lower()
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6 or any(c not in "0123456789abcdef" for c in h):
        raise ValueError(f"Niepoprawny kolor: {hexcolor!r} (oczekiwano #rrggbb)")
    return "#" + h


def luminancja(hexcolor: str) -> float:
    h = normalizuj(hexcolor).lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) / 255 for i in (0, 2, 4))

    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def kontrast(a: str, b: str) -> float:
    la, lb = luminancja(a), luminancja(b)
    if la < lb:
        la, lb = lb, la
    return (la + 0.05) / (lb + 0.05)


def wczytaj_tokeny(sciezka: str) -> list[tuple[str, str, str]]:
    if sciezka == "-":
        linie = sys.stdin.read().splitlines()
    else:
        with open(sciezka, encoding="utf-8") as f:
            linie = f.read().splitlines()
    tokeny: list[tuple[str, str, str]] = []
    for nr, surowa in enumerate(linie, 1):
        linia = surowa.strip()
        if not linia or linia.startswith("#"):
            continue
        czesci = linia.split()
        if len(czesci) != 3:
            raise ValueError(
                f"linia {nr}: oczekiwano 'rodzaj nazwa #kolor', jest: {surowa!r}"
            )
        rodzaj, nazwa, kolor = czesci
        if rodzaj not in RODZAJE:
            raise ValueError(
                f"linia {nr}: nieznany rodzaj {rodzaj!r} (dozwolone: {', '.join(RODZAJE)})"
            )
        tokeny.append((rodzaj, nazwa, normalizuj(kolor)))
    return tokeny


def odmiana(n: int, jeden: str, kilka: str, wiele: str) -> str:
    if n == 1:
        return jeden
    if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14):
        return kilka
    return wiele


def hash_tokenow(tokeny: list[tuple[str, str, str]]) -> str:
    """Hash niezależny od kolejności linii: liczy się zestaw tokenów."""
    material = "\n".join(sorted(f"{r} {n} {k}" for r, n, k in tokeny))
    return hashlib.sha256(material.encode("utf-8")).hexdigest()[:12]


def macierz(sciezka: str) -> int:
    try:
        tokeny = wczytaj_tokeny(sciezka)
    except (OSError, ValueError) as e:
        print(f"BŁĄD wejścia: {e}")
        return 2
    tla = [(n, k) for r, n, k in tokeny if r == "tlo"]
    plany = [(r, n, k) for r, n, k in tokeny if r != "tlo"]
    if not tla or not plany:
        print("BŁĄD wejścia: macierz wymaga co najmniej jednego tokenu 'tlo' "
              "i jednego tokenu 'tekst'/'stan'/'fokus'.")
        return 2

    dzis = datetime.date.today().isoformat()
    fokusy = [(n, k) for r, n, k in plany if r == "fokus"]
    print(f"Macierz kontrastów — data {dzis}, hash tokenów {hash_tokenow(tokeny)}")
    print(f"Tokeny: {len(tla)} {odmiana(len(tla), 'tło', 'tła', 'teł')}, "
          f"{len(plany)} {odmiana(len(plany), 'kolor', 'kolory', 'kolorów')} "
          f"pierwszego planu "
          f"(tekst {sum(1 for r, _, _ in plany if r == 'tekst')}, "
          f"stan {sum(1 for r, _, _ in plany if r == 'stan')}, "
          f"fokus {len(fokusy)}).")
    print("Zmiana dowolnego tokenu zmienia hash: wynik ze starym hashem jest "
          "nieaktualny — przelicz i wymień komplet.")
    print()
    for r, n, k in plany:
        prog = PROGI[r]
        prog_txt = "4,5" if prog == 4.5 else "3,0"
        for tn, tk in tla:
            w = kontrast(k, tk)
            ok = "TAK" if w >= prog else "NIE"
            print(f"{r} {n} {k} na tlo {tn} {tk}: {w:.2f}:1 | próg >={prog_txt}: {ok}")

    bledy: list[str] = []
    print()
    print("Kontrola fokusa (WCAG 1.4.11 — każde tło musi mieć token fokusa >=3,0:1):")
    if not fokusy:
        bledy.append("brak tokenu rodzaju 'fokus' — każde tło strony musi mieć "
                     "widoczny obrys fokusa (WCAG 1.4.11)")
    else:
        for tn, tk in tla:
            wyniki = [(fn, fk, kontrast(fk, tk)) for fn, fk in fokusy]
            fn, fk, w = max(wyniki, key=lambda x: x[2])
            if w >= 3.0:
                print(f"tlo {tn} {tk}: OK (fokus {fn} {fk} = {w:.2f}:1)")
            else:
                bledy.append(
                    f"tlo {tn} {tk}: żaden token fokusa nie osiąga 3,0:1 "
                    f"(najlepszy: {fn} {fk} = {w:.2f}:1) — to tło wymaga "
                    f"osobnego tokenu fokusa (ciemne tło → jasny token)"
                )
    if bledy:
        for b in bledy:
            print(f"BŁĄD: {b}")
        print(f"Wynik: BŁĄD ({len(bledy)})")
        return 1
    print("Wynik: OK — każde tło ma token fokusa >=3,0:1.")
    return 0


def main(argv: list[str]) -> int:
    if argv and argv[0] == "--macierz":
        if len(argv) != 2:
            print(__doc__)
            return 2
        return macierz(argv[1])
    if len(argv) < 2 or len(argv) % 2 != 0:
        print(__doc__)
        return 2
    for i in range(0, len(argv), 2):
        fg, bg = argv[i], argv[i + 1]
        k = kontrast(fg, bg)
        tekst = "TAK" if k >= 4.5 else "NIE"
        ui = "TAK" if k >= 3.0 else "NIE"
        print(f"{fg} na {bg}: {k:.2f}:1 | tekst >=4,5: {tekst} | UI >=3,0: {ui}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
