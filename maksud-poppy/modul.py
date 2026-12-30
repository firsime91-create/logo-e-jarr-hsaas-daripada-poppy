import json
# babak enam logo modul. Masa mutlak video = 1000+saat; V = mula narasi vo5
V=1090.5
IK=json.load(open('ikon.json'));CO=['#eaf5f3','#f0665c','#24d8b8','#f0665c']
MD=[('icu','ICU','Unit Rawatan Rapi',5.0,7.9,[(6.32,'Ventilator bersambung kepada pesakit'),(8.72,'Menyokong setiap nafas')]),
('aps','APS/OAS','Perkhidmatan Kesakitan Akut<br>&amp; Analgesia Obstetrik',11.9,14.4,[(14.4,'Skala kesakitan 0 hingga 10'),(17.3,'Kapsul ubat'),(18.36,'Sakit diukur, kemudian dilegakan')]),
('klinik','KLINIK','Klinik Anestesia',21.1,24.9,[(22.24,'Dua orang berdampingan'),(24.0,'Tanda betul'),(24.96,'Pesakit dinilai dan bersedia')]),
('bedah','BEDAH','Dewan Bedah',28.4,29.4,[(29.44,'Pisau bedah'),(30.4,'Di tengah medan pembedahan')]),
('rhu','RHU','Unit Respiratori Hemodinamik',32.4,35.7,[(33.76,'Paru-paru untuk respiratori'),(35.76,'Garis nadi untuk hemodinamik')]),
('nora','NORA','Anestesia Luar Dewan Bedah',38.15,39.1,[(39.12,'Keluar dari dewan bedah'),(41.52,'Anestesia sampai kepada pesakit')])]
FIN=45.6;END=1141.3
def ikon(k,kl=''):
    r=IK[k];s=''
    for j,p in enumerate(r['p']):
        if p:s+='<path class="%s%s" fill="%s" fill-rule="evenodd" d="%s"/>'%('mr' if j in(1,3) else 'mp',kl,CO[j],p)
    return '<g transform="translate(%s %s)">%s</g>'%(-r['w']/2,-r['h']/2,s)
def nm(n):return '<tspan class="Z" font-weight="400" font-size="1.32em" style="stroke:#f4fbfa;stroke-width:.03em;stroke-linejoin:round">e</tspan>-'+n
def buat(t,M,K):
    X=[t('Enam logo, satu untuk setiap perkhidmatan',960,1000,V+1.2,V+4.9,64,anc='middle',w=600)];S=''
    for i,(k,n,u,a,r,R) in enumerate(MD):
        z=(MD[i+1][3] if i<5 else FIN)-.3
        S+=f'<g class="mod" data-a="{V+a}" data-b="{V+z}" data-r="{V+r}">{ikon(k)}</g>'
        us=u.split('<br>');y=300 if len(us)>1 else 330
        X.append(t(nm(n)+' <tspan fill="#f0766c">HSAAS</tspan>',930,y,V+a+.1,V+z,118))
        for q,l in enumerate(us):X.append(t(l,930,y+75+q*54,V+a+.3,V+z,46,M,600))
        y+=185+(len(us)-1)*54
        for q,(s,l) in enumerate(R):
            X.append(t(l,968,y+q*82,V+s,V+z,54,w=600))
            S+=f'<circle class="tk" data-a="{V+s}" data-b="{V+z}" cx="941" cy="{y+q*82-18}" r="9" fill="{K}"/>'
        S+=f'<g class="mn" data-i="{i}" data-a="{V+.9+i*.42}" data-n="{V+a}" data-z="{V+z}" data-x="{585+i*150}">{ikon(k,"n")}</g>'
        kn=i>2;x=1590 if kn else 330;yy=[190,480,770][i%3];d=-1 if kn else 1;ex=1130 if kn else 790
        S+=f'<path class="sb" data-a="{V+FIN+.5+i*.12}" pathLength="1" d="M{x+150*d} {yy}C{x+320*d} {yy} {ex-140*d} 455 {ex} 455" fill="none" stroke="#24f0c8" stroke-width="4"/>'
        S+=f'<g class="mg" data-a="{V+FIN+i*.12}" data-x="{x}" data-y="{yy}">{ikon(k,"n")}</g>'
        X.append(t(nm(n),x,yy+148,V+FIN+.2+i*.12,END,46,anc='middle'))
    X+=[t('Enam logo, satu jabatan',960,930,V+46.0,END,76,anc='middle'),t('Semuanya bersambung dalam e-JARR',960,1005,V+48.0,END,50,M,600,'middle')]
    return S,X
