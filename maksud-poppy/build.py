import re,glob,os
L='../intro/lapisan/'
inn=lambda k:re.sub(r'<defs>.*?</defs>','',re.search(r'<svg[^>]*>(.*)</svg>',open(L+k+'.svg').read(),re.S)[1]).replace('url(#p)','url(#pg)')
huruf=''.join(f'<g class="hr">{inn(os.path.basename(f)[:-4])}</g>' for f in sorted(glob.glob(L+'huruf*.svg')))
ic=lambda n,x,y,s,c:f'<g transform="translate({x} {y}) scale({s/24})" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'+re.search(r'<svg[^>]*>(.*)</svg>',open(f'../p/v/node_modules/lucide-static/icons/{n}.svg').read(),re.S)[1]+'</g>'
import math,random
random.seed(4)
stars=''.join(f'<circle class="st" cx="{random.randint(100,1010)}" cy="{random.randint(60,620)}" r="{random.choice([2,2.5,3.5])}" fill="#d9fff5"/>' for _ in range(46))
mahkota=' '.join(f'{430+ (108 if i%2==0 else 70)*math.cos(i*math.pi/9-math.pi)*1:.1f},{300+(34 if i%2==0 else 20)*math.sin(i*math.pi/9-math.pi):.1f}' for i in range(18))
pod=f'''<g id="pod"><path d="M430 560C436 700 400 800 440 900" stroke="#5f9a84" stroke-width="22" fill="none" stroke-linecap="round"/>
<path d="M430 318C540 318 590 400 580 470C570 545 500 580 430 582C360 580 290 545 280 470C270 400 320 318 430 318Z" fill="url(#pd)"/>
<path d="M430 320C400 400 400 500 430 580M430 320C340 380 330 500 385 572M430 320C520 380 530 500 475 572" stroke="#2f6a58" stroke-opacity=".45" stroke-width="5" fill="none"/>
<rect x="392" y="288" width="76" height="40" rx="12" fill="#4d8672"/><polygon points="{mahkota}" fill="#8cc4ab" stroke="#4d8672" stroke-width="5" stroke-linejoin="round"/>
<path d="M340 420L372 520M420 410L424 530M505 415L486 520" stroke="#f3f0e4" stroke-width="7" stroke-linecap="round"/>
<g class="tit"><path d="M0 -16C10 2 14 10 14 18A14 14 0 0 1 -14 18C-14 10 -10 2 0 -16Z" fill="#fbf8ee"/></g><g class="tit"><path d="M0 -16C10 2 14 10 14 18A14 14 0 0 1 -14 18C-14 10 -10 2 0 -16Z" fill="#fbf8ee"/></g><g class="tit"><path d="M0 -16C10 2 14 10 14 18A14 14 0 0 1 -14 18C-14 10 -10 2 0 -16Z" fill="#fbf8ee"/></g></g>'''
bulan='''<g id="bulan"><circle cx="500" cy="430" r="270" fill="url(#mg)"/><path d="M590 215A230 230 0 1 0 700 540A190 190 0 0 1 590 215Z" fill="#f4efdc"/><path d="M345 440Q385 478 425 446" stroke="#8b8570" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M358 458l-10 16M385 467l-2 18M411 460l8 16" stroke="#8b8570" stroke-width="6" stroke-linecap="round"/></g>'''
kr=''.join(f'<polygon class="kr" data-x="{x}" data-y="{y}" points="0,-{h} {w},-{h*.55:.0f} {w},{h*.35:.0f} 0,{h*.6:.0f} -{w},{h*.35:.0f} -{w},-{h*.55:.0f}" fill="#fff" fill-opacity=".92" stroke="#9fe9d6" stroke-width="3"/>' for x,y,w,h in[(720,690,20,38),(770,700,16,28),(820,684,22,44),(868,702,15,26),(672,704,15,24)])
kelalang=f'''<g id="kel"><path d="M735 330V480L620 690Q600 740 655 740H885Q940 740 920 690L805 480V330" fill="#0a3b3f" fill-opacity=".6" stroke="#c9f5ea" stroke-width="9" stroke-linejoin="round"/><path d="M686 590H854L910 692Q926 731 884 731H656Q614 731 630 692Z" fill="#1fc7a6" fill-opacity=".45"/><path d="M715 330H825" stroke="#c9f5ea" stroke-width="16" stroke-linecap="round"/>{kr}</g>'''
def kad(i,x,n,t):return f'<g class="kad" data-i="{i}" data-x="{x+230}"><rect x="{x}" y="270" width="460" height="430" rx="34" fill="#0b3f42" stroke="#24f0c8" stroke-width="4"/>{ic(n,x+155,335,150,"#86f5d3")}<text x="{x+230}" y="600" class="kt">{t}</text></g>'
kads=kad(0,190,'syringe','Dewan bedah')+kad(1,730,'bed-double','ICU')+kad(2,1270,'heart-pulse','Rawatan kesakitan')
def tx(x,y,a,b,s,c='#f4fbfa',w=700,anc='start',cl='',k='up',ls=0,f='B'):
    return f'<g class="a {cl}" data-a="{a}" data-b="{b}" data-k="{k}"><text x="{x}" y="{y}" font-size="{s}" fill="{c}" font-weight="{w}" text-anchor="{anc}" letter-spacing="{ls}" class="{f}">'
def t(txt,*a,**k):return tx(*a,**k)+txt+'</text></g>'
M,K='#86f5d3','#f0766c'
X=[]
X+=[t('Kenapa bunga popi?',960,905,.35,2.45,118,anc='middle',f='Z')]
X+=[t('Kisah manusia melawan',960,470,3.1,8.2,82,w=600),t('kesakitan',960,585,4.45,8.2,128,K),t('banyak bermula dengan pokok ini',960,680,5.5,8.2,54,M,500)]
X+=[t('ZAMAN PURBA',960,330,8.4,14.5,36,M,600,ls=6),t('Getah popi',960,440,9.9,14.5,120),t('melegakan sakit',960,560,11.35,14.5,66,K,600),t('dan membawa tidur',960,650,12.7,14.5,66,'#f4efdc',600)]
X+=[t('MITOS YUNANI',1080,330,14.7,19.6,36,M,600,ls=6),t('Hypnos',1080,470,17.1,19.6,150,f='Z'),t('dewa tidur',1080,570,18.0,19.6,66,'#f4efdc',600),t('Popi menjadi lambangnya',1080,650,18.5,19.6,44,M,500)]
X+=[t('AWAL ABAD KE-19',1070,300,19.9,30.2,36,M,600,ls=6),t('Friedrich Sertürner',1070,400,22.85,26.4,84),t('ahli farmasi Jerman',1070,470,23.2,26.4,46,M,500),t('mengasingkan morfin',1070,590,24.2,26.4,62,K,600),t('daripada popi',1070,665,25.3,26.4,62,K,600)]
X+=[t('Morpheus',1070,440,27.75,30.2,140,f='Z'),t('dewa mimpi',1070,525,28.6,30.2,54,'#f4efdc',500),t('asal nama <tspan fill="#f0766c" font-weight="700">morfin</tspan>',1070,650,28.9,30.2,64,w=600)]
X+=[t('Hari ini, morfin masih membantu pesakit',960,190,30.6,37.6,72,anc='middle')]
X+=[t('Popi, dan anestesiologi',960,860,38.75,42,104,anc='middle'),t('Sejarah yang tidak terpisah',960,940,40.3,42,48,M,500,'middle')]
X+=[t('Dalam logo kita',1000,490,42.3,46.2,72,M,600),t('setiap bahagian',1000,590,43.7,46.2,92),t('ada ceritanya',1000,690,44.6,46.2,92)]
X+=[t('Anestesia',560,275,47.95,52.2,84,anc='end'),t('Tidur yang dijaga',560,330,48.2,52.2,40,M,500,'end'),t('Rawatan rapi',1350,200,49.1,52.2,84),t('Saat paling genting',1350,255,49.3,52.2,40,M,500),t('Rawatan kesakitan',1350,440,50.45,52.2,62),t('Melegakan derita',1350,495,50.6,52.2,40,M,500)]
X+=[t('Enam biji, enam jawatan',960,125,52.5,68.3,76,anc='middle')]
JW=[('Pegawai<br>perubatan',4.83,0),('Penolong pegawai<br>perubatan (MA)',6.16,0),('Jururawat',8.16,0),('PPK',9.28,1),('JTP',10.4,1),('Staf<br>pentadbiran',11.6,1)]
for q,(n,a,r) in enumerate(JW):
    y=[385,600,815][q%3];p=n.split('<br>')
    for z,l in enumerate(p):X.append(t(l,[560,1360][r],y+18+(z-(len(p)-1)/2)*58,52.35+a,68.3,56,anc=['end','start'][r]))
X+=[t('Enam peranan, satu pasukan',960,1000,52.35+13.44,68.3,64,M,600,'middle')]
X+=[t('BATANG',1000,300,68.9,75.4,36,M,600,ls=6),t('Melentur,',1000,400,69.1,75.4,96),t('tetapi tidak patah',1000,490,70,75.4,72,w=600),t('Seperti nadi pesakit',1000,740,71.7,75.4,66,K,600),t('yang kita jaga setiap saat',1000,815,73.1,75.4,52,M,500)]
X+=[t('Tradisi lama, dalam nafas digital',960,985,78.5,81.5,62,M,600,'middle')]
X+=[t('Tidur yang tenang',400,880,82.75,87.6,70,anc='middle'),t('Sakit yang reda',960,880,84.1,87.6,70,K,anc='middle'),t('Jaga yang selamat',1520,880,85.5,87.6,70,M,anc='middle')]
TL=['Zaman purba','Mitos Yunani','Abad ke-19','Hari ini']
tl='<g id="tl"><line x1="360" x2="1560" y1="950" y2="950" stroke="#1d6a68" stroke-width="5"/><line id="tlp" x1="360" x2="360" y1="950" y2="950" stroke="#24f0c8" stroke-width="7"/>'+''.join(f'<circle class="td" cx="{360+400*i}" cy="950" r="14"/><text class="tt" x="{360+400*i}" y="1010">{n}</text>' for i,n in enumerate(TL))+'</g>'
call='<g id="call" stroke="#86f5d3" stroke-width="4" fill="none"><path data-a="47.95" pathLength="1" d="M700 262H590"/><path data-a="49.1" pathLength="1" d="M1180 200L1220 178H1325"/><path data-a="50.45" pathLength="1" d="M1235 420H1325"/></g>'
JP=['M790 485L740 385H590','M918 600H590','M818 700L760 815H590','M1035 418L1080 385H1330','M1190 606H1330','M1060 750L1110 815H1330']
call=call[:-4]+''.join(f'<path class="jl" data-a="{52.35+a:.2f}" pathLength="1" d="{d}"/>' for d,a in zip(JP,[4.83,6.16,8.16,9.28,10.4,11.6]))+'</g>'
from importlib import import_module
mark=f'<g id="mark"><g id="batang">{inn("batang")}</g><path id="kilau" d="" />'+''.join(f'<g class="kp">{inn(f"kelopak{i}")}</g>' for i in range(3))+''.join(f'<g class="bj">{inn(f"biji{i}")}</g>' for i in range(6))+f'<g id="nama">{huruf}</g><g id="jab">{inn("jabatan")}</g></g>'
html=f'''<!DOCTYPE html><meta charset="utf-8"><style>@font-face{{font-family:BS;font-weight:500;src:url(b500.woff2)}}@font-face{{font-family:BS;font-weight:600;src:url(b600.woff2)}}@font-face{{font-family:BS;font-weight:700;src:url(b700.woff2)}}
body{{margin:0;background:#000;overflow:hidden}}svg{{display:block}}.B,.kt,.tt{{font-family:BS}}.Z{{font-family:Z003}}.kt{{font-size:54px;font-weight:700;fill:#f4fbfa;text-anchor:middle}}.tt{{font-size:32px;font-weight:600;text-anchor:middle;fill:#cfe6e2}}</style>
<svg id="s" width="1920" height="1080" viewBox="0 0 1920 1080"><defs><linearGradient id="pg" gradientUnits="userSpaceOnUse" x1="60" y1="100" x2="330" y2="257"><stop stop-color="#E8645A"/><stop offset="1" stop-color="#C23A34"/></linearGradient>
<linearGradient id="pd" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#8fcbb0"/><stop offset="1" stop-color="#437c68"/></linearGradient><radialGradient id="mg"><stop stop-color="#f4efdc" stop-opacity=".28"/><stop offset="1" stop-color="#f4efdc" stop-opacity="0"/></radialGradient>
<radialGradient id="bg" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="1"><stop stop-color="#0a5054"/><stop offset=".45" stop-color="#052f34"/><stop offset=".85" stop-color="#011014"/><stop offset="1" stop-color="#00080b"/></radialGradient></defs>
<rect width="1920" height="1080" fill="#00080b"/><g id="bgw"><circle r="1" fill="url(#bg)"/></g><g id="stars">{stars}</g><path id="ecg" d="M-40 610H420L445 585L475 660L520 440L570 740L605 610H1000L1022 594L1045 610H1600L1622 580L1650 650L1688 500L1730 690L1760 610H1960" pathLength="1000" fill="none" stroke="#5ff5d3" stroke-width="5" stroke-linejoin="round"/>
{pod}{bulan}{kelalang}<path id="anak" d="M480 545H575M548 518L577 545L548 572" stroke="#86f5d3" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>{kads}{mark}{call}{tl}{''.join(X)}<rect id="tutup" width="1920" height="1080" fill="#000"/></svg><script src="cues.js"></script><script src="r.js"></script>'''
open('index.html','w').write(html)
