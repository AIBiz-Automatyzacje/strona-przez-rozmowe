#!/usr/bin/env python3
"""Read-only lint for docs/grafiki.md and its audited outputs (stdlib only)."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import struct
import sys
from pathlib import Path


ALLOWED_OPERATIONS = (
    re.compile(r"normalizacja orientacji EXIF [2-8][→>-]+1$"),
    re.compile(r"skalowanie \d+[→>-]+\d+$"),
    re.compile(r"kadr brzegów: \d+/\d+/\d+/\d+ px$"),
    re.compile(r"przycięcie marginesów \(zapas \d+ px\)$"),
    re.compile(r"osadzenie na przezroczystym płótnie \d+[×x]\d+$"),
    re.compile(r"konwersja do jpg q\d+$"),
    re.compile(r"konwersja do png$"),
    re.compile(r"konwersja profilu do sRGB$"),
    re.compile(r"metadane prywatne usunięte$"),
    re.compile(r"wygenerowane — .+$"),
)
EVIDENCE_ROLES = ("realizacja", "przed-po", "dowód", "galeria realizacji")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def split_row(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def bare(value: str) -> str:
    """Strip a single pair of backticks wrapping the whole cell (Markdown formatting, not content)."""
    value = value.strip()
    if len(value) >= 2 and value[0] == "`" and value[-1] == "`":
        return value[1:-1].strip()
    return value


def section_text(text: str, heading: str) -> str:
    """Cały tekst sekcji `## heading` (tabela + notatki pod nią) do następnego `## `."""
    match = re.search(rf"^## {re.escape(heading)}\s*$", text, re.M)
    if not match:
        return ""
    body = text[match.end() :]
    return re.split(r"^## ", body, maxsplit=1, flags=re.M)[0]


# Decyzja 17.08.2026: skill nie podaje kwot — kolumny zgody niosą wyłącznie ślad zgody,
# a w całej sekcji (także w notatkach pod tabelą) nie ma walut, kredytów ani szacunków.
CONSENT_RE = re.compile(r"^zgoda właściciela \d{2}\.\d{2}\.\d{4}$")
AMOUNT_RE = re.compile(
    r"\$|€|\bzł\b|\bPLN\b|\bUSD\b|kredyt|≈|\bok\.\s*\d|\d[\d,.]*\s*(?:zł|\$|€|PLN|USD)\b",
    re.I,
)


def table(text: str, heading: str) -> list[dict[str, str]]:
    match = re.search(rf"^## {re.escape(heading)}\s*$", text, re.M)
    if not match:
        return []
    body = text[match.end() :]
    body = re.split(r"^## ", body, maxsplit=1, flags=re.M)[0]
    lines = [line for line in body.splitlines() if line.strip()]
    for index in range(len(lines) - 1):
        if lines[index].lstrip().startswith("|") and re.match(r"^\s*\|?\s*:?-{3,}", lines[index + 1]):
            headers = split_row(lines[index])
            rows = []
            for line in lines[index + 2 :]:
                if not line.lstrip().startswith("|"):
                    break
                cells = split_row(line)
                if len(cells) == len(headers):
                    rows.append(dict(zip(headers, cells)))
            return rows
    return []


def image_info(path: Path) -> tuple[str, int, int]:
    data = path.read_bytes()
    if data.startswith(b"\x89PNG\r\n\x1a\n") and len(data) >= 24:
        width, height = struct.unpack(">II", data[16:24])
        return "png", width, height
    if data.startswith(b"\xff\xd8\xff"):
        offset = 2
        while offset + 9 < len(data):
            if data[offset] != 0xFF:
                offset += 1
                continue
            marker = data[offset + 1]
            offset += 2
            if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
                continue
            if offset + 2 > len(data):
                break
            length = struct.unpack(">H", data[offset : offset + 2])[0]
            if marker in {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}:
                height, width = struct.unpack(">HH", data[offset + 3 : offset + 7])
                return "jpeg", width, height
            offset += length
    raise ValueError("magic bytes nie są obsługiwanym PNG/JPEG")


def dimensions(value: str) -> tuple[int, int] | None:
    match = re.fullmatch(r"(\d+)×(\d+)", value.replace(" ", ""))
    return (int(match.group(1)), int(match.group(2))) if match else None


def project_path(root: Path, value: str) -> Path:
    path = Path(value)
    return path.resolve() if path.is_absolute() else (root / path).resolve()


def is_inside(path: Path, parent: Path) -> bool:
    try:
        path.resolve().relative_to(parent.resolve())
        return True
    except ValueError:
        return False


def is_mp4(path: Path) -> bool:
    with path.open("rb") as handle:
        header = handle.read(12)
    return len(header) >= 12 and header[4:8] == b"ftyp"


def parse_opisy(text: str) -> tuple[dict[str, str], list[str]]:
    """Statusy per plik oraz lista wierszy, które leżą POZA tabelą ewidencji.

    Wiersz `| plik | … |` doklejony po akapicie (np. `cat >>` na końcu pliku)
    nie jest w Markdownie częścią tabeli — inny skill, który parsuje tabelę,
    go nie zobaczy (próba 2, 17.08.2026). Status takiego wiersza nadal jest
    zwracany, żeby błąd był jeden (położenie), a nie dwa.
    """
    result: dict[str, str] = {}
    stray: list[str] = []
    lines = text.splitlines()
    in_table = False
    for index, line in enumerate(lines):
        stripped = line.lstrip()
        if not stripped.startswith("|"):
            in_table = False
            continue
        cells = split_row(line)
        next_line = lines[index + 1] if index + 1 < len(lines) else ""
        if not in_table and re.match(r"^\s*\|?\s*:?-{3,}", next_line):
            in_table = True  # wiersz nagłówka; separator jest następny
            continue
        if re.match(r"^\s*\|?\s*:?-{3,}", line):
            continue
        if len(cells) == 4 and cells[0] not in ("Plik", "---"):
            name = cells[0].strip("`")
            result[name] = cells[2]
            if not in_table:
                stray.append(name)
    return result, stray


# Budżety wagi zależne od roli pliku na stronie (references/narzedzia.md §3).
LIMITY_ROLI = {
    "logo": 40_000,
    "dekoracja": 150_000,
    "poster": 200_000,
    "lcp": 200_000,
    "dowod": 350_000,
}


def rola_wyniku(result_id: str, row: dict) -> str:
    """Rola pliku na stronie — z ID wyniku i uwag manifestu, nie z formatu."""
    ident = result_id.lower()
    uwaga = bare(row.get("Uwaga dla budowy", "")).lower()
    if ident.startswith("logo-") or "logo" in ident:
        return "logo"
    if ident.startswith("favicon") or "favicon" in ident:
        return "favicon"
    if "poster" in ident:
        return "poster"
    if ident.startswith("ilu-") or "dekorac" in uwaga or "ilustracja" in ident:
        return "dekoracja"
    if "fetchpriority" in uwaga or "lcp" in uwaga or "priorytet 1" in uwaga:
        return "lcp"
    return "dowod"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", nargs="?", default=".", help="folder projektu zawierający docs/ i strona/")
    args = parser.parse_args()
    root = Path(args.project).resolve()
    manifest_path = root / "docs" / "grafiki.md"
    errors: list[str] = []
    warnings: list[str] = []

    if not manifest_path.is_file():
        print(f"BŁĄD: brak {manifest_path}")
        return 1
    text = manifest_path.read_text(encoding="utf-8")
    status_path = root / "docs" / "status.md"
    status_text = status_path.read_text(encoding="utf-8") if status_path.is_file() else ""
    stale_match = re.search(r"^nieaktualne:\s*(.+?)\s*$", status_text, re.M)
    stale = {
        item.strip() for item in stale_match.group(1).split(",")
    } if stale_match and stale_match.group(1).strip() != "—" else set()
    if not re.search(r"^schema:\s*grafiki/v1\s*$", text, re.M):
        errors.append("brak dokładnego `schema: grafiki/v1`")

    files = table(text, "Pliki")
    usage = table(text, "Mapa użycia")
    operations = table(text, "Operacje")
    outside = table(text, "Poza stroną")
    generated = table(text, "Wygenerowane")
    videos = table(text, "Wideo")
    no_files = bool(re.search(r"^Brak plików wynikowych:\s*tak\s*$", text, re.M))
    if not files and not no_files:
        errors.append("## Pliki: brak tabeli i brak jawnego `Brak plików wynikowych: tak`")
    if not usage:
        errors.append("## Mapa użycia: brak rozliczonych slotów")

    ids: dict[str, dict[str, str]] = {}
    outputs: set[Path] = set()
    required_file_headers = {
        "ID wyniku", "Slot bazowy", "Wariant", "Źródło (`docs/grafiki/`)",
        "Wynik (`strona/img/`)", "Wymiary px", "Render px", "Waga B",
        "Alt-klucz (`tresc.md`)", "Pochodzenie", "Audyt",
    }
    if files and set(files[0]) != required_file_headers:
        errors.append("## Pliki: nagłówki nie są dokładnie zgodne z grafiki/v1")
    required_usage_headers = {
        "Slot", "Kolejność", "Podstrona", "Sekcja (id)", "Rola",
        "ID wyniku / bez obrazu", "Źródło decyzji", "Uwaga dla budowy",
    }
    if usage and set(usage[0]) != required_usage_headers:
        errors.append("## Mapa użycia: nagłówki nie są dokładnie zgodne z grafiki/v1")
    required_operation_headers = {
        "ID wyniku", "Operacje (dokładnie jak w rekordzie audytu)",
        "SHA-256 wejścia", "SHA-256 wyniku", "Kontrola",
    }
    if operations and set(operations[0]) != required_operation_headers:
        errors.append("## Operacje: nagłówki nie są dokładnie zgodne z grafiki/v1")
    required_outside_headers = {
        "Plik źródłowy", "Aktualny status (`opisy.md`)", "Powód", "Źródło decyzji",
    }
    if outside and set(outside[0]) != required_outside_headers:
        errors.append("## Poza stroną: nagłówki nie są dokładnie zgodne z grafiki/v1")
    required_generated_headers = {
        "ID wyniku", "Slot", "Model", "Prompt (dosłownie)", "Proporcje",
        "Koszt zaakceptowany", "Task ID", "Plik stanu", "Ograniczenie użycia",
    }
    if generated and set(generated[0]) != required_generated_headers:
        errors.append("## Wygenerowane: nagłówki nie są dokładnie zgodne z grafiki/v1")
    required_video_headers = {
        "Slot", "Kolejność", "Podstrona", "Sekcja", "MP4",
        "Poster (ID wyniku)", "Wymiary px", "Czas s", "Waga B", "Model",
        "Prompt", "Koszt", "Task ID", "Plik stanu",
    }
    if videos and set(videos[0]) != required_video_headers:
        errors.append("## Wideo: nagłówki nie są dokładnie zgodne z grafiki/v1")

    # Bez kwot (decyzja 17.08.2026): ślad zgody dokładnie `zgoda właściciela DD.MM.RRRR`,
    # żadnej waluty/kredytu/szacunku nigdzie w ## Wygenerowane ani ## Wideo.
    for row in generated:
        consent = bare(row.get("Koszt zaakceptowany", ""))
        if not CONSENT_RE.match(consent):
            errors.append(
                f"wygenerowane {row.get('ID wyniku', '?')}: kolumna „Koszt zaakceptowany” ma być "
                f"dokładnie `zgoda właściciela DD.MM.RRRR` (bez kwot), jest: {consent!r}"
            )
    for row in videos:
        consent = bare(row.get("Koszt", ""))
        if not CONSENT_RE.match(consent):
            errors.append(
                f"wideo {row.get('Slot', '?')}: kolumna „Koszt” ma być dokładnie "
                f"`zgoda właściciela DD.MM.RRRR` (bez kwot), jest: {consent!r}"
            )
    for heading in ("Wygenerowane", "Wideo"):
        for line_no, line in enumerate(section_text(text, heading).splitlines(), start=1):
            hit = AMOUNT_RE.search(line)
            if hit:
                errors.append(
                    f"## {heading}: kwota/waluta/szacunek kosztu ({hit.group(0)!r}) — skill nie zapisuje kwot; "
                    f"zostaw tylko `zgoda właściciela DD.MM.RRRR` (linia sekcji {line_no})"
                )

    operation_ids = [row.get("ID wyniku", "") for row in operations]
    if len(operation_ids) != len(set(operation_ids)):
        errors.append("## Operacje: zduplikowany ID wyniku")
    op_by_id = {row.get("ID wyniku", ""): row for row in operations}
    opisy_path = root / "docs" / "grafiki" / "opisy.md"
    opisy, stray_rows = parse_opisy(opisy_path.read_text(encoding="utf-8")) if opisy_path.is_file() else ({}, [])
    for name in stray_rows:
        errors.append(f"opisy.md: wiersz {name} leży poza tabelą ewidencji (doklejony po tekście) — przenieś go do tabeli")
    tresc_path = root / "docs" / "tresc.md"
    tresc_keys: set[str] = set()
    if tresc_path.is_file():
        for line in tresc_path.read_text(encoding="utf-8").splitlines():
            if line.lstrip().startswith("|"):
                cells = split_row(line)
                # tabela zdjęć ma 3 kolumny (format sprzed 18.08.2026) albo 5
                # (z etykietami stron składanki) — obie niosą alt-klucz w pierwszej
                if len(cells) in (3, 5) and cells[0] not in ("Plik (istniejąca nazwa)", "---"):
                    tresc_keys.add(cells[0].strip("`"))
    outside_sources = {row.get("Plik źródłowy", "") for row in outside}

    for row in files:
        result_id = row.get("ID wyniku", "")
        if not result_id or result_id in ids:
            errors.append(f"duplikat/pusty ID wyniku: {result_id!r}")
            continue
        ids[result_id] = row
        if row.get("Pochodzenie") not in {"własne", "wygenerowane"}:
            errors.append(f"{result_id}: Pochodzenie musi być własne albo wygenerowane")
        source_name = row.get("Źródło (`docs/grafiki/`)", "")
        alt_key = row.get("Alt-klucz (`tresc.md`)", "")
        if not tresc_path.is_file() or alt_key not in tresc_keys:
            message = f"{result_id}: Alt-klucz {alt_key!r} nie istnieje w tresc.md"
            if "tresc" in stale:
                warnings.append(message + "; dozwolone przejściowo, budowa zablokowana")
            else:
                errors.append(message)
        if not source_name or source_name == "—":
            errors.append(f"{result_id}: brak pliku źródłowego")
        elif opisy.get(source_name) != "dopuszczone":
            errors.append(f"{result_id}: źródło {source_name} nie ma statusu dopuszczone")
        if source_name in outside_sources:
            errors.append(f"{result_id}: źródło {source_name} jest równocześnie w Poza stroną")

        output_rel = row.get("Wynik (`strona/img/`)", "")
        output = (root / "strona" / "img" / output_rel).resolve()
        if not is_inside(output, root / "strona" / "img"):
            errors.append(f"{result_id}: wynik wychodzi poza strona/img")
            continue
        if output in outputs:
            errors.append(f"dwa ID wskazują ten sam plik wynikowy: {output_rel}")
        outputs.add(output)
        if not output.is_file():
            errors.append(f"{result_id}: brak wyniku {output_rel}")
            continue
        try:
            fmt, width, height = image_info(output)
        except ValueError as exc:
            errors.append(f"{result_id}: {exc}")
            continue
        expected_ext = output.suffix.lower()
        if (fmt == "png" and expected_ext != ".png") or (fmt == "jpeg" and expected_ext not in (".jpg", ".jpeg")):
            errors.append(f"{result_id}: rozszerzenie nie zgadza się z magic bytes ({fmt})")
        expected_dims = dimensions(row.get("Wymiary px", ""))
        if expected_dims != (width, height):
            errors.append(f"{result_id}: manifest {expected_dims}, plik {(width, height)}")
        try:
            weight = int(row.get("Waga B", ""))
        except ValueError:
            weight = -1
        if weight != output.stat().st_size:
            errors.append(f"{result_id}: waga manifestu {weight} != {output.stat().st_size}")
        # ── budżety zależne od ROLI, nie od kategorii pliku (audyt 18.08.2026) ──
        # Do tej daty logo 161 KB przechodziło jako „ostrzeżenie", mimo że miało
        # 8,7× większą szerokość naturalną niż miejsce, w którym się wyświetlało.
        # Plik ocenia się według pracy, którą wykonuje na stronie.
        rola = rola_wyniku(result_id, row)
        limit = LIMITY_ROLI.get(rola)
        if limit and weight > limit:
            komunikat = (f"{result_id}: {rola} waży {weight // 1000} KB, limit {limit // 1000} KB "
                         "— ten plik nie niesie dowodu, a odbiera pasmo temu, który go niesie")
            if rola == "dowod":
                warnings.append(f"{result_id}: dowód przekracza {limit // 1000} KB "
                                "(czytelność plam ważniejsza niż bajty — sprawdź, czy da się zejść)")
            else:
                errors.append(komunikat)
        # nadmiar rozdzielczości wobec miejsca renderowania (kolumna manifestu)
        render = dimensions(row.get("Render px", "")) if row.get("Render px") else None
        if render and render[0]:
            krotnosc = width / render[0]
            if krotnosc > 2.5:
                tekst = (f"{result_id}: plik jest {krotnosc:.1f}× szerszy niż miejsce, "
                         f"w którym się wyświetla ({width} px na {render[0]} px; limit 2,5×)")
                if rola == "dowod":
                    warnings.append(tekst + " — wyjątek dla dowodu, zapisz go jawnie")
                else:
                    errors.append(tekst)

        audit_rel = row.get("Audyt", "")
        audit = root / audit_rel
        if not audit.is_file():
            errors.append(f"{result_id}: brak audytu {audit_rel}")
            continue
        try:
            record = json.loads(audit.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{result_id}: uszkodzony audyt: {exc}")
            continue
        actual_hash = sha256(output)
        if record.get("output", {}).get("sha256") != actual_hash:
            errors.append(f"{result_id}: SHA-256 wyniku nie zgadza się z audytem")
        if record.get("output", {}).get("width") != width or record.get("output", {}).get("height") != height:
            errors.append(f"{result_id}: wymiary audytu nie zgadzają się z plikiem")
        if record.get("output", {}).get("format") != fmt:
            errors.append(f"{result_id}: format audytu nie zgadza się z magic bytes")
        if record.get("sourceName") != source_name:
            errors.append(f"{result_id}: sourceName audytu != Źródło manifestu")
        if record.get("schema") != 1:
            errors.append(f"{result_id}: nieobsługiwany schema audytu")
        tool = record.get("tool", "")
        if (
            tool.startswith("obrobka-windows/") and tool.endswith("-untested")
        ) or record.get("verification", {}).get("windowsAcceptance") == "PENDING":
            errors.append(f"{result_id}: wynik Windows powstał gałęzią bez testu akceptacyjnego")
        elif not re.fullmatch(r"obrobka-macos/\d+\.\d+\.\d+", tool) and not re.fullmatch(r"obrobka-windows/\d+\.\d+\.\d+", tool):
            errors.append(f"{result_id}: nieznane narzędzie audytu {tool!r}")
        if tool.startswith("obrobka-macos/"):
            verification = record.get("verification", {})
            if verification.get("forbiddenMetadata") != [] or verification.get("orientation") != 1:
                errors.append(f"{result_id}: audyt nie potwierdza czystych metadanych/orientacji")
            if record.get("parameters", {}).get("outputColorSpace") != "sRGB":
                errors.append(f"{result_id}: audyt nie potwierdza sRGB")
        source = (root / "docs" / "grafiki" / source_name).resolve()
        source_root = (root / "docs" / "grafiki").resolve()
        if not is_inside(source, source_root):
            errors.append(f"{result_id}: źródło wychodzi poza docs/grafiki")
        elif not source.is_file():
            errors.append(f"{result_id}: brak źródła docs/grafiki/{source_name}")
        elif record.get("input", {}).get("sha256") != sha256(source):
            errors.append(f"{result_id}: SHA-256 źródła nie zgadza się z audytem")
        audit_input_path = record.get("input", {}).get("path", "")
        audit_output_path = record.get("output", {}).get("path", "")
        if not audit_input_path or project_path(root, audit_input_path) != source:
            errors.append(f"{result_id}: ścieżka wejścia audytu != źródło manifestu")
        if not audit_output_path or project_path(root, audit_output_path) != output.resolve():
            errors.append(f"{result_id}: ścieżka wyjścia audytu != wynik manifestu")
        input_width = record.get("input", {}).get("width")
        input_height = record.get("input", {}).get("height")
        canvas_square = record.get("parameters", {}).get("canvasSquare")
        if canvas_square is not None:
            content_width = record.get("verification", {}).get("renderedContentWidth")
            content_height = record.get("verification", {}).get("renderedContentHeight")
            computed_no_upscale = (
                isinstance(input_width, int) and isinstance(input_height, int)
                and isinstance(content_width, int) and isinstance(content_height, int)
                and max(content_width, content_height) <= max(input_width, input_height)
                and width == height == canvas_square
            )
        else:
            computed_no_upscale = (
                isinstance(input_width, int) and isinstance(input_height, int)
                and max(width, height) <= max(input_width, input_height)
            )
        if record.get("verification", {}).get("noUpscale") is not True or not computed_no_upscale:
            errors.append(f"{result_id}: audyt nie potwierdza noUpscale")
        record_ops = record.get("operations", [])
        for operation in record_ops:
            if not any(pattern.fullmatch(operation) for pattern in ALLOWED_OPERATIONS):
                errors.append(f"{result_id}: operacja spoza słownika: {operation}")
            if operation.startswith("osadzenie na przezroczystym płótnie ") and not result_id.startswith(("logo-", "favicon-")):
                errors.append(f"{result_id}: kwadratowe płótno jest dozwolone tylko dla logo/favicon")
        op_row = op_by_id.get(result_id)
        if not op_row:
            errors.append(f"{result_id}: brak wiersza ## Operacje")
        else:
            if bare(op_row.get("Operacje (dokładnie jak w rekordzie audytu)", "")) != "; ".join(record_ops):
                errors.append(f"{result_id}: operacje manifestu != audyt")
            input_hash = record.get("input", {}).get("sha256", "")
            if bare(op_row.get("SHA-256 wejścia", "")) != input_hash or not re.fullmatch(r"[0-9a-f]{64}", input_hash):
                errors.append(f"{result_id}: hash wejścia w ## Operacje != audyt/źródło")
            if bare(op_row.get("SHA-256 wyniku", "")) != actual_hash:
                errors.append(f"{result_id}: hash w ## Operacje != plik")

    video_slots: set[str] = set()
    video_outputs: set[Path] = set()
    for row in videos:
        slot = row.get("Slot", "")
        if not slot or slot in video_slots:
            errors.append(f"wideo: duplikat/pusty slot {slot!r}")
        video_slots.add(slot)
        mp4_rel = row.get("MP4", "")
        mp4 = (root / "strona" / "img" / mp4_rel).resolve()
        if not is_inside(mp4, root / "strona" / "img"):
            errors.append(f"wideo {slot}: MP4 wychodzi poza strona/img")
        elif not mp4.is_file():
            errors.append(f"wideo {slot}: brak MP4 {mp4_rel}")
        else:
            video_outputs.add(mp4)
            if mp4.suffix.lower() != ".mp4" or not is_mp4(mp4):
                errors.append(f"wideo {slot}: rozszerzenie/magic bytes nie są MP4")
            try:
                video_weight = int(row.get("Waga B", ""))
            except ValueError:
                video_weight = -1
            if video_weight != mp4.stat().st_size:
                errors.append(f"wideo {slot}: waga manifestu {video_weight} != {mp4.stat().st_size}")
            # Wideo odtwarzane automatycznie leży w ścieżce krytycznej: 1,73 MB
            # dekoracji konkurowało o pasmo z materiałem dowodowym (18.08.2026).
            auto = "odroczone" not in bare(row.get("Uwaga dla budowy", "")).lower()
            if auto and video_weight > 1_000_000:
                errors.append(f"wideo {slot}: MP4 {video_weight // 1000} KB przy automatycznym "
                              "odtwarzaniu (limit 1 MB) — większe wideo tylko odroczone albo na żądanie")
            elif video_weight > 3_000_000:
                warnings.append(f"wideo {slot}: MP4 przekracza 3 MB")
        if not dimensions(row.get("Wymiary px", "")):
            errors.append(f"wideo {slot}: nieprawidłowe wymiary")
        try:
            if float(row.get("Czas s", "").replace(",", ".")) <= 0:
                raise ValueError
        except ValueError:
            errors.append(f"wideo {slot}: Czas s nie jest dodatnią liczbą")
        poster = row.get("Poster (ID wyniku)", "")
        if poster not in ids:
            errors.append(f"wideo {slot}: nieznany poster {poster}")
        task_id = row.get("Task ID", "")
        task_rel = row.get("Plik stanu", "")
        task_path = project_path(root, task_rel) if task_rel else root
        if not task_rel or not is_inside(task_path, root / "docs" / "grafiki" / ".zadania"):
            errors.append(f"wideo {slot}: plik stanu musi być w docs/grafiki/.zadania")
        elif not task_path.is_file():
            errors.append(f"wideo {slot}: brak pliku stanu {task_rel}")
        else:
            try:
                state = json.loads(task_path.read_text(encoding="utf-8"))
                if not task_id or state.get("task_id") != task_id:
                    errors.append(f"wideo {slot}: Task ID != plik stanu")
            except (OSError, json.JSONDecodeError) as exc:
                errors.append(f"wideo {slot}: uszkodzony plik stanu: {exc}")

    generated_row_ids: set[str] = set()
    for row in generated:
        result_id = row.get("ID wyniku", "")
        if not result_id or result_id in generated_row_ids:
            errors.append(f"wygenerowane: duplikat/pusty ID {result_id!r}")
        generated_row_ids.add(result_id)
        if result_id not in ids or ids.get(result_id, {}).get("Pochodzenie") != "wygenerowane":
            errors.append(f"wygenerowane: {result_id} nie wskazuje wyniku o pochodzeniu wygenerowane")
        task_id = row.get("Task ID", "")
        task_rel = row.get("Plik stanu", "")
        task_path = project_path(root, task_rel) if task_rel else root
        if not task_rel or not is_inside(task_path, root / "docs" / "grafiki" / ".zadania"):
            errors.append(f"wygenerowane {result_id}: plik stanu musi być w docs/grafiki/.zadania")
        elif not task_path.is_file():
            errors.append(f"wygenerowane {result_id}: brak pliku stanu {task_rel}")
        else:
            try:
                state = json.loads(task_path.read_text(encoding="utf-8"))
                if not task_id or state.get("task_id") != task_id:
                    errors.append(f"wygenerowane {result_id}: Task ID != plik stanu")
            except (OSError, json.JSONDecodeError) as exc:
                errors.append(f"wygenerowane {result_id}: uszkodzony plik stanu: {exc}")
    generated_file_ids = {
        result_id for result_id, row in ids.items() if row.get("Pochodzenie") == "wygenerowane"
    }
    for result_id in sorted(generated_file_ids - generated_row_ids):
        errors.append(f"{result_id}: brak wiersza w ## Wygenerowane")
    for result_id in sorted(generated_row_ids - generated_file_ids):
        errors.append(f"{result_id}: ## Wygenerowane bez wyniku wygenerowanego")

    slots: set[str] = set()
    orders: set[int] = set()
    used_ids: set[str] = set()
    used_video_slots: set[str] = set()
    for row in usage:
        slot = row.get("Slot", "")
        if not slot or slot in slots:
            errors.append(f"duplikat/pusty slot: {slot!r}")
        slots.add(slot)
        try:
            order = int(row.get("Kolejność", ""))
            if order in orders:
                errors.append(f"duplikat kolejności: {order}")
            orders.add(order)
        except ValueError:
            errors.append(f"{slot}: Kolejność nie jest liczbą")
        selected = row.get("ID wyniku / bez obrazu", "")
        if selected.startswith("— (bez obrazu)"):
            if not row.get("Źródło decyzji") or not row.get("Uwaga dla budowy"):
                errors.append(f"{slot}: bez obrazu bez źródła/powodu")
            continue
        if selected.startswith("wideo:"):
            video_slot = selected.removeprefix("wideo:")
            if video_slot != slot or video_slot not in video_slots:
                errors.append(f"{slot}: nieznane wideo {selected}")
            used_video_slots.add(video_slot)
            # poster wideo jest użyty przez ten slot (kolumna "Poster (ID wyniku)" w ## Wideo)
            for vrow in videos:
                if vrow.get("Slot", "") == video_slot and vrow.get("Poster (ID wyniku)", "") in ids:
                    used_ids.add(vrow["Poster (ID wyniku)"])
            continue
        if selected not in ids:
            errors.append(f"{slot}: nieznany ID wyniku {selected}")
            continue
        used_ids.add(selected)
        role = row.get("Rola", "").lower()
        if ids[selected].get("Pochodzenie") == "wygenerowane" and any(term in role for term in EVIDENCE_ROLES):
            errors.append(f"{slot}: AI w roli dowodowej {role}")

    for result_id in set(ids) - used_ids:
        if not result_id.startswith(("favicon-", "logo-")):
            warnings.append(f"{result_id}: wynik nie jest użyty w mapie")
    for slot in sorted(video_slots - used_video_slots):
        errors.append(f"wideo {slot}: brak wpisu `wideo:{slot}` w mapie")
    for result_id in sorted(set(op_by_id) - set(ids)):
        errors.append(f"## Operacje: {result_id} nie ma wyniku w ## Pliki")

    img_dir = root / "strona" / "img"
    if img_dir.is_dir():
        actual = {path.resolve() for path in img_dir.iterdir() if path.is_file() and not path.name.startswith(".")}
        expected = {path.resolve() for path in outputs} | video_outputs
        for extra in sorted(actual - expected):
            errors.append(f"plik bez wpisu w manifeście: {extra.name}")

    favicon_ids = {value for value in ids if value.startswith("favicon-")}
    if favicon_ids and favicon_ids != {"favicon-32", "favicon-180", "favicon-512"}:
        errors.append(f"niepełny komplet favicon: {sorted(favicon_ids)}")

    style_path = root / "docs" / "styl.md"
    if style_path.is_file():
        style = style_path.read_text(encoding="utf-8")
        slot_heading = re.search(r"^### Zlecenia plikowe dla grafik\s*$", style, re.M)
        if slot_heading:
            slot_body = re.split(r"^#{2,3} ", style[slot_heading.end() :], maxsplit=1, flags=re.M)[0]
            slot_rows = []
            lines = [line for line in slot_body.splitlines() if line.strip()]
            for index in range(len(lines) - 1):
                if lines[index].lstrip().startswith("|") and re.match(r"^\s*\|?\s*:?-{3,}", lines[index + 1]):
                    headers = split_row(lines[index])
                    for line in lines[index + 2 :]:
                        if not line.lstrip().startswith("|"):
                            break
                        cells = split_row(line)
                        if len(cells) == len(headers):
                            slot_rows.append(dict(zip(headers, cells)))
                    break
            for required in sorted({row.get("Slot", "") for row in slot_rows} - slots - {""}):
                errors.append(f"slot ze styl.md nierozliczony w mapie: {required}")
        else:
            warnings.append("starszy styl.md bez tabeli slotów: ręcznie sprawdź unię tabel sekcji + ## Zdjęcia/Logo/Ruch")

    for message in errors:
        print(f"BŁĄD: {message}")
    for message in warnings:
        print(f"UWAGA: {message}")
    print(f"Wynik: {len(errors)} błędów, {len(warnings)} ostrzeżeń")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
