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
    ALL = "C T"
    mod("env", 20, 20, 150, 110, "281t", "Kanal 1 · Loop", ALL,
        {"p1": ("PULSE OUT 1", 160, 95, "o", "l")})
    mod("div", 220, 20, 130, 110, "A-160-2", "Teiler", ALL,
        {"clk": ("CLOCK", 235, 85, "i", "r"), "d2": ("÷ 2", 335, 110, "o", "l")})
    mod("chaos", 410, 20, 170, 160, "Chaos", "t · Münzwurf", "C",
        {"tin": ("t-TAKT", 425, 85, "i", "r"), "t1": ("t1", 565, 80, "o", "l"),
         "t2": ("t2", 565, 115, "o", "l"), "t3": ("t3", 565, 150, "o", "l")})
    mod("tur", 410, 210, 170, 160, "µTuring", "+ Pulses", "T",
        {"clk": ("CLOCK", 425, 260, "i", "r"), "pa": ("PULS A", 565, 260, "o", "l"),
         "pb": ("PULS B", 565, 300, "o", "l"), "pc": ("PULS C", 565, 340, "o", "l")})
    mod("bn", 660, 20, 160, 350, "Blck_Noir", "Drums", ALL,
        {"bd": ("BD TRIG", 675, 95, "i", "r"), "hh": ("CH TRIG", 675, 185, "i", "r"),
         "sd": ("SD TRIG", 675, 275, "i", "r"), "out": ("MONO OUT", 805, 340, "o", "l")})
    mod("l6", 870, 20, 120, 350, "Fader·L6", "", ALL,
        {"k5": ("KANAL 5", 885, 340, "i", "r")})
    C = [
        (15, "trig", ("env", "p1"), ("div", "clk"), ALL),
        (16, "trig", ("div", "d2"), ("chaos", "tin"), "C"),
        (17, "trig", ("chaos", "t1"), ("bn", "bd"), "C"),
        (18, "trig", ("chaos", "t2"), ("bn", "hh"), "C"),
        (19, "trig", ("chaos", "t3"), ("bn", "sd"), "C"),
        (20, "trig", ("div", "d2"), ("tur", "clk"), "T"),
        (21, "trig", ("tur", "pa"), ("bn", "bd"), "T"),
        (22, "trig", ("tur", "pb"), ("bn", "hh"), "T"),
        (23, "trig", ("tur", "pc"), ("bn", "sd"), "T"),
        (24, "audio", ("bn", "out"), ("l6", "k5"), ALL),
    ]
    return patchplan(1010, 390, M, C, "C",
                     "Patchplan Groove zu STP-01: PULSE OUT 1 des 281t in den A-160-2, dessen Ausgang durch 2 taktet entweder den Chaos im Münzwurf-Modus "
                     "oder die µTuring Machine mit Pulses-Expander; drei Trigger-Ausgänge spielen Bassdrum, Hi-Hat und Snare des Blck_Noir.")
