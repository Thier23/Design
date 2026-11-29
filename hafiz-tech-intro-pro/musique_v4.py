# Musique originale « ambiante & commerciale » (afro-pop / amapiano léger), synthèse pure — aucun échantillon externe.
# 120 BPM, mesure = 2 s, progression F#m – D – A – E, calée sur le film v3 (64,3 s).
# Sortie : musique_v4.wav (musique + effets sonores adoucis, sans voix off)
import numpy as np, wave, os
SHORT=os.environ.get('SHORT')=='1'
SR=48000; DUR=33.4 if SHORT else 67.4; N=int(SR*DUR); rng=np.random.default_rng(11)
L=np.zeros(N); R=np.zeros(N)          # bus principal
WL=np.zeros(N); WR=np.zeros(N)        # bus envoyé en réverbération
NA,NS,SEG=(3,2,1.8) if SHORT else (7,5,1.8); T_A=9.0; T_SB=T_A+NA*SEG; T_S=T_SB+1.0; T_R=T_S+NS*SEG; T_AC=T_R+(2.9 if SHORT else 8.5); T_T=T_AC+(0 if SHORT else 4.2); T_M=T_T+(0 if SHORT else 5.2); T_G=T_M+(0 if SHORT else 5.2); T_C=T_G+(0 if SHORT else 1.2)
tt=lambda d:np.arange(int(d*SR))/SR
NOTE=lambda m:440*2**((m-69)/12)
def add(s,t,g=1.,pan=0.,wet=0.):
    i=int(t*SR); s=s[:max(0,N-i)]; l,r=np.sqrt((1-pan)/2),np.sqrt((1+pan)/2)
    L[i:i+len(s)]+=s*g*l; R[i:i+len(s)]+=s*g*r
    if wet: WL[i:i+len(s)]+=s*g*l*wet; WR[i:i+len(s)]+=s*g*r*wet
def filt(x,lo=None,hi=None):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); G=np.ones_like(f)
    if lo: G/=np.sqrt(1+(lo/np.maximum(f,1))**4)
    if hi: G/=np.sqrt(1+(f/hi)**4)
    return np.fft.irfft(X*G,len(x))
# ---------------- instruments ----------------
def pad(freqs,d,att=.8,rel=1.0,bright=1800):
    x=tt(d); s=np.zeros(len(x))
    for f in freqs:
        for det in (-0.12,-0.05,0,0.05,0.12):
            ff=f*2**(det/12); ph=rng.random()*6.28
            s+=sum(np.sin(2*np.pi*ff*k*x+ph*k)/k for k in range(1,7))
    s=filt(s,120,bright)/ (len(freqs)*5)
    e=np.clip(np.minimum(x/att,(d-x)/rel),0,1); return s*e
def pluck(f,d=.6,bright=1.):
    x=tt(d); s=sum((1/k**1.1)*np.sin(2*np.pi*f*k*x)*np.exp(-x*(3+k*2.2/bright)) for k in range(1,9))
    return s*np.minimum(1,x/.003)*.5
def rhodes(f,d=1.2):
    x=tt(d); I=2.2*np.exp(-x*3)+.3; s=np.sin(2*np.pi*f*x+I*np.sin(2*np.pi*f*x))*np.exp(-x*1.6)
    s+=.25*np.sin(2*np.pi*2*f*x)*np.exp(-x*4); return s*np.minimum(1,x/.005)*(1+.08*np.sin(2*np.pi*5*x))*.4
def bass(f,d=.45):
    x=tt(d); s=np.sin(2*np.pi*f*x)+.25*np.sin(2*np.pi*2*f*x); s=np.tanh(1.5*s)/1.2
    return s*np.clip(np.minimum(x/.01,(d-x)/.08),0,1)
def kick(g=1.):
    x=tt(.45); f=48+90*np.exp(-x*32); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*7)*g
def clap():
    x=tt(.35); n=filt(rng.standard_normal(len(x)),900,7000); e=sum(np.exp(-np.maximum(0,x-d)*28)*(x>=d) for d in (0,.012,.026)); return n*e*.35
def shaker(acc=1.):
    x=tt(.07); n=filt(rng.standard_normal(len(x)),5000,14000); return n*np.minimum(1,x/.008)*np.exp(-x*55)*.17*acc
def conga(f=220):
    x=tt(.3); return (np.sin(2*np.pi*f*x*(1+.08*np.exp(-x*30)))*np.exp(-x*14)+filt(rng.standard_normal(len(x)),800,3000)*np.exp(-x*60)*.3)*.5
def logdrum(f=55):
    x=tt(.5); ff=f*(1+.6*np.exp(-x*25)); s=np.sin(2*np.pi*np.cumsum(ff)/SR); s=np.tanh(2.2*s)*np.exp(-x*6); return s*.55
def riser(d):
    x=tt(d); n=filt(rng.standard_normal(len(x)),800,9000); return n*(x/d)**2.2*.3
def swell(d):
    x=tt(d); return filt(rng.standard_normal(len(x)),200,3000)*np.sin(np.pi*x/d)**2*.25
CH=[[54,57,61],[50,54,57],[57,61,64],[52,56,59]]          # F#m D A E (graves)
ROOT=[42,38,45,40]
ARP=[0,1,2,1, 2,0,1,2, 0,2,1,2, 1,2,0,1]                    # motif en doubles croches
HOOK=[[73,69,66,69,73,76,73,69],[78,76,74,69,74,76,74,69],[76,73,69,73,76,81,80,76],[71,68,64,68,71,76,73,71]]
def bar_of(t): return int(t//2.0)%4
# ---------------- arrangement ----------------
def sect(t):
    if t<4.0: return 'intro'
    if t<7.0: return 'slam'
    if T_SB<=t<T_S: return 'break'
    if t<T_R: return 'groove'
    if t<T_T: return 'light'
    if t<T_M: return 'calm'
    if t<T_G: return 'build'
    return 'chorus'
# nappes (toute la durée, par mesure)
for b in range(int(np.ceil(DUR/2))):
    t0=b*2.0; s=sect(t0+.01); c=CH[b%4]
    g={'intro':.55,'slam':.45,'break':.5,'groove':.32,'light':.38,'calm':.55,'build':.42,'chorus':.36}[s]
    br={'intro':1100,'calm':1400}.get(s,2200)
    p=pad([NOTE(m) for m in c]+[NOTE(c[0]+12)],2.25,att=.6 if s!='intro' else 1.5,rel=.5,bright=br)
    add(p,t0,g,pan=-.25,wet=.5); add(pad([NOTE(m) for m in c],2.25,att=.6,rel=.5,bright=br),t0,g*.8,pan=.25,wet=.5)
# arpèges pincés
t=1.0
while t<DUR-1.0:
    s=sect(t); step=int(round(t/.125))%16; c=CH[bar_of(t)]
    dense={'intro':2,'slam':2,'break':2,'groove':1,'light':1,'calm':2,'build':1,'chorus':1}[s]
    if step%dense==0:
        m=c[ARP[step]]+12+(12 if step in (5,13) else 0)
        g={'intro':.16*min(1,(t-1)/2),'slam':.14,'break':.12,'groove':.17,'light':.15,'calm':.12,'build':.17,'chorus':.17}[s]
        add(pluck(NOTE(m),.5),t,g,pan=.35 if step%2 else -.35,wet=.35)
        add(pluck(NOTE(m),.5),t+.375,g*.35,pan=-.5 if step%2 else .5,wet=.5)   # écho pointé
    t+=.125
# piano électrique (accords plaqués)
for b in range(int(DUR/2)):
    t0=b*2.0; s=sect(t0+.01)
    if s in ('light','calm','chorus','build'):
        for k,off in enumerate((0,.75,1.25) if s!='calm' else (0,1.0)):
            for m in CH[b%4]: add(rhodes(NOTE(m+12),1.4),t0+off,.11 if s!='calm' else .14,pan=(m%3-1)*.3,wet=.45)
# basse + batterie
t=7.0
while t<DUR-.6:
    s=sect(t); beat=int(round((t-7.0)/.5)); b=bar_of(t); r=NOTE(ROOT[b])
    duck=1.0
    if s in ('groove','chorus','light','build'):
        if not (s=='build' and t<T_M+1.3):
            add(kick(.85 if s!='light' else .6),t,1.0)
        if s in ('groove','chorus') and beat%2==1: add(clap(),t,1.0,wet=.35)
        for q in range(4):
            add(shaker(1.2 if q==2 else .8),t+q*.125+(.012 if q%2 else 0),1.0,pan=.4)
        add(bass(r,.22),t+.25,.42);
        if beat%2==1: add(bass(r*1.5,.18),t+.375,.25)
        if s in ('chorus','light') and beat%4 in (1,3): add(logdrum(NOTE(ROOT[b]+12)),t+.25,.5)
        if s in ('groove','chorus'):
            if beat%4==2: add(conga(260),t+.125,.6,pan=-.4); add(conga(200),t+.375,.5,pan=-.3)
            if beat%4==3: add(conga(330),t+.25,.4,pan=.4)
    elif s=='calm':
        for q in (0,2): add(shaker(.7),t+q*.125,.7,pan=.4)
        if beat%2==0: add(bass(r,.9),t,.3)
    t+=.5
# mélodie d'accroche (refrain final + rappel sur les produits)
def hook(t0,t1,g):
    t=t0
    while t<t1-.1:
        b=bar_of(t); k=int(round((t%2.0)/.25))%8; m=HOOK[b][k]
        add(pluck(NOTE(m),.7,bright=1.6),t,g,pan=.1,wet=.4); add(pluck(NOTE(m-12),.5),t,g*.3,wet=.3)
        t+=.25
hook(T_C+.0,DUR-1.5,.08); hook(T_A+(1.8 if SHORT else 3.6),T_A+(5.4 if SHORT else 7.6),.06)
# transitions musicales
add(swell(4.0),0,.6,wet=.5); add(riser(1.5),5.5,.5); add(riser(1.0),T_SB,.4); add(riser(2.0 if not SHORT else 1.0),T_C-(1.0 if SHORT else 2.0),.5); add(riser(1.0),T_R-1.0,.3)
for k in range(8): add(clap(),T_C-1.0+k*.125,.25+k*.06,wet=.2)       # roulement avant la fin
for m in CH[2]+[69,73]: add(pad([NOTE(m)],3.2,att=.05,rel=2.8,bright=2600),DUR-3.3,.2,wet=.6)   # accord final (A)
# ---------------- effets sonores adoucis ----------------
def tick(f=1800): x=tt(.06); return np.sin(2*np.pi*f*x)*np.exp(-x*70)
def whoosh(d=.4,f0=300,f1=4000):
    x=tt(d); n=rng.standard_normal(len(x)); out=np.zeros(len(x)); K=16; ed=np.linspace(0,len(x),K+1).astype(int)
    for k in range(K): c=f0*(f1/f0)**(k/K); out[ed[k]:ed[k+1]]=filt(n,c*.5,c*1.8)[ed[k]:ed[k+1]]
    return out*np.sin(np.pi*np.clip(x/d,0,1))**2*1.2
def impact(d=2.0,g=1.):
    x=tt(d); f=32+70*np.exp(-x*7); return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*2.2)+filt(rng.standard_normal(len(x)),150,3000)*np.exp(-x*12)*.4)*g
def bell(f=1318,d=1.5): x=tt(d); return sum(a*np.sin(2*np.pi*f*m*x)*np.exp(-x*k) for a,m,k in [(1,1,2.5),(.5,2.76,5),(.25,5.4,8)])*.25
def thud(): x=tt(.6); return np.sin(2*np.pi*(60+80*np.exp(-x*20))*x)*np.exp(-x*8)
def key(): x=tt(.05); return filt(rng.standard_normal(len(x)),1500,7000)*np.exp(-x*90)*.6
def ring(d=.8): x=tt(d); return (np.sin(2*np.pi*1400*x)+np.sin(2*np.pi*1760*x))*.12*(np.sin(2*np.pi*20*x)>0)*np.minimum(1,(d-x)/.05)
FX=.75
# intro logo
def hum(d):
    x=tt(d); return (np.sin(2*np.pi*55*x)+.4*np.sin(2*np.pi*110*x)+filt(rng.standard_normal(len(x)),2000,6000)*.15*(np.sin(2*np.pi*8*x)>0))*np.sin(np.pi*np.clip(x/d,0,1))*.25
add(hum(1.0),0,.6)                                                                    # circuit qui s'allume
for j in range(10): add(tick(2200+150*(j%4)),.05+j*.07,.08,(j%3-1)*.6)
add(whoosh(.55,200,2500),.35,.35*FX,0,.3)                                            # le téléphone monte
add(whoosh(.25,300,2500),.85,.2*FX); add(tick(1200),1.1,.4); add(tick(2600),1.11,.25)   # câble branché + étincelle
add(bell(1568,.8),1.15,.15,wet=.4)                                                   # charge
add(bell(1046,2.0),1.62,.22,wet=.6); add(bell(1568,1.8),1.64,.16,wet=.6); add(bell(2093,1.6),1.66,.12,wet=.6)   # démarrage
add(whoosh(.5,200,4500),2.05,.45*FX)                                                 # plongée dans l'écran
add(impact(2.5),2.5,.8*FX,wet=.3); add(bell(1318,2.5),2.52,.28,wet=.5)
for j in range(9): add(tick(1100+90*j),2.55+j*.055,.16,(j/8-.5))
add(bell(2637,1.5),3.15,.22,wet=.5)
for i,t in enumerate([4.0,4.5,5.0,5.5]): add(impact(.9,.55+.1*i),t,.7*FX); add(kick(.9),t,.8)
add(whoosh(.35,300,3000),6.0,.35*FX,-.6); add(whoosh(.35,300,3000),6.05,.35*FX,.6); add(impact(2.2,.9),7.0,.8*FX,wet=.3)
fxk=['cols','watch','pop','cols','flip'] if SHORT else ['cols','split','lid','watch','spin','airpods','pop','cols','flip','flip','spin','pop']
for i in range(NA+NS):
    a=T_A+i*SEG if i<NA else T_S+(i-NA)*SEG
    add(tick(2300),a,.28); add(whoosh(.36,300,4500),a+.05,.3*FX,.6 if i%2 else -.6); add(whoosh(.25,3500,400),a+SEG-.22,.15*FX)
    k=fxk[i]
    if k=='cols':
        for j in range(4 if i==0 else 3): add(tick(1400+200*j),a+.12+j*.13,.2,(j-1.5)/2)
    elif k=='watch': add(bell(1976,1.0),a+.6,.2,wet=.4)
    elif k=='airpods': add(tick(1300),a+.45,.28); add(bell(2637,.8),a+1.02,.12,wet=.4)
    elif k in ('flip','spin','lid','split'): add(whoosh(.45,4000,400) if k=='flip' else whoosh(.45,300,3000),a+.25,.22*FX)
add(whoosh(.3,5000,300),T_SB-.1,.35*FX); add(impact(1.6,.9),T_SB,.7*FX,wet=.3)
add(impact(1.2,.6),T_R,.5*FX); add(whoosh(.5,2500,300),T_R+1.0,.25*FX); add(tick(2000),T_R+1.6,.25); add(bell(2093,1),T_R+1.75,.15,wet=.4)
if not SHORT:
    add(tick(800),T_R+3.7,.3)
    for k in range(8): add(tick(900+180*k),T_R+3.7+k*.2,.08)
    add(bell(2637,.8),T_R+5.3,.15,wet=.4)
    for k in range(4): add(tick(1600),T_R+6.3+k*.35,.2)
    for k in range(4): add(tick(1100+200*k),T_AC+1.15+k*.6,.28,(k%2-.5))
    add(bell(1046,2.2),T_T+.05,.15,wet=.5)
if not SHORT:
    add(whoosh(.8,300,2000),T_M,.25*FX); add(whoosh(.3,3000,500),T_M+.8,.3*FX); add(thud(),T_M+1.05,.6); add(bell(1760,1.2),T_M+1.08,.16,wet=.5)
    for i in range(12): add(tick(900+120*(i%6)),T_G+i*.06,.2,(i%3-1)*.5)
    add(impact(1.4,.9),T_G+.7,.6*FX); 
add(impact(3.0,1.0),T_C,.7*FX,wet=.3); add(bell(1318,3),T_C+.05,.22,wet=.5)
def pop(f=1200): x=tt(.12); return np.sin(2*np.pi*f*x*(1+.5*np.exp(-x*40)))*np.exp(-x*30)*.6
def swoosh(): return whoosh(.22,600,5000)
# conversation : frappe, envoi, réception
CL=[(.7,1.8),(4.3,5.3),(7.8,8.3)]; RECV=[2.9,3.7,6.4,7.3]
for (ta,tb) in CL:
    n=int((tb-ta)/.07)
    for k in range(n): add(key(),T_C+ta+k*.07,.14,(k%2-.5)*.2)
    add(swoosh(),T_C+tb-.05,.25); add(pop(1500),T_C+tb,.3)
for tr in RECV: add(pop(880),T_C+tr,.32); add(pop(1320),T_C+tr+.06,.2)
for (ta,tb) in [(T_C+9.5,T_C+10.3),(T_C+9.9,T_C+10.7)]:
    for k in range(10): add(key(),ta+(tb-ta)*k/10,.12)
add(tick(1500),T_C+9.4,.3); add(bell(1976,1.5),T_C+10.5,.18,wet=.5)
# ---------------- mix : réverbération + pompage + master ----------------
ir=tt(2.6); irn=rng.standard_normal((2,len(ir)))*np.exp(-ir*2.6); irn[:,0]=0; irn/=np.sqrt((irn**2).sum(1,keepdims=True))
def conv(x,h): n=len(x)+len(h); return np.fft.irfft(np.fft.rfft(x,n)*np.fft.rfft(h,n),n)[:len(x)]
L+=.55*conv(WL,irn[0]); R+=.55*conv(WR,irn[1])
fade=np.ones(N); k=int(1.5*SR); fade[-k:]=np.linspace(1,0,k)**1.5
st=np.stack([L*fade,R*fade],1); st=np.tanh(st*1.1)/1.1; st/=np.abs(st).max()/.89
with wave.open('musique_court.wav' if SHORT else 'musique_v4.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes())
print('musique_v4.wav ok')
