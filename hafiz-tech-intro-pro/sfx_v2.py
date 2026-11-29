# Bande son originale (synthèse, sans échantillon externe) — 120 BPM, 24 s, calée sur index.html
import numpy as np, wave
SR=48000; DUR=41.0; N=int(SR*DUR); rng=np.random.default_rng(3)
L=np.zeros(N); Rr=np.zeros(N)
T_SLAM,T_SPLIT,T_LIFE,T_A=4.0,6.0,7.0,9.0; NA,NS=6,5; SEG=1.5; T_SB=T_A+NA*SEG; T_S=T_SB+.5; T_R=T_S+NS*SEG; T_T=T_R+4.0; T_G=T_T+4.5; T_C=T_G+1.5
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

def zap(d=.6):
    x=tt(d); f=900+700*np.sin(x*60)+400*rng.standard_normal(len(x))*.2
    s=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.25+filt(rng.standard_normal(len(x)),2000,9000)*.3
    return s*(np.sin(np.pi*np.clip(x/d,0,1)))*(0.6+0.4*np.sin(x*2*np.pi*30))
def screw(d=.25):
    x=tt(d); return filt(rng.standard_normal(len(x)),2500,8000)*(0.5+0.5*np.sin(x*2*np.pi*38))*np.exp(-x*6)*.6
# ---- INTRO LOGO (0-4 s) : drone sombre, verrouillage du H, lettres, câble électrique, reflet
add(filt(saw(NOTE(33),4.2,a=1.0,r=.5),hi=260)*.3,0); add(filt(saw(NOTE(40),4.0,a=1.5,r=.5),hi=400)*.12,0)
add(riser(.5),0,.35); add(whoosh(.55,200,2500),.45,.5,-.5); add(whoosh(.55,200,2500),.47,.5,.5)
add(impact(3.0,1.2),1.0,1.0); add(bell(1318,2.5),1.02,.35); add(bell(659,3),1.02,.2)
for j in range(9): add(tick(1100+90*j),1.15+j*.07,.28,(j/8-.5))
add(zap(.62),1.85,.35,.4); add(tick(2400),2.45,.4); add(bell(2637,1.5),2.5,.3,.2); add(bell(1976,2),2.55,.2,-.2)
add(riser(.5),3.5,.5)
# ---- mots qui claquent
for i,t in enumerate([T_SLAM,T_SLAM+.5,T_SLAM+1,T_SLAM+1.5]):
    add(impact(1.0,.7+.1*i),t,.8); add(kick(),t,.9); add(clap(),t,.35)
add(riser(.5),T_SPLIT-.5,.6)
add(whoosh(.35,300,3000),T_SPLIT,.45,-.6); add(whoosh(.35,300,3000),T_SPLIT+.05,.45,.6); add(tick(1200),T_SPLIT+.32,.4)
add(riser(.6),T_LIFE-.6,.5); add(impact(2.6,1.1),T_LIFE,1.0); add(whoosh(.4,300,3000),T_LIFE+.15,.35,.6)
# ---- beat principal (lifestyle -> mosaïque)
prog=[45,45,41,43]
t=T_LIFE
while t<T_C-1e-6:
    b=int(round((t-T_LIFE)/.5))
    if not (T_SB<=t<T_S) and not (T_G+.5<=t<T_G+1.0):
        soft = T_T<=t<T_G
        add(kick(),t,.85 if not soft else .6)
        if b%2==1: add(clap(),t,.4 if not soft else .25,-.1)
        for q in (0,.125,.25,.375):
            if soft and q in (.125,.375): continue
            add(hat(q==.25),t+q,.12 if q!=.25 else .1,.3)
        root=NOTE(prog[(b//4)%4]-12); add(filt(saw(root,.22,a=.005,r=.1,h=5),hi=500)*.35,t+.25)
    t+=.5
for m in [57,61,64]: add(filt(saw(NOTE(m),T_G-T_T,a=.8,r=.8,h=6),hi=1600)*.04,T_T,pan=(m%3-1)*.4)   # nappe chaleureuse (confiance)
for i in range(NA+NS):
    a=T_A+i*SEG if i<NA else T_S+(i-NA)*SEG
    add(tick(2300),a,.45); add(tick(3100),a+.03,.25)          # sélection dans le dock
    add(whoosh(.36,300,4500),a+.05,.5,.6 if i%2 else -.6)       # le produit jaillit
    add(whoosh(.25,3500,400),a+SEG-.22,.25)                      # retour au dock
    fxk=['cols','split','lid','watch','spin','airpods','cols','flip','flip','spin','pop'][i]
    if fxk=='cols':
        for j in range(4 if i==0 else 3): add(tick(1400+200*j),a+.12+j*.13,.3,(j-1.5)/2)
    elif fxk=='split': add(whoosh(.3,500,4000),a+.12,.3,-.7); add(whoosh(.3,500,4000),a+.25,.3,.7); add(tick(1800),a+.5,.35)
    elif fxk=='lid': add(whoosh(.5,200,1800),a+.35,.35); add(tick(900),a+.88,.35)
    elif fxk=='watch': add(whoosh(.35,300,3000),a+.25,.3); add(bell(1976,1.0),a+.6,.25); add(bell(2637,.8),a+.62,.15)
    elif fxk=='spin': add(whoosh(.5,300,3500),a+.2,.35)
    elif fxk=='flip': add(whoosh(.45,4000,400),a+.25,.35); add(tick(1500),a+.72,.3)
    elif fxk=='pop': add(tick(1700),a+.3,.35); add(tick(2200),a+.42,.25)
    elif fxk=='airpods': add(tick(1300),a+.45,.4); add(tick(900),a+.5,.25); add(whoosh(.4,300,3000),a+.7,.35); add(bell(2637,.8),a+1.02,.15)
    add(bell(2637,.6),a+.3,.08)
add(whoosh(.3,5000,300),T_SB-.1,.5); add(impact(1.6,1.1),T_SB,1.0); add(glitch(.15),T_SB+.02,.4); add(riser(.4),T_SB+.1,.4)
add(impact(1.2),T_S,.6)
# ---- réparation : coupes, vissages, pastilles
add(whoosh(.35,4000,300),T_R-.15,.4); add(impact(1.4),T_R,.7)
for c in (T_R+1.25,T_R+2.5): add(whoosh(.25,600,5000),c-.05,.35); add(tick(1600),c,.3)
for j in range(4): add(tick(1300+150*j),T_R+1.0+j*.5,.35); add(screw(),T_R+1.0+j*.5+.05,.25)
add(whoosh(.3,4000,300),T_T-.2,.4)
# ---- confiance
add(bell(1046,2.2),T_T+.05,.25); add(bell(1568,2),T_T+.2,.15,.3)
for j in range(4): add(tick(1000+120*j),T_T+1.0+j*.5,.3,(j-1.5)/3)
add(riser(.4),T_G-.4,.4)
# ---- mosaïque
for i in range(12): add(tick(900+120*(i%6)),T_G+i*.075,.35,(i%3-1)*.5)
add(impact(1.6,1.1),T_G+1.0,.95); add(glitch(.15),T_G+1.0,.35); add(riser(.5),T_C-.5,.5)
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
