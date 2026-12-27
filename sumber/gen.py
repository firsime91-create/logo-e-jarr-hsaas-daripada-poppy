import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
O='../logo/'
F=lambda w:TTFont(f'node_modules/@fontsource/outfit/files/outfit-latin-{w}-normal.woff2')
B,M=F(700),F(500)
def glyph(f,ch,x,y,s):
    """ink-left at x; returns path,ink-right"""
    gs=f.getGlyphSet();n=f.getBestCmap()[ord(ch)]
    b=BoundsPen(gs);gs[n].draw(b);l,_,r,_=b.bounds
    p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'))
    gs[n].draw(TransformPen(p,(s,0,0,-s,x-l*s,y)));return p.getCommands(),x+(r-l)*s
def run(f,t,x,y,s,gaps):
    out=''
    for i,c in enumerate(t):
        d,x=glyph(f,c,x,y,s);out+=d
        if i<len(t)-1:x+=gaps[i] if isinstance(gaps,list) else gaps
    return out,x
def flower(cx,cy,k,seed,gap,rot=0):
    P=[("#C8443C","M-6,-2C-30,-20 -44,-62 -78,-72C-112,-80 -146,-46 -142,-8C-138,30 -98,46 -62,38C-36,32 -16,16 -6,-2Z"),
       ("#DB5A4E","M0,-8C-22,-26 -42,-62 -30,-92C-18,-118 18,-112 38,-98C56,-86 74,-104 92,-90C108,-74 92,-46 68,-30C46,-16 20,-8 0,-8Z"),
       ("#B5362F","M2,0C30,-12 62,-18 90,-16C112,-14 128,-26 136,-42C152,-14 148,34 118,62C88,90 46,88 22,62C4,42 -4,20 2,0Z")]
    s=f'<g transform="translate({cx} {cy}) rotate({rot}) scale({k})">'
    s+=''.join(f'<path fill="{c}" stroke="{gap}" stroke-width="5" stroke-linejoin="round" d="{d}"/>' if gap else f'<path fill="{c}" d="{d}"/>' for c,d in P)
    s+='<circle cy="-3" r="40" fill="#9E2B27"/>'
    s+=''.join(f'<circle cx="{x}" cy="{y}" r="11.5" fill="{seed}"/>' for x,y in [(0,-4),(4,-33),(31,-13),(18,18),(-16,17),(-29,-13)])
    return s+'</g>'
def svg(w,h,body,bg=None,rx=0):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="e-JARR HSAAS"><title>e-JARR HSAAS</title>'+(f'<rect width="{w}" height="{h}" rx="{rx}" fill="{bg}"/>' if bg else '')+body+'</svg>'

import math
def taper(segs,w0,w1,tp=.62):
    """stem outline: constant w0 from hook, narrowing to w1 at the flower"""
    pts=[]
    for i,(p0,p1,p2,p3) in enumerate(segs):
        for k in range(0 if i==0 else 1,41):
            u=k/40;v=1-u
            pts.append(tuple(v**3*p0[j]+3*v*v*u*p1[j]+3*v*u*u*p2[j]+u**3*p3[j] for j in(0,1)))
    n=len(pts)-1;L=[];R=[]
    for i,(x,y) in enumerate(pts):
        q,r=pts[max(0,i-1)],pts[min(n,i+1)];dx,dy=r[0]-q[0],r[1]-q[1];h=math.hypot(dx,dy)
        f=i/n;e=max(0,(f-tp)/(1-tp));e=e*e*(3-2*e);w=(w0+(w1-w0)*e)/2
        L.append((x-dy/h*w,y+dx/h*w));R.append((x+dy/h*w,y-dx/h*w))
    c=lambda P:'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)
    return f'M{c(L)}L{c(R[::-1])}A{w0/2} {w0/2} 0 0 0 {L[0][0]:.1f} {L[0][1]:.1f}Z'
def word(ink,sub,seed,gap,bg=None):
    y=590;s=.36;top=y-252;base=y+150
    d1,x=run(B,'e-',70,y,s,14)
    jx=x+60
    J=taper([((jx-128,base-62),(jx-112,base-14),(jx-6,base-10),(jx,base-110)),
             ((jx,base-110),(jx+6,base-215),(jx-34,top+90),(jx+4,top-92))],58,26)
    ax=jx+52
    d2,xe=run(B,'ARR',ax,y,s,[16,22])
    s2=.142;_,e0=run(M,'HSAAS',0,0,s2,0);g=(xe-ax-8-e0)/4
    d3,_=run(M,'HSAAS',ax+8,base,s2,g)
    b=f'<path fill="{ink}" d="{d1}{d2}"/><path fill="{ink}" d="{J}"/><path fill="{sub}" d="{d3}"/>'
    b+=flower(jx+2,top-120,1.3,seed,gap,-10)
    return svg(round(xe+70),810,b,bg)
def icon():
    J=taper([((352,800),(372,900),(560,905),(576,740)),((576,740),(588,610),(490,540),(522,380))],88,40)
    return svg(1024,1024,f'<path fill="#1F5166" d="{J}"/>'+flower(516,350,2.6,'#1B1B1D','#FBF6F0',-10),'#FBF6F0',220)
W=lambda n,t:open(O+n+'.svg','w').write(t)
W('ejarr-logo',word('#1F5166','#6F777B','#1B1B1D','#FFFFFF'))
W('ejarr-logo-latar-gelap',word('#FFFFFF','#C5D3D9','#0E1B22','#173F50','#173F50'))
W('ejarr-ikon',icon())
