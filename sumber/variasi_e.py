"""Cadangan 4 dengan enam variasi huruf e."""
import math,re
from cadangan import *
CX,CY=212,402
asal=lencana_e(CX,CY)
DEFS=re.search(r'<defs>.*?</defs>',asal).group(0).replace('</defs>','<linearGradient id="m" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#D9544B"/><stop offset="1" stop-color="#9E2723"/></linearGradient><linearGradient id="u" gradientUnits="userSpaceOnUse" x1="175" y1="365" x2="249" y2="439"><stop stop-color="#2B6E87"/><stop offset="1" stop-color="#143D4E"/></linearGradient><clipPath id="kanan"><rect x="212" y="340" width="70" height="120"/></clipPath></defs>')
LENG,PAL=re.findall(r'<path d="([^"]+)"/>',asal)
cakera=lambda isi,dalam=True:f'<circle cx="{CX}" cy="{CY}" r="60.5" fill="#fff" stroke="url(#g)" stroke-width="3"/>'+(f'<circle cx="{CX}" cy="{CY}" r="55" fill="{isi}"/>' if dalam else '')
def e(warna,pal=None,k=1,nadi=False):
    p=f'<path d="{PAL}" fill="{pal or warna}"/>'
    if nadi:
        q=[(-27,2),(-13,2),(-7,-12),(2,15),(8,2),(34,2)]
        p='<path fill="none" stroke="%s" stroke-width="5" stroke-linejoin="round" d="M%s"/>'%(pal or warna,'L'.join(f'{CX+x},{CY+y}' for x,y in q))
    return f'<g transform="translate({CX} {CY}) scale({k}) translate({-CX} {-CY})">{p}<path d="{LENG}" fill="{warna}"/>{p.replace("<path ",'<path clip-path="url(#kanan)" ') if pal else ""}</g>'
def batang_sambung():
    P=((187,206),(135,272),(262,290),(210,357));L=[];M=[]
    for i in range(121):
        u=i/120;v=1-u;b=[v**3*P[0][j]+3*v*v*u*P[1][j]+3*v*u*u*P[2][j]+u**3*P[3][j] for j in(0,1)]
        d=[3*v*v*(P[1][j]-P[0][j])+6*v*u*(P[2][j]-P[1][j])+3*u*u*(P[3][j]-P[2][j]) for j in(0,1)];h=math.hypot(*d);w=9.5-1.5*u
        L.append((b[0]-d[1]/h*w,b[1]+d[0]/h*w));M.append((b[0]+d[1]/h*w,b[1]-d[0]/h*w))
    c=lambda Q:'L'.join(f'{x:.2f},{y:.2f}' for x,y in Q)
    return f'<path fill="{GREY}" d="M{c(L)}L{c(M[::-1])}A9.5,9.5 0 0 0 {L[0][0]:.2f},{L[0][1]:.2f}Z"/>'
BUNGA=poppy(True);BUNGA=BUNGA[:BUNGA.index('<defs><linearGradient id="t"')]
TANPA=re.sub(r'<path fill="#8F9496"[^>]*/>',batang_sambung(),BUNGA)
TULIS=nama(290,420,430)+jab(292,451,426,15.4)
V=[(BUNGA,cakera('url(#t)')+e('#fff')),
   (BUNGA,cakera('',False)+e(TEAL,k=1.12)),
   (BUNGA,cakera('url(#m)')+e('#fff')),
   (BUNGA,e('url(#u)',pal='#C9A544',k=1.58)),
   (BUNGA,cakera('url(#t)')+e('#fff',k=1.12,nadi=True)),
   (TANPA,e('url(#u)',k=1.5))]
for i,(b,x) in enumerate(V):simpan(f'cadangan-4-e{i+1}',720,b+DEFS+x+TULIS)
