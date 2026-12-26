# Grafiken für Anhang E „DAW 2 Eurorack“ (daw.html)
from figs import f
from figs2 import patchplan


def fig_daw_session():
    """Links die Session-Ansicht mit vier Szenen, rechts dieselben vier Stimmen am Pult als durchlaufende Bänder."""
    W, H = 780, 340
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Links ein Raster aus vier Spuren und vier Szenen, in dem jeweils eine ganze Zeile fertiger Clips läuft. '
         'Rechts dieselben vier Stimmen als durchgehende Bänder, die mit der Zeit dicker und dünner werden, ohne je neu gestartet zu werden.">']
    namen = ["Drums", "Bass", "Fläche", "Motiv"]
    o.append('<text x="20" y="28" class="t-lab">Session: zwischen Bausteinen wechseln</text>')
    o.append('<text x="420" y="28" class="t-lab">Pult: einen Baustein verändern</text>')
    belegt = [(0, 0, 1, 1), (1, 0, 1, 1), (1, 1, 1, 1), (0, 0, 1, 0)]
    for c, n in enumerate(namen):
        o.append(f'<text x="{90+c*68+30}" y="62" class="t-sub" text-anchor="middle">{n}</text>')
    for r, zeile in enumerate(belegt):
        y = 74 + r * 48
        an = r == 1
        o.append(f'<text x="20" y="{y+24}" class="t-sub">Szene {r+1}</text>')
        for c, voll in enumerate(zeile):
            x = 90 + c * 68
            if voll:
                stil = 'fill="var(--audio)" fill-opacity=".85"' if an else 'fill="var(--audio)" fill-opacity=".22"'
                o.append(f'<rect x="{x}" y="{y}" width="60" height="38" rx="3" {stil}/>')
            else:
                o.append(f'<rect x="{x}" y="{y}" width="60" height="38" rx="3" fill="none" stroke="var(--line)"/>')
        if an:
            o.append(f'<path d="M366,{y+10} l14,9 l-14,9 z" class="fill-audio"/>')
    o.append('<text x="20" y="296" class="t-sub">Szene 2 läuft. Ein Klick, und Szene 3 ist da,</text>')
    o.append('<text x="20" y="313" class="t-sub">jedes Mal genau so, wie Du sie abgelegt hast.</text>')
    # Bänder: halbe Dicke an fünf Zeitpunkten
    dick = [(1, 1, 10, 13, 2), (1, 1, 3, 12, 1), (9, 11, 7, 8, 12), (3, 8, 9, 5, 4)]
    x0, x1 = 480, 750
    xs = [x0 + (x1 - x0) * i / 4 for i in range(5)]
    for r, (n, d) in enumerate(zip(namen, dick)):
        y = 93 + r * 48
        o.append(f'<text x="420" y="{y+4}" class="t-sub">{n}</text>')
        def kurve(pts):
            s = ""
            for (a, b), (c, e) in zip(pts, pts[1:]):
                m = (a + c) / 2
                s += f' C{f(m)},{f(b)} {f(m)},{f(e)} {f(c)},{f(e)}'
            return s
        oben = [(x, y - k) for x, k in zip(xs, d)]
        unten = [(x, y + k) for x, k in zip(xs, d)][::-1]
        o.append(f'<path d="M{f(oben[0][0])},{f(oben[0][1])}{kurve(oben)} L{f(unten[0][0])},{f(unten[0][1])}{kurve(unten)} z" fill="var(--audio)" fill-opacity=".6"/>')
    o.append('<text x="420" y="296" class="t-sub">Alle vier Stimmen laufen immer. Deine Hände</text>')
    o.append('<text x="420" y="313" class="t-sub">entscheiden, wie viel davon zu hören ist.</text>')
    o.append('</svg>')
    return "\n".join(o)


def pp_daw():
    M = {}

    def mod(i, x, y, w, h, t, s, st, jacks):
        M[i] = dict(x=x, y=y, w=w, h=h, title=t, sub=s, st=st, jacks=jacks)
    ALL = "V B"
    mod("prog", 20, 20, 160, 480, "Programm", "110 BPM", ALL,
        {"d1": ("DRUM 1", 165, 80, "o", "l"), "d2": ("DRUM 2", 165, 120, "o", "l"),
         "p1": ("SEQ.1 PITCH", 165, 200, "o", "l"), "g1": ("SEQ.1 GATE", 165, 245, "o", "l"),
         "p2": ("SEQ.2 PITCH", 165, 420, "o", "l"), "g2": ("SEQ.2 GATE", 165, 465, "o", "l")})
    mod("blck", 560, 20, 180, 125, "Blck_Noir", "Drums", ALL,
        {"bd": ("Bassdrum", 575, 80, "i", "r"), "hh": ("Closed Hi-Hat", 575, 120, "i", "r"),
         "out": ("STEREO OUT", 725, 100, "o", "l")})
    mod("vco", 280, 165, 170, 110, "258t", "OSC 1", ALL,
        {"voct": ("1V/OCT", 295, 220, "i", "r"), "out": ("OUT", 435, 250, "o", "l")})
    mod("env", 280, 290, 170, 90, "281t", "Kanal 1 · AD", ALL,
        {"t": ("TRIG 1", 295, 350, "i", "r"), "o": ("OUT 1", 435, 350, "o", "l")})
    mod("lpg", 560, 165, 180, 130, "DPLPG", "Kanal 1", ALL,
        {"in": ("IN 1", 575, 225, "i", "r"), "t": ("TRIG 1", 575, 270, "i", "r"), "o": ("OUT 1", 725, 245, "o", "l")})
    mod("ring", 560, 400, 180, 100, "Rings", "ohne Kabel an IN", ALL,
        {"v": ("V/OCT", 575, 455, "i", "r"), "s": ("STRUM", 575, 485, "i", "r"), "o": ("ODD", 725, 470, "o", "l")})
    mod("cali", 280, 520, 170, 80, "Cali", "Säge, liegt auf A", ALL, {"o": ("OUT", 435, 578, "o", "l")})
    mod("ochd", 280, 620, 170, 80, "øchd", "Ausgang 8", "B", {"o": ("8", 435, 678, "o", "l")})
    mod("sem", 560, 520, 180, 180, "A-106-5", "SEM", ALL,
        {"in": ("AUDIO IN", 575, 580, "i", "r"), "cv": ("CV2 IN", 575, 670, "i", "r"), "o": ("MIX-OUT", 725, 625, "o", "l")})
    mod("l6", 860, 20, 130, 680, "Fader · L6", "", ALL,
        {"k5": ("K5 Drums", 875, 100, "i", "r"), "k3": ("K3 Bass", 875, 245, "i", "r"),
         "k6": ("K6 Motiv", 875, 470, "i", "r"), "k4": ("K4 Fläche", 875, 625, "i", "r")})
    C = [
        (1, "trig", ("prog", "d1"), ("blck", "bd"), ALL),
        (2, "trig", ("prog", "d2"), ("blck", "hh"), ALL),
        (3, "audio", ("blck", "out"), ("l6", "k5"), ALL),
        (4, "cv", ("prog", "p1"), ("vco", "voct"), ALL),
        (5, "gate", ("prog", "g1"), ("env", "t"), ALL),
        (6, "cv", ("env", "o"), ("lpg", "t"), ALL),
        (7, "audio", ("vco", "out"), ("lpg", "in"), ALL),
        (8, "audio", ("lpg", "o"), ("l6", "k3"), ALL),
        (9, "audio", ("cali", "o"), ("sem", "in"), ALL),
        (10, "audio", ("sem", "o"), ("l6", "k4"), ALL),
        (11, "cv", ("prog", "p2"), ("ring", "v"), ALL),
        (12, "gate", ("prog", "g2"), ("ring", "s"), ALL),
        (13, "audio", ("ring", "o"), ("l6", "k6"), ALL),
        (14, "cv", ("ochd", "o"), ("sem", "cv"), "B"),
    ]
    return patchplan(1010, 720, M, C, "V",
                     "Patchplan Vier Clips, vier Stimmen: Das Programm spielt Blck_Noir, den 258t durch das DPLPG und Rings, der Cali liegt als Fläche "
                     "durch den SEM; jede Stimme hat einen eigenen Kanal am L6. In der zweiten Stufe bewegt der øchd das Filter der Fläche.")
