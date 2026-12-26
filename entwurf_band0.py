# Baut den Entwurf von Band 0 als eigene Seite (python3 entwurf_band0.py ZIEL.html). Gehört nicht zu build.py.
import re, sys, band0_zeit as z
BUCH = "https://3rdfloor4.rocks/lab-workbook/3f4-lab-workbook.html"
head = open("head.html", encoding="utf-8").read().replace("<title>3F4-Lab Workbook</title>", "<title>Band 0 · Entwurf · 3F4-Lab Workbook</title>")
b = open("band0.html", encoding="utf-8").read().replace("{{ZEIT:grafik}}", z.grafik()).replace("{{ZEIT:liste}}", z.liste())
eigene = set(re.findall(r'id="([^"]+)"', b))
buch = set(re.findall(r'id="([^"]+)"', open("3f4-lab-workbook.html", encoding="utf-8").read()))
fehlt = {a for a in re.findall(r'href="#([^"]+)"', b) if a not in eigene and a not in buch}
assert not fehlt, fehlt
b = re.sub(r'href="#([^"]+)"', lambda m: m.group(0) if m.group(1) in eigene else f'href="{BUCH}#{m.group(1)}" target="_blank" rel="noopener"', b)
css = """<style>
.zeit{list-style:none;padding:0;margin:0 0 28px;border-top:1px solid var(--line)}
.zeit li{display:grid;grid-template-columns:64px minmax(0,1fr);gap:16px;padding:11px 0;border-bottom:1px solid var(--line);margin:0}
.zeit .j{font-family:var(--f-mono);font-size:15px;line-height:1.75;color:var(--label);font-variant-numeric:tabular-nums}
.q{font-size:13px;color:var(--muted);white-space:nowrap}
@media (max-width:560px){.plan thead,.pult thead{display:none}.plan,.pult,.plan tbody,.pult tbody,.plan tr,.pult tr,.plan td,.pult td{display:block;width:auto;min-width:0}
.plan tr,.pult tr{border-bottom:1px solid var(--line);padding:10px 0}.plan td,.pult td{border:0!important;padding:2px 0}}
</style>"""
kurz = [("b0", "Einstieg"), ("b0-plan", "Die dreizehn Stationen"), ("b0-zeit", "Zeitstrahl")]
kurz += [(f"b0-{n}", f"{n} · {t}") for n, t in re.findall(r'id="b0-(\d\d)">.*?<h3>([^:<]+)', b, re.S)]
nav = "".join(f'<a href="#{i}">{t}</a>' for i, t in kurz)
page = f"""<!DOCTYPE html>
<html lang="de"><head><meta name="viewport" content="width=device-width, initial-scale=1">
{head}{css}</head><body>
<div class="shell" lang="de"><aside class="side"><details open><summary>Inhalt</summary><nav aria-label="Inhalt"><p class="grp">Band 0 · Entwurf</p>{nav}</nav></details></aside>
<main><header class="cover"><p class="eyebrow">Entwurf · 26. Dezember 2026 · noch nicht im Buch</p><h1>Band 0</h1><p class="lede">Die Geschichte des modularen Synthesizers, erzählt an den Modulen im Pult: ein Zeitstrahl und dreizehn Stationen.</p></header>
{b}</main></div></body></html>"""
assert "{{" not in page
open(sys.argv[1], "w", encoding="utf-8").write(page)
