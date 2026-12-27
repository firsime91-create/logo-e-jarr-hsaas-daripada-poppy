"""Cadangan 4 dengan 'e' sebagai huruf biasa: e-JARR HSAAS tanpa lencana.
Gaya kursif guna Z003 (pakej fonts-urw-base35), alternatif terbuka gaya Corsiva."""
from variasi_e import *
Z=TTFont('/usr/share/fonts/opentype/urw-base35/Z003-MediumItalic.otf')
def unit(f):return f.get('OS/2').sCapHeight if f is not Z else .7*Z['head'].unitsPerEm
def baris(bhg,x,y,w,semak=.03):
    """bhg: (fon,teks,warna,skala,jarak selepas); dipadankan kepada lebar w"""
    def susun(cap):
        X=x;o=''
        for f,t,c,k,j in bhg:
            gs=f.getGlyphSet();cm=f.getBestCmap();s=cap*k/unit(f);d=''
            for ch in t:
                g=cm[ord(ch)];p=SVGPathPen(gs,ntos=lambda v:f'{v:.2f}');gs[g].draw(TransformPen(p,(s,0,0,-s,X,y)));d+=p.getCommands();X+=gs[g].width*s+semak*cap
            X+=j*cap;tb=f' stroke="{c}" stroke-width="{cap*k*.028:.2f}" stroke-linejoin="round"' if f is Z else '';o+=f'<path fill="{c}"{tb} d="{d}"/>'
        return o,X-x
    return susun(60*w/susun(60)[1])[0]
J=jab(178,452,540,18.5)
V=[[(B,'e-JARR',TEAL,1,.2),(S,'HSAAS',RED,1,0)],
   [(Z,'e',TEAL,1.62,.1),(B,'-JARR',TEAL,1,.2),(S,'HSAAS',RED,1,0)],
   [(Z,'e-JARR',TEAL,1,.3),(S,'HSAAS',RED,.86,0)],
   [(B,'e',RED,1,0),(B,'-JARR',TEAL,1,.2),(S,'HSAAS',GREY,1,0)]]
if __name__=='__main__':
    for i,v in enumerate(V):simpan(f'cadangan-4-m{i+1}',720,BUNGA+baris(v,176,404 if i==2 else 418,543)+(jab(178,455,540,18.5) if i==2 else J))
