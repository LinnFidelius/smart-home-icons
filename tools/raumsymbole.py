#!/usr/bin/env python3
"""Zeichnet die Raumsymbole (bett, sofa, badewanne, treppe) als isometrische 3D-, flache 2D- und Linien-Symbole nach src/."""
import pathlib
R = pathlib.Path(__file__).resolve().parent.parent

def mix(h, f):
    n = int(h[1:], 16); c = [n >> 16 & 255, n >> 8 & 255, n & 255]
    c = [round(v * f) if f <= 1 else round(v + (255 - v) * (f - 1)) for v in c]
    return '#%02X%02X%02X' % tuple(c)

def P(u, v, z=0): return (100 + (u - v) * 80, 100 + (u + v) * 40 - z)
def poly(pts, fill): return '<polygon points="%s" fill="%s"/>' % (' '.join('%.1f,%.1f' % p for p in pts), fill)

def box(u0, u1, v0, v1, z0, z1, col, top=None):
    """Quader: oben hell, links (zum Betrachter, +v) Grundton, rechts (+u) dunkler."""
    top = top or mix(col, 1.18)
    return (poly([P(u0, v1, z0), P(u1, v1, z0), P(u1, v1, z1), P(u0, v1, z1)], col)
            + poly([P(u1, v1, z0), P(u1, v0, z0), P(u1, v0, z1), P(u1, v1, z1)], mix(col, .86))
            + poly([P(u0, v0, z1), P(u1, v0, z1), P(u1, v1, z1), P(u0, v1, z1)], top))

def plinth(col):
    return (poly([(20, 140), (100, 100), (180, 140), (100, 180)], col) + poly([(20, 140), (100, 180), (100, 194), (20, 154)], mix(col, .85))
            + poly([(100, 180), (180, 140), (180, 154), (100, 194)], mix(col, .92)))

def svg3(body): return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">%s</svg>' % body

def sofa():
    """Dreisitzer-Couch: lang (u), flach (v), Rückenlehne hinten, Armlehnen an den Enden, drei Sitzkissen."""
    b = '#8497B0'; k = '#9AC1E4'
    s = plinth('#CCCCFF')
    s += box(.04, .96, .3, .44, 0, 42, b)                       # Rückenlehne
    s += box(.04, .16, .44, .78, 0, 22, b, mix(b, 1.25))        # Armlehne hinten
    s += box(.16, .84, .44, .78, 0, 12, b)                      # Sitzgestell
    for i in range(3):                                          # Sitzkissen
        u0 = .16 + i * (.68 / 3)
        s += box(u0 + .005, u0 + .68 / 3 - .005, .45, .77, 12, 19, k)
    for i in range(3):                                          # Rückenkissen
        u0 = .16 + i * (.68 / 3)
        s += box(u0 + .01, u0 + .68 / 3 - .01, .36, .44, 19, 42, k)
    s += box(.84, .96, .44, .78, 0, 22, b, mix(b, 1.25))        # Armlehne vorn
    return svg3(s)

def bett():
    s = plinth('#FFCCCC')
    s += box(.1, .9, .08, .16, 0, 38, '#CC9900')               # Kopfteil
    s += box(.12, .88, .16, .9, 0, 9, '#F8CBAD')               # Rahmen
    s += box(.14, .86, .16, .88, 9, 20, '#FFFFFF', '#FFFFFF')  # Matratze
    s += box(.2, .46, .2, .4, 20, 26, '#9AC1E4') + box(.54, .8, .2, .4, 20, 26, '#9AC1E4')  # Kissen
    s += box(.14, .86, .46, .88, 20, 24, '#BCDFCE')            # Decke
    return svg3(s)

def badewanne():
    s = plinth('#CCFFFF')
    s += box(.08, .92, .24, .76, 0, 28, '#EDEDED', '#FFFFFF')  # Wanne
    s += poly([P(.14, .3, 28), P(.86, .3, 28), P(.86, .7, 28), P(.14, .7, 28)], '#C9CCD3')  # Innenrand
    s += poly([P(.15, .32, 28), P(.85, .32, 28), P(.85, .68, 28), P(.15, .68, 28)], '#9AC1E4')  # Wasser
    s += box(.9, .96, .46, .54, 28, 44, '#C9CCD3') + box(.8, .96, .46, .54, 44, 48, '#C9CCD3')  # Armatur
    return svg3(s)

def treppe():
    s = plinth('#CCCC99')
    for k in range(5):  # k=0 hinten/hoch, k=4 vorn/niedrig
        s += box(.1 + .16 * k, .1 + .16 * (k + 1), .25, .75, 0, 50 - 10 * k, '#EDEDED', '#FFFFFF')
    return svg3(s)

def flat(body, sockel, w=1): return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect x="16" y="150" width="168" height="22" rx="11" fill="%s"/><rect x="16" y="164" width="168" height="8" rx="4" fill="%s"/>%s</svg>' % (sockel, mix(sockel, .85), body)

def r(x, y, w, h, c, rx=0): return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"/>' % (x, y, w, h, rx, c)

D2 = {
 'sofa': flat(r(30, 74, 140, 46, '#8497B0', 12) + r(14, 96, 30, 54, '#8497B0', 10) + r(156, 96, 30, 54, '#8497B0', 10) + r(44, 106, 112, 44, '#8497B0', 6) + ''.join(r(46 + i * 37, 80, 34, 24, '#9AC1E4', 6) + r(46 + i * 37, 108, 34, 22, '#9AC1E4', 6) for i in range(3)), '#CCCCFF'),
 'bett': flat(r(26, 54, 148, 96, '#CC9900', 6) + r(34, 62, 132, 80, '#FFFFFF', 6) + r(42, 68, 52, 26, '#9AC1E4', 6) + r(106, 68, 52, 26, '#9AC1E4', 6) + r(34, 100, 132, 42, '#BCDFCE', 6), '#FFCCCC'),
 'badewanne': flat(r(20, 82, 160, 66, '#EDEDED', 18) + r(32, 92, 136, 44, '#9AC1E4', 12) + r(150, 40, 8, 44, '#C9CCD3', 3) + r(124, 36, 34, 8, '#C9CCD3', 3), '#CCFFFF'),
 'treppe': flat('<polygon points="26,150 26,120 66,120 66,96 106,96 106,72 146,72 146,48 174,48 174,150" fill="#EDEDED"/><polygon points="26,120 66,120 66,126 26,126" fill="#C9CCD3"/><polygon points="66,96 106,96 106,102 66,102" fill="#C9CCD3"/><polygon points="106,72 146,72 146,78 106,78" fill="#C9CCD3"/><polygon points="146,48 174,48 174,54 146,54" fill="#C9CCD3"/>', '#CCCC99'),
}
M = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">%s</svg>'
MONO = {
 'sofa': M % '<path d="M5 10V8a3 3 0 0 1 3-3h8a3 3 0 0 1 3 3v2"/><path d="M3 12a2 2 0 0 1 4 0v2h10v-2a2 2 0 0 1 4 0v5H3z"/><path d="M5 17v2M19 17v2"/>',
 'bett': M % '<path d="M3 6v13M3 16h18M21 19v-6a3 3 0 0 0-3-3h-7v6"/><circle cx="7" cy="11" r="2"/>',
 'badewanne': M % '<path d="M3 12h18v2a4 4 0 0 1-4 4H7a4 4 0 0 1-4-4z"/><path d="M6 12V6a2 2 0 0 1 4 0M7 18l-1 2M17 18l1 2"/>',
 'treppe': M % '<path d="M3 20h4v-4h4v-4h4V8h4V4"/><path d="M3 20h18"/>',
}
for n, f in (('sofa', sofa), ('bett', bett), ('badewanne', badewanne), ('treppe', treppe)):
    (R / 'src' / '3d' / f'{n}.svg').write_text(f())
    (R / 'src' / '2d' / f'{n}.svg').write_text(D2[n])
    (R / 'src' / 'mono' / f'{n}.svg').write_text(MONO[n])
print('fertig')
