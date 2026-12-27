import re,base64,io,numpy as np
from PIL import Image,ImageDraw
src=open('gen.py').read();exec(src[:src.index('def flower')]);R=F(400)
im=Image.open('poppy.png').convert('RGB').crop((420,8,880,700));im=im.resize((im.width*2,im.height*2),Image.LANCZOS)
a=np.asarray(im).astype(float);al=np.clip((a.max(2)-a.min(2)-30)/80,0,1);al=np.maximum(al,np.clip((205-a.max(2))/50,0,1))
# interior highlights: anything not reachable from the outside is opaque
mk=Image.fromarray(((al<.5)*255).astype('uint8')).copy();ImageDraw.floodfill(mk,(0,0),128)
al[np.asarray(mk)==255]=1
from PIL import ImageFilter
core=Image.fromarray(((al>=.5)*255).astype('uint8')).copy().filter(ImageFilter.MinFilter(5));al[np.asarray(core)==255]=1
al3=al[...,None];rgb=np.where(al3>0,(a-250*(1-al3))/np.maximum(al3,.02),0).clip(0,255)
cut=Image.fromarray(np.dstack([rgb,al*255]).astype('uint8'),'RGBA')
b=io.BytesIO();cut.save(b,'PNG',optimize=True);U='data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
img=lambda x,y,k:f'<image href="{U}" x="{x}" y="{y}" width="{460*k}" height="{692*k}"/>'
def cutlight():
    global U
    r=rgb.copy();g=(r[...,1]>r[...,0])[...,None];g[:560]=False
    r=np.where(g,255*(r/255)**.68,r);b=io.BytesIO();Image.fromarray(np.dstack([r,al*255]).astype('uint8'),'RGBA').save(b,'PNG',optimize=True);U='data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
def svg(w,h,body,bg=None,rx=0):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="e-JARR HSAAS"><title>e-JARR HSAAS</title>'+(f'<rect width="{w}" height="{h}" rx="{rx}" fill="{bg}"/>' if bg else '')+body+'</svg>'
def word(ink,sub,bg=None):
    y=655;s=.29;x0=60
    d,x=run(R,'e-',x0,y,s,14)
    st=x+24        # stem left edge; in crop the stem spans 218..242 at mid height
    ix=st-218
    d2,xe=run(R,'ARR',st+24+22,y,s,[18,24]);ax=st+46
    s2=.118;_,e0=run(R,'HSAAS',0,0,s2,0);g=(xe-ax-6-e0)/4
    d3,_=run(R,'HSAAS',ax+6,y+111,s2,g)
    return svg(round(xe+x0),830,f'<path fill="{ink}" d="{d}{d2}"/><path fill="{sub}" d="{d3}"/>'+img(ix,60,1.03),bg)
W=lambda n,t:open('../logo/'+n+'.svg','w').write(t)
W('ejarr-realistik-logo',word('#17404F','#5F6A6F'))
W('ejarr-realistik-ikon',svg(1024,1024,img(512-230*1.27,72,1.27),'#FFFFFF',220))
cutlight()
W('ejarr-realistik-latar-gelap',word('#FFFFFF','#C5D3D9','#102F3B'))
