import math
from figs import f
from figs2 import patchplan

# Standard-Patches (Teil V, Abschnitt STP) · STP-01 „Der 258-Bass“
# Marker-IDs mit Präfix s01, damit sie auf der ganzen Seite eindeutig bleiben.


def pp_stp01():
    M = {}

    def mod(i, x, y, w, h, t, s, st, jacks):
        M[i] = dict(x=x, y=y, w=w, h=h, title=t, sub=s, st=st, jacks=jacks)
    ALL = "G W F S"
    mod("env", 20, 20, 150, 110, "281t", "Kanal 1 · Loop", ALL,
        {"o1": ("OUT 1", 160, 95, "o", "l")})
    mod("vco", 20, 170, 150, 170, "258t", "110 Hz · 112 Hz", ALL,
        {"o1": ("OSC 1 OUT", 160, 235, "o", "l"), "o2": ("OSC 2 OUT", 160, 295, "o", "l")})
    mod("mix", 230, 170, 130, 170, "Mixer", "CatSynth 4×", "G W F",
        {"i1": ("IN 1", 245, 235, "i", "r"), "i2": ("IN 2", 245, 295, "i", "r"),
         "out": ("OUT", 345, 265, "o", "l")})
    mod("bigo", 410, 300, 230, 160, "Capt’n Big-O", "Fold → Drive", "F S",
        {"fin": ("F.IN", 425, 350, "i", "r"), "fold": ("FOLD", 625, 350, "o", "l"),
         "din": ("DRIVE IN", 425, 395, "i", "r"), "dout": ("DRIVE OUT", 625, 395, "o", "l"),
         "fcv": ("FOLD-CV", 425, 440, "i", "r")})
    mod("four", 20, 470, 150, 175, "FOUR LFO", "PHASE-Modus", "S",
        {"o3": ("SINE 3", 160, 505, "o", "l"), "o1": ("SINE 1", 160, 565, "o", "l"), "o2": ("SINE 2", 160, 615, "o", "l")})
    mod("vca", 230, 520, 150, 190, "A-130-8", "zwei Kanäle", "S",
        {"in2": ("IN 2", 245, 575, "i", "r"), "in3": ("IN 3", 245, 610, "i", "r"),
         "cv2": ("CV 2", 245, 645, "i", "r"), "cv3": ("CV 3", 245, 680, "i", "r"),
         "sum": ("Σ 1-4", 365, 610, "o", "l")})
    mod("sem", 690, 20, 160, 180, "A-106-5", "SEM · LP", ALL,
        {"cv2": ("CV2 IN", 705, 70, "i", "r"), "aud": ("AUDIO IN", 705, 125, "i", "r"),
         "mix": ("MIX-OUT", 835, 165, "o", "b")})
    mod("l6", 890, 20, 110, 180, "Fader·L6", "ohne VCA", ALL,
        {"k3": ("KANAL 3", 905, 115, "i", "b")})
    C = [
        (1, "audio", ("vco", "o1"), ("mix", "i1"), "G W F"),
        (2, "audio", ("vco", "o2"), ("mix", "i2"), "G W F"),
        (3, "audio", ("mix", "out"), ("sem", "aud"), "G W"),
        (4, "audio", ("sem", "mix"), ("l6", "k3"), ALL),
        (5, "cv", ("env", "o1"), ("sem", "cv2"), ALL),
        (6, "audio", ("mix", "out"), ("bigo", "fin"), "F"),
        (7, "audio", ("bigo", "fold"), ("bigo", "din"), "F S"),
        (8, "audio", ("bigo", "dout"), ("sem", "aud"), "F S"),
        (9, "audio", ("vco", "o1"), ("vca", "in2"), "S"),
        (10, "audio", ("vco", "o2"), ("vca", "in3"), "S"),
        (11, "audio", ("vca", "sum"), ("bigo", "fin"), "S"),
        (12, "cv", ("four", "o1"), ("vca", "cv2"), "S"),
        (13, "cv", ("four", "o2"), ("vca", "cv3"), "S"),
        (14, "cv", ("four", "o3"), ("bigo", "fcv"), "S"),
    ]
    return patchplan(1020, 720, M, C, "G",
                     "Patchplan STP-01: 258t OSC 1 und OSC 2 über den Mixer in den SEM, SEM-Ausgang über einen Passivfader direkt in den L6, "
                     "281t Kanal 1 im Loop auf CV2 des SEM. In Variante 2 läuft die Mischung erst durch Wavefolder und Drive des Capt’n Big-O. In Variante 3 ersetzen zwei Kanäle des A-130-8 den Mixer; der FOUR LFO schaltet sie gegenphasig um und bewegt die Faltung.")


def fig_stp01_spek():
    W, H = 760, 360
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Oben das Spektrum: OSC 1 als Sinus nur bei 110 Hz, OSC 2 als Rechteck bei 112, 336, 560 und 784 Hz. '
         'Nur der Grundton hat einen Partner, 110 gegen 112 Hz schwebt mit 2 Hz. Die Filterkurve des SEM liegt über den Obertönen von OSC 2 und wird vom 281t bewegt. '
         'Unten die Summe der beiden Grundtöne über zwei Sekunden: vier Anschwellungen, also zwei pro Sekunde.">']
    o.append('<defs><marker id="s01C" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
             '<path d="M0,0 L10,5 L0,10 z" class="fill-cv"/></marker></defs>')
    # --- Spektrum ---
    x0, x1, yb, hs = 60, 740, 190, 130
    sx = lambda hz: x0 + hz / 900 * (x1 - x0)
    o.append(f'<text x="{x0}" y="22" class="t-lab">Spektrum · wer schwebt mit wem</text>')
    o.append(f'<line x1="{x0}" y1="{yb}" x2="{x1}" y2="{yb}" class="t-grid"/>')
    for hz in (0, 110, 220, 330, 440, 550, 660, 770, 880):
        o.append(f'<line x1="{f(sx(hz))}" y1="{yb}" x2="{f(sx(hz))}" y2="{yb+5}" class="t-grid"/>')
        o.append(f'<text x="{f(sx(hz))}" y="{yb+18}" class="t-ax" text-anchor="middle">{hz}</text>')
    o.append(f'<text x="{x1}" y="{yb+32}" class="t-ax" text-anchor="end">Hz</text>')
    # Filterkurve (schematisch, 12 dB Tiefpass mit Resonanz), Cutoff bei ≈ 330 Hz
    fc = 330.0
    pts = []
    for i in range(0, 181):
        hz = 5 + i * 5
        r = hz / fc
        q = 2.6
        mag = 1 / math.sqrt((1 - r * r) ** 2 + (r / q) ** 2)
        y = yb - min(mag, 2.9) * hs / 2.9
        pts.append(f'{"M" if i == 0 else "L"}{f(sx(hz))},{f(y)}')
    o.append(f'<path d="{" ".join(pts)}" class="stp-env"/>')
    o.append(f'<text x="{f(sx(fc)+16)}" y="{f(yb-hs+18)}" class="t-ax">SEM-Tiefpass · Resonanz 10</text>')
    o.append(f'<line x1="{f(sx(fc)-70)}" y1="{yb-hs-22}" x2="{f(sx(fc)+70)}" y2="{yb-hs-22}" class="wire-cv" marker-start="url(#s01C)" marker-end="url(#s01C)"/>')
    o.append(f'<text x="{f(sx(fc)+78)}" y="{yb-hs-18}" class="t-ax">281t bewegt den Cutoff</text>')
    # Linien
    o.append(f'<rect x="{f(sx(110)-6)}" y="{yb-118}" width="5" height="118" class="fill-ink"/>')
    for n in (1, 3, 5, 7):
        hz = 112 * n
        h = 118 / n
        o.append(f'<rect x="{f(sx(hz)+1)}" y="{f(yb-h)}" width="5" height="{f(h)}" class="fill-audio"/>')
    o.append(f'<text x="{f(sx(110)-10)}" y="{yb-124}" class="t-sub" text-anchor="end">110 Sinus · OSC 1</text>')
    o.append(f'<text x="{f(sx(336)+10)}" y="{f(yb-46)}" class="t-sub">336</text>')
    o.append(f'<text x="{f(sx(560)+10)}" y="{f(yb-30)}" class="t-sub">560</text>')
    o.append(f'<text x="{f(sx(784)+10)}" y="{f(yb-24)}" class="t-sub">784 · Rechteck OSC 2</text>')
    o.append(f'<text x="{f(sx(112)+12)}" y="{yb-124}" class="t-sub">112 → mit 110: 2 Hz</text>')
    o.append(f'<text x="{f(sx(480))}" y="{yb-86}" class="t-sub">ungerade Obertöne ohne Partner: stehen ruhig</text>')
    # --- Zeitbereich ---
    y0, A = 300, 30
    o.append(f'<text x="{x0}" y="{y0-58}" class="t-lab">Summe der Grundtöne · 2 Sekunden</text>')
    o.append(f'<text x="{x1}" y="{y0-58}" class="t-ax" text-anchor="end">Träger verlangsamt, Schwebung maßstäblich</text>')
    o.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" class="t-grid"/>')
    p, e1, e2 = [], [], []
    N, car, d = 1400, 24, 2.0  # Träger schematisch verlangsamt, Schwebung maßstäblich
    for i in range(N + 1):
        t = i / N * 2
        x = x0 + i / N * (x1 - x0)
        v = 0.5 * (math.sin(2 * math.pi * car * t) + math.sin(2 * math.pi * (car + d) * t))
        en = abs(math.cos(math.pi * d * t))
        c = "M" if i == 0 else "L"
        p.append(f'{c}{f(x)},{f(y0 - v * A)}')
        if i % 7 == 0 or i == N:
            e1.append(f'{"M" if not e1 else "L"}{f(x)},{f(y0 - en * A)}')
            e2.append(f'{"M" if not e2 else "L"}{f(x)},{f(y0 + en * A)}')
    o.append(f'<path d="{"".join(p)}" class="stp-wave"/>')
    o.append(f'<path d="{"".join(e1)}" class="stp-env"/><path d="{"".join(e2)}" class="stp-env"/>')
    o.append(f'<text x="{x0}" y="{H-6}" class="t-ax">0 s</text>')
    o.append(f'<text x="{(x0+x1)/2}" y="{H-6}" class="t-ax" text-anchor="middle">1 s</text>')
    o.append(f'<text x="{x1}" y="{H-6}" class="t-ax" text-anchor="end">2 s</text>')
    o.append('</svg>')
    return "\n".join(o)


def pp_stp01_groove():
    M = {}

    def mod(i, x, y, w, h, t, s, st, jacks):
        M[i] = dict(x=x, y=y, w=w, h=h, title=t, sub=s, st=st, jacks=jacks)
    A = "T M"
    mod("env", 20, 20, 150, 110, "281t", "Kanal 1 · Loop", A,
        {"p1": ("PULSE OUT 1", 160, 95, "o", "l")})
    mod("div", 220, 20, 130, 110, "A-160-2", "optional", A,
        {"clk": ("CLOCK", 235, 85, "i", "r"), "d2": ("÷ 2", 335, 110, "o", "l")})
    mod("tur", 400, 20, 190, 340, "µTuring", "+ Pulses · 2× Volts", A,
        {"clk": ("CLOCK", 415, 85, "i", "r"), "pa": ("PULSES 1", 575, 100, "o", "l"),
         "pb": ("PULSES 1+2", 575, 145, "o", "l"), "pc": ("PULSES 4", 575, 190, "o", "l"),
         "p2": ("PULSES 2", 575, 245, "o", "l"), "volts": ("VOLTS 1", 575, 290, "o", "l"), "volts2": ("VOLTS 2", 575, 335, "o", "l")})
    mod("bn", 650, 20, 160, 215, "Samples II", "909-Kit", A,
        {"bd": ("TRIG 1 · BD", 665, 100, "i", "r"), "sd": ("TRIG 2 · SD", 665, 145, "i", "r"),
         "hh": ("TRIG 3 · HH", 665, 190, "i", "r"), "out": ("OUT 5", 795, 215, "o", "l")})
    mod("otf", 20, 390, 150, 120, "Stylophone OTF", "Transpose live", "M",
        {"cv": ("CV OUT", 160, 455, "o", "l")})
    mod("q", 650, 375, 150, 135, "A-156", "Q1 · Dur", "M",
        {"in": ("Q1 CV IN", 665, 430, "i", "r"), "tr": ("TRANSPOSE", 665, 480, "i", "r"),
         "out": ("Q1 OUT", 785, 430, "o", "l")})
    mod("el", 850, 270, 170, 240, "Elements", "STRIKE · perkussiv", "M",
        {"gate": ("GATE", 865, 325, "i", "r"), "bri": ("BRIGHTNESS", 865, 368, "i", "r"), "voct": ("V/OCT", 865, 420, "i", "r"),
         "out": ("OUT L", 1005, 455, "o", "l"), "outr": ("OUT R", 1005, 490, "o", "l")})
    mod("l6", 1070, 20, 120, 490, "Fader·L6", "", A,
        {"k5": ("KANAL 5", 1085, 215, "i", "r"), "k6": ("KANAL 6 L", 1085, 455, "i", "r"), "k6r": ("KANAL 6 R", 1085, 490, "i", "r")})
    C = [
        (15, "trig", ("env", "p1"), ("div", "clk"), A),
        (16, "trig", ("div", "d2"), ("tur", "clk"), A),
        (17, "trig", ("tur", "pa"), ("bn", "bd"), A),
        (18, "trig", ("tur", "pb"), ("bn", "hh"), A),
        (19, "trig", ("tur", "pc"), ("bn", "sd"), A),
        (20, "audio", ("bn", "out"), ("l6", "k5"), A),
        (21, "trig", ("tur", "p2"), ("el", "gate"), "M"),
        (22, "cv", ("tur", "volts"), ("q", "in"), "M"),
        (23, "cv", ("q", "out"), ("el", "voct"), "M"),
        (24, "cv", ("otf", "cv"), ("q", "tr"), "M"),
        (25, "audio", ("el", "out"), ("l6", "k6"), "M"),
        (58, "audio", ("el", "outr"), ("l6", "k6r"), "M"),
        (59, "cv", ("tur", "volts2"), ("el", "bri"), "M"),
    ]
    return patchplan(1200, 530, M, C, "T",
                     "Patchplan Groove zu STP-01: PULSE OUT 1 des 281t, wahlweise über den Teiler A-160-2, taktet die µTuring Machine; "
                     "drei Pulses-Ausgänge spielen 909-Bassdrum, -Snare und -Hi-Hat am Samples II. In der Stufe Melodie spielt Volts über den Quantizer A-156 "
                     "eine Melodie auf Elements, angeschlagen von Pulses 2; der Stylophone OTF transponiert sie über TRANSPOSE. "
                     "Ein zweiter Volts-Expander moduliert BRIGHTNESS an Elements, das stereo über OUT L und OUT R in den L6 läuft.")


# STP-02 „Sanfter Sidechain“ · Stufen G (Grundbaustein) · S (Samples-II-Kick) · P (Pumpen) · N (nur das Nasse)
def pp_stp02():
    M = {}

    def mod(i, x, y, w, h, t, s, st, jacks):
        M[i] = dict(x=x, y=y, w=w, h=h, title=t, sub=s, st=st, jacks=jacks)
    ALL = "G S P N"
    mod("kick", 20, 20, 150, 120, "Kick-Trigger", "µTuring · Programm", ALL,
        {"o": ("TRIG", 155, 80, "o", "l")})
    mod("mult", 220, 20, 130, 130, "aktiver Mult", "CatSynth", ALL,
        {"i": ("IN", 235, 70, "i", "r"), "a": ("OUT", 335, 95, "o", "l"), "b": ("OUT", 335, 130, "o", "l")})
    mod("env", 400, 20, 150, 130, "281t", "Kanal 4 · AD", ALL,
        {"t": ("TRIG 4", 415, 95, "i", "r"), "o": ("OUT 4", 535, 95, "o", "l")})
    mod("att", 600, 20, 150, 130, "Attenuverter", "umdrehen + OFFSET", ALL,
        {"i": ("IN A", 615, 95, "i", "r"), "o": ("OUT A", 735, 95, "o", "l")})
    mod("m8", 800, 20, 130, 130, "1×8 Mult", "CatSynth aktiv", ALL,
        {"i": ("IN", 815, 70, "i", "r"), "a": ("OUT", 915, 95, "o", "l"), "b": ("OUT", 915, 130, "o", "l")})
    mod("smp", 20, 220, 150, 150, "Samples II", "909-Kick", "S",
        {"t": ("TRIG", 35, 270, "i", "r"), "o": ("OUT", 155, 350, "o", "l")})
    mod("bn", 220, 220, 150, 150, "Blck_Noir", "Drums", "G P N",
        {"t": ("BD TRIG", 235, 270, "i", "r"), "o": ("MONO OUT", 355, 350, "o", "l")})
    mod("voice", 420, 200, 150, 85, "SEM", "Stimme, z. B. STP-01", ALL,
        {"o": ("MIX-OUT", 555, 268, "o", "l")})
    mod("lyra", 420, 305, 150, 95, "Lyra8-FX", "nasser Weg", "N",
        {"o": ("DELAY OUT", 555, 378, "o", "l")})
    mod("vca", 630, 200, 170, 210, "A-130-8", "Kanal 5 · 6", ALL,
        {"c5": ("CV 5", 645, 258, "i", "r"), "c6": ("CV 6", 645, 292, "i", "r"),
         "i5": ("IN 5", 645, 330, "i", "r"), "i6": ("IN 6", 645, 368, "i", "r"),
         "s": ("SUMME 5-8", 785, 312, "o", "l")})
    mod("l6", 860, 200, 150, 210, "Fader·L6", "", ALL,
        {"k3": ("KANAL 3", 875, 312, "i", "r"), "k4": ("KANAL 4", 875, 348, "i", "r"),
         "k5": ("KANAL 5", 875, 384, "i", "r")})
    C = [
        (1, "trig", ("kick", "o"), ("mult", "i"), ALL),
        (2, "trig", ("mult", "a"), ("bn", "t"), "G P N"),
        (2, "trig", ("mult", "a"), ("smp", "t"), "S"),
        (3, "trig", ("mult", "b"), ("env", "t"), ALL),
        (4, "cv", ("env", "o"), ("att", "i"), ALL),
        (5, "cv", ("att", "o"), ("m8", "i"), ALL),
        (6, "cv", ("m8", "a"), ("vca", "c5"), "G S P"),
        (7, "audio", ("voice", "o"), ("vca", "i5"), "G S P"),
        (8, "audio", ("vca", "s"), ("l6", "k3"), ALL),
        (9, "audio", ("bn", "o"), ("l6", "k5"), "G P N"),
        (9, "audio", ("smp", "o"), ("l6", "k5"), "S"),
        (10, "cv", ("m8", "b"), ("vca", "c6"), "N"),
        (11, "audio", ("lyra", "o"), ("vca", "i6"), "N"),
        (12, "audio", ("voice", "o"), ("l6", "k4"), "N"),
    ]
    return patchplan(1030, 430, M, C, "G",
                     "Patchplan STP-02 Sanfter Sidechain: Der Kick-Trigger geht über einen Mult an die Kick und an Kanal 4 des 281t. "
                     "Dessen Hüllkurve wird im Attenuverter umgedreht und mit OFFSET auf Ruhepegel gehoben, über den 1×8 Mult an die CV-Eingänge "
                     "des A-130-8 verteilt und senkt dort Stimmen und Effekte bei jedem Kickschlag kurz ab. Die Kick selbst läuft ungeduckt auf den L6.")


def pp_stp03():
    M = {}

    def mod(i, x, y, w, h, t, s, st, jacks):
        M[i] = dict(x=x, y=y, w=w, h=h, title=t, sub=s, st=st, jacks=jacks)
    ALL = "G M P V"
    mod("bn", 20, 20, 160, 140, "Blck_Noir", "Drums", ALL,
        {"s": ("STEREO OUT", 165, 85, "o", "l"), "m": ("MONO OUT", 165, 130, "o", "l")})
    mod("prog", 20, 210, 160, 180, "Programm", "am Takt", "M P V",
        {"d7": ("DRUM 7", 165, 262, "o", "l"), "p": ("SEQ.2 PITCH", 165, 315, "o", "l"), "d8": ("DRUM 8", 165, 375, "o", "l")})
    mod("att", 290, 256, 170, 84, "Attenuverter 2", "Ruhepunkt, Hub", "P V",
        {"ia": ("IN A", 305, 316, "i", "r"), "oa": ("OUT A", 445, 316, "o", "l")})
    mod("rob", 580, 100, 190, 285, "Roboto", "Buchsen vorläufig", ALL,
        {"i": ("IN", 595, 165, "i", "r"), "r": ("ROBOT", 595, 205, "i", "r"),
         "p": ("PITCH CV", 595, 260, "i", "r"), "v": ("VIBRATO", 595, 348, "i", "r"),
         "o": ("OUT", 755, 165, "o", "l")})
    mod("l6", 860, 20, 140, 180, "Fader·L6", "", ALL,
        {"k5": ("KANAL 5", 875, 85, "i", "r"), "k6": ("KANAL 6", 875, 165, "i", "r")})
    C = [
        (1, "audio", ("bn", "s"), ("l6", "k5"), ALL),
        (2, "audio", ("bn", "m"), ("rob", "i"), ALL),
        (3, "audio", ("rob", "o"), ("l6", "k6"), ALL),
        (4, "gate", ("prog", "d7"), ("rob", "r"), "M P V"),
        (5, "cv", ("prog", "p"), ("att", "ia"), "P V"),
        (6, "cv", ("att", "oa"), ("rob", "p"), "P V"),
        (7, "gate", ("prog", "d8"), ("rob", "v"), "V"),
    ]
    return patchplan(1020, 430, M, C, "G",
                     "Patchplan PW-BB-03 Roboter-Drums: Der Blck_Noir geht stereo trocken auf den L6 und mono in den Roboto, dessen "
                     "Ausgang auf einen zweiten L6-Kanal. Zwei kurze Hits einer Drum-Spur des Programm öffnen und schließen an ROBOT "
                     "den vierten Takt. Das Programm schiebt über den Attenuverter die Tonhöhe und schaltet mit einem Drum-Gate das Vibrato.")


def pp_stp01_drywet():
    M = {}

    def mod(i, x, y, w, h, t, s, st, jacks):
        M[i] = dict(x=x, y=y, w=w, h=h, title=t, sub=s, st=st, jacks=jacks)
    A = "L H"
    mod("vco", 20, 20, 150, 140, "258t", "110 Hz · 112 Hz", A,
        {"o1": ("OSC 1 OUT", 160, 75, "o", "l"), "o2": ("OSC 2 OUT", 160, 125, "o", "l")})
    mod("mix", 220, 20, 120, 140, "Mixer", "CatSynth 4×", A,
        {"i1": ("IN 1", 235, 75, "i", "r"), "i2": ("IN 2", 235, 125, "i", "r"), "out": ("OUT", 325, 100, "o", "l")})
    mod("mult", 390, 20, 110, 140, "2×4 Mult", "Teil A", A,
        {"in": ("IN", 405, 100, "i", "r"), "a": ("OUT", 485, 75, "o", "l"), "b": ("OUT", 485, 125, "o", "l")})
    mod("lyra", 550, 170, 150, 110, "Lyra8-FX", "nur nass", A,
        {"in": ("AUDIO IN", 565, 228, "i", "r"), "dout": ("DELAY OUT", 685, 260, "o", "l")})
    mod("four", 550, 320, 150, 130, "FOUR LFO", "PHASE · 180°", "L",
        {"o1": ("SINE 1", 685, 365, "o", "l"), "o2": ("SINE 2", 685, 410, "o", "l")})
    mod("vca", 750, 20, 150, 200, "A-130-8", "trocken ↔ nass", "L",
        {"in2": ("IN 2", 765, 75, "i", "r"), "in3": ("IN 3", 765, 110, "i", "r"),
         "cv2": ("CV 2", 765, 150, "i", "r"), "cv3": ("CV 3", 765, 190, "i", "r"),
         "sum": ("Σ 1-4", 885, 75, "o", "l")})
    mod("xf", 750, 260, 150, 130, "A-138f", "von Hand", "H",
        {"ia": ("IN A", 765, 300, "i", "r"), "ic": ("IN C", 765, 345, "i", "r"), "out": ("OUT", 885, 320, "o", "l")})
    mod("sem", 960, 20, 160, 160, "A-106-5", "SEM · danach", A,
        {"aud": ("AUDIO IN", 975, 75, "i", "r")})
    C = [
        (1, "audio", ("vco", "o1"), ("mix", "i1"), A),
        (2, "audio", ("vco", "o2"), ("mix", "i2"), A),
        (41, "audio", ("mix", "out"), ("mult", "in"), A),
        (43, "audio", ("mult", "b"), ("lyra", "in"), A),
        (42, "audio", ("mult", "a"), ("vca", "in2"), "L"),
        (44, "audio", ("lyra", "dout"), ("vca", "in3"), "L"),
        (45, "audio", ("vca", "sum"), ("sem", "aud"), "L"),
        (46, "cv", ("four", "o1"), ("vca", "cv2"), "L"),
        (47, "cv", ("four", "o2"), ("vca", "cv3"), "L"),
        (48, "audio", ("mult", "a"), ("xf", "ia"), "H"),
        (49, "audio", ("lyra", "dout"), ("xf", "ic"), "H"),
        (50, "audio", ("xf", "out"), ("sem", "aud"), "H"),
    ]
    return patchplan(1140, 470, M, C, "L",
                     "Patchplan Dry/Wet vor dem Filter: Die Oszillator-Mischung teilt sich im Mult. Ein Weg geht trocken, der andere durch den Lyra8-FX; "
                     "beide treffen sich im A-130-8, dessen Kanäle der FOUR LFO gegenphasig öffnet, oder im Crossfader A-138f von Hand, und laufen erst dann in den SEM.")


def pp_stp01_lpg():
    M = {}

    def mod(i, x, y, w, h, t, s, st, jacks):
        M[i] = dict(x=x, y=y, w=w, h=h, title=t, sub=s, st=st, jacks=jacks)
    ALL = "A R"
    mod("tur", 20, 20, 150, 130, "µTuring", "+ Pulses", ALL,
        {"p2": ("PULSES 2", 155, 90, "o", "l")})
    mod("mult", 230, 20, 130, 170, "2×4 Mult", "Teil B", "A",
        {"in": ("IN", 245, 90, "i", "r"), "a": ("OUT", 345, 75, "o", "l"), "b": ("OUT", 345, 160, "o", "l")})
    mod("div", 20, 230, 150, 130, "A-160-2", "Takt der Turing", "R",
        {"d2": ("÷ 2", 155, 300, "o", "l")})
    mod("ary", 230, 230, 130, 130, "Arythmatik", "E(5,8)", "R",
        {"clk": ("CLK", 245, 300, "i", "r"), "o2": ("OUT 2", 345, 325, "o", "l")})
    mod("el", 640, 20, 160, 130, "Elements", "DAMPING lang", ALL,
        {"gate": ("GATE", 655, 75, "i", "r"), "out": ("OUT L", 785, 95, "o", "l"), "outr": ("OUT R", 785, 130, "o", "l")})
    mod("mult2", 640, 230, 130, 130, "2×4 Mult 2", "Teil A", ALL,
        {"in": ("IN", 655, 325, "i", "r"), "a": ("OUT", 755, 290, "o", "l"), "b": ("OUT", 755, 335, "o", "l")})
    mod("env", 430, 230, 160, 130, "281t", "Kanal 2 · AD", ALL,
        {"t": ("TRIG 2", 445, 285, "i", "r"), "o": ("OUT 2", 575, 325, "o", "l")})
    mod("lpg", 860, 130, 150, 230, "DPLPG", "Kanal 1 und 2", ALL,
        {"in": ("IN 1", 875, 190, "i", "r"), "in2": ("IN 2", 875, 230, "i", "r"),
         "t": ("TRIG 1", 875, 295, "i", "r"), "t2": ("TRIG 2", 875, 340, "i", "r"),
         "o": ("OUT 1", 995, 250, "o", "l"), "o2": ("OUT 2", 995, 318, "o", "l")})
    mod("l6", 1070, 190, 110, 170, "Fader·L6", "", ALL,
        {"k6": ("KANAL 6 L", 1085, 250, "i", "r"), "k6r": ("KANAL 6 R", 1085, 318, "i", "r")})
    C = [
        (51, "trig", ("tur", "p2"), ("mult", "in"), "A"),
        (52, "trig", ("mult", "a"), ("el", "gate"), "A"),
        (53, "trig", ("mult", "b"), ("env", "t"), "A"),
        (21, "trig", ("tur", "p2"), ("el", "gate"), "R"),
        (29, "trig", ("div", "d2"), ("ary", "clk"), "R"),
        (57, "trig", ("ary", "o2"), ("env", "t"), "R"),
        (54, "cv", ("env", "o"), ("mult2", "in"), ALL),
        (62, "cv", ("mult2", "a"), ("lpg", "t"), ALL),
        (63, "cv", ("mult2", "b"), ("lpg", "t2"), ALL),
        (55, "audio", ("el", "out"), ("lpg", "in"), ALL),
        (60, "audio", ("el", "outr"), ("lpg", "in2"), ALL),
        (56, "audio", ("lpg", "o"), ("l6", "k6"), ALL),
        (61, "audio", ("lpg", "o2"), ("l6", "k6r"), ALL),
    ]
    return patchplan(1200, 380, M, C, "A",
                     "Patchplan Elements durch das DPLPG: Pulses 2 schlägt über einen Mult Elements an und startet Kanal 2 des 281t, dessen Hüllkurve "
                     "über einen zweiten Mult beide Kanäle des DPLPG öffnet; Elements läuft stereo durch das DPLPG und über zwei Passivfader in den L6. Im zweiten Rhythmus schlägt Pulses 2 nur Elements an, "
                     "und das Arythmatik startet den 281t.")
