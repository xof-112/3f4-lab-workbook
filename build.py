# 3F4-Lab Workbook · Bausatz – setzt alle Teile zu 3f4-lab-workbook.html zusammen.
# Seit Fassung 2.5 aus der veröffentlichten Seite 2.4 zurückgewonnen: Texte, Tabellen, Register und die meisten
# Grafiken stehen fertig im HTML. Nur die Grafiken im Dict F (grafiken.py) kommen noch aus Python (figs*.py).
import os, re, sys, figs
from grafiken import F
# Sprache: python3 build.py (Deutsch) oder python3 build.py --lang en (Englisch aus i18n/en/*.json → docs/en/index.html)
LANG = sys.argv[sys.argv.index("--lang") + 1] if "--lang" in sys.argv else "de"
# Feste Bausteine mit Text (tools/i18n.py liest sie hier aus und übersetzt sie wie die HTML-Teile)
SNIPPETS = {
    "READER": '<div class="reader" data-reader hidden><button type="button" class="rd-play">▶ Vorlesen</button><button type="button" class="rd-stop">■ Stopp</button><label>Tempo <select class="rd-rate"><option value="0.85">langsam</option><option value="1" selected>normal</option><option value="1.2">schneller</option></select></label><span class="rs" aria-live="polite"></span></div>',
    "BACK": '<a class="back toc-back" href="#inhalt">↑ zum Inhaltsverzeichnis</a>',
}
# Sprachumschalter ({{LANG}} in body1.html): je Fassung die Adresse der anderen. Vollständige Adressen, damit der
# Knopf auch auf der Artifact-Seite funktioniert; script.html hängt die gerade gelesene Stelle als #Anker an.
SITE = "https://3rdfloor4.rocks/lab-workbook/"  # xofs eigene Seite; GitHub Pages bleibt aus (xof, 26.12.2026)
PAIR = {"de": "3f4-lab-workbook.html", "en": "3f4-lab-workbook-en.html"}
# Das Historybook (Band 0) ist ein eigenes Dateipaar im selben Ordner ({{BAND0}} in body1.html)
BAND0 = {"de": "3f4-historybook.html", "en": "3f4-historybook-en.html"}
SWITCH = {
    "de": f'<a class="xof-lang-btn" href="{SITE}{PAIR["en"]}" hreflang="en" lang="en" title="Read this page in English" aria-label="English version">EN</a>',
    "en": f'<a class="xof-lang-btn" href="{SITE}{PAIR["de"]}" hreflang="de" lang="de" title="Diese Seite auf Deutsch lesen" aria-label="Deutsche Fassung">DE</a>',
}
ALTERNATE = (f'<link rel="alternate" hreflang="de" href="{SITE}{PAIR["de"]}">\n'
             f'<link rel="alternate" hreflang="en" href="{SITE}{PAIR["en"]}">\n')
# Dateipaar zum Selbstablegen (Ordner export/): beide Fassungen nebeneinander, der Sprachknopf zeigt auf die andere Datei
def write_pair(page):
    other = "en" if LANG == "de" else "de"
    old = SWITCH[LANG].split(" hreflang")[0]
    assert page.count(old) == 1
    page = page.replace(old, f'<a class="xof-lang-btn" href="{PAIR[other]}"').replace(ALTERNATE, "")
    os.makedirs("export", exist_ok=True)
    open(f"export/{PAIR[LANG]}", "w", encoding="utf-8").write(page)
if LANG != "de":
    sys.path.insert(0, "tools")
    import i18n
    TABLE = i18n.table_for(LANG)
    tr = lambda text, p="build": i18n.localize(p, text, TABLE, LANG)
else:
    tr = lambda text, p="build": text
def rd(p):
    return tr(open(p, encoding="utf-8").read(), p)
ORDER = ("head.html", "body1.html", "body2.html", "ch02.html", "ch03.html", "ch04.html", "ch05.html",
         "ch06.html", "ch07.html", "ch08.html", "ch09.html", "ch10.html",
         "band2.html", "band3.html", "werkstatt.html", "kwp-register.html", "pruefen.html", "anhang.html", "script.html")
html = "\n".join(rd(p) for p in ORDER)
html = re.sub(r"\{\{INC:([\w.]+)\}\}", lambda m: rd(m.group(1)), html)
html = re.sub(r"\{\{FIG:(\w+)\}\}", lambda m: tr(F[m.group(1)](), "figs"), html)
def kn(m):
    return figs.knob(float(m.group(1)), m.group(2), m.group(3), bip=bool(m.group(4)))
html = re.sub(r"\{\{KNOB:([\d.]+)\|([^|]*)\|([^|}]*)(?:\|(b))?\}\}", kn, html)
html = html.replace("{{READER}}", tr(SNIPPETS["READER"])).replace("{{BACK}}", tr(SNIPPETS["BACK"]))
html = html.replace("{{LANG}}", SWITCH[LANG])
html = html.replace("{{BAND0}}", SITE + BAND0[LANG])
# Zahlen im Text ({{N:karten}}, {{N:bb}}, {{N:mp}}): beim Bauen aus den deutschen Quellen gezählt, nie von Hand eintragen
SRC = "\n".join(open(p, encoding="utf-8").read() for p in ORDER)
SRC = re.sub(r"\{\{INC:([\w.]+)\}\}", lambda m: open(m.group(1), encoding="utf-8").read(), SRC)
COUNT = {
    "karten": len(set(re.findall(r'pw-born">Karte #(\d+)', SRC))),            # alle Karten der Patch-Werkstatt
    "bb": max(map(int, re.findall(r'class="sid">PW-BB-(\d+)', SRC))),          # letzte Karte in Brot und Butter
    "mp": len(re.findall(r'<article class="sample" id="mp-', SRC)),            # Modulporträts samt Kurzporträts
}
html = re.sub(r"\{\{N:(\w+)\}\}", lambda m: str(COUNT[m.group(1)]), html)
assert "{{" not in html, re.findall(r"\{\{[^}]*\}\}", html)
if LANG != "de":
    # Englische (oder andere) Fassung: nur docs/<lang>/index.html, die deutsche Seite bleibt unberührt
    html = html.replace('<div class="shell" lang="de">', f'<div class="shell" lang="{LANG}">', 1)
    os.makedirs(f"docs/{LANG}", exist_ok=True)
    page = (
        f'<!DOCTYPE html>\n<html lang="{LANG}">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        + ALTERNATE + html + '\n</html>\n')
    open(f"docs/{LANG}/index.html", "w", encoding="utf-8").write(page)
    write_pair(page)
    print(LANG, len(html), COUNT)
    sys.exit(0)
open("3f4-lab-workbook.html", "w", encoding="utf-8").write(html)
# GitHub Pages (Ordner docs/): dieselbe Seite als vollständiges HTML-Dokument
os.makedirs("docs", exist_ok=True)
page = (
    '<!DOCTYPE html>\n<html lang="de">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
    + ALTERNATE + html + '\n</html>\n')
open("docs/index.html", "w", encoding="utf-8").write(page)
write_pair(page)
open("docs/.nojekyll", "w").close()
print(len(html), COUNT)
