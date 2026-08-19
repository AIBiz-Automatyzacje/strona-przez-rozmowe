#!/usr/bin/env python3
"""Parser schematu `docs/tresc.md` → kanoniczne segmenty semantyczne.

Sonda 17.08.2026 (po review projektu budowy, uwaga 2). Każdy segment ma
klucz pochodzenia, którym budowa oznacza HTML (`data-zrodlo`), a lint
porównuje `textContent` kontenera z tekstem segmentu.

Klucze:
  wspolne:<pole>                                  (## Teksty wspólne)
  tresc:<podstrona>#wyszukiwarka.tytul|.opis
  tresc:<podstrona>#<id>.naglowek
  tresc:<podstrona>#<id>.akapit.<n>               (akapit „treść:")
  tresc:<podstrona>#<id>.lista.<n>                (element listy w „treść:")
  tresc:<podstrona>#<id>.przycisk.<n>             (tekst przycisku; cel osobno)
  tresc:<podstrona>#<id>.fakt.<n>                 (pasek krótkich faktów)
  tresc:<podstrona>#<id>.<wariant>.naglowek|akapit.<n>|lista.<n>   (podstawowy|docelowy)
  tresc:<podstrona>#formularz.wstep|.pole.<nazwa>.etykieta|.pole.<nazwa>.przyklad|.wyslij|.stan.wyslano|.stan.blad
  zdjecia:<plik>.alt | zdjecia:<plik>.podpis
Wartości specjalne: `—` (brak) i `""` (celowo pusty alt) → tekst pusty, flaga.

Normalizacja tekstu (ta sama po stronie HTML): zdjęcie składni Markdown
(`**`, znaczniki list), NFC, encje HTML → znaki, zwinięcie białych znaków.
Interpunkcja i cudzysłowy typograficzne nietknięte.
"""
import re, sys, json, unicodedata, html

POLA_PROSTE = ("nagłówek", "wstęp", "warunek", "tytuł", "opis", "forma",
               "zastrzeżenie", "oznaczenie wymagane", "nota prywatności")
# „forma" to kontrakt z styl.md, nie tekst na stronie — jak „warunek".
POLA_NIEWYSWIETLANE = ("warunek", "forma")
MARKER = re.compile(r"^\s*(?:[-*]|\d+[.)])\s+")


def norm(t: str) -> str:
    t = html.unescape(unicodedata.normalize("NFC", t))
    t = re.sub(r"\*\*(.+?)\*\*", r"\1", t, flags=re.S)
    t = re.sub(r"(?<!\*)\*(?!\*)(.+?)\*(?!\*)", r"\1", t, flags=re.S)
    return re.sub(r"\s+", " ", t).strip()


def podziel_tresc(linie):
    """Wartość pola `treść:` → lista (rodzaj, tekst): akapit | lista."""
    bloki, blok = [], []
    for l in linie:
        if l.strip():
            blok.append(l)
        elif blok:
            bloki.append(blok); blok = []
    if blok:
        bloki.append(blok)
    wynik = []
    for b in bloki:
        if any(MARKER.match(l) for l in b):
            # lista: pierwsza linia bloku jest elementem nawet bez markera
            # (skill teksty często „połyka" pierwszy myślnik za „treść:")
            elementy = []
            for i, l in enumerate(b):
                if MARKER.match(l) or i == 0:
                    elementy.append([MARKER.sub("", l, count=1)])
                else:
                    elementy[-1].append(l)
            wynik += [("lista", norm(" ".join(e))) for e in elementy]
        else:
            wynik.append(("akapit", norm(" ".join(b))))
    return wynik


def emituj(seg, klucz, tekst, **flagi):
    t = tekst.strip()
    if t == "—":
        seg.append({"klucz": klucz, "tekst": "", "brak": True, **flagi}); return
    if t == '""':
        seg.append({"klucz": klucz, "tekst": "", "pusty_celowo": True, **flagi}); return
    seg.append({"klucz": klucz, "tekst": norm(t), **flagi})


def emituj_pola(seg, prefiks, pola, ostrzezenia):
    """pola: lista (nazwa, [linie wartości]) w kolejności."""
    liczniki = {}
    for nazwa, linie in pola:
        wartosc = " ".join(l.strip() for l in linie).strip()
        n = nazwa.lower()
        if n in POLA_PROSTE:
            k = {"nagłówek": "naglowek", "wstęp": "wstep", "tytuł": "tytul",
                 "zastrzeżenie": "zastrzezenie", "oznaczenie wymagane": "oznaczenie-wymagane",
                 "nota prywatności": "nota-prywatnosci"}.get(n, n)
            # mikroetykiety zapisuje się w cudzysłowie (jak teksty przycisków),
            # bo bez niego nie widać, gdzie kończy się wartość — cudzysłów jest
            # znacznikiem cytatu, nie częścią napisu na stronie
            if n in ("oznaczenie wymagane",):
                wartosc = wartosc.strip().strip('„”"\u201e\u201d')
            emituj(seg, f"{prefiks}.{k}", wartosc, wyswietlany=(n not in POLA_NIEWYSWIETLANE))
        elif n == "treść":
            for rodzaj, tekst in podziel_tresc(linie):
                liczniki[rodzaj] = liczniki.get(rodzaj, 0) + 1
                seg.append({"klucz": f"{prefiks}.{rodzaj}.{liczniki[rodzaj]}", "tekst": tekst})
        elif n == "przycisk" or n == "przycisk wysyłki":
            m = re.match(r"[„\"“](.+?)[”\"“]\s*(?:→\s*cel:\s*(.+))?$", wartosc)
            if not m:
                ostrzezenia.append(f"{prefiks}: przycisk bez cudzysłowu/celu: {wartosc!r}"); continue
            liczniki["przycisk"] = liczniki.get("przycisk", 0) + 1
            k = f"{prefiks}.wyslij" if n == "przycisk wysyłki" else f"{prefiks}.przycisk.{liczniki['przycisk']}"
            seg.append({"klucz": k, "tekst": norm(m.group(1)), "cel": (m.group(2) or "").strip() or None})
        elif n.startswith("pole "):
            pole = n[5:].strip()
            m = re.match(r"etykieta\s+[„\"“](.+?)[”\"“]\s*(?:\(przykład w polu:\s*(.+?)\))?\s*$", wartosc)
            if not m:
                ostrzezenia.append(f"{prefiks}: pole {pole} w nieznanym zapisie: {wartosc!r}"); continue
            seg.append({"klucz": f"{prefiks}.pole.{pole}.etykieta", "tekst": norm(m.group(1))})
            prz = (m.group(2) or "").strip().strip("„”\"")
            emituj(seg, f"{prefiks}.pole.{pole}.przyklad", prz or "—")
        elif n == "fakt":
            # pasek krótkich faktów (np. w otwarciu) — powtarzalne pole,
            # dołożone 18.08.2026 wieczorem razem z zamówieniem „pasek
            # faktów" w styl.md; każdy fakt to osobny segment
            liczniki["fakt"] = liczniki.get("fakt", 0) + 1
            seg.append({"klucz": f"{prefiks}.fakt.{liczniki['fakt']}", "tekst": norm(wartosc)})
        elif n == "liczba":
            # forma `liczby`: pas konkretów — wartość i jej podpis stoją w jednym
            # wierszu, bo rozdzielone tracą powiązanie przy tłumaczeniu na HTML
            m = re.match(r"(.+?)\s*\|\s*podpis:\s*(.+)$", wartosc)
            if not m:
                ostrzezenia.append(f"{prefiks}: liczba bez podpisu: {wartosc!r}"); continue
            liczniki["liczba"] = liczniki.get("liczba", 0) + 1
            i = liczniki["liczba"]
            seg.append({"klucz": f"{prefiks}.liczba.{i}.wartosc", "tekst": norm(m.group(1))})
            seg.append({"klucz": f"{prefiks}.liczba.{i}.podpis", "tekst": norm(m.group(2))})
        elif n.startswith("pomoc pola "):
            pole = n[len("pomoc pola "):].strip()
            emituj(seg, f"{prefiks}.pole.{pole}.pomoc", wartosc.strip("„”\""))
        elif n.startswith("stan "):
            stan = re.sub(r"[„”\"]", "", n[5:]).strip()
            k = {"wysłano": "wyslano", "błąd": "blad"}.get(stan, stan)
            seg.append({"klucz": f"{prefiks}.stan.{k}", "tekst": norm(wartosc)})
        elif n.startswith("wariant"):
            pass  # obsłużone w parsuj_sekcje
        else:
            ostrzezenia.append(f"{prefiks}: nieznane pole {nazwa!r}")


def zbierz_pola(linie):
    """Linie sekcji → lista (nazwa, [linie wartości]); pole = `- nazwa: wartość`
    na wcięciu 0 (lub 2 dla wariantów)."""
    pola, biezace = [], None
    for l in linie:
        m = re.match(r"^- ([^:]+?):\s?(.*)$", l)
        if m:
            biezace = [m.group(2)]
            pola.append((m.group(1).strip(), biezace))
        elif biezace is not None:
            biezace.append(l)
    return pola


def parsuj_sekcje(seg, prefiks, linie, ostrzezenia):
    # warianty: `- wariant podstawowy (gotowy):` + wcięte pola `  - nagłówek: …`
    zwykle, wariant, wlinie = [], None, []
    warianty = []
    for l in linie:
        m = re.match(r"^- wariant (podstawowy|docelowy)(?: \((gotowy)\))?:\s*(.*)$", l)
        if m:
            if wariant:
                warianty.append((wariant, wlinie))
            wariant, wlinie = {"nazwa": m.group(1), "gotowy": bool(m.group(2)), "reszta": m.group(3)}, []
            continue
        if wariant is not None and (l.startswith("  ") or not l.strip()):
            wlinie.append(l[2:] if l.startswith("  ") else l)
        else:
            if wariant:
                warianty.append((wariant, wlinie)); wariant, wlinie = None, []
            zwykle.append(l)
    if wariant:
        warianty.append((wariant, wlinie))
    emituj_pola(seg, prefiks, zbierz_pola(zwykle), ostrzezenia)
    for w, wl in warianty:
        p = f"{prefiks}.{w['nazwa']}"
        if not w["gotowy"]:
            seg.append({"klucz": p, "tekst": "", "oczekuje": True, "info": norm(w["reszta"])})
            continue
        emituj_pola(seg, p, zbierz_pola(wl), ostrzezenia)
        seg[-1:]  # no-op
        for s_ in seg:
            if s_["klucz"].startswith(p + "."):
                s_["wariant"] = w["nazwa"]


def parsuj(tekst: str):
    seg, ostrz = [], []
    podstrona, sekcja, tryb = None, None, None
    bufor = []

    def flush():
        nonlocal bufor
        if tryb == "wspolne":
            for nazwa, linie in zbierz_pola(bufor):
                emituj(seg, f"wspolne:{nazwa}", " ".join(l.strip() for l in linie))
        elif tryb == "sekcja" and podstrona and sekcja:
            parsuj_sekcje(seg, f"tresc:{podstrona}#{sekcja}", bufor, ostrz)
        elif tryb == "zdjecia":
            for l in bufor:
                if l.startswith("|") and not re.match(r"^\|\s*:?-{3,}", l) and "Plik" not in l.split("|")[1]:
                    kom = [c.strip() for c in l.strip().strip("|").split("|")]
                    # 3 kolumny = format sprzed 18.08.2026; 5 = z etykietami stron
                    # składanki przed/po (mikrotreści dostarcza krok tekstów)
                    if len(kom) not in (3, 5):
                        ostrz.append(f"zdjęcia: wiersz o {len(kom)} kolumnach: {l.strip()!r}"); continue
                    plik, alt, podpis = kom[0], kom[1], kom[2]
                    emituj(seg, f"zdjecia:{plik}.alt", alt)
                    emituj(seg, f"zdjecia:{plik}.podpis", podpis)
                    if len(kom) == 5:
                        emituj(seg, f"zdjecia:{plik}.etykieta-lewa", kom[3])
                        emituj(seg, f"zdjecia:{plik}.etykieta-prawa", kom[4])
                elif l.startswith("Poza stroną"):
                    seg.append({"klucz": "zdjecia:poza-strona", "tekst": norm(l), "wyswietlany": False})
                elif l.strip().startswith("Brak materiałów graficznych:"):
                    seg.append({"klucz": "zdjecia:brak", "tekst": norm(l), "wyswietlany": False})
        bufor = []

    for l in tekst.splitlines():
        if l.startswith("## Teksty wspólne"):
            flush(); tryb = "wspolne"; continue
        m = re.match(r"^## Podstrona:\s*(\S+)", l)
        if m:
            flush(); podstrona, sekcja, tryb = m.group(1), None, None; continue
        if l.startswith("## Zdjęcia"):
            flush(); tryb = "zdjecia"; continue
        m = re.match(r"^### (\S+)", l)
        if m:
            flush(); sekcja, tryb = m.group(1), "sekcja"; continue
        if l.startswith("## ") or l.startswith("# "):
            flush(); tryb = None; continue
        bufor.append(l)
    flush()
    return seg, ostrz


if __name__ == "__main__":
    sciezka = sys.argv[1] if len(sys.argv) > 1 else "docs/tresc.md"
    seg, ostrz = parsuj(open(sciezka, encoding="utf-8").read())
    print(json.dumps({"segmenty": seg, "ostrzezenia": ostrz}, ensure_ascii=False, indent=1))
