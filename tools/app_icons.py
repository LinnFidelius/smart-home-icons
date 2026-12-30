#!/usr/bin/env python3
"""Rubrik „App-Icons“: glänzende Kacheln für Apps und Repos im Stil des neuen App-Designs.
Erzeugt aus den Motiven in icons/src und den hier gezeichneten Repo-Motiven:
  apps/src/<name>.svg       Kachel mit runden Ecken
  apps/voll/<name>.svg      ohne runde Ecken, für App-Icons (das Handy rundet selbst)
  apps/png/<Größe>/         PNG der Kachel in 64, 256 und 512 px
  apps/png/app/             PNG ohne runde Ecken in 512 px, dazu <name>-maskable.png mit Sicherheitsrand
  docs/app-icons.png        Übersicht
Gerendert wird mit Chromium (Playwright), weil die Schatten SVG-Filter sind. Danach tools/build.py aufrufen."""
import asyncio, base64, pathlib, re
R=pathlib.Path(__file__).resolve().parent.parent
FILL={'#5B9BD5':'fBlau','#9AC1E4':'fHell','#4A4F57':'fDunkel','#FFFFFF':'fWeiss','#FFC20D':'fGold','#FFE8A2':'fSand','#FF9999':'fRot','#C6E0B4':'fGruen','#D9DEF2':'fGrau','#FFCCCC':'fRosa'}
G={'fBlau':('#8FC3F0','#5B9BD5','#3B78B3'),'fHell':('#DCEBFA','#9AC1E4','#7BAAD6'),'fDunkel':('#737B87','#4A4F57','#2C3037'),'fWeiss':('#FFFFFF','#FFFFFF','#DDE6F2'),
 'fGold':('#FFE27A','#FFC20D','#E89E00'),'fSand':('#FFF7DC','#FFE8A2','#FFD55E'),'fRot':('#FFC4C4','#FF9999','#F26D6D'),'fGruen':('#E6F5DB','#C6E0B4','#93C274'),'fGrau':('#F4F6FC','#D9DEF2','#B4BEDD'),'fRosa':('#FFF0F0','#FFCCCC','#FFA9A9')}
def grads(p):
    o=''
    for k,(a,b,c) in G.items():
        st=f'<stop offset="0" stop-color="{a}"/><stop offset=".5" stop-color="{b}"/><stop offset="1" stop-color="{c}"/>'
        o+=f'<linearGradient id="{p}{k}" x1="0" y1="0" x2=".35" y2="1">{st}</linearGradient><linearGradient id="{p}s{k}" gradientUnits="userSpaceOnUse" x1="0" y1="SY0" x2="0" y2="SY1">{st}</linearGradient>'
    return o
def shine(body,p):
    body=re.sub(r'fill="#fff"','fill="#FFFFFF"',body)
    for h,g in FILL.items():
        body=re.sub(f'fill="{h}"',f'fill="url(#{p}{g})"',body); body=re.sub(f'stroke="{h}"',f'stroke="url(#{p}s{g})"',body)
    return body
W=lambda d,o=.45:f'<path d="{d}" fill="#fff" opacity="{o}"/>'
L=lambda d,w=20,o=.6:f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}"/>'
def src(n):
    s=(R/'icons'/'src'/f'{n}.svg').read_text()
    return re.search(r'<g transform="translate\((?:0 -4\) scale\(0\.19531|30 6\) scale\(1\.4)\)">(.*)</g></svg>\s*$',s,re.S).group(1)
D='#4A4F57';B='#5B9BD5'
def st(d,c=D,w=40): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
import math
def pfeil(a0,a1,c):
    P=lambda a,r:(512+r*math.cos(math.radians(a)),512+r*math.sin(math.radians(a)))
    x0,y0=P(a0,265);x1,y1=P(a1,265);h=[P(a1-4,400),P(a1-4,130),P(a1+42,265)]
    return f'<path d="M{x0:.0f} {y0:.0f} A265 265 0 0 1 {x1:.0f} {y1:.0f}" fill="none" stroke="{c}" stroke-width="96" stroke-linecap="round"/><path d="M'+' L'.join(f'{x:.0f} {y:.0f}' for x,y in h)+f' Z" fill="{c}" stroke="{c}" stroke-width="30" stroke-linejoin="round"/>'
A={ # name: (Titel, Verlauf hell, mitte, tief, Motiv, Skalierung, dx, dy, SY-Bereich)
'startseite':('Home','#DDEEFD','#9AC1E4','#5B9BD5',src('startseite')+W('M512 215 L230 450 H330 L560 256 Z',.28)+L('M335 470 V700',18,.9),1.04,0,20),
'tasting':('Tasting','#FFF8DF','#FFE8A2','#FFC20D',src('tasting')+L('M318 345 L300 470',20,.75)+L('M610 330 L640 460',20,.75),1.0,0,20),
'kochbuch':('Kochbuch','#FFEDED','#FFCCCC','#FF9999',src('kochbuch')+L('M300 500 V640',26,.55)+L('M390 365 Q450 315 520 305',16,.9),1.0,0,20),
'tanken':('Tanken','#EFF9E8','#C6E0B4','#8FC06F',src('tanken')+L('M283 230 V690',18,.55),1.06,-15,30),
'haushaltsbuch':('Haushaltsbuch','#E4F7EF','#BCDFCE','#7CC9B0',src('haushaltsbuch')+L('M374 200 V680',16,.5)+L('M665 560 Q690 535 725 532',14,.8),1.08,-20,30),
'arbeitszeit':('Arbeitszeit','#EEEEFF','#CCCCFF','#9A9AE8',src('arbeitszeit')+'<path d="M50 11.5 A38.5 38.5 0 0 0 14 38" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".65"/>',7.0,0,0),
'dokumentensuche':('Docs','#FFF0E6','#F8CBAD','#EF8D4B',src('dokumentensuche')+L('M625 600 Q640 555 685 550',18,.9),1.08,-20,35),
# Repos
'energiefluss-card':('Energiefluss Card','#FFF6D6','#FFE08A','#FFC20D',f'<path d="M580 130 L270 560 H470 L420 890 L770 420 H555 Z" fill="{B}" stroke="{B}" stroke-width="36" stroke-linejoin="round"/>'+L('M548 220 L345 510',24,.6),.98,0,0),
'server-card':('Server Card','#EFF9E8','#C6E0B4','#8FC06F',''.join(f'<rect x="220" y="{y}" width="584" height="200" rx="44" fill="{c}"/><circle cx="320" cy="{y+100}" r="28" fill="#C6E0B4"/><circle cx="400" cy="{y+100}" r="28" fill="#FFC20D"/><rect x="540" y="{y+78}" width="200" height="44" rx="22" fill="#FFFFFF"/><path d="M262 {y+30} H762" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity=".5"/>' for y,c in ((165,B),(395,B),(625,D))),1.0,0,15),
'room-climate-card':('Room Climate Card','#E2FAFA','#A6E3E1','#5FC7C5',f'<path d="M400 250 a92 92 0 0 1 184 0 V555 a170 170 0 1 1 -184 0 Z" fill="#FFFFFF" stroke="{B}" stroke-width="38"/><circle cx="492" cy="695" r="104" fill="#FF9999"/><rect x="462" y="370" width="60" height="330" rx="30" fill="#FF9999"/>'+st('M690 270 H790 M690 380 H760 M690 490 H790',D,38)+L('M438 250 V520',18,.95)+L('M430 690 Q435 650 465 632',20,.8),1.0,-20,-10),
'update-card':('Update Card','#EEEEFF','#CCCCFF','#9A9AE8',pfeil(185,305,B)+pfeil(5,125,D)+L('M285 420 A245 245 0 0 1 480 270',18,.65),1.0,0,0),
'shutter-plan':('Shutter Card','#E0EFFC','#9AC1E4','#5B9BD5',f'<rect x="230" y="170" width="564" height="690" rx="54" fill="#FFFFFF" stroke="{B}" stroke-width="40"/><rect x="278" y="560" width="468" height="252" rx="18" fill="#FFE8A2"/><circle cx="660" cy="660" r="54" fill="#FFC20D"/>'+''.join(f'<rect x="266" y="{y}" width="492" height="78" rx="22" fill="{B}"/><path d="M296 {y+20} H728" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".55"/>' for y in (214,304,394,484))+f'<rect x="190" y="130" width="644" height="92" rx="40" fill="{D}"/>',.98,0,15),
'plug-card':('Plug Card','#FFEDED','#FFCCCC','#FF9999',f'<rect x="190" y="190" width="644" height="644" rx="120" fill="{B}"/><circle cx="512" cy="512" r="226" fill="#FFFFFF"/><circle cx="418" cy="512" r="38" fill="{D}"/><circle cx="606" cy="512" r="38" fill="{D}"/><rect x="484" y="286" width="56" height="62" rx="14" fill="#FFC20D"/><rect x="484" y="676" width="56" height="62" rx="14" fill="#FFC20D"/>'+L('M262 330 Q275 262 345 252',24,.6),.96,0,0),
'section-ref-card':('Section Ref Card','#FFF0FF','#FFCCFF','#EE9BEE',f'<rect x="200" y="290" width="520" height="540" rx="70" fill="#FFFFFF" stroke="{B}" stroke-width="42"/><rect x="280" y="620" width="150" height="130" rx="26" fill="#9AC1E4"/><rect x="470" y="620" width="170" height="130" rx="26" fill="#C6E0B4"/>'+f'<path d="M440 580 L775 245" stroke="{D}" stroke-width="68" stroke-linecap="round" fill="none"/><path d="M590 180 H840 V430 Z" fill="{D}" stroke="{D}" stroke-width="40" stroke-linejoin="round"/>'+L('M262 360 V570',18,.9),1.0,0,10),
'smart-home-icons':('Smart Home Icons','#FFF0E6','#F8CBAD','#EF8D4B',f'<path d="M512 150 L830 330 L512 510 L194 330 Z" fill="#9AC1E4" stroke="#9AC1E4" stroke-width="24" stroke-linejoin="round"/><path d="M194 350 L500 524 V880 L194 706 Z" fill="{B}" stroke="{B}" stroke-width="24" stroke-linejoin="round"/><path d="M830 350 L524 524 V880 L830 706 Z" fill="{D}" stroke="{D}" stroke-width="24" stroke-linejoin="round"/><path d="M274 571 L347 537 L420 654 L399 642 L399 747 L295 687 L295 582 Z" fill="#FFFFFF" stroke="#FFFFFF" stroke-width="14" stroke-linejoin="round"/><path d="M700 520 L620 690 L668 664 L648 790 L742 604 L690 632 Z" fill="#FFC20D"/>'+L('M250 325 L505 182',18,.8),.98,0,0),
# Profilbild für GitHub (runder Zuschnitt): Haus mit Code-Klammern und Blitz
'profil':('Profilbild','#EAF4FF','#9AC1E4','#8C8CE6','<rect x="676" y="215" width="84" height="190" rx="18" fill="#4A4F57"/>'
  f'<path d="M270 440 H754 V800 Q754 850 704 850 H320 Q270 850 270 800 Z" fill="#FFFFFF" stroke="{B}" stroke-width="38" stroke-linejoin="round"/>'
  f'<path d="M180 480 L512 190 L844 480 Z" fill="{B}" stroke="{B}" stroke-width="52" stroke-linejoin="round"/>'
  +st('M412 580 L324 668 L412 756 M612 580 L700 668 L612 756',D,46)+'<path d="M540 545 L446 690 H506 L480 800 L584 642 H522 Z" fill="#FFC20D" stroke="#FFC20D" stroke-width="14" stroke-linejoin="round"/>'
  +W('M512 190 L180 480 H300 L568 240 Z',.28)+L('M505 238 L262 452',18,.7),.93,0,20),
}
def svg(n,shape='rund',masch=False):
    t,a,b,c,m,k,dx,dy=A[n]; p='i'
    az=n=='arbeitszeit'
    if az: tr=f'translate({100-50*1.5:.2f} {100-51*1.5:.2f}) scale(1.5)'; y0,y1=8,92
    else:
        f=.19*k; tr=f'translate({100-(512-dx)*f:.2f} {100-(512-dy)*f:.2f}) scale({f:.5f})'; y0,y1=130,860
        if n=='tasting': y0,y1=-190,230
    if masch: tr=f'translate(100 100) scale(.84) translate(-100 -100) {tr}'
    r=0 if shape=='voll' else 46
    d=f'<linearGradient id="bg" x1="0" y1="0" x2=".7" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".48" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient>'
    d+='<radialGradient id="li" cx=".22" cy=".08" r=".75"><stop offset="0" stop-color="#fff" stop-opacity=".8"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
    d+='<radialGradient id="un" cx=".5" cy="1.12" r=".6"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
    d+='<linearGradient id="gl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".62"/><stop offset="1" stop-color="#fff" stop-opacity=".08"/></linearGradient>'
    d+='<linearGradient id="ra" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".5" stop-color="#fff" stop-opacity=".15"/><stop offset="1" stop-color="#fff" stop-opacity=".5"/></linearGradient>'
    d+=f'<filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="5" stdDeviation="4.5" flood-color="#1d2a44" flood-opacity=".32"/></filter><clipPath id="cl"><rect width="200" height="200" rx="{r}"/></clipPath>'
    d+=grads(p).replace('SY0',str(y0)).replace('SY1',str(y1))
    rand='' if shape=='voll' else f'<rect x="1.5" y="1.5" width="197" height="197" rx="{r-1.5}" fill="none" stroke="url(#ra)" stroke-width="3"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><title>{t}</title><defs>{d}</defs><g clip-path="url(#cl)"><rect width="200" height="200" fill="url(#bg)"/><rect width="200" height="200" fill="url(#li)"/><rect width="200" height="200" fill="url(#un)"/>'
      f'<path d="M0 0 H200 V78 Q100 122 0 78 Z" fill="url(#gl)"/></g>{rand}<g filter="url(#sh)"><g transform="{tr}">{shine(m,p)}</g></g></svg>')
REPOS=['energiefluss-card','server-card','room-climate-card','update-card','shutter-plan','plug-card','section-ref-card','smart-home-icons']
async def bauen():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b=await p.chromium.launch(); g=await b.new_page()
        url=lambda t:'data:image/svg+xml;base64,'+base64.b64encode(t.encode()).decode()
        async def png(t,px,out):
            out.parent.mkdir(parents=True,exist_ok=True)
            await g.set_viewport_size({'width':px,'height':px})
            await g.set_content(f'<body style="margin:0;background:transparent"><img src="{url(t)}" width="{px}" height="{px}" style="display:block">')
            await g.evaluate('document.images[0].decode()')
            await g.screenshot(path=str(out),omit_background=True)
        for d in ('src','voll'): (R/'apps'/d).mkdir(parents=True,exist_ok=True)
        for n in A:
            rund,voll=svg(n),svg(n,'voll')
            (R/'apps'/'src'/f'{n}.svg').write_text(rund); (R/'apps'/'voll'/f'{n}.svg').write_text(voll)
            for px in (64,256,512): await png(rund,px,R/'apps'/'png'/str(px)/f'{n}.png')
            await png(voll,512,R/'apps'/'png'/'app'/f'{n}.png'); await png(svg(n,'voll',True),512,R/'apps'/'png'/'app'/f'{n}-maskable.png')
        reihe=lambda ns:''.join(f'<div><img src="{url(svg(n))}" width="130"><br>{n}</div>' for n in ns)
        await g.set_viewport_size({'width':1200,'height':400})
        await g.set_content('<body style="margin:0;background:#1c1c1c;color:#bbb;font:13px sans-serif"><div id="x" style="display:grid;grid-template-columns:repeat(7,1fr);gap:22px 10px;padding:24px 14px;text-align:center">'+reihe([n for n in A if n not in REPOS and n!='profil']+REPOS)+'</div>')
        await g.wait_for_timeout(300); await g.locator('#x').screenshot(path=str(R/'docs'/'app-icons.png'))
        await b.close()
if __name__=='__main__': asyncio.run(bauen()); print(len(A),'App-Icons gebaut')
