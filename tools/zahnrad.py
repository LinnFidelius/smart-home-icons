"""Erzeugt das Symbol „zahnrad“ (Einstellungen) in 2D, 3D (Isometrie), Linie (mono) und als Icon."""
import math, pathlib, sys
R = pathlib.Path(sys.argv[1])
N, RO, RI, RH = 8, 1.0, 0.80, 0.34   # Zähne, Außen-/Fußradius, Loch (relativ)
def outline(steps=6):
    pts = []
    for k in range(N):
        a0 = 2 * math.pi * k / N
        # Zahn: Fuß – Flanke – Kopf – Flanke (Kopf etwas schmaler als Fuß)
        for t, r in ((-0.30, RI), (-0.17, RO), (0.17, RO), (0.30, RI)):
            pts.append((r, a0 + t * 2 * math.pi / N))
        for j in range(1, steps):  # Fußkreis zwischen den Zähnen
            pts.append((RI, a0 + (0.30 + 0.40 * j / steps) * 2 * math.pi / N))
    return [(r * math.cos(a), r * math.sin(a)) for r, a in pts]
def hole(n=36): return [(RH * math.cos(2 * math.pi * i / n), RH * math.sin(2 * math.pi * i / n)) for i in range(n)]
f = lambda v: f'{v:.1f}'
P = lambda pts: ' '.join(f'{f(x)},{f(y)}' for x, y in pts)
D = lambda pts: 'M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in pts) + 'Z'
BASE2D = '<rect x="16" y="150" width="168" height="22" rx="11" fill="#CCFFCC"/><rect x="16" y="164" width="168" height="8" rx="4" fill="#ADD9AD"/>'
TOP, LEFT, RIGHT, IN = '#D9D9D9', '#A6A6A6', '#BFBFBF', '#808080'
# ---- 2D: Zahnrad stehend über dem Sockel, Lichtkante oben links
c2, s2 = (100, 90), 58
o2 = [(c2[0] + x * s2, c2[1] + y * s2) for x, y in outline()]; h2 = [(c2[0] + x * s2, c2[1] + y * s2) for x, y in hole()]
sh = [(x + 4, y + 5) for x, y in o2]; shh = [(x + 4, y + 5) for x, y in h2]
svg2 = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">{BASE2D}'
        f'<path d="{D(sh)} {D(shh[::-1])}" fill="{LEFT}" fill-rule="evenodd"/><path d="{D(o2)} {D(h2[::-1])}" fill="{TOP}" fill-rule="evenodd"/>'
        f'<circle cx="{c2[0]}" cy="{c2[1]}" r="{f(RH * s2 + 9)}" fill="none" stroke="{RIGHT}" stroke-width="5"/></svg>')
# ---- 3D: liegendes Zahnrad auf der Bodenplatte (gleiche Platte wie die Technik-Symbole), echte Isometrie
iso = lambda u, v, z=0: (100 + 40 * (u - v), 140 + 20 * (u + v) - z)
sc, H = 0.95, 20
base = ('<polygon points="20.0,140.0 100.0,100.0 180.0,140.0 100.0,180.0" fill="#CCFFCC"/>'
        '<polygon points="20.0,140.0 100.0,180.0 100.0,194.0 20.0,154.0" fill="#ADD9AD"/>'
        '<polygon points="100.0,180.0 180.0,140.0 180.0,154.0 100.0,194.0" fill="#BCEBBC"/>')
O = [(x * sc, y * sc) for x, y in outline()]; Hh = [(x * sc, y * sc) for x, y in hole()]
z0 = 2  # Abstand über der Platte, damit die Seiten sichtbar sind
parts = []
# Außenwände: nur die zum Betrachter (u+v wächst nach vorn)
walls = []
for i in range(len(O)):
    a, b = O[i], O[(i + 1) % len(O)]
    nx, ny = (b[1] - a[1]), -(b[0] - a[0])  # Außennormale (gegen den Uhrzeigersinn im u,v-System?)
    walls.append((a, b, nx, ny))
# Orientierung prüfen: Normale soll vom Mittelpunkt weg zeigen
mx, my = (O[0][0] + O[1][0]) / 2, (O[0][1] + O[1][1]) / 2
if walls[0][2] * mx + walls[0][3] * my < 0: walls = [(a, b, -nx, -ny) for a, b, nx, ny in walls]
vis = [w for w in walls if w[2] + w[3] > 1e-9]
vis.sort(key=lambda w: (w[0][0] + w[0][1] + w[1][0] + w[1][1]))
for a, b, nx, ny in vis:
    col = LEFT if (ny - nx) > 0 else RIGHT  # zur linken bzw. rechten Bildseite gerichtet
    q = [iso(*a, z0), iso(*b, z0), iso(*b, z0 + H), iso(*a, z0 + H)]
    parts.append(f'<polygon points="{P(q)}" fill="{col}" stroke="{col}" stroke-width="0.7" stroke-linejoin="round"/>')
# Innenwand des Lochs: sichtbar ist die hintere Hälfte (Normale nach innen zeigt zum Betrachter)
inw = []
for i in range(len(Hh)):
    a, b = Hh[i], Hh[(i + 1) % len(Hh)]; mxx, myy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    if -(mxx + myy) > 0: inw.append((a, b))
for a, b in inw:
    q = [iso(*a, z0), iso(*b, z0), iso(*b, z0 + H), iso(*a, z0 + H)]
    parts.append(f'<polygon points="{P(q)}" fill="{IN}" stroke="{IN}" stroke-width="0.7" stroke-linejoin="round"/>')
top = [iso(x, y, z0 + H) for x, y in O]; th = [iso(x, y, z0 + H) for x, y in Hh]
parts.append(f'<path d="{D(top)} {D(th[::-1])}" fill="{TOP}" fill-rule="evenodd"/>')
# Lichtkante: Ring um das Loch
ring = [iso(x * 1.55, y * 1.55, z0 + H) for x, y in Hh]
parts.append(f'<path d="{D(ring)}" fill="none" stroke="#F2F2F2" stroke-width="3"/>')
svg3 = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">{base}{"".join(parts)}</svg>'
# ---- Linie (24 × 24, currentColor)
om = [(12 + x * 8.6, 12 + y * 8.6) for x, y in outline(4)]
mono = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
        f'<path d="{D(om)}"/><circle cx="12" cy="12" r="3"/></svg>')
# ---- Icon (vereinfachter Stil wie die übrigen Icons: weiße Fläche, blaue Kontur, dunkle Details)
oi = [(512 + x * 300, 470 + y * 300) for x, y in outline(5)]
icon = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect x="16" y="150" width="168" height="22" rx="11" fill="#CCFFCC"/><rect x="16" y="164" width="168" height="8" rx="4" fill="#ADD9AD"/>'
        f'<g transform="translate(0 -4) scale(0.19531)"><path d="{D(oi)}" fill="#FFFFFF" stroke="#5B9BD5" stroke-width="34" stroke-linejoin="round"/>'
        f'<circle cx="512" cy="470" r="104" fill="none" stroke="#4A4F57" stroke-width="34"/></g></svg>')
for p, s in (('src/2d/zahnrad.svg', svg2), ('src/3d/zahnrad.svg', svg3), ('src/mono/zahnrad.svg', mono), ('icons/src/zahnrad.svg', icon)):
    (R / p).write_text(s)
print('ok')
