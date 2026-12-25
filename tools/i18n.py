#!/usr/bin/env python3
"""i18n-Werkzeug für das 3F4-Lab Workbook (seit Etappe 0 der Übersetzung, Dezember 2026).

Zieht alle sichtbaren Texte aus den HTML-Teilen in JSON-Listen und setzt übersetzte Fassungen
daraus wieder zusammen. Übersetzt wird nur i18n/<lang>/<teil>.json, nie das HTML selbst.

Einheiten ("Zeilen"):
  html   Text eines Blocks samt Inline-Markup (<b>, <a>, <span> …), z. B. ein ganzer <p>
  svg    Text in einem SVG (<text>, <title>), ohne Grafikcode
  attr   übersetzbares Attribut (title, aria-label, alt, placeholder, msg, data-cap-*, meta content)
  js     sichtbarer Text in einem JavaScript-String (Inhalt zwischen den Anführungszeichen)
Jede Zeile trägt h = Hash des deutschen Textes (Leerraum zusammengefasst). Gleiche Texte haben
denselben Hash und werden nur einmal übersetzt (Nachschlagen über alle Teile hinweg).

Befehle (aus dem Repo-Wurzelordner):
  python3 tools/i18n.py extract [--lang en]     de-JSON neu schreiben, en-JSON abgleichen
  python3 tools/i18n.py stats   [--lang en]     offene Zeilen und Wörter je Teil
  python3 tools/i18n.py todo TEIL [--limit N] [--from H] [--all] [--start ID] [--stop ID]
                                                offene Zeilen als JSON {h: de} ausgeben
                                                (--start/--stop: Abschnitt ab/vor der ersten Stelle mit
                                                dieser ID bzw. diesem ID-Präfix, z. B. --start b2-c --stop b2-f)
  python3 tools/i18n.py words TEIL [--start ID] [--stop ID]   Wörter eines Abschnitts
  python3 tools/i18n.py apply TEIL DATEI.json   {h: en} einspielen (wird vorher geprüft)
  python3 tools/i18n.py diff    [--lang en]     Zeilen mit neuem/geändertem deutschem Text
  python3 tools/i18n.py check   [--lang en]     alle Übersetzungen prüfen (Tags, Platzhalter, Quotes)
  python3 tools/i18n.py links DATEI.html        tote #-Links und doppelte IDs finden
  python3 tools/i18n.py german DATEI.html       deutsche Reste im sichtbaren Text suchen
  python3 tools/i18n.py selftest                Rundlauf: ohne Übersetzung byte-gleich?
Format i18n/en/<teil>.json: Liste von {"h", "k", "de", "en"} in Dokumentreihenfolge.
  en = ""  noch offen;  en == de  bewusst unverändert (Modulnamen, Buchsen, Kürzel);
  "stale": true  deutscher Text gibt es nicht mehr (alte Übersetzung als Hilfe, prune entfernt sie).
"""
import ast, hashlib, html as htmlmod, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
I18N = os.path.join(ROOT, "i18n")

def parts():
    """Alle Quellteile in Build-Reihenfolge (ORDER aus build.py, dazu {{INC}}-Dateien) 'build' (SNIPPETS)
    und 'figs' (fertige Grafiken aus figs*.py, Liste in grafiken.py)."""
    src = open(os.path.join(ROOT, "build.py"), encoding="utf-8").read()
    order = None
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", None) == "ORDER":
            order = ast.literal_eval(node.value)
    out = []
    for p in order:
        out.append(p)
        for inc in re.findall(r"\{\{INC:([\w.]+)\}\}", open(os.path.join(ROOT, p), encoding="utf-8").read()):
            out.append(inc)
    return out + ["build", "figs"]

def snippets():
    src = open(os.path.join(ROOT, "build.py"), encoding="utf-8").read()
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", None) == "SNIPPETS":
            return ast.literal_eval(node.value)
    return {}

def part_name(p):
    return p[:-5] if p.endswith(".html") else p

def read_part(p):
    if p == "build":
        return "\n".join(snippets().values())
    if p == "figs":
        # Beschriftungen der Python-Grafiken: übersetzt wird das fertige SVG, der Code bleibt deutsch
        if ROOT not in sys.path:
            sys.path.insert(0, ROOT)
        from grafiken import F
        return "\n".join(f'<div id="fig-{name}">{fig()}</div>' for name, fig in F.items())
    return open(os.path.join(ROOT, p), encoding="utf-8").read()

# ---------------------------------------------------------------- Zerlegen
INLINE = {"a", "abbr", "b", "bdi", "bdo", "br", "cite", "code", "data", "dfn", "em", "i", "kbd", "mark",
          "q", "s", "samp", "small", "span", "strong", "sub", "sup", "time", "u", "var", "wbr", "input", "img"}
SVG_INLINE = {"tspan", "a"}
ATTRS = {"title", "aria-label", "alt", "placeholder", "msg", "aria-description"}
TOKEN = re.compile(
    r"(?P<comment><!--.*?-->)"
    r"|(?P<raw><(?P<rawtag>script|style)\b[^>]*>.*?</(?P=rawtag)\s*>)"
    r"|(?P<tag></?[a-zA-Z][\w:-]*(?:[^\"'>]|\"[^\"]*\"|'[^']*')*>)"
    r"|(?P<placeholder>\{\{[^}]*\}\})", re.S | re.I)
ATTR = re.compile(r"([\w:.-]+)\s*=\s*(\"[^\"]*\"|'[^']*')")
LETTER = re.compile(r"[A-Za-zÄÖÜäöüß]")
DE_CAPS = re.compile(r"[ÄÖÜ]|\b(KANAL|SUMME|KURVE|RAUM|GLANZ|DRUCK|AUSDRUCK|RESONANZ|K[1-6])\b")
WS = re.compile(r"\s+")
TRANS_ATTR = re.compile(r'\s(?:title|aria-label|alt|placeholder|msg|aria-description|data-cap-[\w-]+)\s*=\s*("[^"]*"|\'[^\']*\')')

def norm(s):
    return WS.sub(" ", s).strip()

def exact(kind):
    """In JS-Strings und Attributen zählt jedes Leerzeichen; dort wird nicht normalisiert."""
    return kind in ("js", "jsfrag", "attr", "knob")

def hsh(s, kind="html"):
    t = s if exact(kind) else norm(s)
    return hashlib.sha1(t.encode("utf-8")).hexdigest()[:10]

def tagname(tok):
    m = re.match(r"</?([a-zA-Z][\w:-]*)", tok)
    return m.group(1).lower()

def plain_text(text):
    """Sichtbarer Text einer Einheit: ohne Markup und Platzhalter, aber mit übersetzbaren Attributwerten."""
    attrs = " ".join(m.group(1)[1:-1] for m in TRANS_ATTR.finditer(text))
    return re.sub(r"<[^>]*>|&\w+;|&#\d+;|\{\{[^}]*\}\}|\$\{[^}]*\}", " ", text) + " " + attrs

def keepable(text):
    """Texte ohne Kleinbuchstaben (CUTOFF, OUT 1, B1-04, VCO 2) bleiben automatisch stehen.
    Ausnahmen seit Etappe 18: deutsche Versalien (KANAL 1), L6-Kanäle (K1 → CH 1), Dezimalkomma (0,5 V)."""
    t = plain_text(text)
    if re.search(r"[a-zäöüß]", t) or DE_CAPS.search(t):
        return False
    return not re.search(r"\d,\d", re.sub(r"E\(\d+,\d+\)", "", t))   # E(3,8) = euklidisch, bleibt

def has_text(text):
    """Text mit Buchstaben, dazu reine Zahlen mit Dezimalkomma (0,5): die brauchen im Englischen einen Punkt."""
    t = plain_text(text)
    return bool(LETTER.search(t) or re.search(r"\d,\d", t))

def units(text):
    """Liefert (start, end, kind, raw, ctx) für jede übersetzbare Stelle, nicht überlappend, aufsteigend."""
    out = []
    stack = []          # offene Elemente
    svg = 0
    seg = []            # (start, end, is_text) im laufenden Abschnitt
    last_id = [""]

    def ctx():
        return last_id[0] + " > " + (stack[-1] if stack else "")

    def flush():
        # führender/abschließender Leerraum und reine Markup-Ränder bleiben außen vor
        while seg and seg[0][2] == "t" and not text[seg[0][0]:seg[0][1]].strip():
            seg.pop(0)
        while seg and seg[-1][2] == "t" and not text[seg[-1][0]:seg[-1][1]].strip():
            seg.pop()
        if seg:
            a, b = seg[0][0], seg[-1][1]
            raw = text[a:b]
            lead = len(raw) - len(raw.lstrip()); trail = len(raw) - len(raw.rstrip())
            a += lead; b -= trail; raw = text[a:b]
            if any(k == "t" for _, _, k in seg) and has_text(raw):
                out.append((a, b, "svg" if svg else "html", raw, ctx()))
            else:
                # Abschnitt ohne Text: Attribute der enthaltenen Tags trotzdem anbieten
                for s0, e0, k in seg:
                    if k == "g":
                        attr_units(s0, e0)
        seg.clear()

    def attr_units(s0, e0):
        tok = text[s0:e0]
        name = tagname(tok)
        for m in ATTR.finditer(tok):
            an = m.group(1).lower()
            val = m.group(2)[1:-1]
            ok = an in ATTRS or an.startswith("data-cap-") or (an == "content" and name == "meta" and 'name="claude:search"' in tok)
            if ok and has_text(val):
                a = s0 + m.start(2) + 1
                out.append((a, a + len(val), "attr", val, ctx() + " @" + an))

    pos = 0
    for m in TOKEN.finditer(text):
        if m.start() > pos:
            seg.append((pos, m.start(), "t"))
        pos = m.end()
        if m.group("placeholder"):
            km = re.match(r"\{\{KNOB:[\d.]+\|([^|]*)\|([^|}]*)", m.group())
            if km:
                # Regler: Beschriftung (Feld 2) und Untertitel (Feld 3) einzeln übersetzbar
                flush()
                for g in (1, 2):
                    if km.group(g) and not keepable(km.group(g)):
                        out.append((m.start() + km.start(g), m.start() + km.end(g), "knob", km.group(g), ctx() + " {{KNOB}}"))
            else:
                seg.append((m.start(), m.end(), "p"))
            continue
        if m.group("comment"):
            flush(); continue
        if m.group("raw"):
            flush()
            if m.group("rawtag").lower() == "script":
                body_start = text.index(">", m.start()) + 1
                body_end = text.rindex("</", m.start(), m.end())
                out.extend(js_units(text, body_start, body_end, last_id[0]))
            continue
        tok = m.group("tag")
        name = tagname(tok)
        closing = tok.startswith("</")
        selfclose = tok.endswith("/>")
        idm = re.search(r'\sid="([^"]+)"', tok)
        inline = (name in SVG_INLINE) if svg else (name in INLINE)
        if inline:
            seg.append((m.start(), m.end(), "g"))
        else:
            flush()
            attr_units(m.start(), m.end())
        if idm:
            last_id[0] = idm.group(1)
        if name == "svg":
            if closing: svg = max(0, svg - 1)
            elif not selfclose: svg += 1
        if not inline:
            if closing:
                if name in stack:
                    while stack and stack.pop() != name:
                        pass
            elif not selfclose and name not in ("br", "hr", "input", "img", "meta", "link", "wbr", "source", "col"):
                stack.append(name)
    if pos < len(text):
        seg.append((pos, len(text), "t"))
    flush()
    # Inline-Tags in Textabschnitten tragen ihre Attribute im Abschnitt selbst
    out.sort(key=lambda u: u[0])
    clean = []
    for u in out:
        if clean and u[0] < clean[-1][1]:
            continue        # Attribut innerhalb eines html-Abschnitts: gehört zum Abschnitt
        clean.append(u)
    return clean

# ---- JavaScript: Stringliterale
JS_KEYS = {"Escape", "Enter", "ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "Space", "Tab", "Home", "End",
           "PageUp", "PageDown", "Backspace", "Delete", "INPUT", "TEXTAREA", "SELECT", "BUTTON", "A",
           "Hz", "Q", "dB", "ms", "V", "LFO", "CV"}

def js_units(text, start, end, ctxid):
    out = []
    i = start
    prev = ""   # letztes bedeutsames Zeichen (für Regex-Erkennung)
    while i < end:
        c = text[i]
        if c == "/" and text[i + 1:i + 2] == "/":
            i = text.find("\n", i, end); i = end if i < 0 else i; continue
        if c == "/" and text[i + 1:i + 2] == "*":
            i = text.find("*/", i + 2, end) + 2; continue
        if c == "/" and (prev == "" or prev in "(,=:[!&|?{};+-*%<>~^" or text[max(start, i - 7):i].rstrip().endswith("return")):
            j = i + 1; cls = False
            while j < end:
                d = text[j]
                if d == "\\": j += 2; continue
                if d == "[": cls = True
                elif d == "]": cls = False
                elif d == "/" and not cls: break
                elif d == "\n": break
                j += 1
            i = j + 1; prev = "x"; continue
        if c in "'\"`":
            j = i + 1; depth = 0
            while j < end:
                d = text[j]
                if d == "\\": j += 2; continue
                if c == "`" and d == "$" and text[j + 1:j + 2] == "{" and depth == 0:
                    # ${…} überspringen (mit verschachtelten Klammern und Strings)
                    k = j + 2; lvl = 1
                    while k < end and lvl:
                        e = text[k]
                        if e in "'\"`":
                            q = e; k += 1
                            while k < end and text[k] != q:
                                k += 2 if text[k] == "\\" else 1
                        elif e == "{": lvl += 1
                        elif e == "}": lvl -= 1
                        k += 1
                    j = k; continue
                if d == c: break
                j += 1
            s = text[i + 1:j]
            if js_candidate(s):
                out.append((i + 1, j, "js", s, ctxid + " > script"))
            elif js_fragment(s) and not s.startswith(":") and re.search(r"[a-zäöüß]{3,}", frag_text(s)):
                out.append((i + 1, j, "jsfrag", s, ctxid + " > script (Tag-Bruchstück)"))
            i = j + 1; prev = "x"; continue
        if not c.isspace():
            prev = c
        i += 1
    return out

def js_fragment(s):
    """String mit angeschnittenem Tag ('<label for="' oder '" style="…">'): nicht automatisch übersetzbar."""
    rest = re.sub(r"<[a-zA-Z/][^<>]*>", "", re.sub(r"\$\{[^}]*\}", "", s))
    return "<" in rest or ">" in rest or re.search(r'^[^"]*"\s*[\w-]+=|=\s*"$|="$', rest) is not None

def frag_text(s):
    """Text in einem Tag-Bruchstück: ohne Tags, ohne Attribute (außer übersetzbaren Werten), ohne ${…}."""
    t = re.sub(r"\$\{[^}]*\}|<[a-zA-Z/][^<>]*>?", " ", s)
    t = re.sub(r'(?:title|aria-label|alt|placeholder)="', " ", t)
    t = re.sub(r'[\w-]+="[^"]*"?|[\w-]+="', " ", t)
    return t

def frag_skeleton(s):
    return re.findall(r'[<>"=/]|[\w-]+(?==)|\$\{[^}]*\}', s)

def js_candidate(s):
    if not has_text(s) or s in JS_KEYS or js_fragment(s):
        return False
    plain = re.sub(r"\$\{[^}]*\}", "", s)
    if re.fullmatch(r"[.#\[][\w\[][\w\-\[\]=\"'.#:,\s>*()^$~]*", plain):   # CSS-Selektor
        return False
    if re.fullmatch(r"[a-z][\w\-]*(:[\w\-]+)?", plain) and not re.search(r"[^\x00-\x7f]", plain):
        return False    # Bezeichner, Klassen, Schlüssel (klein beginnend)
    if re.match(r"[a-z-]+:|;|var\(--", plain):
        return False    # CSS (opacity:, stroke-width:1.5 …)
    toks = plain.split()
    if toks and all(re.fullmatch(r"[a-z][a-z0-9]*(-[a-z0-9]+)*", t) for t in toks) and any("-" in t for t in toks):
        return False    # Klassenlisten (sig sig-audio)
    if re.fullmatch(r"[A-Z][a-z]+[A-Z]\w*", plain):
        return False    # DOMContentLoaded u. ä.
    if re.search(r"https?://", plain) or not re.search(r"[A-Za-zÄÖÜäöüß]{2,}", plain_text(s)):
        return False
    return True

# ---------------------------------------------------------------- Dateien
def de_path(p):
    return os.path.join(I18N, "de", part_name(p) + ".json")

def lang_path(p, lang):
    return os.path.join(I18N, lang, part_name(p) + ".json")

def load(path):
    if not os.path.exists(path):
        return []
    return json.load(open(path, encoding="utf-8"))

def dump(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n")

def extract_rows(p):
    rows, seen = [], set()
    for a, b, kind, raw, ctx in units(read_part(p)):
        h = hsh(raw, kind)
        if h in seen:
            continue
        seen.add(h)
        rows.append({"h": h, "k": kind, "c": ctx, "de": raw if exact(kind) else norm(raw)})
    return rows

def global_table(lang):
    t = {}
    for p in parts():
        for r in load(lang_path(p, lang)):
            if r.get("en") and not r.get("stale"):
                t.setdefault(r["h"], r["en"])
    return t

def cmd_extract(lang):
    allp = parts()
    table = global_table(lang)
    for p in allp:
        rows = extract_rows(p)
        dump(de_path(p), rows)
        old = {r["h"]: r for r in load(lang_path(p, lang))}
        new = []
        for r in rows:
            o = old.pop(r["h"], None)
            en = (o["en"] if o else "") or table.get(r["h"], "")
            if not en and keepable(r["de"]):
                en = r["de"]
            new.append({"h": r["h"], "k": r["k"], "de": r["de"], "en": en})
        for o in old.values():
            if o.get("en"):
                o["stale"] = True
                new.append(o)
        dump(lang_path(p, lang), new)
    cmd_stats(lang)

def words(s):
    return len(re.sub(r"<[^>]*>|\{\{[^}]*\}\}|\$\{[^}]*\}", " ", htmlmod.unescape(s)).split())

def cmd_stats(lang):
    tw = to = tr = 0
    print(f"{'Teil':<16}{'Zeilen':>8}{'offen':>8}{'Wörter':>9}{'offen':>9}")
    for p in parts():
        rows = [r for r in load(lang_path(p, lang)) if not r.get("stale")]
        w = sum(words(r["de"]) for r in rows)
        op = [r for r in rows if not r["en"]]
        ow = sum(words(r["de"]) for r in op)
        tw += w; to += ow; tr += len(rows)
        print(f"{part_name(p):<16}{len(rows):>8}{len(op):>8}{w:>9}{ow:>9}")
    print(f"{'gesamt':<16}{tr:>8}{'':>8}{tw:>9}{to:>9}")

def find_part(name):
    for p in parts():
        if part_name(p) == name or p == name:
            return p
    sys.exit(f"Teil {name!r} unbekannt. Teile: " + ", ".join(part_name(p) for p in parts()))

def section(p, start_id="", stop_id=""):
    """Hashes der Zeilen von der ersten Stelle mit ID start_id (Präfix) bis vor stop_id (Präfix)."""
    rows, on, out = load(de_path(p)), not start_id, set()
    for r in rows:
        cid = r.get("c", "").split(" > ")[0]
        if start_id and cid.startswith(start_id):
            on = True
        if stop_id and cid.startswith(stop_id) and on and (not start_id or not cid.startswith(start_id)):
            break
        if on:
            out.add(r["h"])
    return out

def cmd_todo(name, lang, limit, start, show_all, sec=("", "")):
    p = find_part(name)
    rows = [r for r in load(lang_path(p, lang)) if not r.get("stale") and (show_all or not r["en"])]
    if sec[0] or sec[1]:
        keep = section(p, *sec)
        rows = [r for r in rows if r["h"] in keep]
    if start:
        idx = next((i for i, r in enumerate(rows) if r["h"] == start), 0)
        rows = rows[idx:]
    if limit:
        rows = rows[:limit]
    print(json.dumps({r["h"]: r["de"] for r in rows}, ensure_ascii=False, indent=0))

# ---------------------------------------------------------------- Prüfen

def skeleton(s, kind):
    """Was in Original und Übersetzung gleich sein muss (Menge, Reihenfolge darf sich ändern)."""
    items = re.findall(r"\{\{[^}]*\}\}|\$\{[^}]*\}", s)
    if kind == "jsfrag":
        return frag_skeleton(s)
    if kind in ("html", "svg", "js"):
        for t in re.findall(r"</?[a-zA-Z][^>]*>", s):
            items.append(TRANS_ATTR.sub(' ‹text›', t))
    return sorted(items)

def problems(de, en, kind):
    errs = []
    if skeleton(de, kind) != skeleton(en, kind):
        a, b = skeleton(de, kind), skeleton(en, kind)
        errs.append("Markup/Platzhalter weichen ab: fehlt " + str([x for x in a if x not in b])[:200]
                    + " zu viel " + str([x for x in b if x not in a])[:200])
    if exact(kind) and (de[:1].isspace() != en[:1].isspace() or de[-1:].isspace() != en[-1:].isspace()):
        errs.append("Leerzeichen am Anfang/Ende müssen bleiben wie im Deutschen")
    if kind == "knob" and re.search(r"[|}]", en):
        errs.append("im Regler-Text kein | und keine }")
    if kind == "attr" and re.search(r'"', en):
        errs.append('Attribut darf kein " enthalten (&quot; benutzen)')
    if kind in ("html", "svg") and re.search(r"<(?![a-zA-Z/!])", en):
        errs.append("nacktes < im Text (&lt; benutzen)")
    if kind in ("js", "jsfrag"):
        if re.search(r"(?<!\\)[\"'`]", re.sub(r"\$\{[^}]*\}", "", en)) and not re.search(r"(?<!\\)[\"'`]", re.sub(r"\$\{[^}]*\}", "", de)):
            errs.append("Anführungszeichen im JS-String: typografische ‘ ’ “ ” oder \\' benutzen")
        if "\n" in en:
            errs.append("Zeilenumbruch im JS-String")
    return errs

def cmd_check(lang):
    bad = 0
    for p in parts():
        for r in load(lang_path(p, lang)):
            if r.get("en") and not r.get("stale"):
                for e in problems(r["de"], r["en"], r["k"]):
                    bad += 1
                    print(f"{part_name(p)} {r['h']}: {e}")
    print("Prüfung:", "ok" if not bad else f"{bad} Fehler")
    return bad

def cmd_apply(name, path, lang):
    p = find_part(name)
    rows = load(lang_path(p, lang))
    upd = json.load(open(path, encoding="utf-8"))
    byh = {r["h"]: r for r in rows}
    ok = bad = 0
    for h, en in upd.items():
        r = byh.get(h)
        if r is None:
            print(f"{h}: nicht in {part_name(p)}"); bad += 1; continue
        errs = problems(r["de"], en, r["k"])
        if errs:
            print(f"{h}: " + "; ".join(errs)); bad += 1; continue
        r["en"] = en; ok += 1
    dump(lang_path(p, lang), rows)
    print(f"{ok} übernommen, {bad} abgelehnt")

def cmd_diff(lang):
    """Deutsche Zeilen, die in i18n/de neu oder geändert sind und noch keine Übersetzung haben."""
    n = 0
    for p in parts():
        en = {r["h"]: r for r in load(lang_path(p, lang))}
        for r in extract_rows(p):
            if not (en.get(r["h"]) or {}).get("en") and not keepable(r["de"]):
                n += 1
                print(f"{part_name(p)} {r['h']} [{r['k']}] {r['de'][:150]}")
    print(f"{n} Zeilen offen. Erst 'extract' laufen lassen, dann todo/apply.")

# ---------------------------------------------------------------- Bauen
def translate(text, table):
    """Ersetzt jede Einheit durch ihre Übersetzung; fehlt sie, bleibt der deutsche Text."""
    out, pos = [], 0
    for a, b, kind, raw, ctx in units(text):
        en = table.get(hsh(raw, kind))
        if en is None:
            continue
        out.append(text[pos:a]); out.append(en); pos = b
    out.append(text[pos:])
    return "".join(out)

def code_fixes(p, text, lang):
    """Feste Code-Ersetzungen je Sprache aus i18n/<lang>/_code.json (Gebietsschema, Vorlesestimme).
    Jede Ersetzung muss genau so oft passen wie angegeben, sonst bricht der Build ab."""
    path = os.path.join(I18N, lang, "_code.json")
    for r in (json.load(open(path, encoding="utf-8")) if os.path.exists(path) else []):
        if r["file"] != p:
            continue
        n = text.count(r["de"])
        if n != r.get("count", 1):
            sys.exit(f"_code.json: {r['de']!r} kommt in {p} {n}× vor, erwartet {r.get('count', 1)}×")
        text = text.replace(r["de"], r["en"])
    return text

def localize(p, text, table, lang):
    # Eigene Übersetzung des Teils geht vor der Gesamttabelle ("Form" heißt je nach Teil Shape oder Form)
    if lang != "de":
        own = {r["h"]: r["en"] for r in load(lang_path(p, lang)) if r.get("en") and not r.get("stale")}
        table = {**table, **own}
    """Ein Quellteil in der Zielsprache: erst Text übersetzen, dann Code-Ersetzungen."""
    return code_fixes(p, translate(text, table), lang)

def table_for(lang):
    return global_table(lang) if lang != "de" else {}

# ---------------------------------------------------------------- Seite prüfen
def visible(htmltext):
    t = re.sub(r"<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->", " ", htmltext, flags=re.S)
    return htmlmod.unescape(re.sub(r"<[^>]*>", " ", t))

def cmd_links(path):
    s = open(path, encoding="utf-8").read()
    s2 = re.sub(r"<script\b.*?</script>", "", s, flags=re.S)
    ids = re.findall(r'\sid="([^"]+)"', s2)
    dup = sorted({i for i in ids if ids.count(i) > 1}) if len(ids) < 50000 else []
    seen, dup = set(), set()
    for i in ids:
        if i in seen: dup.add(i)
        seen.add(i)
    dead = sorted({h for h in re.findall(r'href="#([^"]+)"', s2) if h not in seen and h not in ("ebook", "dark")})
    print(f"{len(ids)} IDs, {len(dup)} doppelt, {len(dead)} tote #-Links")
    for d in sorted(dup)[:50]: print("  doppelt:", d)
    for d in dead[:50]: print("  tot:", d)
    return len(dup) + len(dead)

GERMAN = ("und", "der", "die", "das", "nicht", "mit", "ist", "auf", "für", "ein", "eine", "den", "dem", "des",
          "zum", "zur", "wird", "oder", "auch", "noch", "über", "bei", "aus", "wie", "sich", "nur", "dann")

def cmd_german(path):
    words_ = re.findall(r"[A-Za-zÄÖÜäöüß]+", visible(open(path, encoding="utf-8").read()))
    from collections import Counter
    c = Counter(w for w in words_ if w.lower() in GERMAN or re.search(r"[äöüß]", w))
    print(f"{sum(c.values())} deutsch wirkende Wörter im sichtbaren Text (Stoppwörter, Umlaute)")
    for w, n in c.most_common(40): print(f"  {n:6} {w}")

def pseudo(raw, kind):
    """Ersatztext für den Selbsttest: Wörter → 'xx', Markup und Platzhalter bleiben."""
    if kind in ("attr", "knob"):
        return "xx"
    if kind == "jsfrag":
        return re.sub(r"[A-Za-zÄÖÜäöüß]+(?![\w-]*=)", "xx", raw)
    keep = re.findall(r"<[^>]*>|\{\{[^}]*\}\}|\$\{[^}]*\}|&#?\w+;", raw)
    text = re.sub(r"<[^>]*>|\{\{[^}]*\}\}|\$\{[^}]*\}|&#?\w+;", "\0", raw)
    text = re.sub(r"[A-Za-zÄÖÜäöüß]+", "xx", text)
    it = iter(keep)
    return re.sub("\0", lambda m: next(it), text)

def cmd_selftest():
    """1) Ohne Übersetzung bleibt jede Datei byte-gleich. 2) Mit Pseudo-Übersetzung (alle Wörter → xx)
    bleiben Tags, IDs und Links gleich, und es zeigt sich, wie viel deutscher Text NICHT erfasst wird."""
    ok = True
    print(f"{'Teil':<16}{'Einheiten':>10}{'Rest-Stoppwörter':>18}")
    for p in parts():
        t = read_part(p)
        us = units(t)
        if translate(t, {}) != t or translate(t, {hsh(u[3], u[2]): u[3] for u in us}) != t:
            print("Rundlauf verändert", p); ok = False
        t2 = translate(t, {hsh(u[3], u[2]): pseudo(u[3], u[2]) for u in us})
        strip = lambda x: re.findall(r"\sid=\"[^\"]*\"|href=\"[^\"]*\"", x)
        if strip(t) != strip(t2):
            print("IDs/Links verändert", p); ok = False
        rest = [w for w in re.findall(r"[A-Za-zÄÖÜäöüß]+", visible(t2)) if w.lower() in GERMAN]
        print(f"{part_name(p):<16}{len(us):>10}{len(rest):>18}  {' '.join(rest[:8])}")
    print("selftest:", "ok" if ok else "FEHLER")
    return ok

def main(argv):
    if len(argv) < 2:
        print(__doc__); return 0
    cmd = argv[1]
    lang = argv[argv.index("--lang") + 1] if "--lang" in argv else "en"
    if cmd == "extract": cmd_extract(lang)
    elif cmd == "stats": cmd_stats(lang)
    elif cmd == "todo":
        lim = int(argv[argv.index("--limit") + 1]) if "--limit" in argv else 0
        frm = argv[argv.index("--from") + 1] if "--from" in argv else ""
        sec = (argv[argv.index("--start") + 1] if "--start" in argv else "",
               argv[argv.index("--stop") + 1] if "--stop" in argv else "")
        cmd_todo(argv[2], lang, lim, frm, "--all" in argv, sec)
    elif cmd == "words":
        # Wörter eines Abschnitts: words TEIL [--start ID] [--stop ID]
        p = find_part(argv[2])
        sec = (argv[argv.index("--start") + 1] if "--start" in argv else "",
               argv[argv.index("--stop") + 1] if "--stop" in argv else "")
        keep = section(p, *sec)
        rows = [r for r in load(de_path(p)) if r["h"] in keep]
        print(f"{len(rows)} Zeilen, {sum(words(r['de']) for r in rows)} Wörter")
    elif cmd == "apply": cmd_apply(argv[2], argv[3], lang)
    elif cmd == "diff": cmd_diff(lang)
    elif cmd == "check": return 1 if cmd_check(lang) else 0
    elif cmd == "links": return 1 if cmd_links(argv[2]) else 0
    elif cmd == "german": cmd_german(argv[2])
    elif cmd == "selftest": return 0 if cmd_selftest() else 1
    else:
        print(__doc__); return 2
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
