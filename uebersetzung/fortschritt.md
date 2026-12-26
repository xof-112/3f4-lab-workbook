# Fortschritt der englischen Fassung

Plan: [plan.md](plan.md) · Begriffe: [glossar.md](glossar.md) · Werkzeug: `tools/i18n.py` (Hilfe: `python3 tools/i18n.py`)

## Etappen

| Nr. | Inhalt | Wörter (gezählt 21.12.) | Stand |
|---|---|---|---|
| 0 | Werkzeug, `build.py --lang en`, `i18n/`, `docs/en/`, Glossar-Entwurf, diese Datei | – | ✅ 21.12.2026, Fassung 3.24, Commit b333606 |
| 1 | Oberfläche: `script`, `head`, `build` (Vorlese-Leiste, Rücksprung) und `body1` | 11.100 | ✅ 21.12.2026, Commits 81a2ed9 + a0fbc67 |
| 2 | `body2`, `ch02`, `ch03` | 14.300 | ✅ 21.12.2026, Commits 2207360, d679e20 und der Abschluss-Commit danach |
| 3 | `ch04`, `ch05` | 18.300 | ✅ 21.12.2026, Commits dbd8265 und der Abschluss-Commit danach |
| 4 | `ch06`, `ch07` | 10.900 | ✅ 21.12.2026, Commits ce7f637 und der Abschluss-Commit danach |
| 5 | `ch08`, `ch09` | 17.600 | ✅ 21.12.2026, Commits 9f8ed53, 218cb63, 4a25e67; dazu Stilpass über Etappen 1–4 |
| 6 | `ch10`, `kwp-register`, `anhang` | 14.900 | ✅ 21.12.2026, Commits a98b8ce, 2f1611e, 23a3e56, 6b97615 und der Abschluss-Commit danach |
| 7 | `band2` Teil 1: `todo band2 --stop b2-c` (Techniken A, B) | 9.500 | ✅ 21.12.2026, Commits der Etappe 7 (Zwischenstände und Abschluss-Commit) |
| 8 | `band2` Teil 2: `--start b2-c --stop b2-f` (Techniken C–E) | 11.200 | ✅ 21.12.2026, Commit der Etappe 8 |
| 9 | `band2` Teil 3: `--start b2-f --stop mp-` (F-Seiten, Modulübersicht, Register, Funktion statt Modul) | 9.400 | ✅ 25.12.2026, Commit der Etappe 9 |
| 10 | `band2` Teil 4: `--start mp-` (Modulporträts) | 14.000 | ✅ 25.12.2026, Commit der Etappe 10 |
| 11 | `band3` Teil 1: `--stop b3-04` (Grundpatch, B3-01 bis B3-03) | 14.800 | ✅ 25.12.2026, Commits cb1a501 und der Abschluss-Commit danach |
| 12 | `band3` Teil 2: `--start b3-04` (B3-04, B3-05, Stilvergleich) | 6.900 | ✅ 25.12.2026, Commit der Etappe 12 |
| 13 | `werkstatt` Teil 1: `--stop pw-klassik` (Übersicht, Brot und Butter, + nachgebaut) | 14.100 | ✅ 25.12.2026, Commit der Etappe 13 |
| 14 | `werkstatt` Teil 2: `--start pw-klassik` (Klassiker, Nachempfunden, Labore, NT-Exkurs) | 15.100 | ✅ 25.12.2026, Commit der Etappe 14 |
| 15 | `beads`, `stp` | 14.100 | ✅ 25.12.2026, Commit der Etappe 15 |
| 16 | Add-ons A1–A7 ins Buch eingebaut (deutsch und englisch), `addonregister` neu | 31.200 | ✅ 25.12.2026, Fassung 3.26, be64960 |
| 17 | `pruefen` (bis 25.12. Nr. 16) | 11.600 | ✅ 25.12.2026, Commit der Etappe 17 |
| 18 | Grafiktexte aus `figs*.py` (Wörterliste), Sprachumschalter DE/EN, Endprüfung (bis 25.12. Nr. 17) | 3.200 (635 Zeilen) | ✅ 25.12.2026, Fassung 3.27, Commit der Etappe 18 |

Die Wörter sind mit `python3 tools/i18n.py stats` bzw. `words` gezählt, ohne Doppelungen innerhalb eines Teils, aber mit dem Text in Inline-SVGs, Attributen und Scripts (gesamt rund 207.700). Gleiche Zeilen in mehreren Teilen werden nur einmal übersetzt: Nach jedem `apply` übernimmt `extract` sie in alle anderen Teile, die offene Zahl sinkt dort mit.

## So arbeitet eine Etappe

```
git pull --rebase origin main
python3 tools/i18n.py extract                     # de-JSON auffrischen, en-JSON abgleichen
python3 tools/i18n.py todo ch02 --limit 150 > /tmp/todo.json        # offene Zeilen {h: deutsch}
#   … übersetzen, als {h: englisch} nach /tmp/done.json schreiben …
python3 tools/i18n.py apply ch02 /tmp/done.json   # prüft Tags, Platzhalter, Leerzeichen, Quotes
python3 tools/i18n.py extract                     # Übersetzungen in andere Teile übernehmen
python3 tools/i18n.py check                       # alle en-Zeilen prüfen
python3 build.py --lang en                        # → docs/en/index.html
python3 tools/i18n.py links docs/en/index.html    # tote #-Links, doppelte IDs
python3 tools/i18n.py german docs/en/index.html   # deutsche Reste
```

Blockweise (150–300 Zeilen) übersetzen, nach jedem Block `apply` und bei Bedarf committen. Eine halbe Datei ist kein Problem: Offene Zeilen bleiben im Build deutsch.

## Etappe 0: was gebaut ist

- `tools/i18n.py`: zerlegt jeden Teil (ORDER aus `build.py`, dazu die `{{INC}}`-Dateien `stp.html` und `beads.html`, dazu die Bausteine `SNIPPETS` in `build.py` als Teil `build`) in Zeilen der Arten `html`, `svg`, `attr`, `knob`, `js`, `jsfrag`. Hash je Zeile (sha1 des deutschen Textes, 10 Zeichen). `selftest` beweist: ohne Übersetzung byte-gleich, mit Pseudo-Übersetzung bleiben alle IDs und Links gleich, und im sichtbaren Text der Teile bleibt kein deutsches Stoppwort übrig.
- `build.py --lang en`: setzt die Seite aus den Übersetzungen zusammen, schreibt nur `docs/en/index.html` (`<html lang="en">`), die deutsche Seite bleibt byte-gleich (geprüft, sha256 vor/nach gleich).
- `i18n/en/_code.json`: feste Code-Ersetzungen im Script (Zahlen- und Datumsformat `en-US`, englische Vorlesestimme).
- `docs/en/index.html` ist bis Etappe 1 noch deutsch (nur das Gerüst).

## Etappe 1: Hinweise

- Vier neue Code-Ersetzungen in `i18n/en/_code.json` (Einzahl/Mehrzahl „beat/beats“, öffnendes “ in der Formleiste, „2. und 3. Teilton“ → „partials 2 and 3“, Vorlesen überspringt auch „↗ see“). Die zugehörigen Zeilen in `script.json` bleiben bewusst deutsch (en = de), sonst greift die Ersetzung nicht.
- Im Script bleiben CSS-Selektoren, Klassen und Ereignisnamen unverändert (en = de). Die Vorlese-Regel `(\d),(\d)` bekommt `$1,$2` (Tausender werden im Englischen nicht als „Komma“ gelesen).
- Die alten Schreibweisen in der Tabelle „Vereinheitlicht in 2.0“ (`<code class="old">`) bleiben deutsch: Sie zitieren den früheren deutschen Text.

## Etappe 2: Hinweise

- `tools/i18n.py extract` übernahm Übersetzungen bisher nur in neue Zeilen, nicht in schon vorhandene leere (`en = ""`). Behoben: Jetzt füllt `extract` jede leere Zeile aus der Gesamttabelle, wie oben beschrieben. Dadurch sanken beim ersten Lauf auch die offenen Zeilen in späteren Teilen (gleiche Überschriften, Bausteine).
- Kanäle in Grafikbeschriftungen kurz („ch 1“, „ch A“), im Fließtext ausgeschrieben („channel 1“).

## Etappe 3: Hinweise

- Kartentitel in Verweisen (z. B. „Drei Stimmen, eine löst sich“) folgen den schon übersetzten Titeln im Inhaltsverzeichnis von `body1`. Spätere Etappen (13, 14) sollten dieselben Titel nehmen.
- Der Titel „Klangwege im Pult“ bleibt im Fließtext deutsch in “…” (wie im Glossar). Die `german`-Prüfung meldet deshalb in ch04/ch05 zwei Treffer „im“; das ist gewollt.
- Tabellenkopf „Takt bei 90 BPM“ (Notenwerte) → „Length at 90 BPM“.

## Etappe 4: Hinweise

- Die Beschriftungen der Leo-Leo-Panelkarte in ch06 („Regeln für Lauf“, „ABCD und DCBA“, „Zahlen = Reihenfolge der Schritte …“) kommen aus `figs*.py` und bleiben bis Etappe 17 deutsch. Sonst meldet `german` für Kapitel 06/07 nichts.
- „Geht auch mit“: Für „als LFO FOUR LFO“ gibt es in ch05 zwei Fassungen („as an LFO“ / „as LFO“); ch06 nimmt durchgehend „as an LFO FOUR LFO“.
- Neue Funktionsnamen in „Geht auch mit“: Matrix-Sequencer → matrix sequencer, Zufallsschleife, Pulse → random loop, pulses, Drums mit Effekt → drums with effect, Drum-Samples → drum samples, euklidische Gates → Euclidean gates (stehen auch im Glossar).

## Etappe 5: Hinweise

- Neue Stilregel „nicht zu wörtlich“ (xof, 21.12.2026) steht im Glossar unter Grundsätze und im Grundprompt in `plan.md`.
- Stilpass über Etappen 1–4 (body1, body2, ch02–ch07): Germanismen gesucht und gezielt geglättet, kein kompletter Neuübersatz. Vor allem „dose/dosing“ (17 Zeilen) → set/scale, dazu einzelne Sätze wie „How time comes about in the rack“ → „Where the clock comes from in the rack“, „Goal before guide value“ → „What you hear comes first“, „thrift rule“, „So that you can still steer …“.
- „Geht auch mit“: „als LFO FOUR LFO“ heißt jetzt überall „FOUR LFO as an LFO“ (ch02–ch09), in ch05 „cycling, as an LFO“.
- In ch08/ch09 bleiben nur Grafiktexte aus `figs*.py` deutsch (Etappe 17), z. B. „Throw: Hüllkurve, Gate“, „4 Allpässe“, „nur Abhören“ und die aria-labels der Figuren.
- Die Spielplatz-Texte der Formleiste kommen aus `script` (Etappe 1); die Knopfbeschriftungen in ch09 folgen ihnen („hard cut allowed“, „Sound on“).

## Etappe 6: Hinweise

- Patchnamen in ch10: 10A “The playing surface”, 10B “Levels and multitrack”, 10C “The repeatable performance”, 10D “The duo”; in Bildunterschriften klein nach dem Komma („Patch 10A, the playing surface.“).
- Makronamen „Glanz“, „Raum“, „Ausdruck“ heißen “Shine”, “Space”, “Expression”, auch in den Regler-Beschriftungen (SHINE, SPACE, PRESSURE).
- Im KWP-Register bleiben die Varianten „Weiche Blende“ (KWP-11) und „Spannungsgesteuerte Zugriegel“ (KWP-03) als “Soft fade” und “Voltage-controlled drawbars” übersetzt; Etappe 13/14 sollte die Variantentitel auf den Karten genauso nennen.
- Quellenliste (anhang): Linktexte, die Seitentitel zitieren (Videotitel, „Operation Manual“, „User Guide“), bleiben wie im Original; nur die deutschen Beschreibungen sind übersetzt. „740HP Rack-Schema“ bleibt als Titel deutsch.
- Die `german`-Prüfung meldet in den drei Teilen nur „im“ aus dem Titel “Klangwege im Pult” und „die“ in “die away”.

## Etappe 7: Hinweise

- 588 offene Zeilen in B2-A-01 bis B2-B-06 übersetzt (rund 9.500 Wörter). Seitentitel folgen dem Inhaltsverzeichnis in `body1` („Audio, CV, gate and trigger“, „Classic voice architectures“ …); „Technikseite“ → “Technique page”, „Kennwerte im Pult“ → “Key figures in my rack”.
- Die `german`-Prüfung meldet im Abschnitt B2-A/B nur Grafiktexte aus `figs7.py` (Schwellen-Grafik in A-01, Clipping-Grafik und Kanalplan in A-02); die kommen in Etappe 17.
- Tabellenköpfe der Swarm-Buchsen („Ein · Aus“) → “In · Out”; Swarm-Modellnamen (Organ, Strings, Reed …) und Reglernamen in Kleinschrift (spread, character, in, voice vol) bleiben wie auf dem Panel.
- „dosieren“ auch hier vermieden: „Jedes Ziel bekommt seine Dosis“ → “Each destination gets its own amount”, „über einen Send dosiert“ → “amount set with a send”.

## Etappe 8: Hinweise

- 732 offene Zeilen in B2-C-01 bis B2-E-05 übersetzt (rund 11.600 Wörter). Kartentitel und Abschnittsverweise wie in Etappe 3–7 („patch 5C“, „side note 5S“, „extensions“, „variation 3“); Patch 5C heißt im Text wie in ch05 “Distance”.
- „Programm“ (Cre8audio) bleibt ohne Artikel („Programm leads“, „Programm’s CHANCE IN“).
- Die `german`-Prüfung meldet im Abschnitt B2-C bis B2-E nur Grafiktexte aus `figs*.py` (Hüllkurven-Grafik in C-01 „Trigger genügt“, Halbierungs-Grafik in E-04); die kommen in Etappe 17.
- Roboto (E-05): „am Gerät prüfen“ steht oft mitten im Satz; im Englischen dann mit Doppelpunkt davor („How long the delay is: check on hardware“).

## Etappe 9: Hinweise

- 782 offene Zeilen von B2-F-01 bis MOD-0 „Funktion statt Modul“ übersetzt (rund 9.400 Wörter). Die `german`-Prüfung meldet in diesem Abschnitt nichts.
- Das Rezeptverzeichnis (B2-F-03) nennt schon die Titel aus Band 3 und Band 4. Etappen 11–14 sollten dieselben Titel nehmen, z. B. B3-01A “pad, breath, space”, B3-04A “rules instead of moves”, PW-KL-03 “Carrier, modulator, folder, LPG”, PW-BB-10 “Four taps, darkened return path, slight wobble”, PW-NB-01D “Morph 4, built properly (note M1)”. Vollständige Liste: `band2.json`, Zeilen mit „Patch B3-“ und „PW-“.
- MOD-IDs bleiben deutsch (MOD-Passivfader, MOD-Masterkeyboard), der Modulname daneben ist übersetzt (“CatSynth passive faders”, “88-key master keyboard”).
- Reihenfolge in Verzeichnissen („alphabetisch nach Modulname“) bleibt wie im Deutschen.

## Etappe 10: Hinweise

- 521 offene Zeilen ab MOD-Mixer übersetzt (rund 13.500 Wörter); `band2` ist damit komplett. Die `german`-Prüfung meldet in den Porträts nichts; deutsch ist dort erst wieder die Einleitung zu Band 3.
- Die Auszüge mit „↗ Stelle“ zitieren Prüfstellen aus Band 1 bis 4. Zitate aus schon übersetzten Kapiteln haben denselben Wortlaut wie dort. Zitate aus Band 3, `werkstatt` und `stp` sind hier zuerst übersetzt: Etappen 11–15 sollten den Wortlaut aus `band2.json` übernehmen (Zeile suchen, in der der deutsche Satz vorkommt).
- „[prüfen]“ im Fließtext der Auszüge → „[check]“ (nicht „check on hardware“, das ist die Marke).
- „0 Stil-Lektionen“ → “no style lessons”; „1 Seiten“ → “1 page”.

## Etappe 11: Hinweise

- 1053 offene Zeilen von der Einleitung zu Teil IV bis B3-03 übersetzt (rund 14.000 Wörter). Die `german`-Prüfung meldet im Abschnitt nichts.
- „Dynamik-Weiche“ → “dynamics switch” mit den Stellungen “note” und “drone” (wie schon in der Patchkarten-Vorlage im Script); „Krepp-Marke“ → “tape mark”, „Kipp-Marke“ → “tipping mark”. Etappe 12 sollte dieselben Begriffe nehmen.
- Tonnamen: das deutsche h heißt im Englischen b (h' → b'); die übrigen bleiben klein mit Strichen wie im Deutschen.
- Teile des Ambient-Bogens und der Techno-Form heißen wie in der Formleiste (`script`): Void, Breath, Pad …, Intro, Groove, Theme ….
- Grafik- und Reglertexte in B3-00 bis B3-03 gegen das Deutsche auf Überstand geprüft; einige sind deshalb kürzer („passive faders“, „3 or 4 echoes“, „shortest“).
- Aus anderen Teilen übernommene Einzelwörter passen nicht immer: In `band3` heißen Form, Anschlag, Mischen und Ebene jetzt “Form”, “Strike”, “Mixing” und “Layer” (vorher “Shape”, “Hit”, “mixing”, “Level”). Spätere Etappen sollten die übernommenen Einwort-Zeilen kurz mitlesen.
- `tools/i18n.py`: Beim Bauen geht jetzt die Übersetzung im eigenen Teil vor der Gesamttabelle. Vorher galt für gleiche deutsche Zeilen überall die erste Fassung, auch wenn ein Teil eine eigene hatte.
- Im Deutschen aufgefallen: B3-03 kündigt „vier eigene Varianten“ an, es sind aber fünf. Englisch vorerst genauso (“four variations”).

## Etappe 12: Hinweise

- 539 offene Zeilen in B3-04, B3-05 und im Stilvergleich übersetzt (rund 6.800 Wörter); `band3` ist damit komplett. Die `german`-Prüfung meldet im Abschnitt nichts.
- „Rahmen und Inhalt“ → “frame and content” mit den Abschnitten Locked, Flipping, Density, Frost, Drifting, Crowded, Thinning, Locked; „kippen“ (Bits der Turing) → “flip”. Teile der additiven Form: Motif, Accent, Kick, Hi-hat, Echo, Shift, Teardown, Motif.
- Übernommene Einzelwörter berichtigt: „Takt“ heißt in `band3` “Beat” (vorher “Clock”), „Teiler“ als Tabellenzeile “Divider”.
- Grafiktexte auf Überstand geprüft und einige gekürzt („Quantizer 2, minor“, „− BD, HH“, „Ch 2 short, 3 loop“).
- Im Deutschen aufgefallen: B3-04 kündigt „vier eigene Varianten“ an, es sind aber fünf (wie in B3-03). In der Rastergrafik von B3-05 heißt es „schwarze Striche“, in der dunklen Ansicht sind sie weiß. Englisch vorerst genauso.

## Etappe 13: Hinweise

- 1071 offene Zeilen von der Einleitung zu Band 4 bis zum Ende von „Brot und Butter + · nachgebaut“ übersetzt (rund 13.400 Wörter). **Letzte fertige Karte: PW-NB-02 (Die endlose Spirale). Etappe 14 beginnt mit der Reihe Klassiker, PW-KL-01:** `todo werkstatt --start pw-klassik`.
- Wiederkehrende Bausteine, bitte in Etappe 14 gleich halten: „Vorlage“ → “the original”, „Vorlage öffnen“ → “Open the original”, „Wenn es nicht klingt“ → “If it doesn’t sound right”, „Kontrollpunkt“ → “Checkpoint”, „Alle Module stecken“ → “Every module is in”, „Umstecken“ → “Repatch”, „Fassung B“ → “version B”, „Band 3 · KWP“ → “Volume 3 · KWP”.
- In Kabelzeilen: “2×4 mult section A”, “1×8 mult”, “passive fader → L6 ch 3”, “echo”/“mixer” klein, am Zeilenanfang groß.
- In der Einleitung zu Band 4 steht auf Englisch zusätzlich, dass PW für Patch Workshop steht und die Buchstaben dahinter von den deutschen Reihennamen kommen (so im Plan vorgesehen).
- „Rings aus dem Pad lösen“ bleibt in PW-BB-06 einmal deutsch: Dort ist es der Titel des externen Detailblatts.
- Das EuroPi-Skript in PW-NB-01C ist eine einzige Zeile in der Liste; in der Übersetzung müssen die Zeilenumbrüche und Einrückungen erhalten bleiben.
- Knopfbeschriftungen im Browser auf Überstand geprüft und einige gekürzt („energy up, space down“, „window width“).
- Im Deutschen behoben (25.12.2026): Auf 13 Karten nannte der Kopf zwei verschiedene Kabelzahlen. Die Gesamtzahl passte überall zur nummerierten Kabelliste, die Zahl beim Aufbau war veraltet und ist angeglichen (deutsch und englisch).

## Etappe 14: Hinweise

- 1021 offene Zeilen von „Klassiker“ (PW-KL-01) bis PW-LNT-06 übersetzt, samt den Modul-Laboren Modulation und disting NT und dem NT-Exkurs (rund 14.600 Wörter); `werkstatt` ist damit komplett.
- „Vorlage“ → “the original”, das Vorbild-Yarns → “the original Yarns”; „Tonhöhen-Anschlag“ → “pitch strike”; „schiefe Quinte“ → “crooked fifth”; Tonname H → B.
- „Takt“ als Tabellenkopf bei den drei Modulationsquellen heißt “Timing”, „Größe“ in der Referenztabelle von PW-LMO-01 “Parameter”.
- Einige Reglertexte gekürzt, damit sie nicht über die Grafik hinausragen („carrier depth“, „stream density“, „2 of 3 on top“).
- Im Deutschen aufgefallen: Die Kurzverweise „PW-LNT-01 bis 38“ bzw. „PW-LNT-02 bis 38“ im NT-Exkurs, beim Joker und in PW-LNT-01 stammen noch aus der alten Nummerierung; die Reihe endet bei PW-LNT-06. In beiden Sprachen berichtigt (68da3b3).

## Etappe 15: Hinweise

- 900 offene Zeilen in `beads` (300) und `stp` (600) übersetzt (rund 14.700 Wörter); beide Teile sind damit komplett. Die `german`-Prüfung meldet im Beads-Labor nichts, in den Standard-Patches nur Grafiktexte aus `figs*.py` (Etappe Grafikbeschriftungen).
- „Learning“ → “Lesson”; Stufen des 258-Basses: rich, wobbly, nasty, spacey; Sidechain: gentle, 909, pumping, wet only; Roboter-Drums: glitch, break, pitch sequence, vibrato. „Grundbaustein“ → “basic block”, „Summenbuchse 1-4“ → “sum jack 1-4”.
- „Drehen auf 15 Uhr“ usw. steht im Englischen in 12-Stunden-Form (“3 o’clock”).
- Übernommene Einzelwörter berichtigt: „Aufbau“ heißt in `stp` “Structure”, „Ablauf“ in `beads` “Steps”.
- Vier Reglertexte gekürzt, damit sie nicht über die Grafik hinausragen (z. B. “12:00 · 12:30 fat”, “until VCA is open”).
- Im Deutschen aufgefallen: Das Learning zur Melodie in PW-BB-01 sagt „Ein Schieberegister, drei Rollen“, nennt aber nur zwei (Pulses: Rhythmus, Volts: Tonhöhe). Englisch steht “two roles”; der deutsche Text ist unverändert.

## Etappe 16: Hinweise

- Neu in der Liste, deshalb verschieben sich die Nummern: `pruefen` ist jetzt Etappe 17, Grafiktexte, Umschalter und Endprüfung sind Etappe 18. In den Hinweisen der Etappen 1 bis 15 meint „Etappe 17“ noch die Grafiktexte.
- Die sieben Add-ons stehen jetzt im Buch: neun Karten (PW-BB-14 bis 19, PW-KL-06 bis 08), rund 40 Abschnitte und der Umbau von PW-BB-03. Jeder Teil endet mit einer Zeile „Herkunft“ (Klasse `aus`), das Register dazu ist `addonregister.html` (Anhang D, per INC in `anhang.html`).
- Rund 31.200 Wörter in 17 Teilen. Die Add-ons brachten ihre Übersetzung mit; neu übersetzt sind Register, Herkunftszeilen, Übersichten, Bildunterschriften und Versionseintrag. Offen ist nur noch `pruefen`, davon 173 Zeilen aus den Add-ons schon übersetzt.
- „Herkunft“ → “Origin”, „Aus demselben Zusammenhang“ → “From the same context”, „Add-on-Register“ → “add-on register”.
- Die Links im Register auf die ursprünglichen Seiten zeigen im Englischen auf deren `en/`-Fassung (sieben Einträge in `_code.json`).
- `pp_stp03` in `figs8.py` ist neu gezeichnet; der aria-Text und die Untertitel „Ruhepunkt, Hub“, „am Takt“ gehören in Etappe 18.
- PW-BB-01, Kabel 25 und 55, Elements OUT L oder OUT R: beantwortet mit Fassung 3.28 (beide).

## Etappe 17: Hinweise

- 876 offene Zeilen in `pruefen` übersetzt (rund 11.600 Wörter); damit sind alle HTML-Teile komplett (`stats`: 0 offen). Die `german`-Prüfung meldet in Anhang B nichts; im Dokument bleiben nur Grafiktexte aus `figs*.py` (Etappe 18).
- Gut zwei Drittel der Einträge zitieren das Buch. Ihr Wortlaut kommt aus den schon übersetzten Teilen (Zuordnung über `id="pr-N"`), damit Eintrag und Stelle gleich klingen. Ändert sich dort eine Übersetzung, den Eintrag hier mitziehen.
- „[prüfen]“ → “[check]”, „Am Pult zu prüfen“ → “Still to check on the rack”, „zur Stelle 12“ → “to item 12”.
- In `ch09` vier Seitenangaben berichtigt („S. 20“ → “p. 20”).
- Berichtigt 25.12.2026 (xof: disting NT und øchd sind im Rack), deutsch und englisch: pr-211 (kein „geplanter disting NT“ mehr), MOD-øchd, Porträt-Einleitung, Einleitung Beads-Labor, PW-LBE-08, PW-LMO-01.

## Etappe 18: Hinweise

- Neuer Teil `figs` im Werkzeug: `i18n/en/figs.json` ist die Wörterliste für alle 38 Grafiken aus `figs*.py` (Beschriftungen und aria-Texte). Übersetzt wird das fertige SVG beim Bauen, der Python-Code bleibt deutsch. Die Liste `F` der Grafiken steht jetzt in `grafiken.py`, damit `build.py` und das Werkzeug dieselbe lesen. `todo figs`, `apply figs` wie bei jedem anderen Teil.
- Bisher unbemerkt deutsch geblieben, weil nur Großbuchstaben oder Zahlen: KANAL 1 → CH 1, SUMME 5-8 → SUM 5-8, KURVE, GLANZ, RAUM, DRUCK, RESONANZ, L6-Kanäle K1–K6 → ch 1–6 (wie im Glossar; K1/K2 am EuroPi sind Knöpfe und bleiben), Dezimalkommas wie 0,17 V. `keepable` und `has_text` in `tools/i18n.py` erkennen solche Stellen jetzt und melden sie als offen.
- Sprachumschalter: Knopf „EN“/„DE“ oben rechts (`{{LANG}}` in `body1.html`, Adressen in `build.py`, Verhalten in `script.html`). Er öffnet die andere Fassung an der gerade gelesenen Stelle. Haken, Notizen, Lesemarken und Ansicht gelten für beide, weil sie im selben Browserspeicher liegen; die Formleiste speichert je Sprache getrennt (`wb-form9-en`), weil sie Teilnamen enthält. Dazu `hreflang`-Angaben im Kopf beider Webseiten.
- Endprüfung: 0 Zeilen offen, 1773 IDs in beiden Fassungen, keine doppelt, keine toten #-Links; keine Fehler im Browser; alle 605 SVGs gegen das Deutsche auf Überstand geprüft und zu lange Texte gekürzt. `german` meldet noch 9 Wörter, alle gewollt (deutsche Titel in Anführungszeichen, englisches „die“).
- PW-BB-01 „drei Rollen“ ist seit 3.28 geklärt. In zwei Grafiken steht „Schwarz“ bzw. „schwarze Striche“, in der dunklen Ansicht sind sie hell (Echo-Grafik in Kapitel 08, Raster in B3-05).

## Fassung 3.28: Nachgezogen

- Antworten von xof vom 25.12.2026, deutsch und englisch: PW-BB-01 mit Elements stereo (OUT L und OUT R, neue Kabel 58, 60 bis 63), zweiter Volts-Expander als dritte Rolle (Kabel 59, Marke 494), zwei Varianten (OTF spielt die Melodie, Rings statt Elements); PW-BB-03 Variante 5 im Ausbau mit PITCH nur auf Schritt 2; Beads „kommt bald“. Damit ist „drei Rollen“ auch im Englischen “three roles”.
- `pp_stp01_groove` und `pp_stp01_lpg` in `figs8.py` neu gezeichnet. Nächste freie Marke: pr-495.

## Fassung 3.29 bis 3.34: Nachgezogen

- 26.12.2026, in einem Zug: rund 25.000 Wörter in zwölf Teilen (neu dabei: `mesa`), danach 0 Zeilen offen. 1949 IDs in beiden Fassungen gleich, keine toten #-Links, keine doppelten IDs.
- Neue Festlegungen: „Übergreifende Konzepte“ → “Overarching concepts”, „Vertiefung je Modul“ → “More by module”, „Weiter am Modul“ → “More on the module”, „Nach <Name>“ (Video-Quelle) → “After <Name>”, „Worauf es ankommt“ → “What matters”, „Umdrehen“ (Spannung) → “invert”, „Handgriff“ (Tastenkombination) → “button combination”, „knapp vor dem Heulen“ → “just short of howling”.

## Fassung 3.35: Nachgezogen

- 26.12.2026: Berichtigungen nach einer Durchsicht von außen, 37 Zeilen, danach 0 offen. Deutsche Notennamen (H, B, Cis, His) werden englisch zu B, B♭, C#, B#. „B′“ in PW-LNT-05 ist im Englischen B♭′.

## Offene Punkte

- Entschieden 21.12.2026 (xof): amerikanisches Englisch, „das Pult“ = „the rack“. Steht im Glossar.
- Grafiktexte aus `figs*.py` (Platzhalter `{{FIG}}`) stehen seit Etappe 18 im Teil `figs` (`i18n/en/figs.json`).
- Drei JS-Strings mit angeschnittenem Tag sind als `jsfrag` erfasst (z. B. „ halten (PLAY STEP)">“): beim Übersetzen nur die Wörter ändern.

## Fassung 3.36: Nachgezogen

- 26.12.2026: neuer Teil `daw` (Anhang E, DAW 2 Eurorack) und der Hinweiskasten am Anfang, 0 Zeilen offen. „Session-Ansicht“ = Session View, „Denkfallen“ = thinking traps, „Griff“ = move. Dazu der Kasten zu Band 0 (`#band0-hinweis`): Band 0 = Volume 0, seit 27.12.2026 „Historybook“ = the History Book, der Link zeigt je Sprache auf die eigene Datei.
