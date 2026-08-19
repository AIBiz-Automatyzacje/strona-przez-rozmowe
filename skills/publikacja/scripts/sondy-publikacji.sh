#!/bin/bash
# ===== SONDY PUBLIKACJI — kurs „strona przez rozmowę", sondy/1.2.0 =====
# Bezpieczne kontrole żywej strony po wgraniu. ŻADNA sonda nie osiąga
# mail() w korpusie 1.3.0: honeypot i pułapka czasowa _ts kończą się
# przed wysyłką, błędy walidacji też. Skrypt NIE zawiera trybu
# „poprawny POST" — jedno prawdziwe doręczenie wykonuje skill osobno,
# skryptem test-doreczenia.sh, po zgodzie just-in-time, nigdy stąd.
#
# Wszystkie parametry pochodzą z docs/strona.md (manifest) — nic
# z persony na sztywno. Użycie:
#
#   sondy-publikacji.sh <URL-bazowy> \
#     --html index.html --html kontakt.html … \
#     --marker prywatnosc=4 --marker nota-formularz=1 \
#     [--php wyslij.php --konfig formularz-konfig.php \
#      --pole imie="Anna" --pole telefon="600 100 200" \
#      --wymagane telefon --pole-crlf imie \
#      --honeypot firma_www --zalacznik zdjecie --limit-b 5242880] \
#     [--host <dodatkowy dozwolony host>] [--demo]
#
# --demo (strona demonstracyjna, wariant „crawlable + noindex"):
#   robots.txt BEZ blankietowego „Disallow: /" (crawler musi móc wejść
#   i ZOBACZYĆ noindex), sitemap.xml NIE istnieje (404 — demo nie
#   zgłasza URL-i do wyszukiwarki), każda podstrona niesie noindex
#   (nagłówek X-Robots-Tag albo <meta name="robots">). Bez --demo
#   (publikacja docelowa): robots + sitemapa wymieniająca podstrony
#   + marker publikacja:canonical wypełniony <link rel="canonical">
#   na każdej podstronie (pusty marker na żywej stronie = objaw R40).
#
# Kody: 0 = wszystkie sondy OK; 1 = co najmniej jedna BŁĄD.
# (bez set -u: puste tablice na bash 3.2/macOS wywalałyby skrypt)

URL="${1:-}"; [ -z "$URL" ] && { echo "BŁĄD użycie: brak URL-a bazowego"; exit 1; }
shift
URL="${URL%/}"

# wa.me — jedyny dozwolony obcy adres (href); schema.org — identyfikator
# JSON-LD, przeglądarka nie wykonuje do niego żadnego żądania
HTMLE=(); MARKERY=(); POLA_N=(); POLA_W=(); HOSTY_OK=("wa.me" "schema.org")
PHP_SCIEZKA=""; KONFIG_SCIEZKA=""; WYMAGANE=""; POLE_CRLF=""
HONEYPOT=""; ZALACZNIK=""; LIMIT_B=""; DEMO=""

while [ $# -gt 0 ]; do
  case "$1" in
    --html)     HTMLE+=("$2"); shift 2 ;;
    --marker)   MARKERY+=("$2"); shift 2 ;;
    --php)      PHP_SCIEZKA="$2"; shift 2 ;;
    --konfig)   KONFIG_SCIEZKA="$2"; shift 2 ;;
    --pole)     POLA_N+=("${2%%=*}"); POLA_W+=("${2#*=}"); shift 2 ;;
    --wymagane) WYMAGANE="$2"; shift 2 ;;
    --pole-crlf) POLE_CRLF="$2"; shift 2 ;;
    --honeypot) HONEYPOT="$2"; shift 2 ;;
    --zalacznik) ZALACZNIK="$2"; shift 2 ;;
    --limit-b)  LIMIT_B="$2"; shift 2 ;;
    --host)     HOSTY_OK+=("$2"); shift 2 ;;
    --demo)     DEMO=1; shift ;;
    *) echo "BŁĄD użycie: nieznana opcja $1"; exit 1 ;;
  esac
done

HOST_WLASNY=$(printf '%s' "$URL" | sed -E 's#^https?://([^/]+).*#\1#')
HOSTY_OK+=("$HOST_WLASNY")
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
V=$(date +%s)
OK=0; ZLE=0

wynik() { # wynik <ok|blad> <nazwa> [szczegóły]
  if [ "$1" = ok ]; then OK=$((OK+1)); echo "OK   $2"
  else ZLE=$((ZLE+1)); echo "BŁĄD $2 — ${3:-}"; fi
}

pobierz() { # pobierz <url> <plik-tresci> -> "kod typ"
  curl -sS -o "$2" -w '%{http_code} %{content_type}' --max-time 30 "$1" 2>/dev/null
}

# ── 1. podstrony: 200, markery wypełnione, zero obcych hostów ──
for h in "${HTMLE[@]}"; do
  meta=$(pobierz "$URL/$h?v=$V" "$TMP/strona.html") || meta="000 -"
  kod="${meta%% *}"
  [ "$kod" = 200 ] && wynik ok "GET $h = 200" || wynik blad "GET $h = 200" "kod $kod"
  # obce hosty: każdy https?:// poza własnym hostem i listą dozwolonych
  obce=$(grep -Eo 'https?://[^"'"'"' <>)]+' "$TMP/strona.html" | sed -E 's#^https?://([^/]+).*#\1#' | sort -u)
  zle_hosty=""
  for hh in $obce; do
    dozw=""
    for d in "${HOSTY_OK[@]}"; do [ "$hh" = "$d" ] && dozw=1; done
    [ -z "$dozw" ] && zle_hosty="$zle_hosty $hh"
  done
  [ -z "$zle_hosty" ] && wynik ok "$h: zero obcych hostów" || wynik blad "$h: zero obcych hostów" "$zle_hosty"
done

# markery: liczba WYPEŁNIONYCH wystąpień w sumie po wszystkich podstronach
for m in "${MARKERY[@]}"; do
  nazwa="${m%%=*}"; ile_oczek="${m#*=}"; ile_jest=0
  for h in "${HTMLE[@]}"; do
    pobierz "$URL/$h?v=$V" "$TMP/m.html" >/dev/null 2>&1
    n=$(perl -0777 -ne '
      my $c=0; while (/<!--\s*publikacja:'"$nazwa"'\s*-->(.*?)<!--\s*\/publikacja:'"$nazwa"'\s*-->/gs)
      { my $t=$1; $t=~s/\s+//g; $c++ if length $t } print $c' "$TMP/m.html")
    ile_jest=$((ile_jest + n))
  done
  [ "$ile_jest" = "$ile_oczek" ] \
    && wynik ok "marker $nazwa wypełniony ($ile_jest/$ile_oczek)" \
    || wynik blad "marker $nazwa wypełniony" "$ile_jest/$ile_oczek"
done

# ── 1b. canonical (tylko publikacja docelowa): marker publikacja:canonical
#        w <head> każdej podstrony wypełniony <link rel="canonical"> we
#        własnej domenie — pusty marker to powtórka objawu R40 ──
if [ -z "$DEMO" ]; then
  for h in "${HTMLE[@]}"; do
    pobierz "$URL/$h?v=$V" "$TMP/canon.html" >/dev/null 2>&1
    tresc=$(perl -0777 -ne '
      print $1 if /<!--\s*publikacja:canonical\s*-->(.*?)<!--\s*\/publikacja:canonical\s*-->/s' "$TMP/canon.html")
    if printf '%s' "$tresc" | grep -Eqi '<link[^>]+rel=.canonical' \
       && printf '%s' "$tresc" | grep -Eqi 'href=.https?://'"$HOST_WLASNY"; then
      wynik ok "$h: canonical wypełniony we własnej domenie"
    elif printf '%s' "$tresc" | grep -q '[^[:space:]]'; then
      wynik blad "$h: canonical wypełniony we własnej domenie" "marker ma treść, ale bez <link rel=\"canonical\"> z hostem $HOST_WLASNY"
    else
      wynik blad "$h: canonical wypełniony we własnej domenie" "marker pusty albo nieobecny (objaw R40)"
    fi
  done
fi

# ── 2. robots + sitemap (docelowa: sitemap wymienia podstrony; --demo: crawlable+noindex, bez sitemapy) ──
meta=$(pobierz "$URL/robots.txt?v=$V" "$TMP/robots.txt"); kod="${meta%% *}"
[ "$kod" = 200 ] && wynik ok "robots.txt = 200" || wynik blad "robots.txt = 200" "kod $kod"
if [ -n "$DEMO" ]; then
  # demo: crawler MUSI móc wejść (blankietowy Disallow zasłoniłby noindex)
  if grep -Eq '^[[:space:]]*Disallow:[[:space:]]*/[[:space:]]*$' "$TMP/robots.txt"; then
    wynik blad "robots.txt bez „Disallow: /” (demo)" "blankietowy Disallow — crawler nie zobaczy noindex"
  else
    wynik ok "robots.txt bez „Disallow: /” (demo)"
  fi
  meta=$(pobierz "$URL/sitemap.xml?v=$V" "$TMP/sitemap.xml"); kod="${meta%% *}"
  [ "$kod" = 404 ] && wynik ok "sitemap.xml nie istnieje (demo) = 404" \
    || wynik blad "sitemap.xml nie istnieje (demo) = 404" "kod $kod — demo nie zgłasza URL-i do wyszukiwarki"
  for h in "${HTMLE[@]}"; do
    curl -sS -o "$TMP/noindex.html" -D "$TMP/naglowki.txt" --max-time 30 "$URL/$h?v=$V" 2>/dev/null
    if grep -qi '^x-robots-tag:.*noindex' "$TMP/naglowki.txt" \
       || grep -Eqi '<meta[^>]+name=.robots.[^>]+noindex' "$TMP/noindex.html"; then
      wynik ok "$h: noindex widoczny dla crawlera"
    else
      wynik blad "$h: noindex widoczny dla crawlera" "brak X-Robots-Tag i meta robots noindex"
    fi
  done
else
  meta=$(pobierz "$URL/sitemap.xml?v=$V" "$TMP/sitemap.xml"); kod="${meta%% *}"
  if [ "$kod" = 200 ]; then
    wynik ok "sitemap.xml = 200"
    for h in "${HTMLE[@]}"; do
      grep -q "$h" "$TMP/sitemap.xml" && wynik ok "sitemap zawiera $h" \
        || wynik blad "sitemap zawiera $h" "brak wpisu"
    done
  else wynik blad "sitemap.xml = 200" "kod $kod"; fi
fi

# ── 3. formularz (tylko gdy --php) — wszystkie sondy kończą się przed mail() ──
if [ -n "$PHP_SCIEZKA" ]; then
  PHP_URL="$URL/$PHP_SCIEZKA"
  J='Accept: application/json'

  # 3a. GET = 405 text/html i ŻADNEGO źródła PHP (wyciek = incydent)
  meta=$(pobierz "$PHP_URL" "$TMP/get.html"); kod="${meta%% *}"; typ="${meta#* }"
  if [ "$kod" = 405 ] && printf '%s' "$typ" | grep -q 'text/html' \
     && ! grep -q '<?php' "$TMP/get.html"; then
    wynik ok "GET $PHP_SCIEZKA = 405 text/html, bez źródła"
  else
    wynik blad "GET $PHP_SCIEZKA = 405 text/html, bez źródła" "kod $kod, typ $typ$(grep -q '<?php' "$TMP/get.html" && echo ', WYCIEK ŹRÓDŁA — KWARANTANNA')"
  fi

  # 3b. konfiguracja niedostępna (żadnego źródła, żadnego ODBIORCY)
  if [ -n "$KONFIG_SCIEZKA" ]; then
    meta=$(pobierz "$URL/$KONFIG_SCIEZKA" "$TMP/konfig.html"); kod="${meta%% *}"
    if grep -q -e '<?php' -e 'ODBIORCA' "$TMP/konfig.html"; then
      wynik blad "GET $KONFIG_SCIEZKA bez źródła" "kod $kod, WYCIEK ŹRÓDŁA — KWARANTANNA"
    else
      wynik ok "GET $KONFIG_SCIEZKA bez źródła (kod $kod)"
    fi
  fi

  # pola poprawne jako tablica argumentów curl
  pola_curl() { # pola_curl <pomin> -> args w tablicy CURL_POLA
    CURL_POLA=()
    local i=0
    while [ $i -lt ${#POLA_N[@]} ]; do
      [ "${POLA_N[$i]}" != "$1" ] && CURL_POLA+=(--data-urlencode "${POLA_N[$i]}=${POLA_W[$i]}")
      i=$((i+1))
    done
  }

  # 3c. brak pola wymaganego → 422
  if [ -n "$WYMAGANE" ]; then
    pola_curl "$WYMAGANE"
    kod=$(curl -sS -o "$TMP/o" -w '%{http_code}' -H "$J" -X POST "${CURL_POLA[@]}" "$PHP_URL")
    [ "$kod" = 422 ] && wynik ok "POST bez pola „$WYMAGANE” = 422" || wynik blad "POST bez pola „$WYMAGANE” = 422" "kod $kod"
  fi

  # 3d. CRLF w polu jednoliniowym → 400
  if [ -n "$POLE_CRLF" ]; then
    pola_curl "$POLE_CRLF"
    kod=$(curl -sS -o "$TMP/o" -w '%{http_code}' -H "$J" -X POST "${CURL_POLA[@]}" \
      --data-urlencode "$POLE_CRLF=$(printf 'A\r\nBcc: x@example.com')" "$PHP_URL")
    [ "$kod" = 400 ] && wynik ok "CRLF w polu „$POLE_CRLF” = 400" || wynik blad "CRLF w polu „$POLE_CRLF” = 400" "kod $kod"
  fi

  # 3e. honeypot wypełniony → 200 (kończy się przed mail(), nic nie wysyła)
  if [ -n "$HONEYPOT" ]; then
    pola_curl ""
    kod=$(curl -sS -o "$TMP/o" -w '%{http_code}' -H "$J" -X POST "${CURL_POLA[@]}" \
      --data-urlencode "$HONEYPOT=http://spam" "$PHP_URL")
    [ "$kod" = 200 ] && wynik ok "honeypot = 200 (cicho, bez wysyłki)" || wynik blad "honeypot = 200" "kod $kod"
  fi

  # 3f. pułapka czasowa _ts (świeży znacznik) → 429; kończy się przed mail()
  pola_curl ""
  kod=$(curl -sS -o "$TMP/o" -w '%{http_code}' -H "$J" -X POST "${CURL_POLA[@]}" \
    --data-urlencode "_ts=$(( $(date +%s) * 1000 ))" "$PHP_URL")
  [ "$kod" = 429 ] && wynik ok "za szybkie wypełnienie (_ts) = 429" || wynik blad "za szybkie wypełnienie (_ts) = 429" "kod $kod"

  # 3g. załączniki: ponad limit → 413; zły MIME → 415 (walidacja przed mail())
  if [ -n "$ZALACZNIK" ] && [ -n "$LIMIT_B" ]; then
    # plik JPEG większy niż limit konfiguracji
    { printf '\xFF\xD8\xFF\xE0'; head -c "$((LIMIT_B + 1024))" /dev/zero; printf '\xFF\xD9'; } > "$TMP/duzy.jpg"
    pola_curl ""
    FORM=()
    local_i=0
    while [ $local_i -lt ${#POLA_N[@]} ]; do
      FORM+=(-F "${POLA_N[$local_i]}=${POLA_W[$local_i]}"); local_i=$((local_i+1))
    done
    kod=$(curl -sS -o "$TMP/o" -w '%{http_code}' -H "$J" -X POST "${FORM[@]}" \
      -F "$ZALACZNIK=@$TMP/duzy.jpg;type=image/jpeg" "$PHP_URL")
    [ "$kod" = 413 ] && wynik ok "załącznik ponad limit = 413" || wynik blad "załącznik ponad limit = 413" "kod $kod"
    # tekst udający JPEG
    printf 'to nie obraz\n' > "$TMP/udaje.jpg"
    kod=$(curl -sS -o "$TMP/o" -w '%{http_code}' -H "$J" -X POST "${FORM[@]}" \
      -F "$ZALACZNIK=@$TMP/udaje.jpg;type=image/jpeg" "$PHP_URL")
    [ "$kod" = 415 ] && wynik ok "zły typ załącznika = 415" || wynik blad "zły typ załącznika = 415" "kod $kod"
  fi
fi

echo
echo "Wynik sond: $OK OK, $ZLE BŁĄD"
[ "$ZLE" = 0 ]
