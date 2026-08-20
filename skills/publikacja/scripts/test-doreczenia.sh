#!/bin/bash
# ===== TEST DORĘCZENIA — kurs „strona przez rozmowę", doręczenie/1.1.0 =====
# JEDYNY dozwolony sposób wykonania testowego doręczenia (jedynego
# poprawnego POST-a) na żywej stronie. Jedna komenda = dokładnie jeden
# poprawny POST; na wyjściu status HTTP i body odpowiedzi. Trwały
# plik-marker (w katalogu danych projektu, np. docs/) pilnuje budżetu
# „maks. jeden poprawny POST": drugą próbę skrypt odmawia PRZED
# transportem — zero żądań sieciowych. Żywa próba 19.08.2026: dwa
# ręczne POST-y curl-em = dwa prawdziwe doręczenia; stąd ten skrypt.
#
# Użycie (pierwsze doręczenie):
#   test-doreczenia.sh <URL-wyslij.php> --marker docs/.test-doreczenia \
#     --zgoda "<czas i zakres klikniętej zgody just-in-time>" \
#     --pole imie="TEST publikacji — proszę zignorować" \
#     --pole telefon="600 100 200" [--pole …] \
#     [--zalacznik zdjecie=/sciezka/maly.jpg]
#
# Kolejne LEGALNE doręczenie (nowa klikana zgoda, np. po zmianie
# skrzynki albo NADAWCY/SPF): zamiast --zgoda podaj
#   --nowa-zgoda "<czas i zakres NOWEJ klikniętej zgody>"
# — poprzedni wpis zostaje w markerze (historia), dochodzi nowy blok.
# Bez tej flagi istniejący marker ZAWSZE oznacza odmowę.
# KAŻDA zgoda jest JEDNORAZOWA: zakres z --nowa-zgoda musi być inny niż
# wszystkie zakresy już rozliczone w markerze — powtórka identycznego
# zakresu to odmowa PRZED transportem (jedno kliknięcie = jeden POST).
#
# Skrypt nie dokleja _ts ani honeypota — to poprawny POST (prawdziwa
# wysyłka). Sondy bez wysyłki robi osobno sondy-publikacji.sh.
#
# Kody wyjścia: 0 = POST wykonany, HTTP 200; 2 = POST wykonany, inny
# kod (wynik w markerze — budżet i tak zużyty); 3 = ODMOWA przed
# transportem (nic nie wysłano); 1 = błąd użycia.

URL="${1:-}"; [ -z "$URL" ] && { echo "BŁĄD użycie: brak URL-a wyslij.php"; exit 1; }
shift

MARKER=""; ZGODA=""; NOWA_ZGODA=""
POLA_N=(); POLA_W=(); ZAL_POLE=""; ZAL_PLIK=""

while [ $# -gt 0 ]; do
  case "$1" in
    --marker)     MARKER="$2"; shift 2 ;;
    --zgoda)      ZGODA="$2"; shift 2 ;;
    --nowa-zgoda) NOWA_ZGODA="$2"; shift 2 ;;
    --pole)       POLA_N+=("${2%%=*}"); POLA_W+=("${2#*=}"); shift 2 ;;
    --zalacznik)  ZAL_POLE="${2%%=*}"; ZAL_PLIK="${2#*=}"; shift 2 ;;
    *) echo "BŁĄD użycie: nieznana opcja $1"; exit 1 ;;
  esac
done

[ -z "$MARKER" ] && { echo "BŁĄD użycie: --marker jest obowiązkowy (plik w katalogu danych projektu, np. docs/.test-doreczenia)"; exit 1; }
[ ${#POLA_N[@]} -eq 0 ] && { echo "BŁĄD użycie: podaj co najmniej jedno --pole"; exit 1; }
if [ -n "$ZGODA" ] && [ -n "$NOWA_ZGODA" ]; then
  echo "BŁĄD użycie: --zgoda i --nowa-zgoda wykluczają się (pierwsze doręczenie = --zgoda, kolejne za nową zgodą = --nowa-zgoda)"; exit 1
fi
if [ -z "$ZGODA" ] && [ -z "$NOWA_ZGODA" ]; then
  echo "BŁĄD użycie: wymagana --zgoda \"<czas i zakres klikniętej zgody>\" (albo --nowa-zgoda przy kolejnym doręczeniu)"; exit 1
fi
if [ -n "$ZAL_PLIK" ] && [ ! -f "$ZAL_PLIK" ]; then
  echo "BŁĄD użycie: załącznik $ZAL_PLIK nie istnieje"; exit 1
fi
KATALOG_MARKERA=$(dirname "$MARKER")
[ -d "$KATALOG_MARKERA" ] || { echo "BŁĄD użycie: katalog markera $KATALOG_MARKERA nie istnieje"; exit 1; }

TERAZ=$(date '+%Y-%m-%d %H:%M:%S')

# ── licznik budżetu: rozstrzygany PRZED jakimkolwiek transportem ──
if [ -z "$NOWA_ZGODA" ]; then
  # pierwsze doręczenie: marker tworzony atomowo (noclobber = O_EXCL);
  # istniejący marker albo przegrana rywalizacja = odmowa
  if [ -e "$MARKER" ]; then
    echo "ODMOWA: testowe doręczenie już wykonano — nic nie wysłano (żadnego żądania)."
    echo "Zapis w markerze $MARKER:"
    sed 's/^/  | /' "$MARKER"
    echo "Kolejne doręczenie jest legalne wyłącznie za NOWĄ klikaną zgodą (np. po zmianie skrzynki): uruchom ponownie z --nowa-zgoda \"<czas i zakres nowej zgody>\"."
    exit 3
  fi
  if ! (set -C; printf 'zgoda: %s\nstart: %s url: %s\n' "$ZGODA" "$TERAZ" "$URL" > "$MARKER") 2>/dev/null; then
    echo "ODMOWA: marker $MARKER właśnie powstał w innym procesie — nic nie wysłano."
    exit 3
  fi
else
  # kolejne doręczenie: wymaga istniejącego markera (historii) i nowej zgody
  if [ ! -e "$MARKER" ]; then
    echo "ODMOWA: brak markera $MARKER — pierwsze doręczenie wykonuje się z --zgoda, nie --nowa-zgoda. Nic nie wysłano."
    exit 3
  fi
  if ! sed -n '$p' "$MARKER" | grep -q '^wynik:'; then
    echo "ODMOWA: ostatni blok markera $MARKER nie ma wpisu wynik: — poprzedni POST mógł zostać wykonany i nierozliczony. Nic nie wysłano; rozlicz go najpierw w rekordzie ## Publikacja."
    exit 3
  fi
  # każda zgoda jest jednorazowa: identyczny zakres już rozliczony
  # w markerze (z --zgoda albo wcześniejszego --nowa-zgoda) = odmowa
  if grep -qxF "zgoda: $NOWA_ZGODA" "$MARKER"; then
    echo "ODMOWA: ten zakres zgody został już wykorzystany — zgoda jest jednorazowa (jedno kliknięcie = jeden POST). Nic nie wysłano (żadnego żądania)."
    echo "Zapis w markerze $MARKER:"
    sed 's/^/  | /' "$MARKER"
    echo "Kolejny POST wymaga NOWEJ klikniętej zgody o zakresie nieużytym wcześniej (inny czas i powód, np. kolejna zmiana skrzynki) — podaj go w --nowa-zgoda."
    exit 3
  fi
  printf -- '---\nzgoda: %s\nstart: %s url: %s\n' "$NOWA_ZGODA" "$TERAZ" "$URL" >> "$MARKER"
fi

# ── dokładnie jeden poprawny POST ──
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
if [ -n "$ZAL_POLE" ]; then
  ARGS=()
  i=0
  while [ $i -lt ${#POLA_N[@]} ]; do
    ARGS+=(-F "${POLA_N[$i]}=${POLA_W[$i]}"); i=$((i+1))
  done
  ARGS+=(-F "$ZAL_POLE=@$ZAL_PLIK;type=image/jpeg")
else
  ARGS=()
  i=0
  while [ $i -lt ${#POLA_N[@]} ]; do
    ARGS+=(--data-urlencode "${POLA_N[$i]}=${POLA_W[$i]}"); i=$((i+1))
  done
fi
KOD=$(curl -sS -o "$TMP/body" -w '%{http_code}' --max-time 60 \
  -H 'Accept: application/json' -X POST "${ARGS[@]}" "$URL")

printf 'wynik: HTTP %s %s\n' "$KOD" "$(date '+%Y-%m-%d %H:%M:%S')" >> "$MARKER"

echo "HTTP $KOD"
cat "$TMP/body"; echo
[ "$KOD" = 200 ] && exit 0 || exit 2
