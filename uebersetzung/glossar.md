# Glossar Deutsch → Englisch (3F4-Lab Workbook)

Entwurf aus Etappe 0, 21.12.2026. Jede Etappe hält sich strikt daran und hängt neue Fachbegriffe unten an (Abschnitt „Nachträge“, mit Etappe). Wer einen Eintrag ändern will, ändert ihn hier und zieht ihn in allen schon übersetzten Dateien nach.

## 1 Grundsätze

- **Schreibweise: amerikanisches Englisch** (color, center, analog, behavior, program, meter). Grund: Die meisten Eurorack-Handbücher und Foren schreiben amerikanisch; `_code.json` stellt Zahlen und Vorlesestimme deshalb auf `en-US`. **Entschieden von xof am 21.12.2026:** gängig geht vor charmant.
- **Ton:** klar, freundlich, kurze Sätze. Du → „you“. Imperativ bleibt Imperativ („Patch OUT 1 to …“). Keine Füllwörter, keine Marketing-Sprache.
- **Nicht zu wörtlich (xof, 21.12.2026):** Sinn und Ton übertragen, nicht Satzbau und Wortwahl. Englisch soll klingen, als wäre es auf Englisch geschrieben; Fügungen wie „Everything here is in development“ oder „dose the depth“ (dosieren) wirken gewollt, nicht gekonnt. Lieber umstellen, zwei Sätze daraus machen oder ein gängiges Verb nehmen (set, scale, bring in). Glossarbegriffe, Kürzel, Buchsen- und Reglernamen bleiben trotzdem fest. Typische Germanismen: dosieren → set/scale (nie „dose“), „So that you …, we …“ → „To …“, „X liegt darunter“ → „runs underneath“, „als LFO FOUR LFO“ → „FOUR LFO as an LFO“.
- **Bleibt unverändert:** Modulnamen (Tiptop 281t, Eowave Volcan, Endorphin.es Milky Way, Befaco Muxlicer, Doepfer A-118-2 …), Buchsen-, Regler- und Schalternamen in Versalien (CUTOFF, OUT 1, MIX, PLAY STEP), Produktnamen (disting NT, NTX-8CV, L6, µYarns, Beads), alle IDs, Anker und Kürzel (B1-04, B2-F-03, B3-00, KWP-12, STP-01, PW-BB-04, MOD-øchd, pr-390, #1–38). Das Werkzeug lässt Zeilen ohne Kleinbuchstaben automatisch stehen.
- **Zahlen:** Dezimalpunkt statt Komma (6,5 V → 6.5 V), Einheit mit Leerzeichen wie im Deutschen (5 V, 110 Hz, −24 dB). Das Minuszeichen − bleibt. Tausender ohne Trennzeichen bis 9999, darüber mit Komma (12,000).
- **Reglerstellungen:** „12 Uhr“ → „12 o’clock“, „ganz links“ → „fully CCW“, „ganz rechts“ → „fully CW“, „Mitte“ → „center“.
- **Satzzeichen:** „…“ → “…”, ‚…‘ → ‘…’. Apostroph immer typografisch ’ (wichtig in JS-Strings, dort kein gerades '). Gedankenstrich: wie im Deutschen das Halbgeviert mit Leerzeichen „ – “; Trenner „·“ bleibt.
- **Abkürzungen:** z. B. → e.g., d. h. → i.e., ca. → approx., bzw. → or (ausschreiben), usw. → etc.
- **Titelschreibung:** Überschriften in Satzschreibung (Sentence case: „Where it appears“), nur Eigennamen groß. Kartentitel ebenso.

## 2 Kürzel (bleiben, einmal erklärt)

| Kürzel | Erklärung auf Englisch |
|---|---|
| B1, B2, B3 | Volume 1, 2, 3 (B1-04 = Volume 1, chapter 04) |
| B2-A … B2-F | Volume 2, technique groups A–F |
| PW | Patch Workshop, the card library (Volume 4) |
| PW-BB | Bread and Butter (Brot und Butter) |
| PW-NB | + rebuilt (nachgebaut) |
| PW-KL | Classics (Klassiker) |
| PW-NE | Recreated (Nachempfunden) |
| PW-LBE, PW-LMO, PW-LNT | Module Labs: Beads, modulation, disting NT |
| KWP | Klangwege im Pult, the former card series (“sound paths through the rack”) |
| STP | Standard patch |
| MOD- | Module portrait |
| pr-NNN | Checklist item |

Unter der Kartenüberschrift: „Karte #12 · seit November 2026 · ehemals KWP-12“ → „Card #12 · since November 2026 · formerly KWP-12“.

## 3 Teile, Bände, Reihen

| Deutsch | Englisch |
|---|---|
| Lab-Workbook, Workbook | Lab Workbook, workbook |
| Band 1 · Lernpfad | Volume 1 · Learning path |
| Band 2 · Nachschlagewerk | Volume 2 · Reference |
| Band 3 · Stil / Vom Patch zum Stil | Volume 3 · Style / From patch to style |
| Band 4 · Patch-Werkstatt | Volume 4 · Patch Workshop |
| Teil I · Bauplan | Part I · Blueprint |
| Teil (II, III …) | Part |
| Kapitel | Chapter |
| Anhang | Appendix |
| Inhalt, Inhaltsverzeichnis | Contents |
| Was sich geändert hat | What changed |
| Fassung 3.24 | Version 3.24 |
| Brot und Butter | Bread and Butter |
| + nachgebaut | + rebuilt |
| Klassiker | Classics |
| Nachempfunden | Recreated |
| Modul-Labore, Labor | Module Labs, lab |
| Beads-Labor | Beads Lab |
| Standard-Patches · Learnings aus dem Pult | Standard patches · Lessons from the rack |
| KWP-Register | KWP register |
| Prüfliste | Checklist |
| Modulporträt | Module portrait |
| Modulübersicht | Module overview |
| Verweisregister | Cross-reference index |
| Rezeptverzeichnis | Recipe index |
| Karte, Patchkarte | Card, patch card |
| Spielplatz | Playground |
| Exkurs | Side note |

## 4 Das Pult

| Deutsch | Englisch |
|---|---|
| das Pult | the rack (entschieden 21.12.2026: Eurorack = rack) |
| im Pult, bei mir | in my rack |
| am Pult, am Gerät | on the rack, on the hardware |
| Modul | module |
| Buchse | jack |
| Regler, Poti | knob, pot |
| Schalter | switch |
| Taster | button |
| Fader, Passivfader | fader, passive fader |
| Kabel, Patchkabel | cable, patch cable |
| Kabelliste | cable list |
| Reglerstellungen | knob settings |
| Patchplan | patch plan |
| Ausbaustufe, Stufe | stage |
| Grundpatch | base patch |
| Signalweg | signal path |
| Mischer | mixer |
| Summe | mix bus / sum (Audio: “mix bus”) |

## 5 Signalarten und Grundbegriffe

| Deutsch | Englisch |
|---|---|
| Audio | audio |
| CV, Steuerspannung | CV, control voltage |
| Gate | gate |
| Trigger | trigger |
| Clock, Takt (Signal) | clock |
| Takt (Musik) | bar |
| V/Oct | V/Oct |
| Tonhöhe | pitch |
| Pegel | level |
| Modulpegel / Line-Pegel | modular level / line level |
| Hüllkurve | envelope |
| Hüllkurvenfolger | envelope follower |
| LFO | LFO |
| Oszillator | oscillator |
| Sägezahn, Dreieck, Rechteck, Puls, Sinus | saw, triangle, square, pulse, sine |
| Rauschen | noise |
| Zufall | random |
| Abschwächer | attenuator |
| Attenuverter | attenuverter |
| Mult | mult |
| Hall | reverb |
| Echo, Delay | delay (Bandecho: tape echo) |
| Tiefpass, Hochpass, Bandpass | low-pass, high-pass, band-pass |
| Resonanz | resonance |
| Obertöne | harmonics |
| Teiltöne | partials |
| Grundton (Spektrum) | fundamental |
| Grundton (Harmonie) | root |
| Schwebung | beating |
| Verstimmung | detune |
| Quantisierung, Quantizer | quantization, quantizer |
| Wavefolder, Falten | wavefolder, folding |
| Rückkopplung, Feedback | feedback |
| trocken / nass | dry / wet |

## 6 Kartenbausteine und Überschriften

| Deutsch | Englisch |
|---|---|
| Kern-Idee | Core idea |
| Lernziel | Learning goal |
| Kurzdefinition | Short definition |
| Funktionsprinzip | How it works |
| Steckbrief | Profile |
| Modulbedarf | Modules needed |
| Kennwerte | Key figures |
| Kennwerte im Pult | Key figures in my rack |
| Fundstellen | Where it appears |
| Querverweise, Verweise | Cross-references |
| Fehlerbilder | Troubleshooting |
| Symptom / häufige Ursache | Symptom / common cause |
| Fehlercheck | Error check |
| Varianten | Variations |
| Praxis | In practice |
| Rezepte | Recipes |
| Griff | Move |
| Rolle | Role |
| Hersteller | Maker |
| Funktion | Function |
| Geht auch mit | Also works with |
| Funktion statt Modul | Function, not module |
| Abgleich | Cross-check |
| Prüfstatus | Check status |
| Workbook-Aufgaben | Workbook tasks |
| Stilmerkmale | Style traits |
| Spielraum | Range |
| was passiert | what happens |
| Aufgabe | Task |
| worum es geht | what it’s about |
| Quelle, Quellen | Source, sources |
| ↗ Stelle | ↗ see |

## 7 Statusmarken (Badges)

| Deutsch | Englisch |
|---|---|
| verifiziert | verified |
| am Gerät prüfen | check on hardware |
| Am Pult bestätigt | Confirmed on the rack |
| am Pult bewährt | proven on the rack |
| Noch zu prüfen | Still to check |
| noch nicht gespielt | not played yet |
| direkt umsetzbar | ready to patch |
| angepasst | adapted |
| heute angepasst / angenähert | adapted today / approximated today |
| heute mit µYarns / ohne NT | today with µYarns / without NT |
| mit disting NT | with disting NT |
| offen | open |
| noch nirgends zitiert | not cited anywhere yet |
| optional · ausgelagerte Module | optional · modules moved out |
| Merker | Note |

## 8 Bedienknöpfe und Oberfläche

| Deutsch | Englisch |
|---|---|
| ▶ Vorlesen | ▶ Read aloud |
| ■ Stopp | ■ Stop |
| Tempo (Vorlesen) | Speed |
| langsam · normal · schneller | slow · normal · faster |
| Optionen | Options |
| Mitlesen | Follow along |
| Verhalten | Behavior |
| Seite scrollt mit | Page scrolls along |
| ▶ Ab hier vorlesen | ▶ Read from here |
| Lesemarke | Bookmark |
| Alle Lesemarken löschen | Clear all bookmarks |
| Start bei … | Start at … |
| Helle Ansicht / Dunkle Ansicht | Light view / Dark view |
| ↑ zum Inhaltsverzeichnis | ↑ Back to contents |
| Ausbaustufe anzeigen | Show stage |
| Anhören | Listen |
| Ton an / Ton aus | Sound on / Sound off |
| Kein Audio / Audio nicht verfügbar | No audio / Audio not available |
| Durchlauf mit Ton | Play through with sound |
| Takt stoppen | Stop the beat |
| Kopieren | Copy |
| Zurücksetzen | Reset |
| abhaken | tick off |

## 9 Patchplan-Stufen

Die Buchstaben sind Knopfbeschriftungen und Schlüssel (`data-stage`, `data-cap-G`): Sie bleiben, nur das Wort dahinter wird übersetzt, auch wenn der Anfangsbuchstabe dann nicht mehr passt.

| Deutsch | Englisch |
|---|---|
| G satt · W wobbelig · F fies · S spacig | G rich · W wobbly · F nasty · S spacey |
| T Groove · M Groove + Melodie | T groove · M groove + melody |
| L LFO · H von Hand | L LFO · H by hand |
| G sanft · S 909 · P pumpend · N nur nass | G gentle · S 909 · P pumping · N wet only |
| G glitch · M Bruch · P Pitch-Folge · V Vibrato | G glitch · M break · P pitch follow · V vibrato |

## 10 Hinweise zum Werkzeug

- Arten der Zeilen: `html` (Absatz mit Inline-Tags), `svg` (Grafiktext), `attr` (title, aria-label …), `knob` (Regler-Untertitel), `js` (String im Script), `jsfrag` (String mit angeschnittenem Tag). Tags, `{{…}}` und `${…}` müssen genau so in der Übersetzung stehen; `apply` lehnt sonst ab.
- In `js`/`jsfrag`/`attr`/`knob` zählt jedes Leerzeichen am Anfang und Ende. Kein gerades `"` in Attributen (`&quot;`), kein gerades `'` in JS (typografisch ’).
- Einzelwörter im Script („Peak“, „Break“, „Line“) sind Anzeigetexte; vor dem Übersetzen kurz prüfen, ob sie im Code verglichen werden (Etappe 0 fand keine Vergleiche).

## Nachträge

(Neue Begriffe hier anhängen: Deutsch | Englisch | Etappe.)

| Deutsch | Englisch | Etappe |
|---|---|---|
| Kontrollpunkt | checkpoint | 1 |
| Teil (Formteil eines Stücks, Formleiste) | section | 1 |
| Formleiste | form bar | 1 |
| Learning (Lehre aus dem Pult) | lesson | 1 |
| Startwerte | starting values | 1 |
| Hörübung | listening exercise | 1 |
| Kompositionsaufgabe | composition task | 1 |
| Ausgearbeitet in Teil II | Written out in Part II | 1 |
| Fließtext | body text | 1 |
| Prüfmarke, Marke | check mark, mark | 1 |
| Kasten, Erklärkasten | box, explanation box | 1 |
| Seitenleiste | sidebar | 1 |
| Fassungsnummer | version number | 1 |
| Verzeichnisse | indexes | 1 |
| Nachbau / Vorbild(-Modul) | clone / model (module) | 1 |
| Joker (disting NT) | joker | 1 |
| Klangwege-Karte | sound-path card; der Titel „Klangwege im Pult“ bleibt deutsch in “…”, beim ersten Mal mit (sound paths through the rack) | 1 |
| Fahne (Delay, Hall) | tail | 1 |
| Griff, Griffplan | move, move plan | 1 |
| Halbton (HT) | semitone (st) | 1 |
| K1 … K6 (Kanäle am L6, 281t) | ch 1 … ch 6 | 1 |
| Mischpult (L6) | mixing desk | 1 |
| STUMM (Simulator) | MUTED | 1 |
| Moll, Moll-Pentatonik | minor, minor pentatonic | 1 |
| Vorlesen: Pause / Weiter / Von vorn | Pause / Resume / From the top | 1 |
| Leiste ausblenden | Hide bar | 1 |
| Modul · Hersteller · Kategorie (Inhaltsverzeichnis) | module · maker · category, Kategorie klein (oscillator, filter, random, effect, voice …) | 1 |
| Normalisierung | normalling | 2 |
| Lötbrücke | solder jumper | 2 |
| Summenbuchse, Summenausgang | sum jack, sum output | 2 |
| Klinke (L6, Kombibuchse) | TRS jack (combo jack) | 2 |
| Übersteuerung, übersteuern | clipping, overdrive | 2 |
| einpegeln | set the level | 2 |
| Grundton (Patch 1A, der einfache Dauerton) | plain tone | 2 |
| Stimme / Fläche | voice / pad | 2 |
| Klangfarbe / Klangformung | timbre / sound shaping | 2 |
| Ostküste / Westküste | East Coast / West Coast | 2 |
| Einfache Variante / Vertiefte Variante | Simple variation / Deeper variation | 2 |
| Vaktrol | vactrol | 2 |
| Anschlag / Anschlagstärke | strike / velocity | 2 |
| Einsatz / Ausklang (Hüllkurve) | onset / decay (ring out) | 2 |
| Kennlinie (VCA) | response, curve | 2 |
| Wechselkabel | swap cable | 2 |
| Prüftabelle | test table | 2 |
| Uhrzeit-Reglerstellung „2:30 Uhr“ | “2:30” / “2:30 o’clock” | 2 |
| Zeitgestalt (Drone, Pad, Pluck) | shape in time | 3 |
| Anregung, anregen / Anstoß, anstoßen | excitation, excite / impulse, strike | 3 |
| Erreger (Elements) | exciter | 3 |
| Cent (Verstimmung) | cents | 3 |
| rein / gleichstufig (Stimmung) | just / equal-tempered | 3 |
| Orgelpunkt | pedal point | 3 |
| Raum-Bus | space bus | 3 |
| Nachhall, Hallschweif / Nachklang (Resonator) | reverb tail / ring-out | 3 |
| Dauer-Gate | constant gate | 3 |
| Sympathiesaiten | sympathetic strings | 3 |
| Schicht (Fläche) | layer | 3 |
| Fundament / Körper / Luft (Schichten) | foundation / body / air | 3 |
| Loop (281t, Volcan im Zyklus) | loop mode („in loop mode“) | 3 |
| Quelle / Ziel (Modulation) | source / destination | 3 |
| Hub / Lage (einer Modulation) | depth / position (center, offset) | 3 |
| Makro, Makro-Spannung | macro, macro voltage | 3 |
| Function Generator | function generator | 3 |
| zyklisch / einmalig, ausgelöst | cycling / one-shot, triggered | 3 |
| Schieberegister | shift register | 3 |
| neu würfeln | reroll | 3 |
| Teilung (EuroPi, FOUR LFO) | division | 3 |
| die Eins (Taktanfang) | downbeat | 3 |
| Zeile / Spalte (Matrix) | row / column | 3 |
| Stationen (Weg einer Modulation) | stations | 3 |
| Exkurs 5S, Exkurs 1D | side note 5S, side note 1D | 3 |
| Kartentitel (PW-BB-04 usw.) | wie im Inhaltsverzeichnis (body1), z. B. „The Frahm pad“, „Drawing Rings out of the pad“ | 3 |
| Ball, aktive Stufe (Leo Leo) | ball, active stage | 4 |
| Takteingang (RIGHT, LEFT, DOWN) | clock input | 4 |
| Lauf nach rechts / links | running right / left | 4 |
| Handtaster | manual button | 4 |
| Stufen-Trigger | stage trigger | 4 |
| Regelschalter (PLAY/SKIP/STOP) | rule switch | 4 |
| Spur (Zeile im Leo Leo) | track | 4 |
| Bordun | drone | 4 |
| Gegenstimme / Gegenbewegung | countermelody / contrary motion | 4 |
| Pult-Clock | rack clock | 4 |
| Clock-Baum | clock tree | 4 |
| Reset-Bus | reset bus | 4 |
| Quelle / Verteiler / Teiler / Multiplikator (Clock-Rollen) | source / distributor / divider / multiplier | 4 |
| Teilersatz (A-160-2): Zweierpotenzen, Primzahlen, Integer | division set: powers of two, primes, Integer | 4 |
| Flanke (steigend / fallend), Pegel-Reset | edge (rising / falling), level reset | 4 |
| Notenwerte: Sechzehntel, Achteltriole, Zweiunddreißigstel | sixteenths, eighth-note triplet, thirty-seconds (Grafik: 16ths, 8th triplets, 32nds) | 4 |
| Polyrhythmik / Polymetrik | polyrhythm / polymeter | 4 |
| Euklid, euklidisch | Euclid, Euclidean | 4 |
| Drehen, Rotation (Euklid) | rotate, rotation | 4 |
| UND / ODER / XOR / NICHT | AND / OR / XOR / NOT | 4 |
| Fenster (Gate in einer UND-Verknüpfung) | window | 4 |
| Akzent, Fill, Ratchet | accent, fill, ratchet | 4 |
| Salve / Wirbel | burst / roll | 4 |
| Geisternoten | ghost notes | 4 |
| Auftakt | pickup | 4 |
| Zuspitzung (Formteil) | build-up | 4 |
| Funktionsnamen in „Geht auch mit“: Matrix-Sequencer, Zufallsschleife, Pulse, Drums mit Effekt, Drum-Samples, euklidische Gates | matrix sequencer, random loop, pulses, drums with effect, drum samples, Euclidean gates | 4 |
| Insert / Send/Return / Schleife (Effekt einbinden) | insert / send/return / loop | 5 |
| Throw (Dub) | throw | 5 |
| Rückweg (einer Schleife) | return path | 5 |
| Schleifenverstärkung, Verstärkung pro Runde | loop gain, gain per pass | 5 |
| Runde (Durchgang durch die Schleife) | pass | 5 |
| aufschaukeln / ausklingen | run away / die away | 5 |
| Pegelsicherheit | safe levels | 5 |
| Notbremse | emergency brake | 5 |
| Begrenzer | limiter | 5 |
| Wiederholung (Delay) | repeat | 5 |
| Tap, Abgriff | tap | 5 |
| Zählspur | counting track | 5 |
| Eimerkettendelay | bucket-brigade delay (BBD) | 5 |
| Vorverzögerung / Nachhallzeit / Dämpfung | predelay / decay / damping | 5 |
| Kamm(filter) / Kerbe | comb (filter) / notch | 5 |
| Allpass | all-pass | 5 |
| Durchsickern des Trägers | carrier bleed | 5 |
| Mono-Probe | mono test | 5 |
| Gegenprobe | cross-check (wie Abgleich) | 5 |
| Spirale (Patch 8C, PW-NB-02) | spiral | 5 |
| Songpult | song desk | 5 |
| Phrasenzähler / Riser / Downlifter | phrase counter / riser / downlifter | 5 |
| Teilgrenze, Grenze | section boundary, boundary | 5 |
| Dichte / Energie | density / energy | 5 |
| Besetzung | lineup | 5 |
| Hebel (im Pult) | control | 5 |
| Rückung | key change (up) | 5 |
| Vorhalt | suspension | 5 |
| Eingriff, freie Hand | intervention, free hand | 5 |
| Durchlauf (Form, Muxlicer) | run, play-through (Formleiste: „Play through“) | 5 |
| Bogen / Treppe mit Bruch / zwei Wellen | arc / staircase with a break / two waves | 5 |
| Rausch-Riser / Ratchet-Wirbel / Lücke / Becken | noise riser / ratchet roll / gap / crash | 5 |
| Rahmen (generativ) / Tonvorrat / Ausmaß | frame / pitch set / extent | 5 |
| Ton an (Formleiste) | Sound on | 5 |
| Motiv / Gegenmotiv | motif / countermotif | 6 |
| Wiederkehr und Variation | return and variation | 6 |
| Spannungsbogen / Kontrast / Entspannung | tension arc / contrast / release | 6 |
| Spielregler / Stellregler | playing knob / setting knob | 6 |
| Gesten: Fahrt, Sprung, Pendeln, Halten | ride, jump, swing, hold | 6 |
| Spielfläche (Patch 10A) | playing surface | 6 |
| Makros „Glanz“, „Raum“, „Ausdruck“ | “Shine”, “Space”, “Expression” | 6 |
| Einwurf | interjection | 6 |
| Patch-Zustand / Rückbau-Test / Rückbau, Wiederaufbau | patch state / rebuild test / teardown, rebuild | 6 |
| Reserve (Pegel) | headroom | 6 |
| Kanalspur (L6) | channel track | 6 |
| Spielkonsole (OTF) / Brain (Programm) | playing console / brain | 6 |
| Abschnitt im Griffplan / Zeichen für den Wechsel | block / cue for the change | 6 |
| Rettungsnetz | safety net | 6 |
| Messkabel | test cable | 6 |
| Mengenregler | amount control | 6 |
| Programm (Cre8audio) | Programm, meist ohne Artikel („Programm holds the form“) | 6 |
| Quellen: Handbuch, Produktseite, Kurzanleitung, technische Daten, Vorstellung, Test (SOS) | manual, product page, quick start (guide), specs, announcement, review | 6 |
| Ergänzt für Fassung 2.9 (15. Dezember 2026) | Added for version 2.9 (December 15, 2026) | 6 |
| ausgebaut / verbaut / Fundus | removed / installed / in storage | 6 |
| Technikseite | technique page | 7 |
| Schwelle, Schaltschwelle | threshold, switching threshold | 7 |
| Wandler (A/D am L6) | converter | 7 |
| Abschwächung / Verstärkung (Pegel) | attenuation / gain | 7 |
| Nennpegel | nominal level | 7 |
| Pegelrechner (Spielplatz) | level calculator | 7 |
| Masseschleife | ground loop | 7 |
| Präzisionsaddierer, Präzisionsaddition | precision adder, precision adding | 7 |
| Handspannung | hand-set voltage | 7 |
| Zugriegel | drawbars | 7 |
| Flankensteilheit (Filter), 2-/4-polig | slope, 2-/4-pole | 7 |
| Eigenheiten (Tabellenkopf) | quirks | 7 |
| paraphon, Duophonie, Mehrstimmigkeit | paraphonic, duophony, polyphony | 7 |
| Vorverkabelung, vorverkabelt / vorverbunden | prewiring, prewired / normalled | 7 |
| Federhall | spring reverb | 7 |
| Gegenphase | opposite phase | 7 |
| Ringmodulator, ringmodulieren / vier Quadranten | ring modulator, ring-modulate / four quadrants | 7 |
| Frequenzverschieber / Seitenband / Träger | frequency shifter / sideband / carrier | 7 |
| ganzzahliges / krummes Verhältnis | whole-number / odd ratio | 7 |
| Probe (kurzer Test am Gerät, „Probe in zwei Minuten“) | test („A two-minute test“) | 7 |
| Grundöffnung (VCA mit Pegelregler) | base opening | 8 |
| verteilen / abschwächen / umdrehen und verschieben (Makro) | split / attenuate / invert and offset | 8 |
| Ziel = Makro × Faktor + Offset | destination = macro × factor + offset | 8 |
| Gleichlauf / Gegenlauf / Fenster / Morph (Makromuster) | in step / against each other / window / morph | 8 |
| Adresse (Muxlicer ADDRESS CV) | address | 8 |
| Kette, Teil-Pattern (OTF PATTERN CHAIN) | chain, sub-pattern | 8 |
| Step-Gates (OTF) | step gates | 8 |
| Weg A / B / C (Sync-Kopplung) | way A / B / C | 8 |
| Stärke / Haken (Tabellenkopf) | strength / catch | 8 |
| Kenngrößen (Tabellenkopf Effekte) | parameters | 8 |
| Kreuzkopplung | cross-coupling | 8 |
| Signalarchitektur / Pegelmanagement / sichere Fehlersuche | signal architecture / gain staging / safe troubleshooting | 8 |
| Halbieren (Fehlersuche) / Abzweig (Messen) | halve / branch | 8 |
| Signalverfolger / Testton / Pegelplan | signal tracer / test tone / level plan | 8 |
| Effektivwert | RMS | 8 |
| Busplatinen-Kabel | bus board ribbon cable | 8 |
| Pitch-Modus / Robot-Modus (Roboto) | pitch mode / robot mode | 8 |
| Ruhepunkt (CV) | resting point | 8 |
| Laufzeit (Latenz eines Effekts) | latency | 8 |
| Umschalten oder Halten (Gate-Verhalten) | toggle or hold | 8 |
| Übersichtsseite / Registerseite | overview page / index page | 9 |
| Zutat (Pads und Drones) | ingredient | 9 |
| Formschema | form template | 9 |
| versetzte Wechsel | staggered changes | 9 |
| Lauflicht | running light | 9 |
| Module laut Aufbau | modules in the build | 9 |
| kommt vor in / zitiert in | appears in / cited in | 9 |
| Eigenbau | DIY | 9 |
| LFO-Fächer | LFO fan | 9 |
| Zufalls-Schleifen-Sequencer | random loop sequencer | 9 |
| Wellenformung | waveshaping | 9 |
| nach Grids / nach Marbles (Vorbild) | modeled on Grids / Marbles | 9 |
| Taktteiler | clock divider | 9 |
| taktbarer LFO | clockable LFO | 9 |
| frei laufend | free-running | 9 |
| Mischmatrix | matrix mixer | 9 |
| Rack-Schema | rack plan | 9 |
| Leiern (Bandecho) | wobble | 9 |
| Falter (Wavefolder) | folder | 9 |
| Im Pult auch / Allgemein (Kasten „Geht auch mit“) | Also in my rack / In general | 10 |
| Kommt vor in … | Appears in … | 10 |
| ↗ Stelle | ↗ see | 10 |
| [prüfen] (im Auszug) | [check] | 10 |
| Am Pult zu prüfen | Still to check on the rack | 10 |
| Patchkarte / Stil-Lektion | patch card / style lesson | 10 |
| Zeile in der Modulübersicht | Row in the module overview | 10 |
| Vorlage (Ausgangstext einer Karte) | the original | 10 |
| Münzwurf (Chaos, Marbles) | coin toss | 10 |
| Haifischzahn (Egressus-Form) | shark tooth | 10 |
| gleichspannungsfest | passes DC | 10 |
| noch nicht eingebaut | not installed yet | 10 |
| Dynamik-Weiche (Stellung „Ton“ / „Drone“) | dynamics switch (“note” / “drone”) | 11 |
| Andockpunkt / andocken | docking point / dock | 11 |
| Grundpatch-Rückbau (Übungsschritt) | teardown | 11 |
| Kipp-Marke / Krepp-Marke | tipping mark / tape mark | 11 |
| Techno-Form / Blockform / Ambient-Bogen | techno form / block form / ambient arc | 11 |
| Teile des Ambient-Bogens (wie Formleiste) | Void, Breath, Pad, Pulse, Light, Height, Afterglow, Silence | 11 |
| Blöcke in B3-03: Ton, Reibung, Schnitt, Spiegel, Schleife, Kipp, Bruch, Rest | Tone, Friction, Cut, Mirror, Loop, Tip, Break, Trace | 11 |
| Bremse (Feedback) | brake | 11 |
| Fetzen | shreds | 11 |
| umstecken, umgesteckt / gezogen (Kabel) | repatch, repatched / pulled | 11 |
| Spielweise (Abschnitt) | How to play it | 11 |
| Tonnamen: h, h' / a, a', c'' … | b, b' / unverändert (a, a', c'' …) | 11 |
| None (Intervall) | ninth | 11 |
| stufenlos (Sync, Gegenteil von quantisiert) | continuous | 11 |
| Nicht anfassen (Merksatz) | Hands off | 11 |
| Rahmen und Inhalt | frame and content | 12 |
| Abschnitte in B3-04: fest, Kippen, Dichte, Frost, Wandern, Gedränge, Lösen | Locked, Flipping, Density, Frost, Drifting, Crowded, Thinning | 12 |
| kippen, Kipp-Wahrscheinlichkeit (Turing) | flip, flip probability | 12 |
| einrasten (Folge) | lock | 12 |
| eine Folge ernten / Ernte | harvest a sequence / harvest | 12 |
| leiser Grund (unter den Anschlägen) | quiet floor | 12 |
| Teile der additiven Form: Versatz, Abbau | Shift, Teardown | 12 |
| Dreiergruppe | group of three | 12 |
| Auslassungen | gaps | 12 |
| Regelsprung | rule jump | 12 |
| Stilvergleich | style comparison | 12 |
| Vorlage (Klangwege-Karte) / Vorlage öffnen | the original / Open the original | 13 |
| Wenn es nicht klingt | If it doesn’t sound right | 13 |
| Umstecken (Kabelschritt) / Fassung A–D | Repatch / version A–D | 13 |
| Neuwürfeln | reroll | 13 |
| Phrasen-Spur / Songpult (Karte PW-BB-09) | phrase track / song desk | 13 |
| Kreuzungsregler, Punkte (A-138m, 8×8) | crosspoint knobs, points | 13 |
| Grunddichte | base density | 13 |
| Grundwert (Regler) | base value | 13 |
| Aufblühen (Wolke, Spirale) | bloom | 13 |
| Fenster / Morph-Achse (Morph 4) | window / morph axis | 13 |
| Unteroktave / Duodezime / 4-Fuß-, 8-Fuß-Register | suboctave / twelfth / 4-foot, 8-foot register | 13 |
| Streichen, gestrichen (Elements BOW) | bow, bowed („the bow keeps moving“) | 13 |
| Vorbild-Module | model modules | 13 |
| 8-Takt-Trigger / Takt-Trigger | 8-bar trigger / clock trigger, bar trigger | 13 |
| Tonhöhen-Anschlag | pitch strike | 14 |
| schiefe Quinte / schiefes Intervall | crooked fifth / crooked interval | 14 |
| Selbstrückkopplung (Krell) | self-feedback | 14 |
| Münzwurf-Modus | coin toss mode | 14 |
| Triller | trill | 14 |
| MIDI-Zentrale | MIDI hub | 14 |
| Sparregel (NT) | thrift rule | 14 |
| Exkurs (NT, in Band 4) | side note | 14 |
| Ausgangsbelegung | output assignment | 14 |
| reine Stimmung / gleichstufige Stimmung | just intonation, just tuning / equal temperament | 14 |
| nachstimmen, nachregeln | retune, correct | 14 |
| Stimme „sucht“ | voice “hunts” | 14 |
| Formteil (Songform) | section | 14 |
| Bewertungsbogen | scoring sheet | 14 |
| Umbau (Zeitangabe im Kartenkopf) | rebuild | 14 |
| Fell (Trommel) | skin | 14 |
| Learning 1 (Abschnitt in PW-BB) | Lesson 1 | 15 |
| satt / wobbelig / fies / spacig (Stufen als Text) | rich / wobbly / nasty / spacey | 15 |
| Grundbaustein / Baustein | basic block / building block | 15 |
| Sidechain-Bus, ducken | sidechain bus, duck | 15 |
| Delle (Hüllkurve) / Ruhepegel | dip / resting level | 15 |
| Phasenspiel | phase play | 15 |
| abwechselnd / gleichzeitig durchschlagen | punch through in turn / together | 15 |
| gegenphasig | in opposite phase | 15 |
| Umschalten / Überblenden | switching / crossfading | 15 |
| Jam-Verfeinerung / Grundton-Wechsler | jam refinement / root changer | 15 |
| Rückung (live am OTF) | key change | 15 |
| gekoppelt / entkoppelt (Gate) | coupled / decoupled | 15 |
| Bruch / Pitch-Folge (Stufen PW-BB-03) | break / pitch sequence | 15 |
| Körnung, körnig | grain, grainy | 15 |
| Korn, Körner (Granular) | grain, grains | 15 |
| Klangquelle (Beads-Labor) | sound source | 15 |
| Organisches Leben | organic life | 15 |
| Gate-Verzögerung | gate delay | 15 |
| rastet (Taster) / Rastpunkte | latches / detents | 15 |
| Add-on-Register | add-on register | 16 |
| Herkunft (Zeile unter einem Add-on-Teil) | Origin | 16 |
| Aus demselben Zusammenhang | From the same context | 16 |
| Fehlerbild (einzeln) | troubleshooting entry | 16 |
| Kippschalter | toggle switch | 16 |
| ungespielt, noch nicht gespielt | not played yet | 16 |
| gegen das Raster | against the grid | 16 |
| abgehakt / Haken / Haken zurücksetzen | ticked off / tick / Reset ticks | 17 |
| Offene als Text | Open items as text | 17 |
| zur Stelle 12 (Vorlesetext) | to item 12 | 17 |
| Exemplar, eigenes Exemplar | unit, your unit | 17 |
| Qualitätsstufe (Beads) | quality setting | 17 |
| Firmware-Stand | firmware version | 17 |
| ab Werk | by default, factory | 17 |
| KANAL 1 / SUMME 1-4 (Patchplan) | CH 1 / SUM 1-4 | 18 |
| Lesart, Faltgrenze, Schwelle (Grafiken) | way to read, folding limit, threshold | 18 |
| Umkehrung (Motiv) | inversion | 18 |
| Fund, Sichern, Reduzieren, Fixieren, Proben, Aufführen | Find, Save, Reduce, Fix, Rehearse, Perform | 18 |
| Buchsen vorläufig | jacks provisional | 18 |
