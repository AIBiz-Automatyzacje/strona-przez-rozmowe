#!/usr/bin/env python3
"""Deterministyczny kontrast WCAG 2.x — nigdy nie licz kontrastu z głowy.

Użycie:
  python3 kontrast.py "#f5f0ea" "#1c1917" ["#e8a13d" "#1c1917" ...]

Argumenty idą parami: kolor pierwszego planu, kolor tła.
Progi: tekst ≥ 4,5:1 (WCAG 1.4.3), elementy interfejsu ≥ 3:1 (WCAG 1.4.11).
"""
import sys


def luminancja(hexcolor: str) -> float:
    h = hexcolor.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        raise ValueError(f"Niepoprawny kolor: {hexcolor!r} (oczekiwano #rrggbb)")
    r, g, b = (int(h[i : i + 2], 16) / 255 for i in (0, 2, 4))

    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def kontrast(a: str, b: str) -> float:
    la, lb = luminancja(a), luminancja(b)
    if la < lb:
        la, lb = lb, la
    return (la + 0.05) / (lb + 0.05)


def main(argv: list[str]) -> int:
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
