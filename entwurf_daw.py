# Baut Hinweiskasten und Anhang E als eigene Seite zum Durchsehen (erst build.py, dann python3 entwurf_daw.py ZIEL.html).
import re, sys
BUCH = "https://3rdfloor4.rocks/lab-workbook/3f4-lab-workbook.html"
buch = open("3f4-lab-workbook.html", encoding="utf-8").read()
head = open("head.html", encoding="utf-8").read().replace("<title>3F4-Lab Workbook</title>", "<title>DAW 2 Eurorack · Entwurf · 3F4-Lab Workbook</title>")
teil = lambda a, z: buch[buch.index(a):buch.index(z, buch.index(a)) + len(z)]
kasten = teil('<div class="box-c" id="daw-hinweis">', '</div>')
anhang = teil('<section class="part" id="daw">', '</section>')
quellen = teil('<h4 id="daw-quellen">', '</p>')
b = f'<section class="part"><p class="mono muted">So steht der Kasten vorn im Buch, zwischen Titel und Inhaltsverzeichnis:</p>{kasten}</section>{anhang}<section class="part">{quellen.replace("DAW 2 Eurorack", "Quellen (stehen im Buch in Anhang C)", 1)}</section>'
b = b.replace('<a class="back toc-back" href="#inhalt">↑ zum Inhaltsverzeichnis</a>', "")
b = re.sub(r'<div class="reader".*?</div>', '', b, flags=re.S)  # Vorlesen gibt es nur im Buch
eigene = set(re.findall(r' id="([^"]+)"', b))
im_buch = set(re.findall(r' id="([^"]+)"', buch))
ziele = set(re.findall(r'href="#([^"]+)"', b))
assert not ziele - im_buch, ziele - im_buch
b = re.sub(r'href="#([^"]+)"', lambda m: m.group(0) if m.group(1) in eigene else f'href="{BUCH}#{m.group(1)}" target="_blank" rel="noopener"', b)
# nur der Umschalter der Patchplan-Stufen, der Rest von script.html braucht das ganze Buch
s = open("script.html", encoding="utf-8").read()
i = s.index('document.querySelectorAll(".stages[data-for]")')
stufen = s[i:s.index("/* ----", i)]
nav = '<a href="#daw-hinweis">Hinweiskasten</a>' + "".join(f'<a href="#{i}">{t}</a>' for i, t in re.findall(r'<h3 id="(daw-[^"]+)">(.*?)</h3>', b))
open(sys.argv[1], "w", encoding="utf-8").write(f"""<!DOCTYPE html>
<html lang="de"><head><meta name="viewport" content="width=device-width, initial-scale=1">
{head}</head><body>
<div class="shell" lang="de"><aside class="side"><details open id="tocbox"><summary>Inhalt</summary><nav aria-label="Inhalt"><p class="grp">Anhang E · Entwurf</p>{nav}</nav></details></aside>
<main><header class="cover"><p class="eyebrow">Entwurf · 26. Dezember 2026 · noch nicht im Buch</p><h1>DAW 2 Eurorack</h1><p class="lede">Hinweiskasten für den Anfang und Anhang E, so wie beide im Buch stehen würden. Verweise auf andere Kapitel öffnen das Buch.</p></header>
{b}</main></div>
<script>(function(){{const $=i=>document.getElementById(i);
{stufen}}})()</script></body></html>""")
