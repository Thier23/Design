# Original procedural score (royalty-free, own composition) + SFX. 48 kHz stereo.
import numpy as np, wave, sys, json
SR=48000; DUR=float(sys.argv[1]); BPM=112; B=60/BPM
import json; MK=json.load(open('markers.json')); DROP=MK['F']; BRK=MK['E']; OFF=DROP-int(DROP/(4*B))*4*B
N=int(DUR*SR); L=np.zeros(N); R=np.zeros(N)
t=np.arange(N)/SR
rng=np.random.default_rng(7)
def env(n,a,d,s=0,rel=0.05):
    e=np.ones(n); na=max(1,int(a*SR)); e[:na]=np.linspace(0,1,na)
    nd=int(d*SR); 
    if nd>0: e[na:na+nd]=np.linspace(1,s,len(e[na:na+nd]))
    e[na+nd:]=s if s>0 else 0
    return e
def add(sig,start,pan=0.0,gain=1.0):
    i=int(start*SR); j=min(N,i+len(sig)); 
    if i>=N: return
    s=sig[:j-i]*gain; L[i:j]+=s*np.sqrt((1-pan)/2); R[i:j]+=s*np.sqrt((1+pan)/2)
def lp(x,a):  # one-pole lowpass
    y=np.empty_like(x); acc=0.0
    for k in range(len(x)): acc+=a*(x[k]-acc); y[k]=acc
    return y
def note(f): return 440*2**((f-69)/12)
# chord progression (Dmaj9 - Bm9 - Gmaj7#11 - Asus4) — airy, premium
prog=[[50,57,62,64,66,69],[47,54,59,61,62,66],[43,50,57,59,61,66],[45,52,57,59,62,64]]
bar=4*B
# PAD: detuned saws softened -> filtered via additive partials
def pad(freqs,dur):
    n=int(dur*SR); tt=np.arange(n)/SR; s=np.zeros(n)
    for f in freqs:
        for det in (-0.08,0.08):
            ff=f*2**(det/12)
            for h in range(1,7): s+=np.sin(2*np.pi*ff*h*tt+rng.uniform(0,6))/(h**1.6)
    e=np.minimum(1,np.minimum(tt/0.9,(dur-tt)/0.9)); return s*e/len(freqs)
t0=0.0; i=0
while t0<DUR-2:
    ch=prog[i%4]; add(pad([note(m) for m in ch[1:]],bar+0.9),t0,0,0.05); t0+=bar; i+=1
# BASS (sub sine) on beat 1 and the "and" of 3, enters at bar 2
def bass(f,d):
    n=int(d*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*tt)*env(n,0.005,d*0.8,0.0)
def kick():
    n=int(0.45*SR); tt=np.arange(n)/SR; f=48+90*np.exp(-tt*28); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-tt*7)
def hat(o=False):
    n=int((0.18 if o else 0.05)*SR); x=rng.standard_normal(n); x=x-lp(x,0.35); return x*np.exp(-np.arange(n)/SR*(14 if o else 70))
def clap():
    n=int(0.25*SR); x=rng.standard_normal(n); x=lp(x,0.5)-lp(x,0.08); e=np.exp(-np.arange(n)/SR*18)
    for d in (0.0,0.012,0.024): e+=np.roll(np.exp(-np.arange(n)/SR*90),int(d*SR))*0.6
    return x*e*0.5
def pluck(f):
    n=int(0.5*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*2*f*tt))*np.exp(-tt*9)
K,HC,HO,CL=kick(),hat(),hat(True),clap()
END=MK['END']
nb=int(DUR/B)
arp=[0,7,12,14,19,14,12,7]
for b in range(nb):
    tb=OFF+b*B; barn=b//4; beat=b%4
    if tb>=DUR-1.5: break
    ch=prog[barn%4]
    inend=tb>=END
    brk=BRK<=tb<DROP
    if barn>=1 and not inend and not brk:
        if beat==0: add(bass(note(ch[0]-12),B*1.4),tb,0,0.30)
        if beat==2: add(bass(note(ch[0]-12),B*0.6),tb+B*0.5,0,0.22)
    if barn>=2 and not inend and not brk:
        add(K,tb,0,0.55 if beat in(0,2) else 0.0)
        if beat in(1,3): add(CL,tb,0,0.22)
        for k in range(4): add(HC,tb+k*B/4,0.3,0.05 if k%2 else 0.03)
        add(HO,tb+B/2,-0.3,0.035)
    if barn>=1 and not brk:
        for k in range(2):
            m=ch[1]+arp[(b*2+k)%8]; add(pluck(note(m+12)),tb+k*B/2,(-0.5 if k else 0.5),0.045 if not inend else 0.03)
mix=np.stack([L,R],1)
# fade out last 1.5 s
f=np.ones(N); nf=int(1.5*SR); f[-nf:]=np.linspace(1,0,nf); mix*=f[:,None]
np.save('music.npy',mix.astype(np.float32))
