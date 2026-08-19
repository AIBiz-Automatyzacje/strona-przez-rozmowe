#!/usr/bin/env python3
"""Składa `strona/wyslij.php` = nagłówek + blok $DANE (JSON z tresc.md/styl.md)
+ ZAMROŻONY korpus (`wyslij.php.korpus`). Weryfikuje: nazwy pól bez spacji
i diakrytyków, komplet tekstów, JSON kodowany bezpiecznie (heredoc nowdoc —
cudzysłowy w tekstach nie psują składni PHP).

Użycie:
  generuj-wyslij.py dane.json strona/wyslij.php
  generuj-wyslij.py - strona/wyslij.php <<'DANE'      # JSON ze standardowego wejścia
  { ... }                                              # (bez pliku tymczasowego w projekcie)
  DANE
  generuj-wyslij.py --sprawdz strona/wyslij.php      # hash korpusu == kopia w skillu?
"""
import sys, json, re, hashlib, pathlib

TU = pathlib.Path(__file__).resolve().parent
KORPUS = TU / "wyslij.php.korpus"
MARKER = "// ===== KORPUS wyslij.php"
WYMAGANE_TEKSTY = ("wyslano", "blad", "405", "tytul_wyslano", "tytul_blad", "powrot")


def hash_korpusu(tekst: str) -> str:
    i = tekst.index(MARKER)
    return hashlib.sha256(tekst[i:].encode("utf-8")).hexdigest()


def zloz(dane: dict) -> str:
    for p in dane["pola"]:
        if not re.fullmatch(r"[a-z][a-z0-9_]*", p["nazwa"]):
            raise SystemExit(f"pole {p['nazwa']!r}: nazwa musi być ASCII bez spacji (PHP zamienia spacje na _)")
        if p.get("typ", "text") not in ("text", "tel", "email", "textarea", "file"):
            raise SystemExit(f"pole {p['nazwa']!r}: nieznany typ")
    for k in WYMAGANE_TEKSTY:
        if not str(dane.get("teksty", {}).get(k, "")).strip():
            raise SystemExit(f"brak tekstu {k!r} w danych")
    js = json.dumps(dane, ensure_ascii=False, indent=2)
    if "\nJSON\n" in js or js.rstrip().endswith("JSON"):
        raise SystemExit("dane zawierają linię 'JSON' — kolizja z nowdoc")
    naglowek = (
        "<?php\n"
        "declare(strict_types=1);\n"
        "// ===== BLOK DANYCH — generowany przez krok budowy z tresc.md/styl.md =====\n"
        "// Teksty i pola są dosłownie z docs/tresc.md (klucze tresc:kontakt.html#formularz.*)\n"
        "// i z zamkniętego inwentarza tekstów interfejsu (ui:php-*). Zmiany — w tresc.md,\n"
        "// potem „zbuduj ponownie”; nie edytuj tu ręcznie.\n"
        "$DANE = json_decode(<<<'JSON'\n"
        f"{js}\n"
        "JSON, true, 512, JSON_THROW_ON_ERROR);\n\n"
    )
    return naglowek + KORPUS.read_text(encoding="utf-8")


def main(argv):
    if argv[:1] == ["--sprawdz"]:
        plik = pathlib.Path(argv[1]).read_text(encoding="utf-8")
        h1, h2 = hash_korpusu(plik), hash_korpusu(KORPUS.read_text(encoding="utf-8"))
        print("korpus:", "ZGODNY" if h1 == h2 else "RÓŻNY", h1[:16], h2[:16])
        return 0 if h1 == h2 else 1
    dane = json.loads(sys.stdin.read() if argv[0] == "-" else pathlib.Path(argv[0]).read_text(encoding="utf-8"))
    wynik = zloz(dane)
    cel = pathlib.Path(argv[1])
    tmp = cel.with_suffix(cel.suffix + ".tmp")
    tmp.write_text(wynik, encoding="utf-8")
    tmp.replace(cel)
    print(f"zapisano {cel} ({len(wynik.encode())} B), korpus {hash_korpusu(wynik)[:16]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
