#!/bin/sh
# ============================================================================
# hook-md-guard.sh — hook PreToolUse (matcher: Bash) kursu „strona przez
# rozmowę". Techniczna blokada zapisu plików .md przez Bash (P1#1; R03, R21).
#
# CO ROBI: blokuje komendy Bash, które ZAPISUJĄ pliki .md projektu kursanta
# (docs/firma.md, docs/styl.md, docs/tresc.md, docs/grafiki.md,
# docs/strona.md, docs/status.md i każdy inny plik .md). Pliki .md wolno
# zmieniać WYŁĄCZNIE narzędziami Edit / Write — te narzędzia nie przechodzą
# przez ten hook (matcher obejmuje tylko Bash), więc pozostają dozwolone.
# Odczyt .md przez Bash (cat, grep, sed -n, shasum, diff) przechodzi.
#
# WEJŚCIE:   JSON zdarzenia PreToolUse na stdin (pola: tool_name,
#            tool_input.command) — format wg dokumentacji hooków Claude Code.
# WYJŚCIE:   exit 0 = przepuść; exit 2 = zablokuj (powód na stderr — trafia
#            do modelu, który ma wykonać zapis narzędziem Edit/Write).
# ZALEŻNOŚCI: wyłącznie POSIX sh + awk (obecne na czystym macOS i Linuksie).
#            Celowo BEZ python3 (na czystym macOS python3 to zaślepka
#            otwierająca instalator — hook by padał i przepuszczał komendy)
#            i BEZ jq (nie ma go w czystym systemie).
# TESTY:     sh testy-hook.sh (w tym samym katalogu).
#
# Uwaga dla edytujących: cały program awk stoi w pojedynczych cudzysłowach
# powłoki — wewnątrz programu NIE wolno użyć znaku apostrofu; w napisach
# i wyrażeniach awk apostrof zapisuje się jako \047.
# ============================================================================

exec awk '
{ raw = raw $0 "\n" }

END {
  Q   = "\"\047"                     # znaki cudzyslowow (podwojny + apostrof)
  BND = "[^A-Za-z0-9_.-]"            # granica po .md (wyklucza .mdx, .md5)
  MD  = "\\.md" BND                  # plik .md jako token
  WB  = "(^|[ \t\"\047(=/;])"        # dopuszczalny znak przed nazwa programu

  tool = jstr(raw, "tool_name")
  if (tool != "Bash") exit 0
  cmd = unesc(jstr(raw, "command"))
  if (cmd == "") exit 0

  cl = tolower(cmd)                  # macOS ma system plikow bez rozroznienia
  cs = cl " "                        # wielkosci liter; wartownik na koncu
  if (cs !~ MD) exit 0               # komenda w ogole nie wymienia pliku .md

  sciezka = ""
  if (match(cs, "[A-Za-z0-9_./~*-]*\\.md"))
    sciezka = substr(cmd " ", RSTART, RLENGTH)

  # --- reguly globalne (cala komenda) -------------------------------------
  # Heredoc: blokuj, gdy TRESC heredoca wymienia plik .md (skrypt na stdin
  # interpretera zapisujacy .md — wzorzec z realnych naruszen T:1131/1781/
  # 1790/1880). Heredoc, ktorego tresc nie dotyka .md, przechodzi — np.
  # analiza JSON w komendzie, ktora gdzie indziej tylko CZYTA pliki .md.
  if (cl ~ /<</ && heredocmd(cl))
    blokada("tresc heredoca (<<) wymienia plik .md — zapis przez interpreter", sciezka)
  if (cs ~ (">>?[|]?[ \t]*[" Q "]?[^" Q " \t<>|;&]*\\.md" BND))
    blokada("przekierowanie > lub >> do pliku .md", sciezka)
  if (cs ~ ("of=[" Q "]?[^" Q " \t;&|]*\\.md" BND))
    blokada("dd of= do pliku .md", sciezka)

  # --- reguly na segmentach (rozbicie po NIEcytowanych ; | & $() i --------
  # --- odwrotnym apostrofie; separatory w cudzyslowach nie rozdzielaja) ---
  n = rozbij(cl, seg, fdel)

  lw = split("sudo doas env command exec nohup time timeout builtin xargs", wtab, " ")
  for (k = 1; k <= lw; k++) WRAP[wtab[k]] = 1

  for (k = 1; k <= n; k++) {
    s  = seg[k]
    ss = s " "
    segmd = (ss ~ MD)

    # program segmentu (z pominieciem przypisan VAR=... i owijek typu xargs)
    m = split(s, tk, /[ \t]+/)
    prog = ""; progi = 0
    for (i = 1; i <= m; i++) {
      t = tk[i]
      gsub("^[" Q "]+", "", t)
      if (t == "") continue
      if (t ~ /^[A-Za-z_][A-Za-z0-9_]*=/) continue
      if (t ~ /^-/) continue
      base = t
      sub(".*/", "", base)
      if (base in WRAP) continue
      prog = base; progi = i
      break
    }

    if (segmd) {
      if (ss ~ (WB "g?sed[ \t]") && ss ~ ("[ \t]-[a-z0-9]*i|--in-place"))
        blokada("sed -i (edycja w miejscu) na pliku .md", sciezka)
      if (ss ~ (WB "(perl|ruby)[0-9.]*[ \t]") && ss ~ ("[ \t]-[a-z0-9]*[ie]"))
        blokada("perl/ruby z -i lub -e przy pliku .md", sciezka)
      if (ss ~ (WB "python[0-9.]*[ \t]") && ss ~ ("[ \t]-[a-z0-9]*c[" Q " \t]"))
        blokada("python -c (kod w komendzie) przy pliku .md", sciezka)
      if (ss ~ (WB "tee[ \t]"))
        blokada("tee piszacy do pliku .md", sciezka)
      if (ss ~ (WB "g?awk[ \t]") && ss ~ ("inplace"))
        blokada("awk -i inplace na pliku .md", sciezka)
      # sed z komenda zapisu w/W: literalne "w sciezka.md" w argumencie
      # (takze wewnatrz skryptu -e; cl jest zlowercasowane, wiec W = w).
      if (ss ~ (WB "g?sed[ \t]") && ss ~ ("(^|[^a-z_])w[ \t]+[" Q "]?[^" Q " \t;|&<>]*\\.md" BND))
        blokada("komenda zapisu w/W seda do pliku .md", sciezka)
      # node/bun z kodem w komendzie oraz deno eval — konserwatywnie jak
      # python -c: jednolinijkowiec interpretera wymieniajacy .md = blokada.
      if (ss ~ (WB "(node|nodejs|bun)[ \t]") && ss ~ ("[ \t](-e|--eval|-p|--print)[" Q "= \t]"))
        blokada("node/bun -e|--eval (kod w komendzie) przy pliku .md", sciezka)
      if (ss ~ (WB "deno[ \t]") && ss ~ ("[ \t](eval|-e|--eval)[" Q "= \t]"))
        blokada("deno eval (kod w komendzie) przy pliku .md", sciezka)
      # patch oraz edytory wierszowe ex/ed/red naklada zmiany na plik
      # z linii komend (wq) — konserwatywnie: wymienienie .md = blokada.
      if (prog == "patch")
        blokada("patch nakladajacy zmiany na plik .md", sciezka)
      if (prog == "ex" || prog == "ed" || prog == "red")
        blokada("ex/ed (edytor wierszowy, zapis przez wq/w) na pliku .md", sciezka)
      if (prog == "cp" || prog == "mv" || prog == "install") {
        cel = ""
        for (i = progi + 1; i <= m; i++) {
          t = tk[i]
          gsub("[" Q "]", "", t)
          if (t == "" || t ~ /^-/) continue
          cel = t
        }
        if (cel ~ /\.md$/)
          blokada("cp/mv nadpisujace plik .md", sciezka)
      }
    }

    # python czytajacy skrypt ze stdin (python3 -): blokuj, gdy segment sam
    # wymienia .md albo gdy potok doprowadzajacy tresc wymienia plik .md
    # (tresc heredoca lapie osobno regula globalna heredocmd).
    if (prog ~ /^python[0-9.]*$/) {
      for (i = progi + 1; i <= m; i++) {
        t = tk[i]
        gsub("[" Q "]", "", t)
        if (t == "-") {
          if (segmd)
            blokada("python ze skryptem na stdin przy pliku .md", sciezka)
          for (j2 = k - 1; j2 >= 1; j2--) {
            if (fdel[j2] != "|") break
            if ((seg[j2] " ") ~ MD)
              blokada("potok z trescia wymieniajaca plik .md do python ze stdin", sciezka)
          }
        }
        if (t != "" && t !~ /^-/) break   # plik skryptu = normalne uzycie
      }
    }
  }
  exit 0
}

# --- blokada: komunikat dydaktyczny na stderr i exit 2 ----------------------
function blokada(powod, sciezka,    err, gdzie) {
  gdzie = (sciezka != "") ? (" (plik: " sciezka ")") : ""
  err = "cat 1>&2"
  print "md-guard: ZABLOKOWANO te komende Bash — wyglada na ZAPIS do pliku .md." | err
  print "Wykryty wzorzec: " powod gdzie "." | err
  print "" | err
  print "Pliki .md projektu (umowy i status w docs/ oraz kazdy inny plik .md)" | err
  print "zapisujesz i zmieniasz WYLACZNIE narzedziami Edit / Write:" | err
  print "  - zmiana fragmentu   -> Edit," | err
  print "  - nowa calosc pliku  -> Write (cala tresc w jednym wywolaniu)." | err
  print "Odczyt .md przez Bash (cat, grep, sed -n, shasum, diff) jest dozwolony" | err
  print "i nie jest blokowany." | err
  print "Nie szukaj obejscia inna komenda Bash — wykonaj ten zapis narzedziem" | err
  print "Edit albo Write." | err
  close(err)
  exit 2
}

# --- rozbij: podzial komendy na segmenty proste -----------------------------
# Dzieli na NIEcytowanych ; | & nowa-linia, odwrotnym apostrofie i $( —
# separator stojacy w cudzyslowie (np. srodek programu sed) nie rozdziela.
# Zwraca liczbe segmentow, wypelnia segarr oraz delarr (delarr[i] = znak
# separatora KONCZACEGO segment i; "|" oznacza potok do nastepnego).
function rozbij(c, segarr, delarr,    n, i, len, ch, q, cur, SQ, DQ) {
  SQ = "\047"; DQ = "\""
  n = 0; q = ""; cur = ""
  len = length(c)
  for (i = 1; i <= len; i++) {
    ch = substr(c, i, 1)
    if (q == "") {
      if (ch == "\\") { cur = cur ch substr(c, i + 1, 1); i++; continue }
      if (ch == SQ || ch == DQ) { q = ch; cur = cur ch; continue }
      if (ch == ";" || ch == "|" || ch == "&" || ch == "\n" || ch == "`") {
        segarr[++n] = cur; delarr[n] = ch; cur = ""; continue
      }
      if (ch == "$" && substr(c, i + 1, 1) == "(") {
        segarr[++n] = cur; delarr[n] = "("; cur = ""; i++; continue
      }
      cur = cur ch
    } else {
      if (q == DQ && ch == "\\") { cur = cur ch substr(c, i + 1, 1); i++; continue }
      if (ch == q) q = ""
      cur = cur ch
    }
  }
  segarr[++n] = cur
  delarr[n] = ""
  return n
}

# --- heredocmd: czy tresc ktoregos heredoca wymienia plik .md ---------------
# Znajduje znaczniki <<TAG (takze <<-TAG i TAG w cudzyslowach), wyznacza
# tresc do linii rownej TAG i sprawdza w niej wzorzec pliku .md. Zwraca 1,
# gdy ktorakolwiek tresc heredoca wymienia .md; inaczej 0. Gdy znacznika
# konca brak, za tresc uznaje wszystko do konca komendy (ostroznie).
function heredocmd(c,    hd_n, hd_lin, hd_i, hd_j, hd_p, hd_tag, hd_t) {
  hd_n = split(c, hd_lin, "\n")
  for (hd_i = 1; hd_i <= hd_n; hd_i++) {
    hd_p = index(hd_lin[hd_i], "<<")
    if (hd_p == 0) continue
    hd_tag = substr(hd_lin[hd_i], hd_p + 2)
    sub(/^-?[ \t]*/, "", hd_tag)
    gsub("[\"\047\\\\]", "", hd_tag)
    if (match(hd_tag, /^[a-z0-9_]+/) == 0) continue   # np. herestring <<<
    hd_tag = substr(hd_tag, 1, RLENGTH)
    for (hd_j = hd_i + 1; hd_j <= hd_n; hd_j++) {
      hd_t = hd_lin[hd_j]
      gsub(/^[ \t]+|[ \t]+$/, "", hd_t)
      if (hd_t == hd_tag) { hd_i = hd_j; break }
      if ((hd_lin[hd_j] " ") ~ MD) return 1
    }
  }
  return 0
}

# --- jstr: wartosc klucza tekstowego z JSON (bez pelnego parsera) -----------
# Szuka \"klucz\" poprzedzonego znakiem innym niz backslash, po ktorym
# nastepuje dwukropek i napis; zwraca surowa (wciaz zaescapowana) tresc.
function jstr(buf, key,    pat, pos, i, j, len, c, start) {
  pat = "\"" key "\""
  pos = 0
  len = length(buf)
  while (1) {
    i = index(substr(buf, pos + 1), pat)
    if (i == 0) return ""
    pos = pos + i
    if (pos > 1 && substr(buf, pos - 1, 1) == "\\") continue
    j = pos + length(pat)
    while (substr(buf, j, 1) ~ /[ \t\r\n]/) j++
    if (substr(buf, j, 1) != ":") continue
    j++
    while (substr(buf, j, 1) ~ /[ \t\r\n]/) j++
    if (substr(buf, j, 1) != "\"") continue
    j++
    start = j
    while (j <= len) {
      c = substr(buf, j, 1)
      if (c == "\\") { j += 2; continue }
      if (c == "\"") return substr(buf, start, j - start)
      j++
    }
    return ""
  }
}

# --- unesc: zamiana escapow JSON na prawdziwe znaki -------------------------
function unesc(s,    SEP) {
  SEP = "\001"                       # znak kontrolny; w poprawnym JSON nie
  gsub(/\\\\/, SEP, s)               # wystapi doslownie (bylby jako u0001)
  gsub(/\\n/, "\n", s)
  gsub(/\\t/, "\t", s)
  gsub(/\\r/, "\r", s)
  gsub(/\\"/, "\"", s)
  gsub(/\\\//, "/", s)
  gsub(SEP, "\\\\", s)
  return s
}
'
