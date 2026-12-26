# Band 0 · Zeitstrahl: Balkengrafik und Jahresliste (Entwurf). Jede Zeile der Liste trägt ihre Quelle.
W = "https://en.wikipedia.org/wiki/"
S = "https://www.synthtopia.com/content/"
# (Jahr, Text, Quelle, Name der Quelle)
LISTE = [
 ("Vorläufer", [
  ("1930", "Friedrich Trautwein baut in Berlin das <b>Trautonium</b>. Am 20. Juni spielen es Oskar Sala und Paul Hindemith zum ersten Mal öffentlich.", W+"Trautonium", "Wikipedia"),
  ("1951", "In Köln beschließt der Nordwestdeutsche Rundfunk sein <b>Studio für Elektronische Musik</b>. Die offizielle Eröffnung folgt im Mai 1953, kurz nachdem Karlheinz Stockhausen dort angefangen hat.", W+"Studio_for_Electronic_Music_(WDR)", "Wikipedia"),
  ("1957", "Daphne Oram entwirft in England <b>Oramics</b>: Klang wird auf Filmstreifen gezeichnet.", W+"Oramics", "Wikipedia"),
 ]),
 ("Ostküste, Westküste", [
  ("1963", "Don Buchla beginnt in San Francisco mit dem Entwurf seines ersten Systems. Zwei Jahre später steht die <b>Serie 100</b> im Studio. <a href=\"#b0-03\">Station 03</a>", W+"Don_Buchla", "Wikipedia"),
  ("1964", "Robert Moog zeigt im Oktober in New York seinen <b>modularen Synthesizer</b>. Seine Regel „ein Volt pro Oktave“ gilt in Deinem Pult bis heute.", W+"Moog_synthesizer", "Wikipedia"),
  ("1967", "Morton Subotnick veröffentlicht <b>„Silver Apples of the Moon“</b>, gespielt auf einem Buchla.", W+"Silver_Apples_of_the_Moon_(Morton_Subotnick_album)", "Wikipedia"),
  ("1968", "Wendy Carlos macht den Moog mit <b>„Switched-On Bach“</b> weltbekannt.", W+"Moog_synthesizer", "Wikipedia"),
  ("1969", "EMS in London bringt den <b>VCS 3</b>: Steckfeld statt Kabel, klein genug zum Mitnehmen.", W+"EMS_VCS_3", "Wikipedia"),
  ("1970", "Buchla stellt die <b>Serie 200</b> vor. Aus ihr stammen die Vorbilder von 258t und 281t.", W+"Don_Buchla", "Wikipedia"),
  ("1971", "Der <b>ARP 2600</b> ist fest vorverdrahtet, lässt sich aber mit Kabeln umstecken.", W+"ARP_2600", "Wikipedia"),
 ]),
 ("Selbstbau und Sequenzen", [
  ("1972", "<b>PAiA</b> verkauft in den USA modulare Synthesizer als Bausatz.", W+"Modular_synthesizer", "Wikipedia"),
  ("1973", "Serge Tcherepnin, Dozent am CalArts bei Los Angeles, baut mit Mitstreitern die ersten zwanzig <b>Serge-Systeme</b>. Später gibt es sie fertig oder als Bausatz.", W+"Serge_synthesizer", "Wikipedia"),
  ("1974", "Tangerine Dream veröffentlichen <b>„Phaedra“</b>. Der Moog-Sequencer übernimmt den Bass, die Berliner Schule hat ihren Klang.", W+"Phaedra_(album)", "Wikipedia"),
  ("1977", "Die Zeitschrift Elektor druckt ab Mai den Bauplan des <b>Formant</b>. Auch Dieter Doepfer baut ihn.", "https://sdiy.info/wiki/Elektor_Formant", "SDIY-Wiki"),
 ]),
 ("Der Einbruch", [
  ("1981", "Moog stellt die großen Modularsysteme ein.", W+"Modular_synthesizer", "Wikipedia"),
  ("1983", "Yamahas digitaler <b>DX7</b> kommt heraus und wird zum Massenerfolg.", W+"Yamaha_DX7", "Wikipedia"),
 ]),
 ("Eurorack", [
  ("1995", "Doepfer beginnt das <b>A-100</b> mit zehn Modulen. Daraus wird das Eurorack-Format.", W+"Doepfer_A-100", "Wikipedia"),
  ("2010", "Émilie Gillet verkauft den <b>Shruthi-1</b> als Bausatz, der Anfang von Mutable Instruments. <a href=\"#b0-09\">Station 09</a>", "https://cdm.link/2010/03/shruti-1-di", "CDM"),
  ("2016", "Die <b>Superbooth</b> findet zum ersten Mal als eigene Messe in Berlin statt, im Funkhaus und mit 96 Ausstellern.", "https://superbooth.com/en/history.html", "Superbooth"),
  ("2021", "Buchla und Tiptop Audio kündigen die Serie 200 fürs Eurorack an.", "https://www.soundonsound.com/news/buchla-200-series-returns", "Sound on Sound"),
  ("2021", "Behringer zeigt mit <b>Brains</b> einen Nachbau des Mutable Plaits, dessen Baupläne offen sind.", S+"2021/06/15/behringer-intros-brains-eurorack-module-a-mutable-instruments-plaits-clone/", "Synthtopia"),
  ("2022", "<b>Mutable Instruments</b> schließt im Dezember.", S+"2022/12/11/mutable-instruments-r-i-p/", "Synthtopia"),
  ("2024", "Expert Sleepers veröffentlicht den <b>disting NT</b>: ein Modul, dessen Aufgabe Du per Software wählst.", "https://expert-sleepers.co.uk/news/files/disting-NT-released.php", "Expert Sleepers"),
  ("2026", "Im Oktober werden auch die Baupläne des <b>Beads</b> frei.", "https://cdm.link/beads-is-now-open-source/", "CDM"),
 ]),
]
# Balken: (Name, Klasse, [(von, bis, Text)]); bis = 2026 heißt „läuft weiter“
SPUREN = [
 ("Buchla", "a", [(1965, 1987, "Serie 100 bis 700"), (2004, 2026, "200e")]),
 ("Moog modular", "c", [(1964, 1981, "Systeme 1964–1981")]),
 ("Serge", "g", [(1973, 2026, "ab 1973, später bei anderen Herstellern")]),
 ("Doepfer A-100", "c", [(1995, 2026, "ab 1995")]),
 ("Mutable", "a", [(2010, 2022, "2010–2022")]),
]
FARBE = {"a": "var(--audio)", "c": "var(--cv)", "g": "var(--gate)"}
def grafik():
    x = lambda j: 128 + (j - 1960) * 9.3
    o = ['<svg viewBox="0 0 760 292" style="min-width:640px" role="img" aria-label="Laufzeiten: Buchla 1965 bis 1987 und wieder ab 2004, Moog modular 1964 bis 1981, Serge ab 1973, Doepfer A-100 ab 1995, Mutable Instruments 2010 bis 2022. Zwischen 1981 und 1995 liegt die Lücke.">']
    o.append(f'<rect x="{x(1981):.0f}" y="26" width="{x(1995)-x(1981):.0f}" height="226" style="fill:var(--box)"/>')
    o.append(f'<text x="{x(1988):.0f}" y="18" class="t-ax" text-anchor="middle">der Einbruch</text>')
    for j in range(1960, 2021, 10):
        o.append(f'<line x1="{x(j):.0f}" y1="26" x2="{x(j):.0f}" y2="252" style="stroke:var(--line)"/><text x="{x(j):.0f}" y="272" class="t-ax" text-anchor="middle">{j}</text>')
    for i, (n, k, bal) in enumerate(SPUREN):
        y = 38 + i * 43
        o.append(f'<text x="0" y="{y+17}" class="t-lab">{n}</text>')
        for v, b, t in bal:
            o.append(f'<rect x="{x(v):.0f}" y="{y+2}" width="{x(b)-x(v):.0f}" height="9" style="fill:{FARBE[k]}"/><text x="{x(v):.0f}" y="{y+26}" class="t-sub">{t}</text>')
    return "\n".join(o) + "</svg>"
def liste():
    o = []
    for kopf, z in LISTE:
        o.append(f'<h4>{kopf}</h4>\n<ol class="zeit">')
        o += [f'<li><b class="j">{j}</b><span>{t} <a class="q" href="{u}" target="_blank" rel="noopener">{q}</a></span></li>' for j, t, u, q in z]
        o.append("</ol>")
    return "\n".join(o)
