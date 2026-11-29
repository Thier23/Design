# Bande son originale (synthèse, sans échantillon externe) — 120 BPM, 24 s, calée sur index.html
import numpy as np, wave
SR=48000; DUR=24.0; N=int(SR*DUR); rng=np.random.default_rng(3)
L=np.zeros(N); Rr=np.zeros(N)
T_SLAM,T_SPLIT,T_A=2.0,4.0,5.0; NA,NS=6,5; T_SB=T_A+NA; T_S=T_SB+.5; T_G=T_S+NS; T_C=T_G+2.5
def add(s,t,g=1.,pan=0.):
    i=int(t*SR); s=s[:max(0,N-i)]; l,r=np.sqrt((1-pan)/2),np.sqrt((1+pan)/2); L[i:i+len(s)]+=s*g*l; Rr[i:i+len(s)]+=s*g*r
tt=lambda d:np.arange(int(d*SR))/SR
def filt(x,lo=None,hi=None):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); G=np.ones_like(f)
    if lo: G/=np.sqrt(1+(lo/np.maximum(f,1))**4)
    if hi: G/=np.sqrt(1+(f/hi)**4)
    return np.fft.irfft(X*G,len(x))
def kick(d=.5):
    x=tt(d); f=45+140*np.exp(-x*30); p=2*np.pi*np.cumsum(f)/SR; return np.sin(p)*np.exp(-x*6)+.3*np.tanh(3*np.sin(p))*np.exp(-x*25)
def clap():
    x=tt(.3); n=filt(rng.standard_normal(len(x)),1000,6000); e=sum(np.exp(-np.maximum(0,x-d)*30)*(x>=d) for d in (0,.01,.022)); return n*e*.6
def hat(o=False):
    x=tt(.18 if o else .05); return filt(rng.standard_normal(len(x)),7000)*np.exp(-x*(18 if o else 80))
def impact(d=2.5,g=1.):
    x=tt(d); f=30+90*np.exp(-x*7); boom=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*1.8)
    crack=filt(rng.standard_normal(len(x)),200,5000)*np.exp(-x*9)*.7; return (boom+crack)*g
def whoosh(d=.4,f0=300,f1=4000):
    x=tt(d); n=rng.standard_normal(len(x)); out=np.zeros(len(x)); K=20; ed=np.linspace(0,len(x),K+1).astype(int)
    for k in range(K):
        c=f0*(f1/f0)**(k/K); out[ed[k]:ed[k+1]]=filt(n,c*.5,c*1.8)[ed[k]:ed[k+1]]
    return out*np.sin(np.pi*np.clip(x/d,0,1))**2*1.6
def riser(d):
    x=tt(d); f=150*(10**(x/d)); s=np.sin(2*np.pi*np.cumsum(f)/SR)*.25; n=filt(rng.standard_normal(len(x)),1200,10000)*.35; return (s+n)*(x/d)**2.4
def rev_swell(d):
    return riser(d)[::-1][::-1]
def glitch(d=.2):
    x=tt(d); s=np.sign(np.sin(2*np.pi*(800+600*np.sin(x*90))*x))*.4; return s*(np.sin(x*2*np.pi*40)>0)*np.exp(-x*6)
def tick(f=1800):
    x=tt(.06); return np.sin(2*np.pi*f*x)*np.exp(-x*70)
def bell(f=1318,d=1.8):
    x=tt(d); return sum(a*np.sin(2*np.pi*f*m*x)*np.exp(-x*k) for a,m,k in [(1,1,2.5),(.5,2.76,5),(.25,5.4,8)])*.3
def saw(f,d,a=.01,r=.2,h=8):
    x=tt(d); s=sum(np.sin(2*np.pi*f*k*x)/k for k in range(1,h)); return s*np.clip(np.minimum(x/a,(d-x)/r),0,1)
NOTE=lambda m:440*2**((m-69)/12)
# ---- intro : drone + logo
add(filt(saw(NOTE(33),2.0,a=.8,r=.3),hi=300)*.25,0)
add(riser(.42),0,.5); add(impact(2.2),.42,.9); add(bell(1318,2),.45,.35); add(bell(1976,1.5),.9,.18,.3)
add(glitch(.18),1.45,.5); add(whoosh(.35,2000,300),1.8,.3)
# ---- mots qui claquent
for i,t in enumerate([T_SLAM,T_SLAM+.5,T_SLAM+1,T_SLAM+1.5]):
    add(impact(1.0,.7+.1*i),t,.8); add(kick(),t,.9); add(clap(),t,.35)
add(riser(.5),T_SPLIT-.5,.6)
# ---- Apple & Samsung
add(whoosh(.35,300,3000),T_SPLIT,.45,-.6); add(whoosh(.35,300,3000),T_SPLIT+.05,.45,.6); add(tick(1200),T_SPLIT+.32,.4)
add(riser(.6),T_A-.6,.5); add(impact(2.6,1.1),T_A,1.0)
# ---- beat principal
prog=[45,45,41,43]  # A F G (basses)
t=T_A
while t<T_C-1e-6:
    b=int(round((t-T_A)/.5))
    if not (T_SB<=t<T_S) and not (T_G+1.0<=t<T_G+1.5):
        add(kick(),t,.85)
        if b%2==1: add(clap(),t,.4,-.1)
        for q in (0,.125,.25,.375): add(hat(q==.25),t+q,.12 if q!=.25 else .1,.3)
        root=NOTE(prog[(b//4)%4]-12); add(filt(saw(root,.22,a=.005,r=.1,h=5),hi=500)*.35,t+.25)
    t+=.5
for i in range(NA+NS):  # whip de chaque produit
    a=T_A+i if i<NA else T_S+(i-NA)
    if i not in (0,NA): add(whoosh(.3,400,5000),a-.12,.5,.7 if i%2 else -.7)
    add(bell(2637,.6),a+.3,.08)  # reflet sur le produit
# rupture Samsung
add(whoosh(.3,5000,300),T_SB-.1,.5); add(impact(1.6,1.1),T_SB,1.0); add(glitch(.15),T_SB+.02,.4); add(riser(.4),T_SB+.1,.4)
add(impact(1.2),T_S,.6)
# mosaïque : tics en croches puis titre
for i in range(12): add(tick(900+120*(i%6)),T_G+i*.125,.35,(i%3-1)*.5)
add(riser(1.0),T_G+.5,.5); add(impact(1.6,1.1),T_G+1.5,.95); add(glitch(.15),T_G+1.5,.35)
for i in range(8): add(clap()*.6,T_G+1.5+.75+i*.0625,.12+.03*i)  # roulement
add(riser(.5),T_C-.5,.6)
# ---- CTA
add(impact(3.5,1.2),T_C,1.0); add(bell(1318,3),T_C+.05,.35); add(bell(1976,2.5),T_C+.7,.25,-.3)
for m in [57,61,64,69]: add(filt(saw(NOTE(m),DUR-T_C,a=.6,r=1.5,h=6),hi=1800)*.05,T_C,pan=(m%3-1)*.4)
t=T_C+.5
while t<DUR-1.2:
    add(kick(),t,.55); add(hat(),t+.25,.08); t+=1.0
add(tick(1500),T_C+.75,.3)
# ---- master
ir=tt(1.5); irn=rng.standard_normal(len(ir))*np.exp(-ir*4); irn[0]=0; irn/=np.sqrt((irn**2).sum())
def conv(x): n=len(x)+len(irn); return np.fft.irfft(np.fft.rfft(x,n)*np.fft.rfft(irn,n),n)[:len(x)]
L=L+.2*conv(L); Rr=Rr+.2*conv(Rr)
fade=np.ones(N); k=int(.8*SR); fade[-k:]=np.linspace(1,0,k)**2
st=np.stack([L*fade,Rr*fade],1); st=np.tanh(st*1.3)/1.3; st/=np.abs(st).max()/.89
with wave.open('audio_brut.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes())
print('ok')
