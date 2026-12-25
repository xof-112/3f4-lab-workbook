# Übersetzungsplan 3F4-Lab Workbook (Deutsch → Englisch)

Stand: 21.12.2026, auf Basis von Fassung 3.15 (Repo xof-112/3f4-lab-workbook, Commit 319f2da).

## Wie es funktioniert

- **Umfang:** etwa 203.000 Wörter Fließtext in 20 HTML-Teilen. Dazu kommen die Beschriftungen in den Grafiken (figs*.py).
- **Kein HTML abschreiben:** Etappe 0 baut ein kleines Werkzeug. Es zieht alle Texte aus einer HTML-Datei in eine JSON-Liste (`i18n/de/<datei>.json`). Übersetzt wird nur diese Liste (`i18n/en/<datei>.json`), und `build.py --lang en` setzt die englische Fassung daraus zusammen (`docs/en/index.html`). Das spart etwa zwei Drittel der Ausgabe, und SVGs, IDs und Links bleiben unangetastet.
- **Jede Etappe ist in sich fertig.** Am Ende wird committet und gepusht. Reißt ein Limit mitten in einer Etappe ab, ist höchstens diese Etappe verloren. Die nächste Sitzung sieht im Repo, was fehlt, und macht dort weiter.
- **Spätere Änderungen am Deutschen:** Jede JSON-Zeile trägt einen Hash des deutschen Textes. „Nachziehen“ (unten) übersetzt nur die Zeilen, deren Hash sich geändert hat.
- **Budget:** Eine Etappe hat etwa 10.000–15.000 Wörter. Das ist ungefähr eine Etappe pro 5-Stunden-Fenster, höchstens zwei. Plane 2–3 Etappen pro Woche, früh in der Woche (Reset Freitag 15 Uhr), und hör bei etwa 60 % Wochenverbrauch auf, damit Platz für Aurora bleibt.

## Kürzel und IDs bleiben deutsch

Alle Kürzel bleiben in der englischen Fassung genau so wie im Deutschen: B1-04, B2-F-03, MOD-øchd und ab Fassung 3.17 auch die neuen Kartenkürzel in Band 4 (PW-BB-04, PW-KL-02, PW-NE-01, PW-NB-01, PW-LBE-03, PW-LMO-01, PW-LNT-02) samt laufender Nummer #1–47. So zeigen Links, Videos und Notizen in beiden Sprachen auf dieselbe Karte. Das Glossar erklärt jedes Kürzel einmal auf Englisch (z. B. „PW = Patch Workshop, the card library“), und in der englischen Einleitung zu Band 4 steht ein Satz dazu. Übersetzt wird nur die Zeile unter der Kartenüberschrift, etwa „Card #12 · since November 2026 · formerly KWP-12“.

## Ablauf pro Etappe

1. Einen neuen Thread im Projekt öffnen, z. B. „Übersetzung Etappe 3“.
2. Den **Grundprompt** einfügen und unten die Zeile `Etappe: N` ergänzen.
3. Warten, bis der Thread „gepusht“ meldet. In `uebersetzung/fortschritt.md` im Repo ist die Etappe dann abgehakt.

## Grundprompt (für jede Etappe gleich)

```
Übersetzung des 3F4-Lab Workbook ins Englische, eine Etappe.
Repo: xof-112/3f4-lab-workbook (main). Hol zuerst origin/main.
Lies uebersetzung/plan.md, uebersetzung/glossar.md und uebersetzung/fortschritt.md im Repo.
Mach genau die Etappe unten, nichts sonst:
- i18n-Werkzeug benutzen (tools/i18n.py extract/build), nur i18n/en/*.json schreiben, kein HTML von Hand.
- Glossar strikt einhalten; neue Fachbegriffe ans Glossar anhängen.
- Modulnamen, Buchsen- und Reglernamen (z. B. CUTOFF, OUT 1) und IDs bleiben wie sie sind.
- Ton: klar, freundlich, Du → "you", kurze Sätze; britisch oder amerikanisch laut Glossar.
- Nicht zu direkt aus dem Deutschen übersetzen: Sinn und Ton übertragen, nicht den Satzbau
  (siehe Glossar, Grundsätze „Nicht zu wörtlich“).
- Danach python3 build.py --lang en, Link- und ID-Prüfung, fortschritt.md abhaken,
  committen (Autor xof-112) und auf main pushen. Melde kurz: fertig, Wörter, offene Fragen.
Wenn das Limit knapp wird: lieber eine halbe Datei sauber committen als nichts.
Etappe: 
```

## Etappen

| Nr. | Inhalt | Wörter etwa |
|---|---|---|
| 0 | Werkzeug `tools/i18n.py` (extract/build, Hash je Zeile), `build.py --lang en`, Ordner `i18n/`, `docs/en/`, Glossar-Entwurf (Signalarten, Kartennamen, Statusbadges, Bedienknöpfe), `fortschritt.md`. Noch keine Übersetzung. | – |
| 1 | Oberfläche (script.html: Vorlesen, Helle Ansicht, Optionen …) und body1.html (Titel, Inhaltsverzeichnis, Bauplan, Änderungsliste) | 9.600 |
| 2 | body2.html, ch02.html, ch03.html | 13.000 |
| 3 | ch04.html, ch05.html | 16.100 |
| 4 | ch06.html, ch07.html | 10.500 |
| 5 | ch08.html, ch09.html | 16.600 |
| 6 | ch10.html, kwp-register.html, anhang.html | 14.200 |
| 7 | band2.html, Teil 1: Techniken A und B | ca. 12.000 |
| 8 | band2.html, Teil 2: Techniken C bis E | ca. 12.000 |
| 9 | band2.html, Teil 3: F-Seiten, Modulübersicht, Funktion statt Modul | ca. 12.000 |
| 10 | band2.html, Teil 4: Modulporträts | ca. 13.000 |
| 11 | band3.html, Teil 1: Grundpatch, B3-01 bis B3-03 | ca. 10.000 |
| 12 | band3.html, Teil 2: B3-04, B3-05, Stilvergleich | ca. 9.500 |
| 13 | werkstatt.html, Teil 1 (erste Hälfte der Karten in Band 4) | ca. 15.000 |
| 14 | werkstatt.html, Teil 2 (Rest der Karten in Band 4, NT-Exkurs) | ca. 14.800 |
| 15 | beads.html, stp.html | 14.000 |
| 16 | Add-ons A1 bis A7 (`alle-add-ons.html`) ins Buch einbauen, deutsch und englisch: Register ganz am Ende (Anhang D), Herkunftshinweis unter jedem verteilten Teil | 31.200, davon das meiste schon in `addon/*/i18n/en.json` übersetzt |
| 17 | pruefen.html (Anhang B, Prüfliste) | 11.600 offen |
| 18 | Grafikbeschriftungen in figs*.py (über eine Wörterliste, nicht im Code übersetzen), Sprachumschalter DE/EN in beiden Fassungen, Endprüfung | – |

Neue Nummern seit 25.12.2026 (xof): Etappe 16 ist neu, die frühere 16 heißt jetzt 17 und die frühere 17 heißt 18.

Die Wortzahlen sind grob und ohne Grafiken gezählt. Hängt eine Etappe, teilt der Thread sie selbst und hält das in `fortschritt.md` fest.

## Nachziehen (nach Änderungen am Deutschen)

```
Englische Fassung des 3F4-Lab Workbook nachziehen.
Repo xof-112/3f4-lab-workbook, origin/main holen, uebersetzung/glossar.md lesen.
python3 tools/i18n.py diff zeigt alle deutschen Zeilen mit neuem Hash. Nur diese übersetzen,
bauen, prüfen, fortschritt.md ergänzen, committen (Autor xof-112), pushen. Kurz melden.
```

## Wann eine Etappe als fertig gilt

- `docs/en/index.html` baut ohne Fehler, keine toten Links, keine doppelten IDs.
- Keine deutschen Reste in den übersetzten Dateien (der Thread prüft mit einer Wörterliste).
- Die Etappe ist in `fortschritt.md` mit Datum und Commit abgehakt.
