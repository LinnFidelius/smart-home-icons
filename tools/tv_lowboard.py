#!/usr/bin/env python3
"""Zeichnet das Symbol „tv-lowboard“ (Fernseher an der Wand, darunter schwebendes Lowboard) in 3D, 2D, Linie und als Icon.
Elemente mit class="boden" (Schatten auf dem Sockel) entfallen in der Variante ohne Sockel, siehe build.py."""
import pathlib
R = pathlib.Path(__file__).resolve().parent.parent

def P(u, v, z=0): return (100 + (u - v) * 80, 100 + (u + v) * 40 - z)
def poly(pts, fill, extra=''): return '<polygon points="%s" fill="%s"%s/>' % (' '.join('%.1f,%.1f' % p for p in pts), fill, extra)
def front(u0, u1, z0, z1, v, col): return poly([P(u0, v, z0), P(u1, v, z0), P(u1, v, z1), P(u0, v, z1)], col)
def box(u0, u1, v0, v1, z0, z1, col, side, top):
    return (front(u0, u1, z0, z1, v1, col)
            + poly([P(u1, v1, z0), P(u1, v0, z0), P(u1, v0, z1), P(u1, v1, z1)], side)
            + poly([P(u0, v0, z1), P(u1, v0, z1), P(u1, v1, z1), P(u0, v1, z1)], top))

W = .13                                    # Wandstärke
F = W + .05                                # Vorderseite Fernseher
B = W + .27                                # Vorderseite Lowboard
s = (poly([(20, 140), (100, 100), (180, 140), (100, 180)], '#FFCCFF') + poly([(20, 140), (100, 180), (100, 194), (20, 154)], '#D9A3D9')
     + poly([(100, 180), (180, 140), (180, 154), (100, 194)], '#EBB8EB'))
s += box(0, 1, 0, W, 0, 86, '#E2E3E6', '#C9CCD3', '#F7F7F7')                      # Wand
s += poly([P(.09, W), P(.95, W), P(.95, W + .3), P(.09, W + .3)], '#4A4F57', ' opacity=".22" class="boden"')
s += box(.07, .93, W, B, 11, 25, '#B38600', '#9A7300', '#DDB02A')                 # Lowboard
for i in range(3): s += front(.09 + i * .28, .07 + (i + 1) * .28, 13, 23, B, '#CC9900')
s += box(.07, .93, W, F, 38, 80, '#3A3E45', '#323539', '#4A4F57')                 # Fernseher
s += front(.10, .90, 40.5, 77.5, F, '#2E4A7A')
s += poly([P(.62, F, 77.5), P(.78, F, 77.5), P(.62, F, 40.5), P(.46, F, 40.5)], '#9AC1E4', ' opacity=".25"')
svg3 = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">%s</svg>' % s

SOCKEL = '<rect x="16" y="150" width="168" height="22" rx="11" fill="#FFCCFF"/><rect x="16" y="164" width="168" height="8" rx="4" fill="#D9A3D9"/>'
def r(x, y, w, h, rx, c): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}"/>'
svg2 = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">' + SOCKEL + r(34, 18, 132, 78, 5, '#4A4F57') + r(40, 24, 120, 66, 2, '#2E4A7A')
        + '<polygon points="116,24 142,24 102,90 76,90" fill="#5A6E8C" opacity=".6"/>'
        + r(22, 110, 156, 28, 4, '#B38600') + ''.join(r(26 + i * 50, 114, 48, 20, 2, '#CC9900') for i in range(3)) + '</svg>')
icon = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">' + SOCKEL + r(38, 22, 124, 74, 6, '#4A4F57') + r(44, 28, 112, 62, 3, '#5B9BD5')
        + r(28, 112, 144, 26, 5, '#CC9900') + r(98, 112, 4, 26, 0, '#8F6B00') + '</svg>')
mono = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
        '<rect x="4" y="3" width="16" height="10" rx="1.5"/><rect x="2" y="16.5" width="20" height="4.5" rx="1"/><path d="M12 16.5 L12 21"/></svg>')
for p, t in (('src/3d', svg3), ('src/2d', svg2), ('src/mono', mono), ('icons/src', icon)):
    (R / p / 'tv-lowboard.svg').write_text(t)
