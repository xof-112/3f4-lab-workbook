# 3F4-Lab Workbook · Bausatz

Quellen der HTML-Seite „3F4-Lab Workbook“
Veröffentlicht: https://claude.ai/artifact/WLhQ4AnPvsSz9kW7jgHpFR
Stand: Fassung 2.19, 17. Dezember 2026 (Bauplan, Band 1–3 mit B2-D-05, B2-E-05 „Synthrotek Roboto“ und Kapitel 10 „Das Duo“, Modulporträts, Patch-Bibliothek KWP-01–26 mit Exkurs „Polyphonie mit dem disting NT“ (ersetzt seit 2.16 den Bastl 1983), Standard-Patches STP-01 „Der 258-Bass“, STP-02 „Sanfter Sidechain“ (Baustein) und STP-03 „Roboter-Drums“, Teil VI „Am Pult prüfen“ mit 383 Marken; Farbsystem „Kante“, umschaltbare E-Book-Ansicht)

## So geht es in einem neuen Gespräch weiter
1. Dieses ZIP anhängen und den Artifact-Link oben nennen.
2. Auftrag nennen, z. B. „B3-06 ausarbeiten“.
3. Claude entpackt das ZIP, baut mit `python3 build.py` und veröffentlicht `3f4-lab-workbook.html` auf dieselbe Artifact-URL.
4. Vorher prüfen: Stimmt die Fassungsnummer hier mit der veröffentlichten Seite überein (Titelzeile „Fassung …“)? Sonst ist das ZIP veraltet. So geschehen bei 1.3 gegen 1.7 und am 21.11.2026: ZIP 1.11 gegen Seite 2.4 (die ZIPs 1.12–2.4 fehlten) und am 5.12.2026: Repo 2.5 gegen Seite 2.8 (2.6 und 2.7 fehlten), siehe „Herkunft“. Am 15.12.2026 stimmten Repo und Seite (beide 2.8, Build byte-gleich, sha256 58bdc1bf…139a).
5. Veröffentlichen mit publish_files (Datei 3f4-lab-workbook.html als index.html), die Seite ist rund 3 MB groß.
6. Repo: https://github.com/xof-112/3f4-lab-workbook (Quelle ab 2.5, statt ZIP auch den Repo-Link nennen). Jede neue Fassung sofort ins Repo, damit kein Stand mehr verloren geht. Nach dem Build `docs/index.html` mit einchecken: Das ist die GitHub-Pages-Fassung unter https://xof-112.github.io/3f4-lab-workbook/

## Herkunft (wichtig)
Fassung 2.8 wurde am 5.12.2026 aus der veröffentlichten Seite 2.8 zurückgewonnen: Die Bausätze 2.6 und 2.7 fehlten (nie ins Repo gelangt). Die Seite wurde entlang der Dateigrenzen von 2.5 zerlegt, alle `{{FIG}}`-, `{{KNOB}}`-, `{{READER}}`- und `{{BACK}}`-Platzhalter ließen sich zurückführen, `build.py` baut die Seite Byte für Byte nach (geprüft, sha256 58bdc1bf…139a). Neue Inhalte aus 2.6–2.8 (B2-D-05, Kapitel 10 Abschnitt „Zwei Sequencer, zwei Hände“, Patch 10D, KWP-21–26, Exkurs `#kwp-1983`) stehen fertig im HTML, ihre Grafiken und Regler als fertiges SVG.

Fassung 2.5 wurde aus der veröffentlichten Seite 2.4 zurückgewonnen: Die Seite wurde wortgetreu in die Dateien unten zerlegt, `build.py` baut sie Byte für Byte nach (geprüft). Folgen:
- Texte, Tabellen, Modulübersicht, Rezeptverzeichnis, Verweisregister, Patch-Anker und Querverweis-Links stehen **fertig im HTML**. `register.py` gibt es nicht mehr: Die Fassung aus 1.11 kannte die Seiten aus 1.12–2.4 nicht (Modulporträts, B3-00 … B3-05, KWP) und brach daran ab. Neue IDs, Register-Zeilen und Fundstellen deshalb von Hand eintragen, Links als `<a class="xref" href="#…">`.
- Aus Python kommen nur noch die 31 Grafiken im Dict `F` in `build.py` (figs*.py, Stand 1.11, deren Ausgabe noch exakt der Seite entsprach). Alle anderen Grafiken, auch die Patchpläne der Kapitel 08 und 09, die Pult-Karte (F-03), A-03 und alle neueren, stehen als fertiges SVG im HTML. Änderungen daran direkt im SVG oder neu in einer figsN.py.

## Aufbau
| Datei | Inhalt |
|---|---|
| head.html | `<title>`, `<meta name="color-scheme" content="dark">`, Schriften, gesamtes CSS, am Ende die E-Book-Ansicht (`<style id="xof-ebook-theme">`) |
| body1.html | Seitenleiste, Titel, Inhaltsverzeichnis, Teil I Bauplan, „Was sich geändert hat“ (`#aenderungen`, je Fassung ein `<h4 id="aend-NN">`) |
| body2.html | Teil II Kopf + Band 1 Kapitel 01 |
| ch02.html … ch10.html | Band 1 Kapitel 02–10 |
| band2.html | Teil III Band 2 (A-01 … F-04, D-05 „Programm und OTF“, E-05 „Synthrotek Roboto“ (seit 2.16), Modulübersicht, Verweisregister, Modulporträts `mp-…`) |
| band3.html | Teil IV Band 3 (B3-00 … B3-05) |
| kwp.html | Teil V Patch-Bibliothek „Klangwege im Pult“ (KWP-01 … KWP-26, Exkurs disting NT `#kwp-nt`, Ausgänge `#kwp-nt-ausg`, Kalibrieren `#kwp-nt-tune`; bis 2.15 Exkurs Bastl 1983) |
| stp.html | Teil V, zweiter Abschnitt „Standard-Patches · Learnings aus dem Pult“ (`#stp`, Karten `stp-NN`, seit 2.9): Übersicht, STP-01 Der 258-Bass mit Patchplan-Stufen G/W/F (`#ppstp01`), Learnings, Varianten als Steigerung; STP-03 Roboter-Drums (`#ppstp03`, Stufen G/M/P/V) |
| pruefen.html | Teil VI „Am Pult prüfen“: alle offenen Marken |
| anhang.html | Quellen, Fußzeile (mit Fassungsnummer) |
| script.html | gesamtes JavaScript: Spielplätze (u. a. fbplay, Formleiste Kap. 09 `formplay` mit Ton, localStorage „wb-form9“; Pegelrechner `pegelplay`; Duo-Spielplatz Programm/OTF mit Ton (Kap. 10, B2-D-05); Patchkarte `pcard`, localStorage „wb-card10“), Vorlesefunktion, Seitenleiste |
| figs.py … figs7.py | Grafik-Generatoren (siehe „Herkunft“), Regler `knob()`, Patchplan-Generator `patchplan()` in figs2.py |
| figs8.py | Standard-Patches: `pp_stp01` (Patchplan, Stufen G satt · W wobbelig · F fies · S spacig), `fig_stp01_spek` (Spektrum und Schwebung), `pp_stp01_groove` (Groove-Zusatz, Stufen T Groove · M Groove + Melodie), `pp_stp01_drywet` (Jam-Verfeinerung E, Stufen L LFO · H von Hand); Marker-Präfix `s01`; `pp_stp02` (Sidechain-Baustein, Stufen G sanft · S 909 · P pumpend · N nur nass); `pp_stp03` (Roboter-Drums, Stufen G glitch · M Bruch · P Pitch-Folge · V Vibrato) |
| build.py | setzt alles zusammen → 3f4-lab-workbook.html (für das Artifact) und docs/index.html (GitHub Pages, mit DOCTYPE, charset, viewport; dazu docs/.nojekyll) |
| shot.js | Playwright-Prüfung (Bildschirmfotos, Konsolenfehler) |

Neue Kapitel oder Teile: als eigene .html anlegen und in `build.py` in ORDER eintragen; neue Grafiken in einer `figsN.py` und in das Dict `F`. SVG-Marker-IDs müssen auf der ganzen Seite eindeutig sein.

## Platzhalter (von build.py ersetzt)
- `{{FIG:name}}` → SVG aus figs*.py
- `{{KNOB:stunde|Beschriftung|Untertitel}}`, mit `|b` für bipolar
- `{{READER}}` (Vorlese-Leiste), `{{BACK}}` (Rücksprung zum Inhaltsverzeichnis)
- `{{INC:datei.html}}` → Inhalt der Datei (zuerst ersetzt)

## Farbsystem „Kante“ (seit 2.5)
Die Seite ist immer dunkel, Aurora-Theme „Kante“. Es gibt keinen Hell/Dunkel-Schalter mehr, kein `data-theme`, kein localStorage „wb-theme“. Werte (in head.html, `:root`):

```
--bg:#1B1C1E; --surface:#232427; --surface2:#2A2B2E; --panel:#2E2F33;
--ink:#C9CBD0; --muted:#8B8E95; --line:#303135;
--audio:#4F9DB5; --cv:#D39B57; --gate:#6FB08A; --trig:#C77DA6;
--audio-soft:#1C2D33; --cv-soft:#33291C; --gate-soft:#1D2B22; --trig-soft:#31202A;
--warn:#D8C24A; --warn-soft:#2E2A16; color-scheme:dark;
```

Regeln: Farben nur über diese Variablen, keine festen Hex-Werte in SVG, Inline-Styles oder Script. Einzige Ausnahme ist der Block `xof-ebook-theme` am Ende von head.html.

### E-Book-Ansicht
Umschaltbar per Knopf oben rechts, Taste E oder `#ebook`: setzt `data-xof-theme="ebook"` auf `<html>` und belegt dieselben Variablen hell und kontraststark (Weiß/Schwarz, gedämpfte Signalfarben), einspaltig, ohne Animationen, E-Ink-tauglich. Neue Farben immer für beide Ansichten setzen. SVG-Text erbt `fill:var(--ink)`. Auf kräftigen Signalfarben-Flächen dunkle Schrift `var(--bg)` (Kabelnummern, Formleisten-Teile ab Energie 4). Prüfung 2.5: alle 3.792 SVG-Texte gegen ihren Untergrund ≥ 3:1, HTML-Text ≥ 3,5:1 (ohne die absichtlich ausgeblendeten späteren Stufen der Patchpläne).

## Konventionen
- Kapitel: `<section class="part chapter" id="kN">`; B2-Seiten: `<article class="sample" id="b2-x0n">`; Modulporträts `mp-…`; B3 `b3-0n`; KWP `kwp-NN`; Standard-Patches `stp-NN`
- Standard-Patches (STP): eigene Patches aus Sessions am Pult. Werte des Spielers übernehmen, Ergänzungen des Buchs als „Vorschlag“ kennzeichnen; Aufbau: Kern-Idee · Patchplan mit Stufen · Kabelliste · Regler (Doepfer-Skala 0–10 = 7–17 Uhr) · Kontrollpunkt · Learnings (Kasten `stp-learn`) · Varianten als Steigerung (`stp-steig`, Kästen `stp-var v1|v2`) · Fehlersuche · Querverweise. Neue Karte: Zeile in der Übersicht von stp.html und in Teil I (`#kwp-stp`), Seitenleiste, Inhaltsverzeichnis, Fundstellen in den Modulporträts („STP 01“)
- Bausteine 00–13, Kontrollpunkt nach jeder Stufe, Kabel durchnummeriert; Klassen `n audio|cv|gate|trig|zero`
- Signalfarben im Fließtext: `<span class="a|c|g|t">`
- Prüfmarken: `tag-h` Hersteller · `tag-ok` verifiziert · `tag-p` am Gerät prüfen · `tag-d` offen
- Signalfarben: Audio blau, CV orange, Gate grün, Trigger magenta, MIDI grau gestrichelt (Kabeltyp `midi`)
- Collagé und andere disting-NT-Algorithmen erst ins Workbook, wenn der disting NT im Pult ist
- Neue Fassung: Titelzeile und Lede in body1.html, Inhaltsverzeichnis-Eintrag „Was sich geändert hat · Fassung …“, Eintrag `aend-NN`, Fußzeile in anhang.html

## Offene Punkte
Maßgeblich ist Teil VI der Seite („Am Pult prüfen · alle offenen Marken“, pruefen.html). Die Listen aus Bausatz 1.11 sind darin aufgegangen.

## Am Pult verifiziert (Stand 1.11, Weiteres in den Kapiteln mit `tag-ok`)
A-106-5 LP = 7 Uhr · A-124 LP = 7 Uhr · A-130-8 Lötbrücken offen · CatSynth Attenuverter: OFFSET ohne Eingang = Spannungsquelle · 281t-Modusschalter links unter CYCLE · µYarns 1M, GATE 1 oben links, CV 1 daneben · Big-O F.IN, FOLD, Fold-CV · Surges schwingt selbst · L6: 8 CatSynth-Passivfader vor den Eingängen
