"""Bunyi intro: pad lembut, bip monitor, degupan jantung, desir mekar, loceng huruf. Disintesis penuh."""
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000;D=8.0;N=int(SR*D);t=np.arange(N)/SR;rng=np.random.default_rng(3)
ss=lambda a,b:(lambda u:u*u*(3-2*u))(np.clip((t-a)/(b-a),0,1))
filt=lambda x,f,k:sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
mix=np.zeros((N,2));wet=np.zeros((N,2))
def add(x,s,g=1,pan=0,w=.4):
    i=int(s*SR);n=min(len(x),N-i);st=np.stack([x*np.sqrt((1-pan)/2),x*np.sqrt((1+pan)/2)],1)[:n]*g*1.414;mix[i:i+n]+=st;wet[i:i+n]+=st*w
# pad D major add9, terbuka bila bunga mekar
pad=np.zeros((N,2))
for f,g in((73.42,.5),(146.83,.5),(220,.35),(293.66,.25),(369.99,.2),(440,.12),(659.26,.07)):
    for ch in(0,1):
        for d in(-.12,.1):pad[:,ch]+=g*np.sin(2*np.pi*(f*(1+d*.01*(1 if ch else -1)))*t+rng.uniform(0,6.28))*(1 if f<200 else ss(1.0,3.0))
pad*=(ss(0,1.6)*(1-ss(6.6,7.95))*(.7+.3*ss(1,3)))[:,None]*.055;mix+=pad;wet+=pad*.5
def bip(f=880,d=.13):
    n=int(d*SR);u=np.arange(n)/SR;return np.sin(2*np.pi*f*u)*np.minimum(1,u/.004)*np.minimum(1,(d-u)/.03)
def degup():
    u=np.arange(int(.7*SR))/SR;k=lambda s,a:np.where(u>s,np.sin(2*np.pi*(46*(u-s)+4.2*(1-np.exp(-(u-s)*22))))*np.exp(-np.maximum(u-s,0)*11)*np.minimum(1,np.maximum(u-s,0)/.004),0)*a
    return k(0,1)+k(.21,.65)
def loceng(f,d=1.8):
    u=np.arange(int(d*SR))/SR;return sum(a*np.sin(2*np.pi*f*r*u)*np.exp(-u*k) for r,a,k in((1,1,3),(2.0,.35,5),(3.01,.15,8)))*np.minimum(1,u/.003)
add(bip(),.62,.07,-.45);add(bip(1108.7,.16),.99,.10,-.2)
add(degup(),.99,.55,0,.15);add(degup(),5.5,.42,0,.15)
nz=rng.standard_normal(N);des=filt(nz,(500,3800),'band')*np.exp(-((t-1.95)/.42)**2)*.055;add(des,0,1,-.15,.6)
low=filt(rng.standard_normal(N),220,'low')*np.exp(-((t-1.7)/.5)**2)*.25;add(low,0,1,0,.2)
for j in range(6):add(loceng([1174.7,1318.5,1480,1760,1975.5,2349.3][j],.5),2.2+.07*j,.018,-.3+.05*j,.8)
for f,s,g,p in((587.33,2.62,.075,-.3),(739.99,2.95,.05,-.1),(880,3.25,.05,.15),(1174.66,3.6,.06,.3),(293.66,3.6,.07,0)):add(loceng(f,3),s,g,p,.8)
sh=filt(rng.standard_normal(N),6000,'high')*np.exp(-((t-5.1)/.35)**2)*.012;add(sh,0,1,.3,.8)
L=int(2.2*SR);u=np.arange(L)/SR
for ch in(0,1):
    ir=filt(rng.standard_normal(L),(250,6000),'band')*np.exp(-u*3.2);ir/=np.sqrt((ir**2).sum());mix[:,ch]+=fftconvolve(wet[:,ch],ir)[:N]*.55
mix*=(1-ss(7.3,7.98))[:,None];mix/=np.abs(mix).max()/.8
wavfile.write('bunyi.wav',SR,(mix*32767).astype(np.int16))
for s in np.arange(0,8,1):print(s,round(float(20*np.log10(np.sqrt((mix[int(s*SR):int((s+1)*SR)]**2).mean())+1e-9)),1))
