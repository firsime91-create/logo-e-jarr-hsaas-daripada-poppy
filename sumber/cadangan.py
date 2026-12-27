"""Empat cadangan: lencana e + JARR HSAAS, tanpa baris 'Hospital Pengajar UPM'."""
from kemas import *
TEAL,RED,GREY='#1F5166','#C0392F','#8F9496'
def lebar(f,t,cap,tr=0):
    gs=f.getGlyphSet();cm=f.getBestCmap();s=cap/f['OS/2'].sCapHeight
    return sum(gs[cm[ord(c)]].width*s for c in t)+tr*(len(t)-1)
def nama(x,y,w,sel=.22):
    """JARR HSAAS sebaris, saiz dipadankan kepada lebar w"""
    k=lebar(B,'JARR',1,.03)+sel+lebar(S,'HSAAS',1,.03);cap=w/k;a=lebar(B,'JARR',1,.03)*cap
    return f'<path fill="{TEAL}" d="{teks(B,"JARR",x,y,cap,a)}"/><path fill="{RED}" d="{teks(S,"HSAAS",x+a+sel*cap,y,cap,lebar(S,"HSAAS",1,.03)*cap)}"/>'
JAB='JABATAN ANESTESIOLOGI DAN RAWATAN RAPI'
def jab(x,y,w,cap):return f'<path fill="{TEAL}" d="{teks(B,JAB,x,y,cap,w)}"/>'
def poppy(cermin=False):
    st=f'<path fill="{GREY}" d="{BATANG}"'+(' transform="translate(374 0) scale(-1 1)"' if cermin else '')+'/>'
    return ('<defs><linearGradient id="p" gradientUnits="userSpaceOnUse" x1="60" y1="100" x2="330" y2="257"><stop stop-color="#D9544B"/><stop offset="1" stop-color="#B8342F"/></linearGradient></defs>'
      +st+''.join(f'<path fill="url(#p)" d="{d}"/>' for d in KEL)+''.join(f'<ellipse cx="{x}" cy="{y}" rx="12.6" ry="10" fill="#17151A"/>' for x,y in BIJI)+lencana_e(212 if cermin else 162))
def simpan(n,w,isi):open(f'../logo/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="30 75 {w} 415" role="img" aria-label="e-JARR HSAAS">{isi}</svg>')
simpan('cadangan-1',768,poppy()+jab(215,289,556,20)+nama(284,433,486))
simpan('cadangan-2',700,poppy()+nama(284,420,418)+jab(286,451,414,15))
simpan('cadangan-3',560,poppy()+f'<path fill="{TEAL}" d="{teks(B,"JARR",282,424,88,lebar(B,"JARR",88,3))}"/>'+f'<path fill="{RED}" d="{teks(S,"HSAAS",286,459,23,lebar(B,"JARR",88,3)-8)}"/>')
simpan('cadangan-4',720,poppy(True)+nama(290,420,430)+jab(292,451,426,15.4))
