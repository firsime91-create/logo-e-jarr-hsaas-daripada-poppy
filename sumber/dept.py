import math
src=open('gen.py').read()
exec(src[:src.index('def flower')]);i=src.index('import math');exec(src[i:src.index('def word')])
S=F(600);R=F(400)
def line(f,t,x,y,s,width=None):
    gs=f.getGlyphSet();cm=f.getBestCmap();adv=[gs[cm[ord(c)]].width*s for c in t]
    tr=(width-sum(adv))/(len(t)-1) if width else 0
    if width and t[0]=="e": s*=.8;adv=[a*.8 for a in adv];tr=(width-sum(adv))/(len(t)-1)
    if width: line.tr=tr
    else: tr=line.tr
    out=''
    for c,a in zip(t,adv):
        p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}');gs[cm[ord(c)]].draw(TransformPen(p,(s,0,0,-s,x,y)));out+=p.getCommands();x+=a+tr
    return out
def emblem(stem,gap,pod='#E9D9B8',dark='#1A1418'):
    G=lambda i,x1,y1,x2,y2,a,b:f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
    o='<defs>'+G('a',560,30,660,250,'#E0402F','#A81C1E')+G('b',830,90,690,250,'#D93A2C','#971719')+G('c',440,210,640,340,'#CF3329','#8E1518')+G('d',860,220,680,330,'#C22C25','#821216')+G('e',480,190,720,310,'#EE5A42','#C92A24')+'</defs>'
    J=taper([((520,604),(520,716),(664,730),(664,560)),((664,560),(664,470),(652,390),(648,290))],34,20,.45)
    o+=f'<path fill="{stem}" d="{J}"/>'
    P=[('c','M464,172C424,184 424,236 446,282C470,332 526,372 574,372C618,370 640,340 650,300L560,220Z'),
       ('d','M834,124C872,146 874,206 856,258C836,316 792,362 742,363C704,362 672,338 654,302L760,220Z'),
       ('b','M718,98C762,66 820,76 836,122C844,176 818,226 798,262C784,290 762,300 736,297L640,304L690,150Z'),
       ('a','M464,176C444,116 474,66 534,40C596,12 676,8 708,50C734,88 722,144 700,186L690,214L640,300L560,232C526,206 486,212 464,176Z')]
    pet=lambda i,d:f'<path fill="url(#{i})" stroke="{gap}" stroke-width="5" stroke-linejoin="round" d="{d}"/>'
    o+=''.join(pet(*p) for p in P)
    # heart + stamens
    cx,cy=654,218
    o+=f'<ellipse cx="{cx}" cy="{cy+14}" rx="62" ry="46" fill="{dark}"/>'
    for k in range(19):
        t=math.radians(172+k*(376-172)/18);r=1 if k%2 else .84
        x,y=cx+86*r*math.cos(t),cy+4+74*r*math.sin(t)
        o+=f'<path d="M{cx+30*math.cos(t):.1f},{cy+24*math.sin(t):.1f}L{x:.1f},{y:.1f}" stroke="{dark}" stroke-width="3.2"/><circle cx="{x:.1f}" cy="{y:.1f}" r="5.6" fill="{dark}"/>'
    o+=f'<ellipse cx="{cx}" cy="{cy}" rx="27" ry="25" fill="{pod}"/>'
    for t in range(0,180,45):
        a,b=22*math.cos(math.radians(t+22)),19*math.sin(math.radians(t+22))
        o+=f'<path d="M{cx-a:.1f},{cy-b:.1f}L{cx+a:.1f},{cy+b:.1f}" stroke="{dark}" stroke-width="2.6" stroke-linecap="round"/>'
    # front petal
    o+=pet('e','M464,174C496,212 530,198 562,226C604,258 664,276 740,297C702,314 654,314 622,300C570,276 548,234 500,212C482,204 468,192 464,174Z')
    return o
def svg(w,h,body,bg=None,rx=0):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="e-JARR, Jabatan Anestesiologi dan Rawatan Rapi, HSAAS UPM">'+(f'<rect width="{w}" height="{h}" rx="{rx}" fill="{bg}"/>' if bg else '')+body+'</svg>'
def lock(ink,sub,rule,gap,bg=None):
    X=640;Wd=1000
    b=f'<g transform="translate(-370 50)">{emblem(ink,gap)}</g><rect x="566" y="150" width="3" height="520" fill="{rule}"/>'
    b+=f'<path fill="{ink}" d="{line(S,"e-JARR",X-9,372,.36,Wd+18)}"/>'
    b+=f'<path fill="{ink}" d="{line(S,"JABATAN ANESTESIOLOGI",X,482,.073,Wd)}{line(S,"DAN RAWATAN RAPI",X,566,.073)}"/>'
    b+=f'<path fill="{sub}" d="{line(R,"HOSPITAL SULTAN ABDUL AZIZ SHAH, UPM",X,664,.0475,Wd)}"/>'
    return svg(X+Wd+70,820,b,bg)
W=lambda n,t:open('../logo/'+n+'.svg','w').write(t)
W('ejarr-jabatan-logo',lock('#143A4A','#5C686E','#C9CFD2','#FFFFFF'))
W('ejarr-jabatan-latar-gelap',lock('#FFFFFF','#C5D3D9','#48636E','#102F3B','#102F3B'))
W('ejarr-jabatan-ikon',svg(1024,1024,f'<g transform="translate(-318 82) scale(1.28 1.28) translate(0 -5)">{emblem("#143A4A","#FFFFFF")}</g>','#FFFFFF',220))
