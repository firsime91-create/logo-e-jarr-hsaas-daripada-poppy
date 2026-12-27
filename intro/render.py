"""Intro e-JARR HSAAS, 8 s 4K 60fps, bahasa visual sama dengan intro e-RHU.
render.py T...      -> bingkai semakan;  render.py --bahagian i n -> segmen video"""
import cv2,numpy as np,sys,subprocess,glob
cv2.setNumThreads(1)
W,H,FPS,D=3840,2160,60,8.0;N=int(FPS*D);K=2.9
x0,x1,y0,y1=880,2960,460,1660;CX,CY=1920.,1060.;LY=1060
sv=lambda x,y:(1920+(x-388)*K,1060+(y-283)*K)
def load(k):
    a=cv2.imread(f'lapisan/{k}.png',-1)[y0:y1,x0:x1].astype(np.float32)/255;a[...,:3]*=a[...,3:];return a
stem=load('batang');PET=[load(f'kelopak{i}') for i in range(3)];SEED=[load(f'biji{i}') for i in range(6)]
LET=[load(f'huruf{i:02d}') for i in range(len(glob.glob('lapisan/huruf*.png')))];TAG=load('jabatan')
yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32)
ss=lambda a,b,t:(lambda u:u*u*(3-2*u))(np.clip((t-a)/(b-a),0,1))
eo=lambda a,b,t:1-(1-np.clip((t-a)/(b-a),0,1))**3
def back(a,b,t,s=1.25):
    u=np.clip((t-a)/(b-a),0,1)-1;return 1+(s+1)*u**3+s*u**2
SX=sv(213.5,0)[0];FX,FY=sv(210,165);T0=.99;T1=5.5
pts=np.array([(-50,0),(700,0),(722,-13),(745,16),(775,-53),(800,46),(826,0),(SX-110,0),(SX-92,-26),(SX-62,40),(SX-22,-150),(SX+18,128),(SX+56,0),(3900,0)],np.float64);pts[:,1]+=LY
Y2,X2=np.mgrid[0:H//4,0:W//4].astype(np.float32);X2=X2*4+2;Y2=Y2*4+2;R=np.hypot((X2-CX)/1.6,Y2-1060)
def bg(glow):
    v=np.exp(-(R/820)**2);w=np.exp(-(R/2300)**2)
    c=np.stack([.075+0*v,.045+0*v,.004+0*v],-1)*w[...,None];c+=np.array([.205,.185,.004],np.float32)*(v*glow)[...,None];return c.astype(np.float32)
TEAL=np.array([.86,.92,.25],np.float32)
beat=lambda t:sum(np.exp(-((t-b)/.10)**2) if t<b else np.exp(-(t-b)/.28) for b in(T0,T1))
sdist=np.where(yy<LY,(LY-yy)/(84*K),(yy-LY)/(183*K))
def warp(L,sc,rot,cx,cy):
    M=cv2.getRotationMatrix2D((float(cx-x0),float(cy-y0)),float(rot),float(max(sc,1e-3)));return np.clip(cv2.warpAffine(L,M,(L.shape[1],L.shape[0]),flags=cv2.INTER_LINEAR),0,1)
def frame(i):
    t=i/FPS;b=beat(t)
    head=-20+3920*(lambda u:u+.06*np.sin(2*np.pi*u))(np.clip((t-.3)/2.2,0,1))
    small=bg(.62*ss(0,.8,t)+.38*ss(1.0,2.8,t)+.12*b)
    la=1-ss(2.1,2.8,t);line=None;A,B=LY-180,LY+180
    if t>.3 and la>0:
        k=pts[pts[:,0]<head];hy=np.interp(head,pts[:,0],pts[:,1]);k=np.vstack([k,[head,hy]])
        msk=np.zeros((H,W),np.uint8);cv2.polylines(msk,[np.round(k*16).astype(np.int32)],False,255,8,cv2.LINE_AA,4)
        fade=np.clip(1-(head-np.arange(W))/2600,.12,1)**1.6;line=msk[A:B].astype(np.float32)/255*fade*la
        full=np.zeros((H,W),np.float32);full[A:B]=line;g=cv2.resize(full,(W//4,H//4),interpolation=cv2.INTER_AREA)
        g=cv2.GaussianBlur(g,(0,0),3)*.9+cv2.GaussianBlur(g,(0,0),12)*1.5
        d2=(X2-head)**2+(Y2-hy)**2;hd=np.exp(-d2/(2*34**2))*.8+np.exp(-d2/(2*110**2))*.22
        small+=(g+hd*la)[...,None]*TEAL*.55
    logo=np.zeros((y1-y0,x1-x0,4),np.float32)
    def put(s,a=1.):
        nonlocal logo
        s=s*(a[...,None] if isinstance(a,np.ndarray) else a);logo=logo*(1-s[...,3:])+s
    if t>T0:
        g=ss(T0,2.0,t)*1.1;put(stem,np.clip((g-sdist)/.08,0,1))
        for j,o in enumerate((0,1,2)):
            s=1.55+.2*j
            if t>s:put(warp(PET[o],back(s,s+.95,t),(1-eo(s,s+1.05,t))*(55,-10,-60)[o],FX,FY),float(ss(s,s+.2,t)))
        for j,L in enumerate(SEED):
            s=2.2+.07*j
            if t>s:
                m=np.argwhere(L[...,3]>.5).mean(0);put(warp(L,back(s,s+.42,t,2.2),0,m[1]+x0,m[0]+y0))
        s=2.6
        if t>s:  # e seperti ditulis: sapuan condong dari kiri
            ex=np.argwhere(LET[0][...,3]>.1)[:,1];l,r=ex.min()+x0,ex.max()+x0
            put(LET[0],np.clip(((l-90)+(r-l+260)*ss(s,s+.55,t)-(xx-(1400-yy)*-.35))/50,0,1))
        for j,L in enumerate(LET[1:]):
            s=2.9+j*.065;al=ss(s,s+.5,t)
            if al>0:
                dy=(1-eo(s,s+.75,t))*70
                put(cv2.warpAffine(L,np.float32([[1,0,0],[0,1,dy]]),(L.shape[1],L.shape[0])) if dy>.01 else L,float(al))
        al=ss(3.75,4.4,t)
        if al>0:
            dy=(1-eo(3.75,4.6,t))*40;put(cv2.warpAffine(TAG,np.float32([[1,0,0],[0,1,dy]]),(TAG.shape[1],TAG.shape[0])) if dy>.01 else TAG,float(al))
        if 4.4<t<5.8:
            c=760+2700*ss(4.45,5.75,t);sw=np.exp(-((xx+(yy-1060)*.45-c)/95)**2)*.36
            tl=logo[...,:3];logo[...,:3]=tl+(logo[...,3:]-tl)*sw[...,None]
        sc=(.96+.04*eo(T0,3.2,t))*(1+.02*np.clip((t-1.4)/6.6,0,1))*(1+.010*b)
        M=np.float32([[sc,0,(CX-x0)*(1-sc)],[0,sc,(CY-y0)*(1-sc)]])
        logo=np.clip(cv2.warpAffine(logo,M,(logo.shape[1],logo.shape[0]),flags=cv2.INTER_CUBIC),0,1)
        a=np.zeros((H//4,W//4),np.float32);aa=cv2.resize(logo[...,3],((x1-x0)//4,(y1-y0)//4),interpolation=cv2.INTER_AREA)
        a[y0//4:y0//4+aa.shape[0],x0//4:x0//4+aa.shape[1]]=aa
        sh=cv2.GaussianBlur(np.roll(a,7,0),(0,0),9);gl=cv2.GaussianBlur(a,(0,0),45)
        small=small+gl[...,None]*np.array([.16,.15,.01],np.float32)*(.8+.6*b);small*=(1-.38*sh)[...,None]
    im=cv2.resize(small,(W,H),interpolation=cv2.INTER_CUBIC)
    if line is not None:l=line[...,None];im[A:B]=im[A:B]*(1-l)+np.array([.97,1,.80],np.float32)*l
    if t>T0:im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-logo[...,3:])+logo[...,:3]
    im*=ss(0,.5,t)*(1-ss(7.25,7.95,t));rng=np.random.default_rng(i)
    n=rng.random((H,W),np.float32)+rng.random((H,W),np.float32)-1
    return np.clip(im*255+n[...,None]*1.6+.5,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='--bahagian':
        i,n=map(int,sys.argv[2:]);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -threads 1 -preset fast -crf 17 -aq-mode 3 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv seg{i}.mp4'.split(),stdin=subprocess.PIPE)
        for f in range(N*i//n,N*(i+1)//n):p.stdin.write(frame(f).tobytes())
        p.stdin.close();print(i,p.wait())
    else:
        F=[cv2.resize(frame(int(float(s)*FPS)),(960,540),interpolation=cv2.INTER_AREA) for s in sys.argv[1:]]
        cv2.imwrite('semak.png',np.vstack([np.hstack(F[k:k+3]) for k in range(0,len(F),3)]))
