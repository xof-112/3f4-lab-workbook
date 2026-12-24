#!/usr/bin/env python3
"""Add-ons zum 3F4-Lab Workbook als eigene Vorschauseiten bauen (Deutsch und Englisch).

Ein Add-on liegt in addon/<name>/: <name>.html (deutsche Quelle im Markup des Buchs) und
i18n/en.json (Zeilen im Format der Übersetzung: h, k, de, en). Es berührt weder build.py noch
die Hauptdateien noch i18n/: Die Seite übernimmt nur CSS und E-Book-Ansicht aus head.html.

  python3 addon/build_addon.py pads            → docs/addon/pads/index.html und docs/addon/pads/en/index.html
  python3 addon/build_addon.py pads --align EN.html
        richtet eine englische Parallelfassung Zeile für Zeile an der deutschen Quelle aus und
        schreibt addon/pads/i18n/en.json (beide Dateien müssen dasselbe Markup haben)
  python3 addon/build_addon.py alle            → docs/addon/alle/: alle Add-ons aus ALLE in einem Dokument

Verweise auf Stellen im Hauptbuch (#k4, #lab-04 …) zeigen in der Vorschau auf die GitHub-Pages-Fassung.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "tools"))
os.chdir(ROOT)
import figs, i18n  # noqa: E402

PAGES = {"de": "https://xof-112.github.io/3f4-lab-workbook/", "en": "https://xof-112.github.io/3f4-lab-workbook/en/"}
ALLE = ["bestandteile", "pads", "roboter-drums", "berlin-school", "mondsequenz", "modular-composing", "monotrail", "live-westcoast"]  # Reihenfolge im Sammeldokument; neue Add-ons hier anhängen
STYLE = """<style id="addon-style">
.addon-ziel{border-top:1px dashed var(--line);margin:34px 0 10px;padding-top:6px}
.addon-label{font-family:var(--f-mono,ui-monospace,monospace);font-size:13px;letter-spacing:.04em;text-transform:uppercase;color:var(--label,var(--muted))}
.addon-nav a{display:inline-block;margin-right:12px}
.addon-toc ul{list-style:none;margin:4px 0 18px;padding:0}
.addon-toc li{margin:3px 0}
.addon-toc h4{margin:18px 0 4px}
.shell{grid-template-columns:minmax(0,1fr);max-width:860px;gap:0}
.addon-bar{font-family:var(--f-mono,ui-monospace,monospace);font-size:13px;color:var(--muted);margin:0 0 18px}
.notes input[type=text]{display:block;width:100%;box-sizing:border-box;margin:2px 0 0;font:inherit;font-size:15px;padding:6px 8px;background:var(--box,var(--surface));color:var(--ink);border:1px solid var(--line);border-radius:2px}
</style>"""


def script():
    """Stufen-Knöpfe und Hervorhebung der Patchpläne aus script.html, dazu Notizfelder (input[data-note])."""
    src = open("script.html", encoding="utf-8").read()
    a = src.index('document.querySelectorAll(".stages[data-for]")')
    stages = src[a:src.index("\n  });\n", a) + 6]
    b = src.index("/* Fassung 3.10: Hover-Hervorhebung")
    hover = src[b:src.index("</script>", b)]
    notes = """document.querySelectorAll("input[data-note]").forEach(i=>{const k="wb-addon-"+i.closest("section").id+"-"+i.dataset.note;
  try{i.value=localStorage.getItem(k)||"";}catch(e){}
  i.addEventListener("input",()=>{try{localStorage.setItem(k,i.value);}catch(e){}});});"""
    return ("<script>\n(function(){\n  const $=id=>document.getElementById(id);\n  " + stages + "\n  " + notes
            + "\n})();\n" + hover + "</script>\n")



def rows_for(name):
    p = os.path.join("addon", name, "i18n", "en.json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else []


def toc(html, lang):
    """Inhaltsverzeichnis des Sammeldokuments aus Teilen, Karten und Zwischentiteln mit id."""
    out = []
    for sec in re.findall(r'<section class="part".*?</section>', html, flags=re.S):
        sid, pn, title = re.search(r'id="([^"]+)".*?<span class="pn">(.*?)</span><h2>(.*?)</h2>', sec, flags=re.S).groups()
        items = []
        for m in re.finditer(r'<article[^>]*\sid="([^"]+)"[^>]*>\s*<span class="sid">(.*?)</span>\s*<h3>(.*?)</h3>'
                             r'|<h[34] id="([^"]+)">(.*?)</h[34]>', sec, flags=re.S):
            i, text = (m[1], m[2].split(" · ")[0] + " · " + m[3]) if m[1] else (m[4], m[5])
            if not i.startswith("aend-"):
                items.append(f'<li><a href="#{i}">{re.sub("<[^>]+>", "", text)}</a></li>')
        out.append(f'<div><h4><a href="#{sid}">{pn.split(" · ")[0].replace("Add-on ", "")} · {title}</a></h4><ul>{"".join(items)}</ul></div>')
    head = "Alle Add-ons" if lang == "de" else "All add-ons"
    lede = ("Die vorläufigen Ergänzungen zum 3F4-Lab Workbook in einem Dokument. Sie stehen neben dem Buch und werden "
            "nach der Übersetzung übernommen." if lang == "de" else
            "The provisional additions to the 3F4-Lab Workbook in one document. They sit alongside the book and will be "
            "merged into it once the translation is finished.")
    return (f'<section class="part" id="addon-alle">\n<div class="part-h"><h2>{head}</h2></div>\n<p class="lede">{lede}</p>\n'
            f'<div class="addon-toc">{"".join(out)}</div>\n</section>\n')


def body(name, lang, snip):
    """Quelltext eines Add-ons in der Zielsprache, mit seiner eigenen Übersetzungstabelle."""
    src = open(os.path.join("addon", name, name + ".html"), encoding="utf-8").read()
    if lang != "de":
        table = i18n.global_table(lang)
        table.update({r["h"]: r["en"] for r in rows_for(name) if r.get("en")})
        src = i18n.translate(src, table)
        snip = {k: i18n.translate(v, table) for k, v in snip.items()}
    return src.replace("{{READER}}", snip["READER"]).replace("{{BACK}}", "")


def addon_ids():
    """Alle ids aus den Quellen der Add-ons in ALLE."""
    return {i for n in ALLE for i in re.findall(r'\sid="([^"]+)"', open(os.path.join("addon", n, n + ".html"), encoding="utf-8").read())}


def page(name, lang):
    head = open("head.html", encoding="utf-8").read()
    if lang != "de":
        table = i18n.global_table(lang)
        if name != "alle":
            table.update({r["h"]: r["en"] for r in rows_for(name) if r.get("en")})
        head = i18n.localize("head.html", head, table, lang)
    snip = i18n.snippets()
    if name == "alle":
        html = "\n".join(body(n, lang, snip) for n in ALLE)
        html = toc(html, lang) + html
        head = re.sub(r"<title>.*?</title>", "<title>3F4-Lab Workbook · Add-ons</title>", head, count=1)
    else:
        html = body(name, lang, snip)
    html = re.sub(r"\{\{KNOB:([\d.]+)\|([^|]*)\|([^|}]*)(?:\|(b))?\}\}",
                  lambda m: figs.knob(float(m.group(1)), m.group(2), m.group(3), bip=bool(m.group(4))), html)
    assert "{{" not in html, re.findall(r"\{\{[^}]*\}\}", html)
    found = re.findall(r'\sid="([^"]+)"', html)
    ids = set(found)
    assert len(ids) == len(found), "doppelte id: " + ", ".join(sorted(i for i in ids if found.count(i) > 1))
    in_addons = addon_ids() - ids  # Stellen in anderen Add-ons: Ziel ist das Sammeldokument, nicht das Hauptbuch
    alle = PAGES["de"] + "addon/alle/" + ("" if lang == "de" else "en/")
    html = re.sub(r'href="#([^"]+)"', lambda m: m.group(0) if m.group(1) in ids else
                  f'href="{alle if m.group(1) in in_addons else PAGES[lang]}#{m.group(1)}" target="_blank" rel="noopener"', html)
    other = "en/" if lang == "de" else "../"
    if name == "alle":  # absolut, damit der Sprachwechsel auch aus der heruntergeladenen Datei geht
        other = PAGES["de"] + "addon/alle/" + ("en/" if lang == "de" else "")
    bar = (f'<p class="addon-bar">Add-on · <a href="{other}">{"English" if lang == "de" else "Deutsch"}</a> · '
           f'<a href="{PAGES[lang]}" target="_blank" rel="noopener">{"zum Workbook" if lang == "de" else "to the workbook"}</a></p>')
    return (f'<!DOCTYPE html>\n<html lang="{lang}">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            + head + STYLE + f'\n<div class="shell" lang="{lang}">\n<main>\n' + bar + html + '\n</main>\n</div>\n'
            + (script() if 'class="stages"' in html or "data-note=" in html else "") + '</html>\n')


def align(name, en_path):
    de = open(os.path.join("addon", name, name + ".html"), encoding="utf-8").read()
    en = open(en_path, encoding="utf-8").read()
    ud, ue = i18n.units(de), i18n.units(en)
    if len(ud) != len(ue):
        for k, (a, b) in enumerate(zip(ud, ue)):
            if i18n.skeleton(a[3], a[2]) != i18n.skeleton(b[3], b[2]):
                sys.exit(f"Einheit {k} passt nicht:\nDE {a[3][:160]!r}\nEN {b[3][:160]!r}")
        sys.exit(f"{len(ud)} deutsche gegen {len(ue)} englische Einheiten")
    rows, seen, bad = [], set(), []
    for a, b in zip(ud, ue):
        kind, raw, txt = a[2], a[3], b[3]
        h = i18n.hsh(raw, kind)
        if h in seen:
            continue
        seen.add(h)
        de_t = raw if i18n.exact(kind) else i18n.norm(raw)
        en_t = txt if i18n.exact(kind) else i18n.norm(txt)
        for pr in i18n.problems(de_t, en_t, kind):
            bad.append((pr, de_t[:120], en_t[:120]))
        rows.append({"h": h, "k": kind, "de": de_t, "en": en_t})
    if bad:
        for b in bad:
            print(*b, sep="\n  ")
        sys.exit(f"{len(bad)} Probleme")
    i18n.dump(os.path.join("addon", name, "i18n", "en.json"), rows)
    print(len(rows), "Zeilen")


if __name__ == "__main__":
    name = sys.argv[1]
    if "--align" in sys.argv:
        align(name, sys.argv[sys.argv.index("--align") + 1])
        sys.exit(0)
    for lang in ("de", "en"):
        out = os.path.join("docs", "addon", name, *([] if lang == "de" else [lang]), "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(page(name, lang))
        print(out)
