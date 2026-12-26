# Historybook (Band 0) als eigenes Dateipaar (python3 build_band0.py): export/3f4-historybook.html und export/3f4-historybook-en.html.
# Texte: band0.html (deutsch) und band0-en.html (englisch), beide direkt bearbeiten und gleich halten. Zeitstrahl: band0_zeit.py.
# Verweise auf Karten und Module führen ins Workbook derselben Sprache; build.py kennt Band 0 nicht.
import os, re, sys, band0_zeit as z
sys.path.insert(0, "tools")
import i18n
SITE = "https://3rdfloor4.rocks/lab-workbook/"
FASSUNG = "1.0"
CSS = """<style>
.zeit{list-style:none;padding:0;margin:0 0 28px;border-top:1px solid var(--line)}
.zeit li{display:grid;grid-template-columns:64px minmax(0,1fr);gap:16px;padding:11px 0;border-bottom:1px solid var(--line);margin:0}
.zeit .j{font-family:var(--f-mono);font-size:15px;line-height:1.75;color:var(--label);font-variant-numeric:tabular-nums}
.q{font-size:13px;color:var(--muted);white-space:nowrap}
@media (max-width:560px){.plan thead,.pult thead{display:none}.plan,.pult,.plan tbody,.pult tbody,.plan tr,.pult tr,.plan td,.pult td{display:block;width:auto;min-width:0}
.plan tr,.pult tr{border-bottom:1px solid var(--line);padding:10px 0}.plan td,.pult td{border:0!important;padding:2px 0}}
</style>"""
T = {
 "de": dict(quelle="band0.html", datei="3f4-historybook.html", andere="3f4-historybook-en.html", buch="3f4-lab-workbook.html", ids="3f4-lab-workbook.html",
   titel="Historybook Band 0 · 3F4-Lab", inhalt="Inhalt", grp="Historybook", h1="Historybook Band 0", werk="Zum Lab-Workbook ↗",
   nav=["Einstieg", "Die dreizehn Stationen", "Zeitstrahl"], eyebrow=f"Begleitheft zum 3F4-Lab Workbook · Fassung {FASSUNG} · 26. Dezember 2026",
   lede="Die Geschichte des modularen Synthesizers, erzählt an den Modulen im Pult: ein Zeitstrahl und dreizehn Stationen. Verweise auf Karten und Module öffnen das",
   suche="Die Geschichte des modularen Synthesizers in dreizehn Stationen: Moog, Buchla, Serge, Berliner Schule, Doepfer, Mutable Instruments, Selbstbau, Superbooth, Behringer.",
   knopf='hreflang="en" lang="en" title="Read this page in English" aria-label="English version">EN</a>'),
 "en": dict(quelle="band0-en.html", datei="3f4-historybook-en.html", andere="3f4-historybook.html", buch="3f4-lab-workbook-en.html", ids="docs/en/index.html",
   titel="History Book Volume 0 · 3F4 Lab", inhalt="Contents", grp="History Book", h1="History Book Volume 0", werk="To the Lab Workbook ↗",
   nav=["Introduction", "The thirteen stations", "Timeline"], eyebrow=f"Companion to the 3F4 Lab Workbook · Version {FASSUNG} · December 26, 2026",
   lede="The history of the modular synthesizer, told through the modules in the rack: a timeline and thirteen stations. Links to cards and modules open the",
   suche="The history of the modular synthesizer in thirteen stations: Moog, Buchla, Serge, Berlin School, Doepfer, Mutable Instruments, DIY, Superbooth, Behringer.",
   knopf='hreflang="de" lang="de" title="Diese Seite auf Deutsch lesen" aria-label="Deutsche Fassung">DE</a>'),
}
rd = lambda p: open(p, encoding="utf-8").read()
def seite(lang):
    t = T[lang]
    head = rd("head.html")
    if lang != "de":
        head = i18n.localize("head.html", head, i18n.table_for(lang), lang)
    head, n = re.subn(r"<title>[^<]*</title>", f"<title>{t['titel']}</title>", head, count=1)
    head, m = re.subn(r'(<meta name="claude:search" content=")[^"]*', lambda x: x[1] + t["suche"], head, count=1)
    assert n == m == 1
    b = rd(t["quelle"]).replace("{{ZEIT:grafik}}", z.grafik(lang)).replace("{{ZEIT:liste}}", z.liste(lang))
    eigene = set(re.findall(r'id="([^"]+)"', b))
    buch = set(re.findall(r'id="([^"]+)"', rd(t["ids"])))
    fehlt = {a for a in re.findall(r'href="#([^"]+)"', b) if a not in eigene and a not in buch}
    assert not fehlt, fehlt
    ziel = SITE + t["buch"]
    b = re.sub(r'href="#([^"]+)"', lambda m: m.group(0) if m.group(1) in eigene else f'href="{ziel}#{m.group(1)}" target="_blank" rel="noopener"', b)
    kurz = list(zip(["b0", "b0-plan", "b0-zeit"], t["nav"]))
    kurz += [(f"b0-{n}", f"{n} · {x}") for n, x in re.findall(r'id="b0-(\d\d)">.*?<h3>([^:<]+)', b, re.S)]
    nav = "".join(f'<a href="#{i}">{x}</a>' for i, x in kurz) + f'<a href="{ziel}" target="_blank" rel="noopener">{t["werk"]}</a>'
    name = "Lab-Workbook" if lang == "de" else "Lab Workbook"
    page = f"""<!DOCTYPE html>
<html lang="{lang}"><head><meta name="viewport" content="width=device-width, initial-scale=1">
{head}{CSS}</head><body>
<a class="xof-lang-btn" href="{t['andere']}" {t['knopf']}
<div class="shell" lang="{lang}"><aside class="side"><details open><summary>{t['inhalt']}</summary><nav aria-label="{t['inhalt']}"><p class="grp">{t['grp']}</p>{nav}</nav></details></aside>
<main><header class="cover"><p class="eyebrow">{t['eyebrow']}</p><h1>{t['h1']}</h1><p class="lede">{t['lede']} <a href="{ziel}" target="_blank" rel="noopener">{name}</a>.</p></header>
{b}</main></div></body></html>"""
    assert "{{" not in page
    return page
struktur = lambda p: re.findall(r"<[^>]+>", rd(p))
assert struktur("band0.html") == struktur("band0-en.html"), "Deutsch und Englisch haben nicht dieselbe Struktur"
os.makedirs("export", exist_ok=True)
for lang, t in T.items():
    p = seite(lang)
    open(f"export/{t['datei']}", "w", encoding="utf-8").write(p)
    print(lang, t["datei"], len(p))
