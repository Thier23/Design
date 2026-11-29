# Bande son originale du spot (20 s, 120 BPM) — synthèse pure
import numpy as np, wave
SR=48000; DUR=20.0; N=int(SR*DUR); rng=np.random.default_rng(5); L=np.zeros(N); R=np.zeros(N); W=np.zeros(N)
tt=lambda d:np.arange(int(d*SR))/SR; NOTE=lambda m:440*2**((m-69)/12)
def add(s,t,g=1.,pan=0.,wet=0.):
    i=int(t*SR); s=s[:max(0,N-i)]; l,r=np.sqrt((1-pan)/2),np.sqrt((1+pan)/2); L[i:i+len(s)]+=s*g*l; R[i:i+len(s)]+=s*g*r; W[i:i+len(s)]+=s*g*wet
def filt(x,lo=None,hi=None):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); G=np.ones_like(f)
    if lo: G/=np.sqrt(1+(lo/np.maximum(f,1))**4)
    if hi: G/=np.sqrt(1+(f/hi)**4)
    return np.fft.irfft(X*G,len(x))
def pad(fs,d): x=tt(d); s=sum(np.sin(2*np.pi*f*2**(dt/12)*k*x)/k for f in fs for dt in (-.08,0,.08) for k in range(1,6)); return filt(s,120,1800)/(len(fs)*3)*np.clip(np.minimum(x/.4,(d-x)/.4),0,1)
def pluck(f,d=.5): x=tt(d); return sum(np.sin(2*np.pi*f*k*x)*np.exp(-x*(3+2.2*k))/k for k in range(1,8))*.5
def kick(): x=tt(.4); return np.sin(2*np.pi*np.cumsum(48+100*np.exp(-x*32))/SR)*np.exp(-x*7)
def clap(): x=tt(.3); return filt(rng.standard_normal(len(x)),900,7000)*sum(np.exp(-np.maximum(0,x-d)*28)*(x>=d) for d in (0,.012,.025))*.35
def hat(): x=tt(.06); return filt(rng.standard_normal(len(x)),6000)*np.exp(-x*60)*.25
def bass(f,d=.22): x=tt(d); return np.tanh(1.5*np.sin(2*np.pi*f*x))*np.clip(np.minimum(x/.01,(d-x)/.06),0,1)
def whoosh(d,f0,f1):
    x=tt(d); n=rng.standard_normal(len(x)); o=np.zeros(len(x)); K=14; e=np.linspace(0,len(x),K+1).astype(int)
    for k in range(K): c=f0*(f1/f0)**(k/K); o[e[k]:e[k+1]]=filt(n,c*.5,c*1.8)[e[k]:e[k+1]]
    return o*np.sin(np.pi*np.clip(x/d,0,1))**2
def impact(d=2.): x=tt(d); return np.sin(2*np.pi*np.cumsum(32+70*np.exp(-x*7))/SR)*np.exp(-x*2.2)+filt(rng.standard_normal(len(x)),150,3000)*np.exp(-x*12)*.4
def riser(d): x=tt(d); return filt(rng.standard_normal(len(x)),800,9000)*(x/d)**2.2*.35
def pop(f): x=tt(.15); return np.sin(2*np.pi*f*x*(1+.6*np.exp(-x*35)))*np.exp(-x*22)*.6
def bell(f,d=1.5): x=tt(d); return sum(a*np.sin(2*np.pi*f*m*x)*np.exp(-x*k) for a,m,k in [(1,1,2.5),(.5,2.76,5),(.25,5.4,8)])*.25
CH=[[54,57,61],[50,54,57],[57,61,64],[52,56,59]]; RT=[42,38,45,40]
for b in range(10): add(pad([NOTE(m) for m in CH[b%4]],2.2),b*2,.4 if b>=1 else .25,wet=.5)
t=.0
while t<DUR-.6:
    st=int(round(t/.125))%16; c=CH[int(t//2)%4]
    if st%2==0 or t>=3: add(pluck(NOTE(c[[0,1,2,1][st%4]]+24)),t,.12,(st%2-.5)*.6,.4)
    t+=.125
t=3.0
while t<DUR-.8:
    b=int(round((t-3)/.5)); r=NOTE(RT[int(t//2)%4])
    if not (14.5<=t<15.0): add(kick(),t,.9); add(hat(),t+.25,1,.3); add(bass(r),t+.25,.35)
    if b%2==1: add(clap(),t,1,wet=.3)
    t+=.5
# logo : formes qui rebondissent, verrouillage, texte, câble
for i in range(3): add(pop(500+i*180),.5+i*.12,.5)
add(whoosh(.35,300,3000),.75,.3); add(impact(1.5),1.05,.5,wet=.3); add(bell(1318),1.07,.3,wet=.5)
add(whoosh(.5,800,5000),1.35,.2); add(pop(1500),2.2,.3); add(bell(2637,1.),2.25,.2,wet=.5); add(riser(.5),2.5,.5); add(whoosh(.45,200,3000),2.55,.4)
# scènes
for s in (3,6,9,12,15): add(impact(1.8),s,.7,wet=.3); add(whoosh(.35,4000,300),s-.3,.35)
add(riser(1.1),4.85,.7); add(whoosh(.9,200,6000),5.05,.4)                  # plongée dans la caméra
add(whoosh(.6,300,2000),6.9,.35); add(pop(900),7.6,.4); add(whoosh(.5,2000,300),8.2,.3)   # pliage
for j in range(3): add(whoosh(.25,500,4000),9.2+j*.15,.25,(j-1)*.6)        # éventail
add(whoosh(.3,300,4000),12.35,.3); add(whoosh(.3,300,4000),12.55,.3); add(impact(1.),12.5,.4); add(impact(1.),13.0,.4)
add(riser(.5),14.5,.5); add(bell(1318,3),15.05,.3,wet=.5); add(pop(1200),16.2,.35)
for m in [57,61,64,69]: add(pad([NOTE(m)],3.5),DUR-3.6,.25,wet=.6)
ir=tt(2.2); h=rng.standard_normal(len(ir))*np.exp(-ir*3); h[0]=0; h/=np.sqrt((h**2).sum())
def conv(x): n=len(x)+len(h); return np.fft.irfft(np.fft.rfft(x,n)*np.fft.rfft(h,n),n)[:len(x)]
rv=conv(W)*.5; L+=rv; R+=rv; f=np.ones(N); k=int(1.2*SR); f[-k:]=np.linspace(1,0,k)**1.5
st=np.stack([L*f,R*f],1); st=np.tanh(st*1.1)/1.1; st/=np.abs(st).max()/.89
with wave.open('spot_audio.wav','wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes())
print('ok')
