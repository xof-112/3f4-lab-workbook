# 3F4-Lab Workbook · Bausatz – setzt alle Teile zu 3f4-lab-workbook.html zusammen.
# Seit Fassung 2.5 aus der veröffentlichten Seite 2.4 zurückgewonnen: Texte, Tabellen, Register und die meisten
# Grafiken stehen fertig im HTML. Nur die Grafiken im Dict F kommen noch aus Python (figs*.py).
import re, sys, figs, figs2, figs3, figs4, figs5, figs6, figs7, figs8
# Sprache: python3 build.py (Deutsch) oder python3 build.py --lang en (Englisch aus i18n/en/*.json → docs/en/index.html)
LANG = sys.argv[sys.argv.index("--lang") + 1] if "--lang" in sys.argv else "de"
# Feste Bausteine mit Text (tools/i18n.py liest sie hier aus und übersetzt sie wie die HTML-Teile)
SNIPPETS = {
    "READER": '<div class="reader" data-reader hidden><button type="button" class="rd-play">▶ Vorlesen</button><button type="button" class="rd-stop">■ Stopp</button><label>Tempo <select class="rd-rate"><option value="0.85">langsam</option><option value="1" selected>normal</option><option value="1.2">schneller</option></select></label><span class="rs" aria-live="polite"></span></div>',
    "BACK": '<a class="back toc-back" href="#inhalt">↑ zum Inhaltsverzeichnis</a>',
}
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
F = {"signals": figs.fig_signals, "arch": figs.fig_arch, "levels": figs.fig_levels,
     "timeline": figs.fig_timeline, "modes": figs.fig_modes, "pp_ch2": figs2.pp_ch2,
     "eastwest": figs2.fig_eastwest, "waves": figs2.fig_waves, "fold": figs2.fig_fold,
     "leopanel": figs3.fig_leopanel, "readings": figs3.fig_readings,
     "fxroute": figs4.fig_fxroute, "echoes": figs4.fig_echoes, "comb": figs4.fig_comb, "shift": figs4.fig_shift,
     "loopgain": figs4.fig_loopgain, "safety": figs4.fig_safety, "pan": figs4.fig_pan,
     "zeitebenen": figs5.fig_zeitebenen, "matrix9": figs5.fig_matrix9, "riser": figs5.fig_riser, "boegen": figs5.fig_boegen,
     "motiv": figs6.fig_motiv, "ctrl10": figs6.fig_ctrl10, "pegel": figs6.fig_pegel, "weg": figs6.fig_weg,
     "suche": figs6.fig_suche, "pp_ch10": figs6.pp_ch10,
     "a01": figs7.fig_a01, "a02clip": figs7.fig_a02clip, "a02route": figs7.fig_a02route,
     "pp_stp01": figs8.pp_stp01, "pp_stp01_groove": figs8.pp_stp01_groove, "pp_stp01_drywet": figs8.pp_stp01_drywet, "pp_stp01_lpg": figs8.pp_stp01_lpg, "stp01_spek": figs8.fig_stp01_spek, "pp_stp02": figs8.pp_stp02, "pp_stp03": figs8.pp_stp03}
html = re.sub(r"\{\{FIG:(\w+)\}\}", lambda m: F[m.group(1)](), html)
def kn(m):
    return figs.knob(float(m.group(1)), m.group(2), m.group(3), bip=bool(m.group(4)))
html = re.sub(r"\{\{KNOB:([\d.]+)\|([^|]*)\|([^|}]*)(?:\|(b))?\}\}", kn, html)
html = html.replace("{{READER}}", tr(SNIPPETS["READER"])).replace("{{BACK}}", tr(SNIPPETS["BACK"]))
assert "{{" not in html, re.findall(r"\{\{[^}]*\}\}", html)
import os
if LANG != "de":
    # Englische (oder andere) Fassung: nur docs/<lang>/index.html, die deutsche Seite bleibt unberührt
    html = html.replace('<div class="shell" lang="de">', f'<div class="shell" lang="{LANG}">', 1)
    os.makedirs(f"docs/{LANG}", exist_ok=True)
    open(f"docs/{LANG}/index.html", "w", encoding="utf-8").write(
        f'<!DOCTYPE html>\n<html lang="{LANG}">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        + html + '\n</html>\n')
    print(LANG, len(html))
    sys.exit(0)
open("3f4-lab-workbook.html", "w", encoding="utf-8").write(html)
# GitHub Pages (Ordner docs/): dieselbe Seite als vollständiges HTML-Dokument
import os
os.makedirs("docs", exist_ok=True)
open("docs/index.html", "w", encoding="utf-8").write(
    '<!DOCTYPE html>\n<html lang="de">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
    + html + '\n</html>\n')
open("docs/.nojekyll", "w").close()
print(len(html))
