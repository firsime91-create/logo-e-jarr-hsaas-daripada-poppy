import numpy as np,subprocess as sp
SR=48000;D=107.0;n=int(D*SR);seg=[(0,1.6),(42.0,2.3),(87.9,2.9)]
def load(f,ch):return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-ar',str(SR),'-ac',str(ch),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,ch).copy()
vo=load('vo.mp3',1)[:,0];v2=load('vo2.mp3',1)[:,0];q=lambda x:np.sqrt((x[np.abs(x)>.01]**2).mean());v2=v2*q(vo)/q(v2);z=int(52.0*SR);y=np.zeros(int(16.2*SR),np.float32);y[int(.35*SR):int(.35*SR)+len(v2)]=v2[:len(y)-int(.35*SR)];v3=load('vo3.mp3',1)[:,0];v3=v3*q(vo)/q(v3);w3=np.zeros(int(13.45*SR),np.float32);w3[int(.55*SR):int(.55*SR)+len(v3)]=v3[:len(w3)-int(.55*SR)];vo=np.concatenate([vo[:z],y,w3,vo[int(63.35*SR):]]);v=np.zeros(n,np.float32)
for i,(a,o) in enumerate(seg):
    b=seg[i+1][0] if i<2 else len(vo)/SR
    x=vo[int(a*SR):int(b*SR)].copy();f=int(.03*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);p=int((a+o)*SR);v[p:p+len(x)]+=x
tg=load('vo4.mp3',1)[:,0];tg=tg*q(vo)/q(tg);g=int(.04*SR);tg[:g]*=np.linspace(0,1,g);p=int(97.9*SR);v[p:p+len(tg)]+=tg
m=load('../p/music.mp3',2);h=480;r=100
env=np.abs(m).mean(1)[:len(m)//h*h].reshape(-1,h).mean(1);on=np.maximum(0,np.diff(env));A=45.;X0=len(m)/SR-D
best=max((np.corrcoef(on[int((A-8)*r):int((A+8)*r)],on[int((A-8)*r)+k:int((A+8)*r)+k])[0,1],k/r) for k in range(int((X0-2)*r),int(X0*r)))
X=int(best[1]*SR);a=int(A*SR);w=int(1.5*SR);t=np.linspace(0,1,w)[:,None]
M=np.concatenate([m[:a],m[a:a+w]*np.cos(t*np.pi/2)+m[a+X:a+X+w]*np.sin(t*np.pi/2),m[a+X+w:]]);print(best,len(M)/SR)
M=M[-n:];f=int(.8*SR);M[:f]*=np.linspace(0,1,f)[:,None];f=int(1.2*SR);M[-f:]*=np.linspace(1,0,f)[:,None]
act=np.convolve((np.convolve(np.abs(v[:n//h*h]).reshape(-1,h).max(1)>.02,np.ones(60),'same')>0).astype(float),np.hanning(50)/np.hanning(50).sum(),'same')
d=np.interp(np.arange(n)/h,np.arange(len(act)),act);rms=lambda x:np.sqrt((x**2).mean());vv=v[np.abs(v)>.01]
M*=rms(vv)*.5/rms(M);mg=M*(1-.66*d)[:,None]
u=np.arange(int(.7*SR))/SR;k=lambda s,g:np.where(u>s,np.sin(2*np.pi*(46*(u-s)+4.2*(1-np.exp(-(u-s)*22))))*np.exp(-np.maximum(u-s,0)*11)*np.minimum(1,np.maximum(u-s,0)/.004),0)*g
for s in(.2,97.1):p=int(s*SR);b=(k(0,1)+k(.21,.65))*rms(vv)*1.5;mg[p:p+len(b)]+=b[:,None]
o=v[:,None]+mg;o*=.8/max(.8,np.abs(o).max())
sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','mix.wav'],input=o.astype(np.float32).tobytes(),check=True)
print('suara-muzik dB',20*np.log10(rms(vv)/rms(mg[d>.9])))
C=[(.08,1.36,'Kenapa bunga popi?'),(2.72,7.3,'Kerana kisah manusia melawan kesakitan,\nbanyak bermula dengan pokok ini.'),(8.48,13.7,'Sejak zaman purba, getah popi digunakan\nuntuk melegakan sakit, dan membawa tidur.'),(14.72,19.2,'Dalam mitos Yunani, popi menjadi\nlambang Hypnos, dewa tidur.'),(19.83,26.4,'Pada awal abad kesembilan belas, ahli farmasi Jerman,\nFriedrich Sertürner, mengasingkan morfin daripada popi.'),(26.56,29.6,'Namanya diambil daripada Morpheus, dewa mimpi.'),(30.47,33.3,'Hari ini, morfin masih membantu pesakit.'),(33.4,37.4,'Di dewan bedah, di ICU, dan dalam rawatan kesakitan.'),(37.9,41.5,'Sebab itulah, popi begitu dekat\ndengan bidang anestesiologi.'),(42.24,46,'Dalam logo kita pula,\nsetiap bahagian ada ceritanya.'),(46.47,51.9,'Tiga kelopak merah. Anestesia, rawatan rapi,\ndan rawatan kesakitan.'),(52.43,56.9,'Enam biji hitam di tengahnya,\nmelambangkan kepelbagaian jawatan.'),(57.1,61.6,'Pegawai perubatan. Penolong pegawai perubatan.\nJururawat.'),(61.63,65.5,'PPK. JTP. Dan staf pentadbiran.'),(65.79,68.2,'Enam peranan, satu pasukan.'),(68.9,73.2,'Batangnya yang melengkung pula,\nseperti alat yang kita guna setiap hari.'),(73.4,77.9,'Tiub ventilator. ETT. Dan laringoskop.'),(78.4,81.5,'Alat yang menjaga nafas pesakit, setiap saat.'),(82.1,84.7,'Dan daripada pokok yang sama, tumbuh e-JARR.'),(84.94,87.6,'Tradisi lama, dalam nafas digital.'),(88.25,93.6,'Popi. Tidur yang tenang, sakit yang reda,\ndan jaga yang selamat.'),(95.1,100.7,'e-JARR. Safe Anesthesia, Critical Care, Connected.')]
off=lambda s:[o for a,o in seg if s>=a][-1];ts=lambda x:'00:%02d:%02d,%03d'%(x//60,x%60,int(x%1*1000))
open('Maksud-Poppy-e-JARR.srt','w').write('\n'.join(f'{i+1}\n{ts(a+off(a))} --> {ts(b+off(a))}\n{s}\n' for i,(a,b,s) in enumerate(C)))
