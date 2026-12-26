# 3F4-Lab Workbook · Bausatz

Quellen der HTML-Seite „3F4-Lab Workbook“
Veröffentlicht: https://claude.ai/artifact/WLhQ4AnPvsSz9kW7jgHpFR
Stand: Fassung 3.36, 26. Dezember 2026, deutsch und englisch (3.36: Anhang E „DAW 2 Eurorack“ `#daw`, Hinweiskästen `#daw-hinweis` und `#band0-hinweis` (Link auf das Historybook, Band 0, eigenes Dateipaar auf 3rdfloor4.rocks) in body1.html, keine neuen Marken und Karten; 3.35: Berichtigungen nach Durchsicht von außen, Karten- und Porträtzahlen zählt build.py; 3.34: übergreifende Konzepte, Abschnitte `#uk-raum`, `#uk-loop` (ch08), `#uk-lfo`, `#uk-clock`, `#uk-ton` (ch05), `#uk-seq` (ch06), `#uk-drum` (ch07), `#uk-minimal` (band3), Karte #55 = PW-BB-22, Marken pr-559–572, nächste freie Marke pr-573, nächste Karte #56; 3.33: neues Porträt `mp-blck-noir`, Technik-Tabellen in den Porträts Samples II, µYarns, Arythmatik, Programm, µTuring, EuroPi, Muxlicer, Leo Leo, mGrids (`#wblck-…`, `#wsamples-…`, `#wuyarns-euklid`, `#waryth-…`, `#wprogramm-live`, `#wuturing-technik`, `#weuropi-phaser`, `#wmuxlicer-klang`, `#wleoleo-griffe`, `#wmgrids-technik`), Marken pr-543–558, pr-204 geklärt, nächste freie Marke pr-559, nächste Karte #55; 3.32: Technik-Tabellen in den Porträts FOUR LFO, Chaos, A-138m, A-151, A-185-2 (`#wlfo-…`, `#wchaos-…`, `#wa138m-technik`, `#wa151-…`, `#wa1852-technik`), neue Porträts `mp-a-115`, `mp-a-138f`, `mp-a-160-2`, `mp-lyra8-fx`, Karte #54 = PW-BB-21, Marken pr-528–542, nächste freie Marke pr-543, nächste Karte #55; 3.31: Technik-Tabellen in den Porträts 281t, 258t, Cali, Big-O, SERRA, DPLPG (`#w281-…`, `#w258-technik`, `#wcali-technik`, `#wbigo-technik`, `#wserra-technik`, `#wdplpg-technik`), Marken pr-518–527, nächste freie Marke pr-528, nächste Karte #54; 3.30: Porträts Rings, Elements und Beads mit Technik-Tabellen, neue Porträts `mp-ears` und `mp-skies` (Fundus), Karte #53 = PW-BB-20, Marken pr-509–517, nächste freie Marke pr-518, nächste Karte #54; 3.29: Modul-Labor MESA `mesa.html` mit PW-LME-01 bis 05 = Karten #48–52, Porträt `mp-mesa`, disting NT live `#kwp-nt-live`, Marken pr-495–508, nächste freie Marke pr-509, nächste Karte #53; 3.27: englische Fassung komplett, Sprachumschalter DE/EN; 3.26: Add-ons A1 bis A7 übernommen, Anhang D Add-on-Register, neun neue Karten bis #47; 3.25 vom 21. Dezember 2026: PW-BB-01 mit Zusatz „Elements durch das DPLPG“; Porträts im Inhaltsverzeichnis mit Kategorie; Porträts mit Punkten, meta charset utf-8; Porträts im Inhaltsverzeichnis mit Hersteller und Funktion; seit 3.21 Bauplan Band 4; seit 3.13 Band 4 Patch-Werkstatt (werkstatt.html, stp.html, beads.html), KWP-Register Anhang A, Prüfliste Anhang B; seit 3.18 Kartenkürzel PW-BB/NB/KL/NE/LBE/LMO/LNT und Kartennummer #1–47; keine Rack-Positionen, HP-Breiten oder Gehäuseangaben; Prüfliste 402 Marken, pr-408–419 gehören zum Add-on pads, nächste freie pr-422. Einzelheiten je Fassung in „Was sich geändert hat“ (body1.html).)

## So geht es in einem neuen Gespräch weiter
1. Dieses ZIP anhängen und den Artifact-Link oben nennen.
2. Auftrag nennen, z. B. „B3-06 ausarbeiten“.
3. Claude entpackt das ZIP, baut mit `python3 build.py` und veröffentlicht `3f4-lab-workbook.html` auf dieselbe Artifact-URL.
4. Vorher prüfen: Stimmt die Fassungsnummer hier mit der veröffentlichten Seite überein (Titelzeile „Fassung …“)? Sonst ist das ZIP veraltet. So geschehen bei 1.3 gegen 1.7 und am 21.11.2026: ZIP 1.11 gegen Seite 2.4 (die ZIPs 1.12–2.4 fehlten) und am 5.12.2026: Repo 2.5 gegen Seite 2.8 (2.6 und 2.7 fehlten), siehe „Herkunft“. Am 15.12.2026 stimmten Repo und Seite (beide 2.8, Build byte-gleich, sha256 58bdc1bf…139a).
5. Veröffentlichen mit publish_files (Datei 3f4-lab-workbook.html als index.html), die Seite ist rund 3 MB groß.
6. Repo: https://github.com/xof-112/3f4-lab-workbook (Quelle ab 2.5, statt ZIP auch den Repo-Link nennen). Jede neue Fassung sofort ins Repo, damit kein Stand mehr verloren geht. Nach dem Build `docs/index.html` mit einchecken: Das ist die Fassung für die Artifact-Seite. GitHub Pages ist aus; online steht das Buch auf https://3rdfloor4.rocks/lab-workbook/3f4-lab-workbook.html (xof lädt das Paar aus `export/` selbst hoch)

## Herkunft (wichtig)
Fassung 2.8 wurde am 5.12.2026 aus der veröffentlichten Seite 2.8 zurückgewonnen: Die Bausätze 2.6 und 2.7 fehlten (nie ins Repo gelangt). Die Seite wurde entlang der Dateigrenzen von 2.5 zerlegt, alle `{{FIG}}`-, `{{KNOB}}`-, `{{READER}}`- und `{{BACK}}`-Platzhalter ließen sich zurückführen, `build.py` baut die Seite Byte für Byte nach (geprüft, sha256 58bdc1bf…139a). Neue Inhalte aus 2.6–2.8 (B2-D-05, Kapitel 10 Abschnitt „Zwei Sequencer, zwei Hände“, Patch 10D, KWP-21–26, Exkurs `#kwp-1983`) stehen fertig im HTML, ihre Grafiken und Regler als fertiges SVG.

Fassung 2.5 wurde aus der veröffentlichten Seite 2.4 zurückgewonnen: Die Seite wurde wortgetreu in die Dateien unten zerlegt, `build.py` baut sie Byte für Byte nach (geprüft). Folgen:
- Texte, Tabellen, Modulübersicht, Rezeptverzeichnis, Verweisregister, Patch-Anker und Querverweis-Links stehen **fertig im HTML**. `register.py` gibt es nicht mehr: Die Fassung aus 1.11 kannte die Seiten aus 1.12–2.4 nicht (Modulporträts, B3-00 … B3-05, KWP) und brach daran ab. Neue IDs, Register-Zeilen und Fundstellen deshalb von Hand eintragen, Links als `<a class="xref" href="#…">`.
- Aus Python kommen nur noch die 31 Grafiken im Dict `F` in `grafiken.py` (figs*.py, Stand 1.11, deren Ausgabe noch exakt der Seite entsprach). Alle anderen Grafiken, auch die Patchpläne der Kapitel 08 und 09, A-03 und alle neueren, stehen als fertiges SVG im HTML. Änderungen daran direkt im SVG oder neu in einer figsN.py.

## Aufbau
| Datei | Inhalt |
|---|---|
| head.html | `<title>`, `<meta name="color-scheme" content="dark">`, Schriften, gesamtes CSS, am Ende die E-Book-Ansicht (`<style id="xof-ebook-theme">`) |
| body1.html | Seitenleiste, Titel, Inhaltsverzeichnis, Teil I Bauplan, „Was sich geändert hat“ (`#aenderungen`, je Fassung ein `<h4 id="aend-NN">`) |
| body2.html | Teil II Kopf + Band 1 Kapitel 01 |
| ch02.html … ch10.html | Band 1 Kapitel 02–10 |
| band2.html | Teil III Band 2 (A-01 … F-04, D-05 „Programm und OTF“, E-05 „Synthrotek Roboto“ (seit 2.16), Modulübersicht, Verweisregister, Modulporträts `mp-…`) |
| band3.html | Teil IV Band 3 (B3-00 … B3-05) |
| werkstatt.html | Teil V, Band 4 „Patch-Werkstatt“ (seit 3.13): Übersicht `#teil5`, bindet `stp.html` und `beads.html` per `{{INC}}` ein; Reihen `#pw-bub` (Brot und Butter, KWP-Karten), `#pw-plus` (+ nachgebaut), `#pw-klassik`, `#pw-nach`, `#pw-labore`, `#pw-nt` (disting NT: `#kwp-nt`, `#kwp-nt-ausg`, `#kwp-nt-tune`, `#kwp-nt-joker`, KWP-21–26), `#pw-mod` (KWP-14). Karten behalten ihre IDs `kwp-NN`, die sid nennt „ehemals KWP-NN“ |
| kwp-register.html | Anhang A „KWP-Register“ (`#kwp-reg`): eine Zeile pro Karte mit neuer Stelle, darunter Herkunft, Status, Abgleich und Erweiterungen der Klangwege (bis 3.12 Kopf von kwp.html) |
| stp.html | Teil V, zweiter Abschnitt „Standard-Patches · Learnings aus dem Pult“ (`#stp`, Karten `stp-NN`, seit 2.9): Übersicht, STP-01 Der 258-Bass mit Patchplan-Stufen G/W/F (`#ppstp01`), Learnings, Varianten als Steigerung; STP-03 Roboter-Drums (`#ppstp03`, Stufen G/M/P/V) |
| beads.html | Teil V, dritter Abschnitt „Beads-Labor“ (`#lab`, seit 3.0): Beads in einer Minute (`#lab-beads`), drei Modulationsquellen (`#lab-mod`), Labore `lab-01` … `lab-09`, je mit Tabelle „Funktion · bei mir · geht auch mit“; Marken pr-390–401 |
| mesa.html | Teil V, MESA-Labor (`#pw-lme`, seit 3.29): PW-LME-01 bis 05 (`lme-01` … `lme-05`); per `{{INC}}` in werkstatt.html |
| pruefen.html | Anhang B „Prüfliste“ (bis 3.12 Teil VI, id weiter `teil6`): alle offenen Marken |
| anhang.html | Quellen, Fußzeile (mit Fassungsnummer) |
| addonregister.html | Anhang D, Add-on-Register (per `{{INC}}` in anhang.html): je Add-on eine Tabelle „Teil · steht jetzt in“. Jeder übernommene Teil endet mit `<p class="aus">Herkunft …</p>`; bei neuen Übernahmen beides ergänzen |
| daw.html | Anhang E, DAW 2 Eurorack (`#daw`, seit 3.36, per `{{INC}}` in anhang.html); Grafiken `daw_session` und `pp_daw` in figs9.py |
| script.html | gesamtes JavaScript: Spielplätze (u. a. fbplay, Formleiste Kap. 09 `formplay` mit Ton, localStorage „wb-form9“; Pegelrechner `pegelplay`; Duo-Spielplatz Programm/OTF mit Ton (Kap. 10, B2-D-05); Patchkarte `pcard`, localStorage „wb-card10“), Vorlesefunktion, Seitenleiste |
| figs.py … figs7.py | Grafik-Generatoren (siehe „Herkunft“), Regler `knob()`, Patchplan-Generator `patchplan()` in figs2.py |
| figs8.py | Standard-Patches: `pp_stp01` (Patchplan, Stufen G satt · W wobbelig · F fies · S spacig), `fig_stp01_spek` (Spektrum und Schwebung), `pp_stp01_groove` (Groove-Zusatz, Stufen T Groove · M Groove + Melodie), `pp_stp01_drywet` (Jam-Verfeinerung E, Stufen L LFO · H von Hand), `pp_stp01_lpg` (Elements durch das DPLPG, Stufen A kurz und trocken · R zweiter Rhythmus); Marker-Präfix `s01`; `pp_stp02` (Sidechain-Baustein, Stufen G sanft · S 909 · P pumpend · N nur nass); `pp_stp03` (Roboter-Drums, Stufen G glitch · M Bruch · P Pitch-Folge · V Vibrato) |
| grafiken.py | Liste `F` aller Grafiken für `{{FIG:name}}`; build.py und tools/i18n.py lesen sie hier |
| build.py | setzt alles zusammen → 3f4-lab-workbook.html (für das Artifact) und docs/index.html (GitHub Pages, mit DOCTYPE, charset, viewport; dazu docs/.nojekyll). `python3 build.py --lang en` baut die englische Fassung docs/en/index.html aus i18n/en/*.json. Der Sprachumschalter (`{{LANG}}`, `SWITCH`) steht auch hier. Beide Läufe schreiben außerdem das Dateipaar zum Selbstablegen: `export/3f4-lab-workbook.html` und `export/3f4-lab-workbook-en.html`, in einen gemeinsamen Ordner legen, der Sprachknopf verweist auf die andere Datei (Namen in `PAIR`) |
| tools/i18n.py, i18n/ | Übersetzung: Texte je Teil in i18n/en/*.json, Grafikbeschriftungen aus figs*.py in i18n/en/figs.json, Code-Ersetzungen in _code.json. Nach jeder Änderung am Deutschen `extract`, `todo`, `apply`, beide Fassungen bauen (uebersetzung/plan.md, „Nachziehen“) |
| shot.js | Playwright-Prüfung (Bildschirmfotos, Konsolenfehler) |

Neue Kapitel oder Teile: als eigene .html anlegen und in `build.py` in ORDER eintragen; neue Grafiken in einer `figsN.py` und in das Dict `F` in `grafiken.py`. SVG-Marker-IDs müssen auf der ganzen Seite eindeutig sein.

## Platzhalter (von build.py ersetzt)
- `{{FIG:name}}` → SVG aus figs*.py
- `{{KNOB:stunde|Beschriftung|Untertitel}}`, mit `|b` für bipolar
- `{{LANG}}` (Sprachumschalter, am Anfang von body1.html)
- `{{READER}}` (Vorlese-Leiste), `{{BACK}}` (Rücksprung zum Inhaltsverzeichnis)
- `{{BAND0}}` → Adresse des Historybooks (Band 0) in der jeweiligen Sprache auf 3rdfloor4.rocks
- `{{N:karten}}`, `{{N:bb}}`, `{{N:mp}}` → Zahl der Karten, letzte PW-BB-Nummer, Zahl der Modulporträts (seit 3.35 in build.py gezählt, nie von Hand eintragen)
- `{{INC:datei.html}}` → Inhalt der Datei (zuerst ersetzt)

## 3F4-Gestaltung (seit 3.0)
Maßgeblich ist das Dokument „3F4 – Gestaltung (Farben, Schrift, Muster)“, Stand 18.12.2026. Dunkle Ansicht als Standard, helle E-Book-Ansicht umschaltbar (Knopf oben rechts, Taste E, `#ebook`/`#dark`), Wahl in localStorage „xof-theme“. Keine externen Anfragen (keine Google Fonts). Werte in head.html, `:root`:

```
--bg:#1C1D21; --surface:#24252A; --line:#303137; --ink:#D0D1D6; --muted:#8E9099;
--accent:#CBE2FE; --marine:#000041; --slate:#4D4E57;
--audio:#CBE2FE; --cv:#A9ABB6; --gate:#9EC4A9; --trig:#D3A7BF; --warn:#D9938F
hell: --bg:#F3F3F5; --surface:#FFFFFF; --line:#D6D6DE; --ink:#141418; --muted:#55565F;
--accent:#1B1B8C; --audio:#1B1B8C; --cv:#4D4E57; --gate:#2D6A43; --trig:#8A3463; --warn:#9B3B3B
```

Schriften: system-ui (Fließtext 17 px), Barlow Condensed nur lokal, ui-monospace für Labels. Die Bausteine kommen aus der Schicht „3F4-Gestaltung (Fassung 3.0)“ am Ende des Haupt-Styles: Kästen werden zu Zeilen mit feinen Trennlinien, Marken zu gedämpften Mono-Versalien, Warnungen zu Absätzen mit dünner Linie links, Marine-Balken unter dem Titel. Abweichung: Die vier Signalfarben bleiben als gedämpfte Töne, weil Gate und Trigger sonst nicht unterscheidbar wären; Audio liegt auf dem Akzent, CV-Kabel sind gestrichelt. Das Logo `img/3f4-logo-transparent.png` fehlt im Bausatz (Seite ist eine einzelne Datei) und ist noch nicht eingebunden.

## Farbsystem „Kante“ (2.5–2.19, abgelöst)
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
- Kartenkürzel (seit 3.18): Jede Karte der Patch-Werkstatt trägt PW-<Reihe>-NN mit eigener Zählung je Reihe: BB Brot und Butter, NB + nachgebaut, KL Klassiker, NE Nachempfunden, LBE/LMO/LNT Labore Beads/Modulation/disting NT. Neue Karten bekommen die nächste freie Nummer ihrer Reihe; vergebene Kürzel ändern sich nie, Lücken sind erlaubt. Unter der Überschrift steht `p.pw-born` „Karte #N · seit Datum“ (laufende Nummer nach Entstehung, nächste freie ist #39). Kürzel bleiben auch in der englischen Fassung gleich. Element-IDs bleiben `stp-NN`, `kwp-NN`, `lab-NN`. Im Inhaltsverzeichnis und in der Seitenleiste ohne „PW-“. Keine Rack-Positionen (Reihe N), keine HP-Breiten und keine Gehäuseangaben im Buch; die zwei Slimline-Attenuverter heißen Attenuverter 1 und 2.
- Kapitel: `<section class="part chapter" id="kN">`; B2-Seiten: `<article class="sample" id="b2-x0n">`; Modulporträts `mp-…`; B3 `b3-0n`; KWP `kwp-NN`; Standard-Patches `stp-NN`
- Standard-Patches (STP): eigene Patches aus Sessions am Pult. Werte des Spielers übernehmen, Ergänzungen des Buchs als „Vorschlag“ kennzeichnen; Aufbau: Kern-Idee · Patchplan mit Stufen · Kabelliste · Regler (Doepfer-Skala 0–10 = 7–17 Uhr) · Kontrollpunkt · Learnings (Kasten `stp-learn`) · Varianten als Steigerung (`stp-steig`, Kästen `stp-var v1|v2`) · Fehlersuche · Querverweise. Neue Karte: Zeile in der Übersicht von stp.html und in Teil I (`#kwp-stp`), Seitenleiste, Inhaltsverzeichnis, Fundstellen in den Modulporträts („STP 01“)
- Bausteine 00–13, Kontrollpunkt nach jeder Stufe, Kabel durchnummeriert; Klassen `n audio|cv|gate|trig|zero`
- Signalfarben im Fließtext: `<span class="a|c|g|t">`
- Prüfmarken: `tag-h` Hersteller · `tag-ok` verifiziert · `tag-p` am Gerät prüfen · `tag-d` offen
- Signalfarben: Audio blau, CV orange, Gate grün, Trigger magenta, MIDI grau gestrichelt (Kabeltyp `midi`)
- Beads-Labor (LAB): Status „noch nicht gespielt“, bis der Beads im Pult ist; jedes Labor beginnt mit „Funktion · bei mir · geht auch mit“; Quelle (Video von The Unperson) in der Statuszeile und in den Quellen
- Neue Fassung: Titelzeile und Lede in body1.html, Inhaltsverzeichnis-Eintrag „Was sich geändert hat · Fassung …“, Eintrag `aend-NN`, Fußzeile in anhang.html
- disting NT (seit 3.3): alle Algorithmen nach Handbuch v1.20 dürfen vorkommen, wo sie einem Patch helfen und nicht zu speziell sind. Nur mit 8 Ausgängen planen (6 vorn, 7/8 am TMB), sparsam: als Joker ein Algorithmus mit 1–2 Ausgängen, Modulation intern über Aux-Busse 21–64; kein Ersatz für Module, die stecken. Die Ausgänge des NTX-8CV (dann ohne TMB, netto +6) nur in Ausnahmefällen, etwa für Collagé

## Offene Punkte
Maßgeblich ist Teil VI der Seite („Am Pult prüfen · alle offenen Marken“, pruefen.html). Die Listen aus Bausatz 1.11 sind darin aufgegangen.

## Am Pult verifiziert (Stand 1.11, Weiteres in den Kapiteln mit `tag-ok`)
A-106-5 LP = 7 Uhr · A-124 LP = 7 Uhr · A-130-8 Lötbrücken offen · CatSynth Attenuverter: OFFSET ohne Eingang = Spannungsquelle · 281t-Modusschalter links unter CYCLE · µYarns 1M, GATE 1 oben links, CV 1 daneben · Big-O F.IN, FOLD, Fold-CV · Surges schwingt selbst · L6: 8 CatSynth-Passivfader vor den Eingängen
