#!/usr/bin/env python3
"""Zeichnet das Symbol „steckdose“ (Wandsteckdose mit rundem Einsatz) in 3D, 2D, Linie und als Icon."""
import math, pathlib
R = pathlib.Path(__file__).resolve().parent.parent

def P(u, v, z=0): return (100 + (u - v) * 80, 100 + (u + v) * 40 - z)
def poly(pts, fill, extra=''): return '<polygon points="%s" fill="%s"%s/>' % (' '.join('%.1f,%.1f' % p for p in pts), fill, extra)
def box(u0, u1, v0, v1, z0, z1, col, side, top):
    return (poly([P(u0, v1, z0), P(u1, v1, z0), P(u1, v1, z1), P(u0, v1, z1)], col)
            + poly([P(u1, v1, z0), P(u1, v0, z0), P(u1, v0, z1), P(u1, v1, z1)], side)
            + poly([P(u0, v0, z1), P(u1, v0, z1), P(u1, v1, z1), P(u0, v1, z1)], top))
def kreis(cu, cz, rad, v, col, extra=''):   # Kreis auf der Vorderseite; 80 Einheiten je u, Höhe in Punkten
    k = rad / 89.4
    return poly([P(cu + k * math.cos(a), v, cz + rad * math.sin(a)) for a in (i * math.pi / 24 for i in range(48))], col, extra)

s = (poly([(20, 140), (100, 100), (180, 140), (100, 180)], '#CCCCFF') + poly([(20, 140), (100, 180), (100, 194), (20, 154)], '#A3A3D9')
     + poly([(100, 180), (180, 140), (180, 154), (100, 194)], '#B8B8EB'))
s += poly([P(.12, .5), P(.98, .5), P(.98, .78), P(.12, .78)], '#4A4F57', ' opacity=".2" class="boden"')
V = .5
s += box(.06, .94, .34, V, 6, 92, '#F2F2F2', '#C9CCD3', '#FFFFFF')                 # Rahmen
s += box(.14, .86, V, V + .035, 14, 84, '#FFFFFF', '#D9DCE2', '#F7F7F7')           # Abdeckung
F = V + .035
s += kreis(.5, 49, 27, F, '#C9CCD3') + kreis(.515, 48, 24.5, F, '#E2E3E6')          # Einsatz
s += kreis(.375, 48, 4.6, F, '#4A4F57') + kreis(.645, 48, 4.6, F, '#4A4F57')         # Pole
s += poly([P(.47, F, 73), P(.56, F, 73), P(.56, F, 67), P(.47, F, 67)], '#CC9900')   # Schutzkontakte
s += poly([P(.47, F, 30), P(.56, F, 30), P(.56, F, 24), P(.47, F, 24)], '#CC9900')
svg3 = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">%s</svg>' % s

SOCKEL = '<rect x="16" y="150" width="168" height="22" rx="11" fill="#CCCCFF"/><rect x="16" y="164" width="168" height="8" rx="4" fill="#A3A3D9"/>'
def r(x, y, w, h, rx, c): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}"/>'
def c(x, y, rad, f): return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{f}"/>'
svg2 = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">' + SOCKEL + r(40, 26, 120, 120, 14, '#9AC1E4') + r(50, 36, 100, 100, 9, '#F2F2F2')
        + c(100, 86, 40, '#D5D8E0') + c(100, 86, 34, '#EDEDED') + c(83, 86, 6, '#4A4F57') + c(117, 86, 6, '#4A4F57') + r(95, 48, 10, 11, 2, '#CC9900') + r(95, 113, 10, 11, 2, '#CC9900') + '</svg>')
icon = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">' + SOCKEL + r(42, 28, 116, 116, 18, '#5B9BD5') + c(100, 86, 40, '#F2F2F2')
        + c(83, 86, 7, '#4A4F57') + c(117, 86, 7, '#4A4F57') + '</svg>')
mono = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
        '<rect x="3" y="3" width="18" height="18" rx="3"/><circle cx="12" cy="12" r="5.8"/><path d="M9.8 12 L9.8 12"/><path d="M14.2 12 L14.2 12"/></svg>')
for p, t in (('src/3d', svg3), ('src/2d', svg2), ('src/mono', mono), ('icons/src', icon)):
    (R / p / 'steckdose.svg').write_text(t)
