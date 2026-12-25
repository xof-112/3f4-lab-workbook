# Add-ons zum 3F4-Lab Workbook

Vorläufige Ergänzungen, die neben dem Buch entstehen, damit die laufende Übersetzung ungestört bleibt.
Kein Add-on ändert eine Hauptdatei, build.py oder i18n/. Später werden sie gesammelt übernommen.

**Stand 25.12.2026: A1 bis A7 sind mit Fassung 3.26 ins Buch übernommen** (Anhang D, `addonregister.html`, zeigt wohin). Die Quellen hier bleiben als Archiv mit den Prüfberichten stehen; Änderungen an übernommenen Teilen nur noch in den Hauptdateien. Nächste freie Nummern: Marke pr-494, Karte #48, PW-BB-20, PW-KL-09, Add-on A8.

| Add-on | Inhalt | Stand |
|---|---|---|
| `pads/` (A1) | Pads nach The Unperson: Prüfbericht, Karte PW-BB-14 (#39), Einschübe B1-04, B1-08, B2-F-01, B3-01, PW-LBE-04, PW-LBE-07, Prüfmarken pr-408–419 | 21.12.2026, Basis Fassung 3.24 |
| `roboter-drums/` (A2) | PW-BB-03 Roboter-Drums: Grundpatch ohne Mult, ROBOT schaltet um (Befund am Pult), Variante 3 Matrixmixer, Variante 4 Glitch, Variante 5 LFO und Zufall (auch 3 gegen 4 mit beiden A-151), Korrekturen in B2-E-05, Prüfmarken pr-422–431 (pr-369 beantwortet, pr-377/378 entfallen); Patchplan `pp_stp03` muss bei der Übernahme neu gezeichnet werden | 22.12.2026, Basis Fassung 3.25 |
| `berlin-school/` (A3) | Simples Berlin School Sequencing: Karte PW-KL-06 (#40) mit Grundstimme, drei Patches (Transposition, Delay, Ratchet), fünf Ideen, drei Übungen, Notizfeldern und Patchplan in vier Stufen; Hauptweg mit Leo Leo statt Muxlicer; Prüfmarken pr-432–438 | 23.12.2026, Basis Fassung 3.25 |
| `mondsequenz/` (A4) | 16-Step-Mondsequenz nach Sieni Instruments: Prüfbericht, Karte PW-KL-07 (#41) mit 19 Kabeln in vier Stufen, Einschübe B1-06 (6.9), B2-A-03, B3-05, Quellen, Prüfmarken pr-439–447; Rack-Liste vom 23.12. (Skies statt Beads) | 24.12.2026, Basis Fassung 3.25 |
| `modular-composing/` (A5) | Modular Composing nach Cinematic Laboratory: Prüfbericht, Karten PW-BB-15 (#42, Chaos-Kontrapunkt, 18 Kabel) und PW-BB-16 (#43, Eine Note, 17 Kabel), Einschübe B1-07, B1-09, B1-10, B2-C-03, B2-C-04, B2-F-01, B3-04, Quellen, Prüfmarken pr-448–461 | 24.12.2026, Basis Fassung 3.25 |
| `monotrail/` (A6) | Monotrail Tech Talk, neun Videos: Prüfbericht, Karte PW-BB-17 (#44, generativer Zwei-Stimmen-Patch, 38 Kabel in vier Stufen), Einschübe B1-05, B1-08, B2-B-03, B2-C-02, B2-C-03, B2-F-01, B3-04, Quellen, Prüfmarken pr-462–476; bei der Übernahme in B2-B-01 und B2-B-03 „Surges (3×)“ auf 2× berichtigen | 24.12.2026, Basis Fassung 3.25 |
| `live-westcoast/` (A7) | Live-Jam und West Coast, 14 Videos (The Unperson, Stazma, Nero Di Seppia, Free Tribe, Synth Seeker): Prüfbericht, Karten PW-BB-18 (#45, Live-Jam-Techno, 26 Kabel in vier Stufen), PW-KL-08 (#46, Buchla-DFAM, 14 Kabel) und PW-BB-19 (#47, Rings in den Granular, 7 Kabel), Einschübe B1-02, B1-07, B1-08, B2-A-03, B2-B-02, B2-B-04, B2-D-03, B3-02, B3-03, B3-05, Quellen, Prüfmarken pr-477–493 | 24.12.2026, Basis Fassung 3.25 |
| `bestandteile/` | Übersicht: welche Bestandteile des Buchs A1 bis A7 ergänzen, ändern oder berichtigen, dazu offene Entscheidungen. Steht vorn im Sammeldokument und wird mit jedem neuen Add-on nachgezogen | 24.12.2026 |

## Aufbau eines Add-ons
- `<name>/<name>.html` deutsche Quelle im Markup des Buchs; jeder Einschub steckt in `<div class="addon-ziel" data-ziel="Datei · Stelle">`.
- `<name>/<name>.en.html` englische Parallelfassung mit identischem Markup (nur zum Schreiben und Abgleichen).
- `<name>/i18n/en.json` Zeilen im Format der Übersetzung (h, k, de, en), erzeugt mit `python3 addon/build_addon.py <name> --align addon/<name>/<name>.en.html`.
- Vorschau bauen: `python3 addon/build_addon.py <name>` → `docs/addon/<name>/index.html` und `docs/addon/<name>/en/index.html` (GitHub Pages: https://xof-112.github.io/3f4-lab-workbook/addon/<name>/).

- Sammeldokument mit allen Add-ons und Inhaltsverzeichnis: `python3 addon/build_addon.py alle` → `docs/addon/alle/` (https://xof-112.github.io/3f4-lab-workbook/addon/alle/). Nach jeder Änderung an einem Add-on neu bauen; neue Add-ons in `ALLE` in `build_addon.py` eintragen. Reine Ausgabe, Quelle bleiben die einzelnen Ordner.
- Stufen-Knöpfe, Hervorhebung im Patchplan und Notizfelder (`input[data-note]`) bindet `build_addon.py` von selbst ein, sobald die Quelle sie nutzt.

## Übernahme ins Buch
1. Jeden `addon-ziel`-Block ohne Rahmen und `addon-label` an die genannte Stelle setzen.
2. Die Zeilen aus `i18n/en.json` in `i18n/en/<zielteil>.json` übernehmen (`python3 tools/i18n.py extract` danach, dann `apply`); die Hashes bleiben gleich, solange der deutsche Text gleich bleibt.
3. Prüfmarken-Nummern gegen den aktuellen Stand prüfen, Fundstellen in Modulübersicht und Porträts ergänzen, neue Fassung eintragen.
