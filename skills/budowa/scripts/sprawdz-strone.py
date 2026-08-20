#!/usr/bin/env python3
"""Lint budowy (tylko flaguje, niczego nie zmienia): `strona/` + `docs/strona.md`
względem umów `docs/tresc.md`, `docs/grafiki.md`, `docs/styl.md` (stdlib only).

Użycie: sprawdz-strone.py <folder projektu>   (folder z docs/ i strona/)
Wyjście: BŁĄD / OSTRZEŻENIE / NIE ZMIERZONO, kod 1 przy błędach.

Kontrole (kurs „strona przez rozmowę", format-strona.md, projekt budowy §5.1):
  dosłowność tekstów po segmentach (data-zrodlo, w obie strony), teksty spoza umów,
  obrazy z manifestu (wymiary, alt, SHA-256 = ## Operacje), wideo, favicony,
  obce hosty, emoji, 100vh, 16 px w polach, hexy poza :root, kontrast tokenów,
  reduced-motion i „bez JS" statycznie, fonty lokalne z manifestu, ?v=<hash>,
  protokół docs/strona.md (schema, wejścia, pliki, właściciele), wyslij.php
  (korpus, pola, konfig).
Po próbie 2 (weryfikacja.md §1): ## Rozliczenie kompletności (każdy slot grafik
  i wymaganie wizualne styl.md ↔ użyte/zastrzeżenie — reguła 12; sieroty bez
  referencji), literalne nagłówki i pola protokołu (reguła 11), marker
  publikacja:canonical w <head> każdej podstrony (reguła 8), format licznika
  pętli (reguła 13), ui:naglowek-cta (html-css-js.md §1), tokeny przycisku
  drugorzędnego (§4), wspólna kreska ikon (§6), LCP bez lazy i srcset/sizes
  przy plikach > 1200 px (§7), @type JSON-LD ze słownika Schema.org (§8).
"""
from __future__ import annotations

import hashlib
import html
import json
import re
import sys
import unicodedata
from html.parser import HTMLParser
from pathlib import Path

TU = Path(__file__).resolve().parent
sys.path.insert(0, str(TU))
try:
    from segmenty_tresc import parsuj as parsuj_tresc, norm as norm_tekst  # type: ignore
except ImportError:  # nazwa pliku z myślnikiem
    import importlib.util
    _spec = importlib.util.spec_from_file_location("segmenty_tresc", TU / "segmenty-tresc.py")
    _mod = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_mod)  # type: ignore
    parsuj_tresc, norm_tekst = _mod.parsuj, _mod.norm

RODZINY_MANIFESTU = {"Archivo Black", "Anton", "Space Grotesk", "Manrope", "Fraunces",
                     "Playfair Display", "Inter", "Source Sans 3"}
# Zamknięty inwentarz tekstów interfejsu (html-css-js.md §1) wbudowany w lint.
# Tabela `## Teksty interfejsu` w docs/strona.md nie wystarcza jako wzorzec,
# bo pisze ją sama budowa — bez tej listy dało się wymyślić nowy klucz,
# wpisać go do własnej tabeli i przejść kontrolę (przegląd 18.08.2026).
# Wartość None = tekst zmienny (pochodzi ze styl.md), wiąże go tylko tabela.
UI_INWENTARZ = {
    "ui:przewin-do-tresci": "Przewiń do treści",
    "ui:menu-otworz": "Menu",
    "ui:menu-zamknij": "Zamknij menu",
    "ui:naglowek-cta": None,   # tekst dosłownie z cudzysłowu w opisie nagłówka styl.md — porównywany niżej z umową
    "ui:pasek-zadzwon": None,
    "ui:pasek-napisz": None,
    "ui:wideo-pauza": "Zatrzymaj animację",
    "ui:wideo-wznow": "Wznów animację",
    "ui:formularz-stan": "",
    "ui:formularz-wysylanie": "Wysyłanie…",
    "ui:formularz-brak-telefonu": "Wpisz numer telefonu.",
    "ui:php-405": "Ta strona przyjmuje tylko wysyłkę formularza.",
    "ui:php-tytul-wyslano": "Wiadomość wysłana",
    "ui:php-tytul-blad": "Nie udało się wysłać",
    "ui:php-powrot": "Wróć na stronę",
}
UI_NAV = re.compile(r"^ui:nav-[a-z0-9-]+$")
# Literalne nagłówki i pola protokołu (format-strona.md, reguła 11): dokładny
# zbiór ze szkieletu; jedyne legalne dodatkowe to `## Poprzednia wersja`
# (reguła 2) i `### Realizacja (historia)` (reguła 6). Próba 2 zapisała
# `### Zgody (runda pytań)` i publikacja nie znalazła tabeli zgód.
NAGLOWKI_H2 = {
    "Wejścia", "Pliki", "Mapa sekcji", "Teksty interfejsu", "Fonty", "Ikony",
    "Weryfikacja", "Rozliczenie kompletności", "Dla publikacji", "Publikacja",
    "Zastrzeżenia do reguł", "Otwarte", "Poprzednia wersja",
}
NAGLOWKI_H3 = {"Realizacja", "Zgody", "Sondy", "Incydenty", "Dla sprawdź", "Realizacja (historia)"}
POLA_NAGLOWKA = {"schema", "zbudowane", "system", "narzędzia", "podgląd"}
POLA_PUBLIKACJI = {"stan", "tryb", "adres", "cel", "snapshot_celu", "dns", "php", "deploy",
                   "formularz", "markery", "doręczenie", "sprzątanie kopii", "opublikowano"}
POLE_PROTOKOLU = re.compile(r"^([a-ząćęłńóśźż_][a-ząćęłńóśźż_ ]*?):(?=\s|$)", re.M)
# JSON-LD: LocalBusiness i jego podtypy z oficjalnego słownika Schema.org
# (html-css-js.md §8) — podtyp NIE jest błędem (próba 2: NailSalon flagowano
# za sam brak literału LocalBusiness); typ spoza słownika = błąd.
SCHEMA_LOCALBUSINESS = {
    "LocalBusiness",
    "AnimalShelter", "ArchiveOrganization", "AutomotiveBusiness", "ChildCare", "Dentist",
    "DryCleaningOrLaundry", "EmergencyService", "EmploymentAgency", "EntertainmentBusiness",
    "FinancialService", "FoodEstablishment", "GovernmentOffice", "HealthAndBeautyBusiness",
    "HomeAndConstructionBusiness", "InternetCafe", "LegalService", "Library", "LodgingBusiness",
    "MedicalBusiness", "ProfessionalService", "RadioStation", "RealEstateAgent", "RecyclingCenter",
    "SelfStorage", "ShoppingCenter", "SportsActivityLocation", "Store", "TelevisionStation",
    "TouristInformationCenter", "TravelAgency",
    # AutomotiveBusiness
    "AutoBodyShop", "AutoDealer", "AutoPartsStore", "AutoRental", "AutoRepair", "AutoWash",
    "GasStation", "MotorcycleDealer", "MotorcycleRepair",
    # EmergencyService
    "FireStation", "Hospital", "PoliceStation",
    # EntertainmentBusiness
    "AdultEntertainment", "AmusementPark", "ArtGallery", "Casino", "ComedyClub", "MovieTheater",
    "NightClub",
    # FinancialService
    "AccountingService", "AutomatedTeller", "BankOrCreditUnion", "InsuranceAgency",
    # FoodEstablishment
    "Bakery", "BarOrPub", "Brewery", "CafeOrCoffeeShop", "Distillery", "FastFoodRestaurant",
    "IceCreamShop", "Restaurant", "Winery",
    # GovernmentOffice
    "PostOffice",
    # HealthAndBeautyBusiness
    "BeautySalon", "DaySpa", "HairSalon", "HealthClub", "NailSalon", "TattooParlor",
    # HomeAndConstructionBusiness
    "Electrician", "GeneralContractor", "HVACBusiness", "HousePainter", "Locksmith",
    "MovingCompany", "Plumber", "RoofingContractor",
    # LegalService
    "Attorney", "Notary",
    # LodgingBusiness
    "BedAndBreakfast", "Campground", "Hostel", "Hotel", "Motel", "Resort", "SkiResort",
    "VacationRental",
    # MedicalBusiness
    "CommunityHealth", "Dermatology", "DietNutrition", "Emergency", "Geriatric", "Gynecologic",
    "MedicalClinic", "Midwifery", "Nursing", "Obstetric", "Oncologic", "Optician", "Optometric",
    "Otolaryngologic", "Pediatric", "Pharmacy", "Physician", "Physiotherapy", "PlasticSurgery",
    "Podiatric", "PrimaryCare", "Psychiatric", "PublicHealth", "VeterinaryCare",
    # SportsActivityLocation
    "BowlingAlley", "ExerciseGym", "GolfCourse", "PublicSwimmingPool", "SportsClub",
    "StadiumOrArena", "TennisComplex",
    # Store
    "BikeStore", "BookStore", "ClothingStore", "ComputerStore", "ConvenienceStore",
    "DepartmentStore", "ElectronicsStore", "Florist", "FurnitureStore", "GardenStore",
    "GroceryStore", "HardwareStore", "HobbyShop", "HomeGoodsStore", "JewelryStore", "LiquorStore",
    "MensClothingStore", "MobilePhoneStore", "MovieRentalStore", "MusicStore",
    "OfficeEquipmentStore", "OutletStore", "PawnShop", "PetStore", "ShoeStore",
    "SportingGoodsStore", "TireShop", "ToyStore", "WholesaleStore",
}
BLOKOWE = {"p", "div", "section", "article", "li", "ul", "ol", "h1", "h2", "h3", "h4", "h5", "h6",
           "figcaption", "summary", "details", "header", "footer", "nav", "main", "aside", "dd", "dt",
           "blockquote", "td", "th", "tr", "label", "button", "form", "fieldset", "legend", "address", "br"}
EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F1E6-\U0001F1FF\U0001F900-\U0001F9FF]")
INTERPUNKCJA = re.compile(r"^[\s\W_·—–\-]+$", re.U)
# śmieci systemu plików — nie są częścią strony (Finder tworzy .DS_Store przy samym otwarciu folderu);
# `.htaccess` NIE jest śmieciem (plik publikacji) — dlatego lista jawna, nie „wszystkie kropkowe"
SMIECI = {".DS_Store", "Thumbs.db", "desktop.ini"}


def pliki_strony(katalog: Path):
    """Pliki katalogu (rekurencyjnie), posortowane, bez śmieci systemu plików."""
    return [p for p in sorted(katalog.rglob("*")) if p.is_file() and p.name not in SMIECI]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for blok in iter(lambda: f.read(1 << 20), b""):
            h.update(blok)
    return h.hexdigest()


def tabela(text: str, heading: str) -> list[dict[str, str]]:
    m = re.search(rf"^## {re.escape(heading)}\s*$", text, re.M)
    if not m:
        return []
    body = re.split(r"^## ", text[m.end():], maxsplit=1, flags=re.M)[0]
    lines = [l for l in body.splitlines() if l.strip()]
    for i in range(len(lines) - 1):
        if lines[i].lstrip().startswith("|") and re.match(r"^\s*\|?\s*:?-{3,}", lines[i + 1]):
            headers = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            rows = []
            for line in lines[i + 2:]:
                if not line.lstrip().startswith("|"):
                    break
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cells) == len(headers):
                    rows.append(dict(zip(headers, cells)))
            return rows
    return []


def bare(v: str) -> str:
    v = v.strip()
    return v[1:-1].strip() if len(v) >= 2 and v[0] == "`" and v[-1] == "`" else v


def sekcja_md(text: str, naglowek: str) -> str:
    """Treść sekcji `## <naglowek>` / `### <naglowek>` do następnego nagłówka h1/h2."""
    m = re.search(rf"^#{{1,3}} {re.escape(naglowek)}\s*$", text, re.M)
    if not m:
        return ""
    return re.split(r"^#{1,2} ", text[m.end():], maxsplit=1, flags=re.M)[0]


def _bullety(text: str) -> list[str]:
    """Wypunktowania markdown jako całe bloki (wiersz `- ` + wcięte kontynuacje)."""
    out: list[str] = []
    biezacy: str | None = None
    for linia in text.splitlines():
        if linia.startswith("- "):
            if biezacy:
                out.append(biezacy)
            biezacy = linia[2:].strip()
        elif biezacy is not None and re.match(r"^\s+\S", linia):
            biezacy += " " + linia.strip()
        else:
            if biezacy:
                out.append(biezacy)
            biezacy = None
    if biezacy:
        out.append(biezacy)
    return out


# ───────────────────────── HTML → drzewo z data-zrodlo ─────────────────────────

class Wezel:
    __slots__ = ("tag", "attrs", "dzieci", "rodzic")

    def __init__(self, tag, attrs, rodzic):
        self.tag, self.attrs, self.dzieci, self.rodzic = tag, dict(attrs), [], rodzic

    def tekst(self) -> str:
        """Tekst z odstępem na granicy elementów blokowych (jak innerText), bez script/style."""
        czesci = []
        for d in self.dzieci:
            if isinstance(d, str):
                czesci.append(d)
            elif d.tag in ("script", "style", "template", "noscript"):
                continue
            else:
                t = d.tekst()
                czesci.append((" " + t + " ") if d.tag in BLOKOWE else t)
        return "".join(czesci)


class Parser(HTMLParser):
    PUSTE = {"img", "br", "meta", "link", "input", "source", "hr", "wbr", "track", "area", "base", "col", "embed", "param"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Wezel("#root", [], None)
        self.cur = self.root
        self.wszystkie: list[Wezel] = []

    def handle_starttag(self, tag, attrs):
        w = Wezel(tag, attrs, self.cur)
        self.cur.dzieci.append(w); self.wszystkie.append(w)
        if tag not in self.PUSTE:
            self.cur = w

    def handle_startendtag(self, tag, attrs):
        w = Wezel(tag, attrs, self.cur)
        self.cur.dzieci.append(w); self.wszystkie.append(w)

    def handle_endtag(self, tag):
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.rodzic
        if n is not None and n.rodzic is not None:
            self.cur = n.rodzic

    def handle_data(self, data):
        self.cur.dzieci.append(data)


def parse_html(text: str) -> Parser:
    p = Parser(); p.feed(text); p.close(); return p


def znajdz(p: Parser, tag: str, **attrs) -> list[Wezel]:
    out = []
    for w in p.wszystkie:
        if w.tag != tag:
            continue
        if all(w.attrs.get(k) == v if v is not None else k in w.attrs for k, v in attrs.items()):
            out.append(w)
    return out


def rodzice(w: Wezel):
    n = w.rodzic
    while n is not None:
        yield n
        n = n.rodzic


# ───────────────────────── kolory ─────────────────────────

def hex_rgb(h: str):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        return None
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def luminancja(rgb):
    def f(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def kontrast(a, b):
    l1, l2 = sorted((luminancja(a), luminancja(b)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


# ───────────────────────── główna kontrola ─────────────────────────

# Zamknięty katalog archetypów sekcji (styl/references/format-styl.md).
ARCHETYPY = {
    "dominanta-dowodowa", "pas-konkretow", "split-asymetryczny", "proces-krokowy",
    "mozaika-1+N", "argument-waski", "cta-finalowe", "pytania", "tekst-prosty",
}
ROLE = {"usluga", "dowod", "cena", "kontakt", "dekoracja"}


def main(argv: list[str]) -> int:
    root = Path(argv[0] if argv else ".").resolve()
    bledy: list[str] = []
    ostrz: list[str] = []
    niezm: list[str] = []
    B, O, N = bledy.append, ostrz.append, niezm.append

    strona = root / "strona"
    docs = root / "docs"
    if not (strona / "index.html").is_file():
        print("BŁĄD: brak strona/index.html"); return 1
    for nazwa in ("tresc.md", "grafiki.md", "styl.md", "strona.md"):
        if not (docs / nazwa).is_file():
            print(f"BŁĄD: brak docs/{nazwa}"); return 1

    tresc_txt = (docs / "tresc.md").read_text(encoding="utf-8")
    graf_txt = (docs / "grafiki.md").read_text(encoding="utf-8")
    styl_txt = (docs / "styl.md").read_text(encoding="utf-8")
    prot_txt = (docs / "strona.md").read_text(encoding="utf-8")

    # ── umowy ──
    segmenty, ostrz_tresc = parsuj_tresc(tresc_txt)
    for o in ostrz_tresc:
        O(f"tresc.md: {o}")
    seg_po_kluczu: dict[str, dict] = {}
    for s in segmenty:
        if s["klucz"] in seg_po_kluczu and not s["klucz"].startswith("zdjecia:poza"):
            B(f"tresc.md: zduplikowany klucz segmentu {s['klucz']}")
        seg_po_kluczu[s["klucz"]] = s

    podstrony = ["index.html"] + re.findall(r"^### .*?\(`([a-z0-9-]+\.html)`\)", styl_txt, re.M)
    # styl.md nazywa stronę główną także nagłówkiem `### Strona główna (`index.html`)`,
    # więc index.html trafiał na listę dwa razy i każda kontrola per podstrona liczyła go
    # podwójnie (fałszywe „segment użyty 2×"). Kolejność zachowana, duplikaty zdjęte.
    podstrony = list(dict.fromkeys(podstrony))
    podstrony_tresc = re.findall(r"^## Podstrona:\s*(\S+)", tresc_txt, re.M)
    for p in podstrony_tresc:
        if p not in podstrony:
            B(f"tresc.md ma podstronę {p}, której nie ma w styl.md")
    for p in podstrony:
        if p not in podstrony_tresc:
            B(f"styl.md ma podstronę {p}, której tresc.md nie opisuje")

    pliki_man = {r["Wynik (`strona/img/`)"]: r for r in tabela(graf_txt, "Pliki")}
    ids_man = {r["ID wyniku"]: r for r in tabela(graf_txt, "Pliki")}
    mapa = tabela(graf_txt, "Mapa użycia")
    operacje = {r["ID wyniku"]: r for r in tabela(graf_txt, "Operacje")}
    wideo_man = tabela(graf_txt, "Wideo")

    kolory_styl = {}
    for r in tabela(styl_txt, "Kolory"):
        for h in re.findall(r"#[0-9a-fA-F]{3,6}\b", r.get("Wartość", "")):
            kolory_styl.setdefault(r.get("Rola", ""), []).append(h.lower())
    rodziny_styl = set(re.findall(r"\*\*(?:Nagłówki|Tekst):\s*([A-Z][A-Za-z0-9 ]+?)\*\*", styl_txt))
    for f in rodziny_styl - RODZINY_MANIFESTU:
        B(f"styl.md: rodzina {f!r} spoza manifestu zasobów")

    # ── wymagania wizualne styl.md (format-strona.md, reguła 12) ──
    # Pozycje wykrywane mechanicznie z umowy: przycisk CTA w nagłówku i dolny
    # pasek (wypunktowania „Dla budowy" w ## Układ i rytm), ornament i favicon
    # (## Grafika i ikony). Próba 2: mozaika-4, ornament i CTA nagłówka
    # wypadły bez śladu — stąd rozliczenie użyte/zastrzeżenie niżej.
    uklad_txt = sekcja_md(styl_txt, "Układ i rytm")
    grafika_ikony_txt = sekcja_md(styl_txt, "Grafika i ikony")
    wymagania_styl: dict[str, dict] = {}
    for b in _bullety(uklad_txt):
        if re.match(r"(?i)\**\s*nagłówek", b):
            m = re.search(r"przycisk(?:iem)?\s+[„\"]([^”\"]+)[”\"]", b)
            if m:
                wymagania_styl["cta-naglowka"] = {
                    "etykieta": f"przycisk CTA w nagłówku („{m.group(1)}”)",
                    "szukaj": ("cta",), "tekst": m.group(1)}
        if re.search(r"(?i)doln", b) and re.search(r"(?i)pas[ek]k?", b):
            wymagania_styl["dolny-pasek"] = {
                "etykieta": "dolny pasek (rozstrzygnięcia układowe)", "szukaj": ("pasek",)}
    for b in _bullety(grafika_ikony_txt):
        if re.match(r"(?i)\**\s*ornament", b):
            wymagania_styl["ornament"] = {
                "etykieta": "ornament (## Grafika i ikony)", "szukaj": ("ornament",)}
    if any(re.match(r"(?i)\**\s*favicon", b) for b in _bullety(uklad_txt) + _bullety(grafika_ikony_txt)):
        if not any(bare(r["Slot"]).startswith("layout-favicon") for r in mapa):
            wymagania_styl["favicon"] = {
                "etykieta": "favicon (zamówienie styl.md bez slotu w manifeście grafik)",
                "szukaj": ("favicon",)}
    # kreska ikon: jedna wspólna wartość dosłownie ze styl.md ## Grafika i ikony;
    # gdy umowa milczy — 2 (html-css-js.md §6; próba 2: umowa 1,75, kod 2)
    m_kreska = re.search(r"kresk\w*[^\d]{0,40}?(\d+(?:[.,]\d+)?)\s*px", grafika_ikony_txt)
    kreska_oczek = m_kreska.group(1).replace(",", ".") if m_kreska else "2"
    kreska_ze_stylu = bool(m_kreska)
    # przycisk drugorzędny: tło DOSŁOWNIE z umowy (html-css-js.md §4; R31)
    sec_przezroczysty = any(re.search(r"(?i)drugorzędn", b) and re.search(r"(?i)przezroczyst", b)
                            for b in _bullety(styl_txt))

    # ── protokół ──
    if not re.search(r"^schema:\s*strona/v1\s*$", prot_txt, re.M):
        B("docs/strona.md: brak `schema: strona/v1`")
    wejscia = {r["Umowa"]: bare(r["SHA-256"]) for r in tabela(prot_txt, "Wejścia")}
    for umowa, plik in (("styl", "docs/styl.md"), ("tresc", "docs/tresc.md"), ("grafiki", "docs/grafiki.md")):
        if umowa not in wejscia:
            B(f"docs/strona.md ## Wejścia: brak wiersza {umowa}")
        elif wejscia[umowa] != sha256(root / plik):
            B(f"docs/strona.md ## Wejścia: hash {umowa} ≠ {plik} (nieaktualne: strona)")
    img_dir = strona / "img"
    # spis img/: linie „nazwa hash" posortowane po nazwie (kolejność bajtowa, jak LC_ALL=C), złączone „\n"
    # bez końcowego znaku nowej linii → SHA-256 tego tekstu (format-strona.md, reguła 3)
    spis_img = "\n".join(f"{p.name} {sha256(p)}" for p in pliki_strony(img_dir) if p.parent == img_dir) if img_dir.is_dir() else ""
    if "img" in wejscia and wejscia["img"] != hashlib.sha256(spis_img.encode()).hexdigest():
        B("docs/strona.md ## Wejścia: hash spisu img/ ≠ stan strona/img/")
    pliki_prot = {}
    for r in tabela(prot_txt, "Pliki"):
        k = bare(r["Plik (`strona/`)"])
        pliki_prot[k] = r  # ostatni wiersz wygrywa (publikacja może zmienić właściciela)
    for p in pliki_strony(strona):
        rel = p.relative_to(strona).as_posix()
        if rel not in pliki_prot:
            B(f"docs/strona.md ## Pliki: brak wiersza dla strona/{rel}")
            continue
        r = pliki_prot[rel]
        if bare(r["SHA-256"]) != sha256(p):
            B(f"docs/strona.md ## Pliki: hash {rel} ≠ plik")
        if r["Właściciel"] not in ("budowa", "publikacja", "grafiki"):
            B(f"docs/strona.md ## Pliki: {rel} — nieznany właściciel {r['Właściciel']!r}")
        if rel.startswith("img/") and r["Właściciel"] != "grafiki":
            B(f"docs/strona.md ## Pliki: {rel} musi mieć właściciela grafiki")
    for rel in pliki_prot:
        if not (strona / rel).is_file():
            B(f"docs/strona.md ## Pliki: {rel} wpisany, a nie istnieje")
    ui_teksty = {bare(r["Klucz"]): norm_tekst(r["Tekst (dosłownie)"]) for r in tabela(prot_txt, "Teksty interfejsu")}
    for k, t in ui_teksty.items():
        if k in UI_INWENTARZ:
            wzor = UI_INWENTARZ[k]
            if wzor is not None and t != norm_tekst(wzor):
                B(f"docs/strona.md ## Teksty interfejsu: {k} = {t!r} ≠ inwentarz ({wzor!r})")
        elif not UI_NAV.match(k):
            B(f"docs/strona.md ## Teksty interfejsu: klucz {k} spoza zamkniętego inwentarza (html-css-js.md §1)")
    if not tabela(prot_txt, "Weryfikacja") and "## Weryfikacja" not in prot_txt:
        B("docs/strona.md: brak ## Weryfikacja")
    # literalne nagłówki i pola (format-strona.md, reguła 11)
    for m in re.finditer(r"^(##|###) (.+?)\s*$", prot_txt, re.M):
        dozwolone = NAGLOWKI_H2 if m.group(1) == "##" else NAGLOWKI_H3
        if m.group(2) not in dozwolone:
            B(f"docs/strona.md: nagłówek `{m.group(1)} {m.group(2)}` spoza szkieletu "
              "(reguła 11 — nagłówki są literalne, bez dopisków i wariantów)")
    for m in POLE_PROTOKOLU.finditer(prot_txt.split("\n## ", 1)[0]):
        if m.group(1) not in POLA_NAGLOWKA:
            B(f"docs/strona.md: pole {m.group(1)!r} spoza schematu nagłówka protokołu (reguła 11)")
    m_pub = re.search(r"^## Publikacja\s*$(.*?)(?=^## |\Z)", prot_txt, re.M | re.S)
    if m_pub:
        cialo_pub = m_pub.group(1).split("\n### ", 1)[0]
        for m in POLE_PROTOKOLU.finditer(cialo_pub):
            if m.group(1) not in POLA_PUBLIKACJI:
                B(f"docs/strona.md ## Publikacja: pole {m.group(1)!r} spoza schematu rekordu (reguła 11)")
        m_mark = re.search(r"^markery:\s*(.+)$", cialo_pub, re.M)
        if m_mark and m_mark.group(1).strip() != "—":
            for wpis in ("prywatnosc", "nota-formularz", "canonical"):
                if wpis not in m_mark.group(1):
                    B(f"docs/strona.md ## Publikacja: pole markery bez wpisu {wpis!r} "
                      "(reguła 8 — trzy typy markerów publikacja:*)")
    # licznik pętli (format-strona.md, reguła 13; próba 2: 6 lintów zapisano jako „Pętle: 2")
    m_wer = re.search(r"^## Weryfikacja\s*$(.*?)(?=^## |\Z)", prot_txt, re.M | re.S)
    if m_wer and not re.search(r"^Pętle:\s*\d+\s*\(linty:\s*\d+,\s*klastry korekt:\s*\d+;\s*poprawki:\s*\S",
                               m_wer.group(1), re.M):
        B("docs/strona.md ## Weryfikacja: brak licznika pętli w formacie "
          "`Pętle: <pełne> (linty: <N>, klastry korekt: <M>; poprawki: <co>)` (reguła 13)")

    # ── manifest ↔ img/ ──
    if img_dir.is_dir():
        for p in pliki_strony(img_dir):
            if p.parent != img_dir:
                continue
            if p.name not in pliki_man and not any(bare(w["MP4"]) == p.name for w in wideo_man):
                B(f"strona/img/{p.name} bez wiersza w docs/grafiki.md")
                continue
            if p.name in pliki_man:
                op = operacje.get(pliki_man[p.name]["ID wyniku"])
                if not op:
                    B(f"grafiki.md: {p.name} bez wiersza ## Operacje")
                elif bare(op["SHA-256 wyniku"]) != sha256(p):
                    B(f"strona/img/{p.name}: SHA-256 ≠ ## Operacje (plik podmieniony?) → nieaktualne: grafiki")
        for nazwa, r in pliki_man.items():
            if not (img_dir / nazwa).is_file():
                B(f"grafiki.md ## Pliki: {nazwa} nie istnieje w strona/img/")

    # zbiór nazw plików wskazanych z HTML/CSS (src/href/poster/srcset/url()) —
    # podstawa kontroli sierot z manifestu grafik (reguła 12; próba 2: mozaika-4)
    pliki_wskazane: set[str] = set()

    # ── CSS ──
    css_pliki = sorted((strona / "css").glob("*.css")) if (strona / "css").is_dir() else []
    css_surowy = "\n".join(p.read_text(encoding="utf-8") for p in css_pliki)
    # Normalizacja (AW-05): komentarze CSS wycięte PRZED wszystkimi kontrolami
    # tekstowymi — url() w komentarzu liczył się jako użycie pliku i domykał
    # kontrolę sierot (reguła 12). Na surowym tekście celowo zostaje tylko
    # kontrola emoji: zakaz obejmuje cały dostarczany plik, także komentarze.
    css_all = re.sub(r"/\*.*?\*/", "", css_surowy, flags=re.S)
    tokeny: dict[str, str] = {}
    m_root = re.search(r":root\s*\{([^}]*)\}", css_all, re.S)
    if m_root:
        for k, v in re.findall(r"(--[a-z0-9-]+)\s*:\s*([^;]+);", m_root.group(1)):
            tokeny[k] = v.strip()
    else:
        B("css: brak bloku :root z tokenami")
    css_bez_root = css_all[:m_root.start()] + css_all[m_root.end():] if m_root else css_all
    css_bez_kom = css_bez_root  # komentarze wycięte już przy normalizacji css_all
    for h in set(re.findall(r"#[0-9a-fA-F]{3,8}\b", css_bez_kom)):
        B(f"css: kolor {h} poza :root (tokeny)")
    if re.search(r"100vh", css_all) and not re.search(r"100svh", css_all):
        B("css: 100vh bez 100svh")
    for blok in re.finditer(r"([^{}]+)\{([^}]*)\}", css_bez_kom):
        sel, body = blok.group(1).strip(), blok.group(2)
        if re.search(r"\b(input|textarea|select)\b", sel):
            m = re.search(r"font-size\s*:\s*([\d.]+)(px|rem|em)", body)
            if m and ((m.group(2) == "px" and float(m.group(1)) < 16) or (m.group(2) in ("rem", "em") and float(m.group(1)) < 1)):
                B(f"css: pole formularza poniżej 16 px ({sel[:40]}: {m.group(0)})")
        if re.search(r"\.rv\b", sel) and re.search(r"opacity\s*:\s*0\b", body):
            for s1 in sel.split(","):
                if ".rv" in s1 and not s1.strip().startswith(".js "):
                    B(f"css: ukrywanie .rv poza selektorem .js ({s1.strip()[:40]}) — bez JS treść niewidoczna")
    m_rm = re.search(r"@media[^{]*prefers-reduced-motion\s*:\s*reduce[^{]*\{(.*)", css_all, re.S)
    if not m_rm:
        B("css: brak @media (prefers-reduced-motion: reduce)")
    else:
        # dopasuj blok do zamykającego nawiasu
        glebokosc, i, tresc_rm = 1, 0, m_rm.group(1)
        while i < len(tresc_rm) and glebokosc:
            glebokosc += {"{": 1, "}": -1}.get(tresc_rm[i], 0); i += 1
        blok_rm = tresc_rm[:i]
        if not re.search(r"(transition|animation)[^;]*:\s*none", blok_rm) and not re.search(r"(transition|animation)-duration\s*:\s*0", blok_rm):
            B("css: blok reduced-motion nie zeruje transition/animation")
        if ".rv" in css_all and not re.search(r"\.rv[^{]*\{[^}]*(opacity\s*:\s*1|transform\s*:\s*none)", blok_rm):
            B("css: blok reduced-motion nie pokazuje .rv (opacity 1 / transform none)")
    if EMOJI.search(css_surowy):  # celowo na surowym pliku: emoji zakazane także w komentarzach
        B("css: emoji w arkuszu")
    for u in re.findall(r"url\(\s*['\"]?([^'\")]+)", css_all):
        if re.match(r"https?://", u):
            B(f"css: zasób z obcego hosta {u}")
        elif not u.startswith("data:"):
            pliki_wskazane.add(u.split("?")[0].split("/")[-1])
            _sprawdz_v(strona / "css", u, "css", B)
    if re.search(r"@import\s+url\(\s*['\"]?https?://", css_all):
        B("css: @import z obcego hosta")
    # wspólna grubość kreski ikon: wartość ≠ token = błąd, wszędzie tam, gdzie
    # linter widzi stroke-width (AW-17: atrybut był sprawdzany, style/CSS nie)
    def _kreska_zla(wart: str) -> bool:
        w_ = wart.strip().strip("'\"").strip()
        m_v = re.fullmatch(r"var\((--[a-z0-9-]+)\)", w_)
        if m_v:
            w_ = tokeny.get(m_v.group(1), "").strip()
        w_ = re.sub(r"px\s*$", "", w_).strip()
        try:
            return abs(float(w_.replace(",", ".")) - float(kreska_oczek)) > 0.001
        except ValueError:
            return True
    for wart in sorted({m_.group(1).strip() for m_ in re.finditer(r"stroke-width\s*:\s*([^;}!]+)", css_all)}):
        if _kreska_zla(wart):
            B(f"css: stroke-width: {wart} ≠ wspólna grubość kreski {kreska_oczek} "
              f"({'styl.md ## Grafika i ikony' if kreska_ze_stylu else 'styl.md milczy → 2'}"
              "; html-css-js.md §6)")
    # kontrast tokenów
    def tok(n):
        v = tokeny.get(n, "")
        return hex_rgb(v) if v.startswith("#") else None
    pary = [("--tekst", "--tlo", 4.5), ("--tekst-2", "--tlo", 4.5), ("--tekst", "--karta", 4.5),
            ("--tekst-2", "--karta", 4.5), ("--przycisk-tekst", "--akcent", 4.5), ("--obrys-pola", "--tlo", 3.0),
            ("--link", "--tlo", 4.5),
            ("--akcent", "--tlo", 3.0)]   # obwódka :focus-visible na tle strony (WCAG 1.4.11)
    # przycisk drugorzędny pisze tekstem --akcent na tle --tlo (html-css-js.md §4)
    # — gdy arkusz używa --akcent jako koloru tekstu, para musi spełnić próg
    # tekstu, nie tylko obwódki; ta para nie była liczona wcale (przegląd 18.08.2026).
    # Przybliżenie na najczęstszym tle: dokładny pomiar na renderze robi sonda.
    if re.search(r"color\s*:\s*var\(--akcent\)", css_bez_kom):
        pary.append(("--akcent", "--tlo", 4.5))
    for a, b, prog in pary:
        ca, cb = tok(a), tok(b)
        if ca and cb:
            k = kontrast(ca, cb)
            if k < prog:
                B(f"css: kontrast {a}/{b} = {k:.2f} < {prog}")
        elif a in tokeny or b in tokeny:
            O(f"css: para {a}/{b} — jeden z tokenów nie jest hexem, kontrast nie policzony")
    for rola, hexy in kolory_styl.items():
        for h in hexy:
            if h not in {v.lower() for v in tokeny.values()}:
                O(f"css: kolor {h} ({rola}) ze styl.md nie występuje w :root")
    # fonty
    for m in re.finditer(r"@font-face\s*\{([^}]*)\}", css_all, re.S):
        fam = re.search(r"font-family\s*:\s*['\"]?([^;'\"]+)", m.group(1))
        src = re.findall(r"url\(\s*['\"]?([^'\")]+)", m.group(1))
        if fam and fam.group(1).strip() not in RODZINY_MANIFESTU:
            B(f"css: @font-face rodzina {fam.group(1).strip()!r} spoza manifestu")
        for s in src:
            if re.match(r"https?://", s):
                B(f"css: font z obcego hosta {s}")
            elif not (strona / "css" / s.split("?")[0]).resolve().is_file() and not (strona / s.split("?")[0].lstrip("./")).is_file():
                B(f"css: plik fontu {s} nie istnieje")
    if (strona / "fonts").is_dir():
        for f in (strona / "fonts").glob("*.woff2"):
            pass
        if not list((strona / "fonts").glob("*OFL*")) and not list((strona / "fonts").glob("LICENCJA*")):
            B("fonts/: brak pliku licencji OFL")

    # ── JS ──
    js_pliki = sorted((strona / "js").glob("*.js")) if (strona / "js").is_dir() else []
    js_all = "\n".join(p.read_text(encoding="utf-8") for p in js_pliki)
    if re.search(r"https?://", re.sub(r"//.*|/\*.*?\*/", "", js_all, flags=re.S)) and not re.search(r"wa\.me", js_all):
        O("js: adres http(s) w skrypcie — sprawdź, czy to nie zasób zewnętrzny")
    if "<video" in re.sub(r"<!--.*?-->", "", "".join((strona / p).read_text(encoding="utf-8")
                                                     for p in podstrony if (strona / p).is_file()), flags=re.S):
        if "prefers-reduced-motion" not in js_all:
            B("js: wideo na stronie, a skrypt nie sprawdza prefers-reduced-motion przed odtworzeniem")
    if EMOJI.search(js_all):
        B("js: emoji w skrypcie")

    # ── formularz / PHP ──
    ma_formularz = "### formularz" in tresc_txt
    php = strona / "wyslij.php"
    if ma_formularz:
        if not php.is_file():
            B("tresc.md ma formularz, brak strona/wyslij.php")
        else:
            txt = php.read_text(encoding="utf-8")
            korpus = TU / "formularz" / "wyslij.php.korpus"
            marker = "// ===== KORPUS wyslij.php"
            if marker not in txt:
                B("wyslij.php: brak markera korpusu")
            elif korpus.is_file():
                h1 = hashlib.sha256(txt[txt.index(marker):].encode()).hexdigest()
                h2 = hashlib.sha256(korpus.read_text(encoding="utf-8")[korpus.read_text(encoding="utf-8").index(marker):].encode()).hexdigest()
                if h1 != h2:
                    B("wyslij.php: korpus różni się od kopii w skillu (edytowany?)")
            else:
                N("wyslij.php: brak kopii korpusu obok lintu — hash niesprawdzony")
            m = re.search(r"\$DANE = json_decode\(<<<'JSON'\n(.*?)\nJSON,", txt, re.S)
            dane = None
            if not m:
                B("wyslij.php: brak bloku $DANE")
            else:
                try:
                    dane = json.loads(m.group(1))
                except json.JSONDecodeError as e:
                    B(f"wyslij.php: blok $DANE nie jest poprawnym JSON ({e})")
            if dane:
                for p_ in dane.get("pola", []):
                    if not re.fullmatch(r"[a-z][a-z0-9_]*", p_.get("nazwa", "")):
                        B(f"wyslij.php: pole {p_.get('nazwa')!r} — nazwa ze spacją/diakrytykiem")
                for k in ("wyslano", "blad"):
                    seg = seg_po_kluczu.get(f"tresc:kontakt.html#formularz.stan.{k}") or next((s for kk, s in seg_po_kluczu.items() if kk.endswith(f"#formularz.stan.{k}")), None)
                    if seg and norm_tekst(dane.get("teksty", {}).get(k, "")) != seg["tekst"]:
                        B(f"wyslij.php: tekst stanu {k!r} ≠ tresc.md")
            konfig = strona / "formularz-konfig.php"
            if not konfig.is_file():
                B("brak strona/formularz-konfig.php (budowa tworzy pusty)")
            else:
                kt = konfig.read_text(encoding="utf-8")
                mo = re.search(r"'ODBIORCA'\s*=>\s*'([^']*)'", kt)
                if mo and mo.group(1).strip() and pliki_prot.get("formularz-konfig.php", {}).get("Właściciel") != "publikacja":
                    B("formularz-konfig.php ma ODBIORCĘ, a właściciel w protokole ≠ publikacja")
            N("wyslij.php: ścieżka HTML/PHP i doręczenie — do sond publikacji")
    elif php.is_file():
        O("strona/wyslij.php istnieje, choć tresc.md nie ma formularza")

    # ── HTML per podstrona ──
    uzyte_zrodla: dict[str, list[tuple[str, str]]] = {}
    html_surowe: list[str] = []
    cta_uzycia: dict[str, list[tuple[str, bool]]] = {}
    for podstrona in podstrony:
        plik = strona / podstrona
        if not plik.is_file():
            B(f"brak strona/{podstrona}")
            continue
        txt_surowy = plik.read_text(encoding="utf-8")
        # marker canonical: budowa zostawia pusty, publikacja wypełnia po znaniu
        # domeny (format-strona.md, reguła 8; html-css-js.md §2a — R40).
        # Markery to komentarze HTML — ta kontrola CELOWO czyta surowy plik,
        # przed normalizacją wycinającą komentarze.
        glowa = txt_surowy.split("</head>", 1)[0]
        if "<!-- publikacja:canonical -->" not in glowa or "<!-- /publikacja:canonical -->" not in glowa:
            B(f"{podstrona}: brak markera publikacja:canonical w <head> "
              "(reguła 8 — canonical uzupełnia publikacja po znaniu domeny)")
        # Zawartość markerów publikacja:* należy do publikacji (notki), nie do
        # umów budowy — kontrola dosłowności i data-zrodlo jej nie obejmuje.
        txt = re.sub(
            r"(<!-- publikacja:([a-z-]+) -->).*?(<!-- /publikacja:\2 -->)",
            r"\1\3", txt_surowy, flags=re.S)
        # Normalizacja (AW-05): komentarze HTML wycięte PRZED wszystkimi
        # kontrolami tekstowymi i parsowaniem — klasa ornamentu czy
        # stroke-width w komentarzu domykały bramki bez elementu w DOM.
        # Na surowym pliku celowo zostają: markery publikacji (wyżej),
        # kontrola emoji i waga pliku (niżej).
        txt = re.sub(r"<!--.*?-->", "", txt, flags=re.S)
        html_surowe.append(txt)
        p = parse_html(txt)
        pref = f"tresc:{podstrona}#"
        htmls = znajdz(p, "html")
        if not htmls or htmls[0].attrs.get("lang") != "pl":
            B(f"{podstrona}: brak lang=\"pl\"")
        h1 = znajdz(p, "h1")
        if len(h1) != 1:
            B(f"{podstrona}: liczba h1 = {len(h1)}")
        if not znajdz(p, "main"):
            B(f"{podstrona}: brak <main>")
        if not znajdz(p, "meta", name="viewport"):
            B(f"{podstrona}: brak meta viewport")
        # title / description
        title = znajdz(p, "title")
        t_seg = seg_po_kluczu.get(pref + "wyszukiwarka.tytul")
        if title and t_seg and norm_tekst(title[0].tekst()) != t_seg["tekst"]:
            B(f"{podstrona}: <title> ≠ tresc.md")
        if title and re.search(r"[\"„”]", title[0].tekst()):
            B(f"{podstrona}: cudzysłów w <title>")
        desc = znajdz(p, "meta", name="description")
        d_seg = seg_po_kluczu.get(pref + "wyszukiwarka.opis")
        if desc and d_seg and norm_tekst(desc[0].attrs.get("content", "")) != d_seg["tekst"]:
            B(f"{podstrona}: meta description ≠ tresc.md")
        # ── metadane umowy (data-*) — warunek działania bramek wizualnych ──
        # Bez nich sonda musiałaby zgadywać intencje z klas CSS: testy byłyby
        # kruche i łatwe do ogrania. Milczenie byłoby najgorsze — raport
        # wyglądałby na czysty, bo nic nie zostało zmierzone (audyt 18.08.2026).
        sekcje_html = [w for w in znajdz(p, "section")]
        bez_archetypu = [w.attrs.get("id", "?") for w in sekcje_html if not w.attrs.get("data-archetyp")]
        if sekcje_html and bez_archetypu:
            B(f"{podstrona}: sekcje bez data-archetyp: {', '.join(bez_archetypu)} "
              "(archetyp bierze się z kolumny w styl.md, nie z własnej oceny)")
        archetypy = [w.attrs.get("data-archetyp", "") for w in sekcje_html if w.attrs.get("data-archetyp")]
        if archetypy:
            nieznane = sorted({a for a in archetypy if a not in ARCHETYPY})
            if nieznane:
                B(f"{podstrona}: archetyp spoza zamkniętego katalogu: {', '.join(nieznane)}")
            rozne = len(set(archetypy))
            # podstrona z jedną sekcją nie może mieć dwóch archetypów — próg
            # rośnie dopiero od dwóch sekcji (bez tego pojedyncza sekcja
            # zawsze oblewała rytm, wykryte na fixturze 18.08.2026)
            wymagane = 4 if len(archetypy) >= 7 else 3 if len(archetypy) >= 5 else 2 if len(archetypy) >= 2 else 1
            if rozne < wymagane:
                B(f"{podstrona}: {len(archetypy)} sekcji na {rozne} archetypach "
                  f"(wymagane {wymagane}) — układ powtarza się i oko przewiduje następną sekcję")
            licznik = {a: archetypy.count(a) for a in set(archetypy)}
            for a, ile in licznik.items():
                if len(archetypy) > 1 and ile > len(archetypy) / 2:
                    B(f"{podstrona}: archetyp „{a}” w {ile} z {len(archetypy)} sekcji (limit: połowa)")
            seria = 1
            for i in range(1, len(archetypy)):
                seria = seria + 1 if archetypy[i] == archetypy[i - 1] else 1
                if seria > 2:
                    B(f"{podstrona}: trzy identyczne archetypy z rzędu („{archetypy[i]}”) — limit dwa")
                    break
        prio1 = [w for w in p.wszystkie if w.attrs.get("data-priorytet") == "1"]
        if sekcje_html and len(prio1) != 1:
            B(f"{podstrona}: elementów z data-priorytet=\"1\" jest {len(prio1)} (ma być dokładnie jeden — "
              "dominanta z tabeli rankingu styl.md)")
        role = {w.attrs.get("data-rola") for w in p.wszystkie if w.attrs.get("data-rola")}
        nieznane_role = sorted(r for r in role if r not in ROLE)
        if nieznane_role:
            B(f"{podstrona}: nieznana data-rola: {', '.join(nieznane_role)}")
        # rola „cena" wolno postawić tylko tam, gdzie widać kwotę — obietnica ceny to usługa
        for w in p.wszystkie:
            if w.attrs.get("data-rola") == "cena" and not re.search(r"\d", w.tekst()):
                B(f"{podstrona}: element z data-rola=\"cena\" nie zawiera żadnej liczby "
                  "(obietnica ceny w prozie to rola „usluga”, nie „cena”)")
        wysokie = [w for w in p.wszystkie if w.attrs.get("fetchpriority") == "high"]
        if len(wysokie) > 1:
            B(f"{podstrona}: {len(wysokie)} elementów z fetchpriority=\"high\" — należy się "
              "dokładnie jednemu, zadeklarowanemu kandydatowi LCP")
        for w in wysokie:
            if w.attrs.get("data-typ-zasobu") == "logo" or "logo" in (w.attrs.get("src") or ""):
                B(f"{podstrona}: logo z fetchpriority=\"high\" — konkuruje o pasmo z materiałem, "
                  "który ma pojawić się pierwszy")

        # ── JSON-LD: mapowanie pól, nie sama obecność ──
        for skrypt in znajdz(p, "script", type="application/ld+json"):
            surowy = skrypt.tekst()
            try:
                dane = json.loads(surowy)
            except ValueError:
                B(f"{podstrona}: JSON-LD nie jest poprawnym JSON-em")
                continue
            # @type: LocalBusiness ALBO prawidłowy podtyp ze słownika Schema.org
            # (html-css-js.md §8; próba 2: NailSalon flagowano za brak literału)
            typy = dane.get("@type")
            for typ in ([typy] if isinstance(typy, str) else (typy or [])):
                if typ not in SCHEMA_LOCALBUSINESS:
                    B(f"{podstrona}: JSON-LD @type={typ!r} spoza słownika Schema.org "
                      "(LocalBusiness albo jego podtyp, np. NailSalon — html-css-js.md §8)")
            opis_ld = norm_tekst(str(dane.get("description", "")))
            if opis_ld:
                godziny = norm_tekst(seg_po_kluczu.get("wspolne:godziny", {}).get("tekst", ""))
                d_ref = seg_po_kluczu.get("tresc:index.html#wyszukiwarka.opis")
                if godziny and opis_ld == godziny:
                    B(f"{podstrona}: JSON-LD „description” zawiera godziny kontaktu zamiast opisu firmy "
                      "(pole opisowe ma opisywać firmę; godziny orientacyjne zostają w widocznej treści)")
                elif d_ref and not opis_ld.startswith(d_ref["tekst"][:40]):
                    O(f"{podstrona}: JSON-LD „description” nie pochodzi z opisu strony głównej — "
                      "sprawdź mapowanie (budowa nie tworzy nowego tekstu)")
            if "openingHoursSpecification" in surowy:
                B(f"{podstrona}: JSON-LD zawiera openingHoursSpecification — godzin orientacyjnych "
                  "nie zamieniamy na formalne, dopóki wywiad ich nie potwierdzi")

        # klasa js w head
        if ".rv" in css_all and "classList.add('js')" not in txt and 'classList.add("js")' not in txt:
            B(f"{podstrona}: brak skryptu ustawiającego klasę js w <head>")
        # skip link = pierwszy <a> w body
        body = znajdz(p, "body")
        pierwszy_a = next((w for w in p.wszystkie if w.tag == "a" and body and body[0] in rodzice(w)), None)
        if not pierwszy_a or not pierwszy_a.attrs.get("href", "").startswith("#"):
            B(f"{podstrona}: pierwszy link w body nie jest linkiem „przewiń do treści”")
        elif not any(w.attrs.get("id") == pierwszy_a.attrs["href"][1:] for w in p.wszystkie):
            B(f"{podstrona}: skip link wskazuje nieistniejący id")
        for nav in znajdz(p, "nav"):
            if not nav.attrs.get("aria-label"):
                O(f"{podstrona}: <nav> bez aria-label")
        if not znajdz(p, "a", **{"aria-current": "page"}) and len(podstrony) > 1:
            O(f"{podstrona}: brak aria-current=\"page\" w nawigacji")
        for btn in znajdz(p, "button", **{"aria-expanded": None}):
            ac = btn.attrs.get("aria-controls")
            if not ac or not any(w.attrs.get("id") == ac for w in p.wszystkie):
                B(f"{podstrona}: przycisk aria-expanded bez działającego aria-controls")
        # zasoby: obce hosty, ?v=
        for w in p.wszystkie:
            for atr in ("src", "href", "poster"):
                u = w.attrs.get(atr)
                if not u:
                    continue
                if w.tag == "a":
                    if re.match(r"https?://", u) and not re.match(r"https://wa\.me/", u):
                        O(f"{podstrona}: link wychodzący {u}")
                    continue
                if w.tag in ("link", "script", "img", "source", "video", "iframe", "audio", "object", "embed"):
                    if re.match(r"https?://|//", u):
                        B(f"{podstrona}: <{w.tag}> z obcego hosta {u}")
                    elif not u.startswith("data:") and not u.startswith("#"):
                        pliki_wskazane.add(u.split("?")[0].split("/")[-1])
                        _sprawdz_v(strona, u, podstrona, B)
        # emoji — celowo na surowym pliku: zakaz obejmuje także komentarze
        if EMOJI.search(txt_surowy):
            B(f"{podstrona}: emoji w HTML")
        # kreska ikon inline-SVG: jedna wspólna wartość w całym projekcie
        # (html-css-js.md §6; R32 — umowa mówiła 1,75 px, kod wpisał 2;
        # AW-17 — style="stroke-width:…" omijało kontrolę samego atrybutu)
        for wart in sorted(set(re.findall(r"stroke-width\s*=\s*[\"']([^\"']+)[\"']", txt))):
            if _kreska_zla(wart):
                B(f"{podstrona}: ikona inline-SVG ze stroke-width=\"{wart}\" ≠ wspólna grubość "
                  f"kreski {kreska_oczek} ({'styl.md ## Grafika i ikony' if kreska_ze_stylu else 'styl.md milczy → 2'}"
                  "; html-css-js.md §6)")
        kreski_style = {m_.group(1).strip()
                        for w in p.wszystkie if w.attrs.get("style")
                        for m_ in re.finditer(r"stroke-width\s*:\s*([^;]+)", w.attrs["style"])}
        for wart in sorted(kreski_style):
            if _kreska_zla(wart):
                B(f"{podstrona}: ikona ze style=\"stroke-width: {wart}\" ≠ wspólna grubość "
                  f"kreski {kreska_oczek} ({'styl.md ## Grafika i ikony' if kreska_ze_stylu else 'styl.md milczy → 2'}"
                  "; html-css-js.md §6)")
        # obrazy
        for img in znajdz(p, "img"):
            src = (img.attrs.get("src") or "").split("?")[0]
            if not src.startswith("img/"):
                B(f"{podstrona}: <img src={src!r}> spoza img/"); continue
            nazwa = src[4:]
            r = pliki_man.get(nazwa)
            if not r:
                B(f"{podstrona}: <img {nazwa}> nie jest wynikiem z manifestu"); continue
            wym = re.match(r"(\d+)[×x](\d+)", r["Wymiary px"])
            if wym and (img.attrs.get("width") != wym.group(1) or img.attrs.get("height") != wym.group(2)):
                B(f"{podstrona}: <img {nazwa}> width/height ≠ manifest {r['Wymiary px']}")
            # kandydat LCP: nigdy loading="lazy", zawsze fetchpriority="high" (html-css-js.md §7)
            if img.attrs.get("data-priorytet") == "1" and img.attrs.get("fetchpriority") != "high":
                B(f"{podstrona}: <img {nazwa}> z data-priorytet=\"1\" bez fetchpriority=\"high\" "
                  "(kandydat LCP ładuje się od razu — html-css-js.md §7)")
            if img.attrs.get("loading") == "lazy" and (
                    img.attrs.get("fetchpriority") == "high" or img.attrs.get("data-priorytet") == "1"):
                B(f"{podstrona}: <img {nazwa}> jest kandydatem LCP i ma loading=\"lazy\" (html-css-js.md §7)")
            # obrazy responsywne: plik > 1200 px w treści wymaga srcset/sizes
            # z wariantem mobilnym z manifestu (html-css-js.md §7; próba 2:
            # pełna strona główna 1,16 MB — telefon pobierał desktopowe piksele)
            szer_pliku = int(wym.group(1)) if wym else 0
            srcset = img.attrs.get("srcset")
            if srcset:
                for czesc in srcset.split(","):
                    u = czesc.strip().split()[0] if czesc.strip() else ""
                    if not u:
                        continue
                    if not u.split("?")[0].startswith("img/") or u.split("?")[0][4:] not in pliki_man:
                        B(f"{podstrona}: srcset {u} spoza manifestu grafik")
                    else:
                        pliki_wskazane.add(u.split("?")[0][4:])
                        _sprawdz_v(strona, u, podstrona, B)
                if not img.attrs.get("sizes"):
                    B(f"{podstrona}: <img {nazwa}> ma srcset bez sizes (html-css-js.md §7)")
            elif szer_pliku > 1200 and not any(n.tag in ("header", "footer") for n in rodzice(img)):
                slot_b = bare(r.get("Slot bazowy", "") or "")
                warianty = [n2 for n2, r2 in pliki_man.items()
                            if n2 != nazwa and slot_b and bare(r2.get("Slot bazowy", "") or "") == slot_b]
                if warianty:
                    B(f"{podstrona}: <img {nazwa}> ({szer_pliku} px) bez srcset/sizes, choć manifest "
                      f"ma wariant ({', '.join(warianty)}) — telefon pobiera desktopowe piksele "
                      "(html-css-js.md §7)")
                else:
                    B(f"{podstrona}: <img {nazwa}> szerszy niż 1200 px bez wariantu mobilnego "
                      "w manifeście → nieaktualne: grafiki (html-css-js.md §7)")
            if "alt" not in img.attrs:
                B(f"{podstrona}: <img {nazwa}> bez alt"); continue
            klucz_alt = bare(r["Alt-klucz (`tresc.md`)"])
            seg = seg_po_kluczu.get(f"zdjecia:{klucz_alt}.alt")
            if not seg:
                B(f"{podstrona}: alt-klucz {klucz_alt} bez wiersza w tresc.md")
            elif norm_tekst(html.unescape(img.attrs["alt"])) != seg["tekst"]:
                B(f"{podstrona}: alt <img {nazwa}> ≠ tresc.md")
            if img.attrs.get("loading") is None and img.attrs.get("fetchpriority") != "high":
                O(f"{podstrona}: <img {nazwa}> bez loading=lazy ani fetchpriority=high")
        # wideo
        for v in znajdz(p, "video"):
            for a in ("muted", "loop", "playsinline"):
                if a not in v.attrs:
                    B(f"{podstrona}: <video> bez {a}")
            if v.attrs.get("preload") != "none":
                B(f"{podstrona}: <video> bez preload=\"none\"")
            poster = (v.attrs.get("poster") or "").split("?")[0]
            if not poster.startswith("img/") or poster[4:] not in pliki_man:
                B(f"{podstrona}: <video> bez postera z manifestu")
            vid = v.attrs.get("id")
            if not vid or not any(w.tag == "button" and w.attrs.get("aria-controls") == vid for w in p.wszystkie):
                B(f"{podstrona}: <video> bez przycisku pauzy (button aria-controls)")
            if "aria-hidden" not in v.attrs and "aria-label" not in v.attrs:
                B(f"{podstrona}: <video> bez aria-hidden ani aria-label")
            srcs = [s.attrs.get("src", "").split("?")[0] for s in v.dzieci if isinstance(s, Wezel) and s.tag == "source"]
            if not any(any(bare(w["MP4"]) == s[4:] for w in wideo_man) for s in srcs if s.startswith("img/")):
                B(f"{podstrona}: <video> bez <source> z pliku MP4 z manifestu")
        # favicony
        fav = [(l.attrs.get("rel"), (l.attrs.get("href") or "").split("?")[0]) for l in znajdz(p, "link") if "icon" in (l.attrs.get("rel") or "")]
        fav_man = [r for r in mapa if r["Slot"].startswith("layout-favicon") and not r["ID wyniku / bez obrazu"].startswith("—")]
        if fav_man and not fav:
            B(f"{podstrona}: manifest ma favicony, HTML ich nie linkuje")
        if not fav_man and fav:
            B(f"{podstrona}: <link rel=icon> bez wyniku w manifeście (zastępcza favicona)")
        for rel, href in fav:
            if not href.startswith("img/") or href[4:] not in pliki_man:
                B(f"{podstrona}: favicona {href} spoza manifestu")
        # dosłowność: kontenery data-zrodlo
        for w in znajdz(p, "*") if False else [w for w in p.wszystkie if "data-zrodlo" in w.attrs]:
            k = w.attrs["data-zrodlo"]
            uzyte_zrodla.setdefault(k, []).append((podstrona, norm_tekst(w.tekst())))
            if k.startswith("ui:"):
                if k not in ui_teksty:
                    B(f"{podstrona}: {k} spoza inwentarza tekstów interfejsu")
                elif norm_tekst(w.tekst()) != ui_teksty[k] and w.tag not in ("input", "button") or (w.tag == "button" and norm_tekst(w.tekst()) not in (ui_teksty[k], "")):
                    if w.tag != "input":
                        B(f"{podstrona}: tekst {k} ≠ inwentarz ({norm_tekst(w.tekst())[:40]!r})")
            elif k.startswith("tresc:") or k.startswith("wspolne:") or k.startswith("zdjecia:"):
                seg = seg_po_kluczu.get(k)
                if not seg:
                    B(f"{podstrona}: {k} nie istnieje w tresc.md")
                elif k.startswith("tresc:") and not k.startswith(pref):
                    B(f"{podstrona}: {k} należy do innej podstrony")
                else:
                    if w.tag in ("input", "textarea", "select"):
                        continue  # etykiety/przykłady sprawdzane przez label/placeholder niżej
                    t = norm_tekst(w.tekst())
                    if w.tag == "a" and seg.get("cel") and t == seg["tekst"]:
                        pass
                    if t != seg["tekst"]:
                        B(f"{podstrona}: {k}: tekst ≠ tresc.md\n    HTML:  {t[:90]!r}\n    tresc: {seg['tekst'][:90]!r}")
            else:
                B(f"{podstrona}: nieznany typ klucza {k}")
        # użycia CTA nagłówka (tekst + czy w <header>) — rozliczenie po pętli
        cta_uzycia[podstrona] = [
            (norm_tekst(w.tekst()), any(n.tag == "header" for n in rodzice(w)))
            for w in p.wszystkie if w.attrs.get("data-zrodlo") == "ui:naglowek-cta"]
        # teksty poza kontenerami
        def tekstowe(w: Wezel, w_zrodle: bool):
            for d in w.dzieci:
                if isinstance(d, str):
                    t = re.sub(r"\s+", " ", d).strip()
                    if t and not w_zrodle and not INTERPUNKCJA.match(t) and w.tag not in ("script", "style", "title", "template", "noscript"):
                        B(f"{podstrona}: tekst poza data-zrodlo: {t[:60]!r} (<{w.tag}>)")
                else:
                    tekstowe(d, w_zrodle or "data-zrodlo" in d.attrs)
        if body:
            tekstowe(body[0], False)
        # placeholder / label formularza
        for inp in znajdz(p, "input") + znajdz(p, "textarea"):
            n = inp.attrs.get("name", "")
            if n and re.search(r"\s", n):
                B(f"{podstrona}: pole formularza name={n!r} ze spacją")
            ph = inp.attrs.get("placeholder")
            if ph:
                # placeholder porównywany z przykładem TEGO pola (nazwy po slugach,
                # bo tresc.md pisze „wiadomość", a HTML name="wiadomosc") — dopasowanie
                # „po zawartości do jakiegokolwiek przykładu" przepuszczało zamianę
                # przykładów między polami (przegląd 18.08.2026)
                seg = next((s for kk, s in seg_po_kluczu.items()
                            if kk.endswith(".przyklad") and ".pole." in kk
                            and _slug(kk.split(".pole.", 1)[1][:-len(".przyklad")]) == _slug(n)), None)
                if not seg:
                    B(f"{podstrona}: pole {n!r} ma placeholder {ph!r}, a tresc.md nie ma dla niego przykładu")
                elif norm_tekst(ph) != seg["tekst"]:
                    B(f"{podstrona}: placeholder pola {n!r} ({ph!r}) ≠ przykład z tresc.md ({seg['tekst'][:40]!r})")
        # figcaption z podpisem
        for fc in znajdz(p, "figcaption"):
            k = fc.attrs.get("data-zrodlo", "")
            if not k.startswith("zdjecia:") or not k.endswith(".podpis"):
                B(f"{podstrona}: <figcaption> bez data-zrodlo zdjecia:<plik>.podpis")
        # wagi — celowo surowy plik: liczy się to, co pobiera przeglądarka
        if len(txt_surowy.encode()) > 60_000:
            O(f"{podstrona}: HTML {len(txt_surowy.encode())} B > 60 KB")

    # ── kontrola odwrotna: każdy segment wyświetlany ma kontener ──
    for k, s in seg_po_kluczu.items():
        if not k.startswith("tresc:") or s.get("wyswietlany") is False or s.get("oczekuje") or not s["tekst"]:
            continue
        if "#wyszukiwarka." in k or ".stan." in k:
            continue  # tytuł/opis → <title>/<meta>; stany formularza → wyslij.php ($DANE) i JS — sprawdzane osobno
        if ".przyklad" in k or ".pole." in k and k.endswith(".etykieta"):
            # etykiety pól: kontener <label data-zrodlo>; przykłady: placeholder (sprawdzone wyżej)
            if k.endswith(".etykieta") and k not in uzyte_zrodla:
                B(f"segment {k} („{s['tekst'][:40]}”) nie ma kontenera na stronie")
            continue
        if k not in uzyte_zrodla:
            B(f"segment {k} („{s['tekst'][:40]}”) nie ma kontenera data-zrodlo na stronie")
        elif len(uzyte_zrodla[k]) > 1:
            B(f"segment {k} użyty {len(uzyte_zrodla[k])}× (ma być raz)")
    for k, s in seg_po_kluczu.items():
        if k.startswith("zdjecia:") and k.endswith(".podpis") and s["tekst"]:
            plik_zr = k[len("zdjecia:"):-len(".podpis")]
            uzyty = any(bare(r["Źródło (`docs/grafiki/`)"]) == plik_zr for r in pliki_man.values())
            if uzyty and k not in uzyte_zrodla:
                B(f"podpis {k} nie ma <figcaption data-zrodlo> na stronie")
    # docelowy (gotowy) → ma być użyty; podstawowy nie
    for k, s in seg_po_kluczu.items():
        if ".docelowy." in k and s.get("wariant") == "docelowy":
            pod = k.replace(".docelowy.", ".podstawowy.")
            if pod in uzyte_zrodla:
                B(f"{pod}: użyty wariant podstawowy, choć docelowy jest (gotowy)")

    # ── rozliczenie kompletności (format-strona.md, reguła 12) ──
    # Każdy slot z ## Mapa użycia grafiki.md i każde wykryte wymaganie wizualne
    # styl.md ma dokładnie jeden wiersz `użyte` (z miejscem) albo `zastrzeżenie`
    # (z powodem) — nic nie znika po cichu (próba 2: mozaika-4, ornament, CTA).
    def rozwin(poz: str) -> set[str]:
        """Tokeny slotów z komórki pozycji (z rozwinięciem `…-32/180/512`)."""
        tokeny: set[str] = set()
        for czlon in re.split(r"[\s,;+]+", re.sub(r"\([^)]*\)", " ", poz)):
            czlon = czlon.strip("`„”\"'.").strip()
            if not czlon:
                continue
            czesci = czlon.split("/")
            baza = czesci[0]
            tokeny.add(baza)
            prefiks = baza.rsplit("-", 1)[0] if "-" in baza else baza
            for c in czesci[1:]:
                tokeny.add(c)
                tokeny.add(f"{prefiks}-{c}")
        return tokeny

    wiersze_rozl: list[tuple[str, str, str]] = []
    for r in tabela(prot_txt, "Rozliczenie kompletności"):
        vals = [bare(v) for v in r.values()]
        if len(vals) < 2 or not vals[0] or vals[0] == "—":
            continue
        poz, stan = vals[0], vals[1]
        powod = vals[2] if len(vals) > 2 else ""
        wiersze_rozl.append((poz, stan, powod))
        if stan not in ("użyte", "zastrzeżenie"):
            B(f"docs/strona.md ## Rozliczenie kompletności: {poz!r} — stan {stan!r} "
              "(dozwolone: użyte | zastrzeżenie — reguła 12)")
        elif not powod.strip() or powod.strip() == "—":
            B(f"docs/strona.md ## Rozliczenie kompletności: {poz!r} — "
              f"{'użyte bez miejsca w HTML' if stan == 'użyte' else 'zastrzeżenie bez powodu'} (reguła 12)")
    sloty_mapy = [bare(r["Slot"]) for r in mapa]
    bez_obrazu = {bare(r["Slot"]) for r in mapa if r["ID wyniku / bez obrazu"].startswith("—")}
    for slot in sloty_mapy:
        pasujace = [w_ for w_ in wiersze_rozl if slot in rozwin(w_[0])]
        if not pasujace:
            B(f"docs/strona.md ## Rozliczenie kompletności: slot {slot} bez wiersza "
              "(użyte albo zastrzeżenie — reguła 12)")
        elif len(pasujace) > 1:
            B(f"docs/strona.md ## Rozliczenie kompletności: slot {slot} ma {len(pasujace)} wierszy "
              "(ma być dokładnie jeden — reguła 12)")
        elif pasujace[0][1] == "użyte" and slot in bez_obrazu:
            B(f"docs/strona.md ## Rozliczenie kompletności: slot {slot} oznaczony „użyte”, "
              "a manifest mówi „bez obrazu”")
    for wym in wymagania_styl.values():
        pasujace = [w_ for w_ in wiersze_rozl if any(s in w_[0].lower() for s in wym["szukaj"])]
        if not pasujace:
            B(f"docs/strona.md ## Rozliczenie kompletności: wymaganie wizualne styl.md — "
              f"{wym['etykieta']} — bez wiersza (użyte albo zastrzeżenie — reguła 12)")
        elif len(pasujace) > 1:
            B(f"docs/strona.md ## Rozliczenie kompletności: {wym['etykieta']} ma "
              f"{len(pasujace)} wierszy (ma być dokładnie jeden — reguła 12)")
    styl_norm = re.sub(r"\s+", " ", styl_txt.lower())
    for poz, stan, powod in wiersze_rozl:
        znany = any(slot in rozwin(poz) for slot in sloty_mapy) or any(
            s in poz.lower() for wym in wymagania_styl.values() for s in wym["szukaj"])
        if not znany:
            fraza = re.sub(r"\s+", " ", re.sub(r"\([^)]*\)", " ", poz)).strip().lower()
            if not fraza or fraza not in styl_norm:
                B(f"docs/strona.md ## Rozliczenie kompletności: wiersz {poz!r} bez pozycji "
                  "(nie jest slotem z grafiki.md ani wymaganiem ze styl.md — reguła 12)")
    # sieroty: plik z manifestu bez żadnej referencji w HTML/CSS (R12: mozaika-4)
    zastrzezone_tokeny: set[str] = set()
    for poz, stan, powod in wiersze_rozl:
        if stan == "zastrzeżenie":
            zastrzezone_tokeny |= rozwin(poz)
    for nazwa, r in pliki_man.items():
        if nazwa in pliki_wskazane:
            continue
        id_wyn = bare(r.get("ID wyniku", "") or "")
        slot_b = bare(r.get("Slot bazowy", "") or "")
        if {id_wyn, slot_b} & zastrzezone_tokeny:
            continue
        B(f"strona/img/{nazwa} (slot {slot_b or '?'}) nie ma żadnej referencji w HTML/CSS — "
          "sierota bez zastrzeżenia w ## Rozliczenie kompletności (reguła 12)")
    html_raz = "\n".join(html_surowe)
    # ornament: wiersz „użyte” musi mieć pokrycie w HTML (R14: ostylowany, nieużyty)
    if "ornament" in wymagania_styl:
        wiersz_orn = next((w_ for w_ in wiersze_rozl if "ornament" in w_[0].lower()), None)
        if wiersz_orn and wiersz_orn[1] == "użyte" and not re.search(r"class=[\"'][^\"']*ornament", html_raz):
            B("styl.md zamawia ornament i rozliczenie mówi „użyte”, a żaden element HTML "
              "nie ma klasy z „ornament” (reguła 12; R14)")
    # CTA nagłówka: tylko gdy styl.md go zamawia; tekst dosłownie z cudzysłowu
    # (html-css-js.md §1; R13 — CTA bez klucza zniknął bez śladu)
    cta = wymagania_styl.get("cta-naglowka")
    if cta:
        if "ui:naglowek-cta" in ui_teksty and ui_teksty["ui:naglowek-cta"] != norm_tekst(cta["tekst"]):
            B(f"docs/strona.md ## Teksty interfejsu: ui:naglowek-cta = "
              f"{ui_teksty['ui:naglowek-cta']!r} ≠ cudzysłów ze styl.md ({cta['tekst']!r})")
        cta_zastrzezony = any(stan == "zastrzeżenie" and any(s in poz.lower() for s in cta["szukaj"])
                              for poz, stan, powod in wiersze_rozl)
        for podstrona in podstrony:
            if podstrona not in cta_uzycia:
                continue
            els = cta_uzycia[podstrona]
            if not els and not cta_zastrzezony:
                B(f"{podstrona}: styl.md zamawia przycisk CTA w nagłówku („{cta['tekst']}”), "
                  "a strona go nie ma (ui:naglowek-cta) — użycie albo zastrzeżenie "
                  "w ## Rozliczenie kompletności (reguła 12)")
            for tekst_el, w_naglowku in els:
                if tekst_el != norm_tekst(cta["tekst"]):
                    B(f"{podstrona}: tekst ui:naglowek-cta {tekst_el!r} ≠ cudzysłów ze styl.md "
                      f"({cta['tekst']!r})")
                if not w_naglowku:
                    B(f"{podstrona}: ui:naglowek-cta poza <header> — przycisk CTA należy "
                      "do nagłówka strony (html-css-js.md §1)")
    else:
        for podstrona, els in cta_uzycia.items():
            if els:
                B(f"{podstrona}: ui:naglowek-cta użyty, a styl.md nie zamawia przycisku CTA "
                  "w nagłówku (html-css-js.md §1: brak zamówienia = brak przycisku)")
    # przycisk drugorzędny: tło DOSŁOWNIE z umowy — transparent, gdy styl.md
    # mówi „tło przezroczyste" (html-css-js.md §4; R31 — podręcznik nadpisał umowę)
    if sec_przezroczysty:
        sec_bloki = []
        for blok in re.finditer(r"([^{}]+)\{([^}]*)\}", css_bez_kom):
            for s1 in blok.group(1).split(","):
                if s1.strip().endswith(".przycisk--drugi"):
                    sec_bloki.append(blok.group(2))
        przezroczysty_w_css = any(re.search(r"background(?:-color)?\s*:\s*transparent\b", b)
                                  for b in sec_bloki)
        if (sec_bloki or "przycisk--drugi" in html_raz) and not przezroczysty_w_css:
            B("css: .przycisk--drugi bez background: transparent, a styl.md mówi "
              "„tło przezroczyste” (html-css-js.md §4 — tokeny komponentu 1:1 z umową)")

    # ── wynik ──
    for b in bledy:
        print("BŁĄD:", b)
    for o in ostrz:
        print("OSTRZEŻENIE:", o)
    for n in niezm:
        print("NIE ZMIERZONO:", n)
    print(f"Wynik: {len(bledy)} błędów, {len(ostrz)} ostrzeżeń, {len(niezm)} niezmierzonych")
    return 1 if bledy else 0


def _slug(s: str) -> str:
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def _sprawdz_v(baza: Path, u: str, gdzie: str, B):
    """Lokalny zasób musi mieć ?v=<8 znaków SHA-256 pliku>."""
    # "%23" to zakodowany "#": odwołanie wewnątrz dokumentu (np. url(%23filtr)
    # w inline SVG w data: URI) — nie jest plikiem do sprawdzenia
    if u.startswith(("mailto:", "tel:", "#", "data:", "%23")) or u.endswith(".html") or ".html#" in u or ".html?" in u or u.endswith(".php"):
        return
    sciezka, _, q = u.partition("?")
    plik = (baza / sciezka).resolve()
    if not plik.is_file():
        # spróbuj względem strona/
        alt = (baza.parent / sciezka).resolve() if baza.name == "css" else None
        if alt and alt.is_file():
            plik = alt
        else:
            B(f"{gdzie}: zasób {u} nie istnieje"); return
    m = re.match(r"v=([0-9a-f]{8})$", q)
    if not m:
        B(f"{gdzie}: zasób {u} bez ?v=<hash>"); return
    if sha256(plik)[:8] != m.group(1):
        B(f"{gdzie}: zasób {u} — ?v= ≠ hash pliku (stara wersja w cache)")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
