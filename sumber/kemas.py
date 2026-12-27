"""Logo asal jabatan disurih semula sebagai vektor; koordinat ikut logo-asal.png (779x523)."""
import base64,io,math
from PIL import Image,ImageFilter
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
F=lambda w:TTFont(f'node_modules/@fontsource/barlow-semi-condensed/files/barlow-semi-condensed-latin-{w}-normal.woff2')
B,S=F(700),F(600)
def teks(f,t,x,y,cap,width):
    gs=f.getGlyphSet();cm=f.getBestCmap();s=cap/f['OS/2'].sCapHeight
    n=[cm[ord(c)] for c in t];adv=[gs[g].width*s for g in n];tr=(width-sum(adv))/(len(t)-1);o=''
    for g,a in zip(n,adv):
        p=SVGPathPen(gs,ntos=lambda v:f'{v:.2f}');gs[g].draw(TransformPen(p,(s,0,0,-s,x,y)));o+=p.getCommands();x+=a+tr
    return o
KEL=['M57,156C57,146 62,134 70,123C82,107 94,101 111,101C130,101 135,113 143,125C153,140 164,145 176,149C190,152 201,151 209,156C214,161 204,168 198,175C188,187 160,199 128,199C98,199 57,186 57,156Z',
 'M173,112C172,104 184,102 199,102C218,103 236,116 250,121C264,126 276,115 286,120C292,124 291,135 286,142C279,152 268,160 257,163C243,164 230,161 218,152C208,146 196,150 183,147C176,140 173,126 173,112Z',
 'M260,163C278,179 306,182 335,184C344,184 342,175 346,175C350,176 353,188 352,198C349,216 334,233 314,243C296,252 274,257 259,257C240,257 224,232 214,216C208,206 206,202 211,193C217,182 220,175 228,167C236,159 250,156 260,163Z']
BATANG='M196,209C197,203 184,201 176,209C162,223 149,262 149,290C149,314 166,326 186,333C212,343 238,351 248,370C257,389 249,412 238,429C229,443 217,456 210,463L218,463C230,454 243,440 251,426C262,408 265,386 260,367C251,339 224,326 200,317C182,310 172,300 172,283C172,254 188,226 196,209Z'
BIJI=[(186,152),(221.5,139.5),(217.3,165.2),(247.2,168.3),(192.5,180),(225.2,188.5)]
def lambang():
    im=Image.open('logo-asal.png').convert('RGB').crop((104,344,220,460)).resize((928,928),Image.LANCZOS)
    im=im.filter(ImageFilter.UnsharpMask(8,120,0)).point(lambda v:min(255,max(0,round((v-6)*255/(236-6)))))
    b=io.BytesIO();im.save(b,'PNG',optimize=True)
    return ('<defs><clipPath id="k"><circle cx="162" cy="402" r="57"/></clipPath><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#A8893A"/><stop offset=".3" stop-color="#E9CE78"/><stop offset=".65" stop-color="#C9A544"/><stop offset="1" stop-color="#8F7430"/></linearGradient></defs>'
     '<circle cx="162" cy="402" r="60.5" fill="#fff" stroke="url(#g)" stroke-width="3"/>'
     f'<image href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}" x="104" y="344" width="116" height="116" clip-path="url(#k)"/>')
def lencana_e(cx=162,cy=402,R=30.5):
    """Huruf e kaligrafi: lengkung tebal-nipis, palang condong, dalam bulatan emas."""
    a0,a1=10,322;L=[];M=[]
    for i in range(241):
        f=i/240;a=math.radians(a1*f)
        w=(7+8.5*math.sin(math.pi*min(1,f*1.02))**1.5)*(1 if f<.8 else 1-.62*((f-.8)/.2)**1.6)
        ux,uy=math.cos(a),-math.sin(a)
        L.append((cx+ux*(R+w/2),cy+uy*(R+w/2)));M.append((cx+ux*(R-w/2),cy+uy*(R-w/2)))
    c=lambda P:'L'.join(f'{x:.2f},{y:.2f}' for x,y in P)
    e=f'M{c(L)}A1.4,1.4 0 0 0 {M[-1][0]:.2f},{M[-1][1]:.2f}L{c(M[::-1])}Z'
    th=math.radians(a0);d=(math.cos(th),-math.sin(th));n=(-d[1],d[0]);h=3.3
    q=lambda s,k:(cx+d[0]*s+n[0]*k,cy+d[1]*s+n[1]*k)
    bar=f'M{c([q(-R+1,-h+5.3),q(R+2.9,-h+5.3),q(R+2.9,h+5.3),q(-R+1,h+5.3)])}Z'
    return ('<defs><linearGradient id="t" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#2B6E87"/><stop offset="1" stop-color="#143D4E"/></linearGradient><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#A8893A"/><stop offset=".3" stop-color="#E9CE78"/><stop offset=".65" stop-color="#C9A544"/><stop offset="1" stop-color="#8F7430"/></linearGradient></defs>'
     f'<circle cx="{cx}" cy="{cy}" r="60.5" fill="#fff" stroke="url(#g)" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="55" fill="url(#t)"/>'
     f'<g fill="#fff"><path d="{e}"/><path d="{bar}"/></g>')
def buat(nama,upm=True,ejarr=False,bg=None):
    t1,t2,st=('#FFFFFF','#C3CDD2','#AEB6BA') if bg else ('#1F5166','#6E7478','#8F9496')
    o='<defs><linearGradient id="p" gradientUnits="userSpaceOnUse" x1="60" y1="100" x2="330" y2="257"><stop stop-color="#D9544B"/><stop offset="1" stop-color="#B8342F"/></linearGradient></defs>'
    o+=f'<path fill="{st}" d="{BATANG}"/>'+''.join(f'<path fill="url(#p)" d="{d}"/>' for d in KEL)
    o+=''.join(f'<ellipse cx="{x}" cy="{y}" rx="12.6" ry="10" fill="#17151A"/>' for x,y in BIJI)
    o+=f'<path fill="{t1}" d="{teks(B,"JABATAN ANESTESIOLOGI DAN RAWATAN RAPI",215,289,20,556)}"/>'
    o+=f'<path fill="{t2}" d="{teks(S,"HOSPITAL PENGAJAR UPM",239,328,18.5,520)}"/>'
    if ejarr:o+=f'<path fill="{t1}" d="{teks(B,"e-JARR",384,238,54,236)}"/><path fill="{"#F0766C" if bg else "#C0392F"}" d="{teks(S,"HSAAS",640,238,32,131)}"/>'
    if upm:o+=lencana_e() if upm=='e' else lambang()
    r=f'<rect x="30" y="75" width="768" height="415" fill="{bg}"/>' if bg else ''
    open(f'../logo/{nama}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="30 75 768 415" role="img" aria-label="Jabatan Anestesiologi dan Rawatan Rapi, Hospital Pengajar UPM">{r}{o}</svg>')
buat('kemas-asal');buat('kemas-asal-tanpa-lambang',upm=False)
buat('kemas-ejarr',ejarr=True);buat('kemas-ejarr-latar-gelap',ejarr=True,bg='#12303D')
buat('kemas-ejarr-e',upm='e',ejarr=True);buat('kemas-ejarr-e-latar-gelap',upm='e',ejarr=True,bg='#12303D')
