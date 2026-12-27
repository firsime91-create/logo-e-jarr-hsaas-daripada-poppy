"""Bina lapisan SVG logo m2 (versi latar gelap) untuk animasi intro."""
import sys,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../sumber'));sys.path.insert(0,'.')
import monotaip as m
from kemas import KEL,BATANG,BIJI
OUT='../intro/lapisan/';os.makedirs(OUT,exist_ok=True)
K=2.9;W,H=3840/K,2160/K;X0,Y0=388-1920/K,283-1060/K
PUTIH,KORAL,MINT='#F6FAFA','#F0685D','#7DE8D0'
G='<defs><linearGradient id="p" gradientUnits="userSpaceOnUse" x1="60" y1="100" x2="330" y2="257"><stop stop-color="#E8645A"/><stop offset="1" stop-color="#C23A34"/></linearGradient></defs>'
L={'batang':f'<path fill="#B9C2C6" d="{BATANG}" transform="translate(374 0) scale(-1 1)"/>'}
for i,d in enumerate(KEL):L[f'kelopak{i}']=f'{G}<path fill="url(#p)" d="{d}"/>'
for i,(x,y) in enumerate(BIJI):L[f'biji{i}']=f'<ellipse cx="{x}" cy="{y}" rx="12.6" ry="10" fill="#17151A"/>'
bhg=[(m.Z,'e',PUTIH,1.62,.1)]+[(m.B,c,PUTIH,1,.2 if i==4 else 0) for i,c in enumerate('-JARR')]+[(m.S,c,KORAL,1,0) for c in 'HSAAS']
baris=m.baris(bhg,176,418,543)
for i,p in enumerate(baris.split('/>')[:-1]):L[f'huruf{i:02d}']=p+'/>'
jab=m.jab(178,452,540,18.5)
L['jabatan']=jab.replace(m.TEAL,MINT)
for n,s in L.items():open(OUT+n+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{X0} {Y0} {W} {H}">{s}</svg>')
batang=L['batang'].replace('#B9C2C6','#AEB6BA')
isi=f'<rect x="30" y="75" width="720" height="415" fill="#12303D"/>'+batang+''.join(L[f'kelopak{i}'] for i in range(3))+''.join(L[f'biji{i}'] for i in range(6))+baris+jab.replace(m.TEAL,PUTIH)
m.simpan('cadangan-4-m2-latar-gelap',720,isi)
