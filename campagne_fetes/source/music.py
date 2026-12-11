import numpy as np, wave
SR=48000; DUR=46.5; N=int(SR*DUR)
L=np.zeros(N); R=np.zeros(N); rng=np.random.default_rng(11)
BPM=118; B=60/BPM; BAR=4*B
def add(sig,t0,g=1.0,pan=0.0,buf=None):
    i=int(t0*SR)
    if i>=N or i+len(sig)<=0: return
    s=sig if i>=0 else sig[-i:]; i=max(i,0); n=min(len(s),N-i)
    L[i:i+n]+=s[:n]*g*(1-max(pan,0)); R[i:i+n]+=s[:n]*g*(1+min(pan,0))
def tt(d): return np.arange(int(d*SR))/SR
def mf(m): return 440*2**((m-69)/12)
def lp(x,a):  # one-pole lowpass, a in (0,1]
    y=np.empty_like(x); acc=0.0
    for i in range(len(x)): acc+=a*(x[i]-acc); y[i]=acc
    return y
def kick(): t=tt(.32); return np.sin(2*np.pi*np.cumsum(48+110*np.exp(-t/.035))/SR)*np.exp(-t/.16)*1.0
def clap():
    t=tt(.22); n=rng.standard_normal(len(t)); e=np.exp(-t/.06)*(1+.6*np.exp(-((t-.012)/.004)**2)+.5*np.exp(-((t-.024)/.004)**2))
    return (np.diff(n,prepend=0)*.6+n*.4)*e*.55+np.sin(2*np.pi*190*t)*np.exp(-t/.05)*.3
def shaker(): t=tt(.07); n=np.diff(rng.standard_normal(len(t)),prepend=0); return n*np.exp(-t/.018)*.5
def conga(f): t=tt(.25); return np.sin(2*np.pi*f*t+2*np.exp(-t/.01))*np.exp(-t/.09)
def jingle():
    t=tt(.16); n=rng.standard_normal(len(t)); s=np.zeros_like(t)
    for f in (5200,6400,7600,8800): s+=np.sin(2*np.pi*f*t+rng.random()*6)
    return (s*.25+np.diff(n,prepend=0)*.3)*np.exp(-t/.045)
def pluck(f,d=.35,bright=.5):
    n=int(SR/f); buf=rng.uniform(-1,1,n); out=np.zeros(int(d*SR)); idx=0
    for i in range(len(out)):
        v=buf[idx]; nxt=buf[(idx+1)%n]; buf[idx]=(v*(1-bright*.5)+nxt*(bright*.5))*.996; out[i]=v; idx=(idx+1)%n
    return out*np.exp(-np.arange(len(out))/SR/ (d*.7))
def bass(f,d):
    t=tt(d); s=np.sin(2*np.pi*f*t)+.35*np.sign(np.sin(2*np.pi*f*t))*.5+.25*np.sin(2*np.pi*2*f*t)
    e=np.minimum(t/.005,1)*np.exp(-t/(d*.9)); return lp(s*e,.08)
def brass(fs,d=.22):
    t=tt(d); s=sum(2*(t*f%1)-1 for f in fs)/len(fs); e=np.minimum(t/.012,1)*np.exp(-t/.12)
    return lp(s*e,.22)
def glock(f,d=.6): t=tt(d); return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*3.02*t)*np.exp(-t/.08))*np.exp(-t/.25)*np.minimum(t/.002,1)
# chords (C major, bright): C  F  G  C   /  Am  F  G  G
prog=[(48,[60,64,67,72]),(53,[60,65,69,72]),(55,[59,62,67,71]),(48,[60,64,67,72]),(45,[60,64,69,72]),(53,[60,65,69,72]),(55,[59,62,67,71]),(55,[62,67,71,74])]
bass_pat=[(0,.4),(.75,.2),(1.5,.4),(2.5,.25),(3,.2),(3.5,.4)]   # beats, durations in beats
gtr_pat=[0,.5,.75,1.5,2,2.5,2.75,3.5]
melody=[(72,0),(74,.5),(76,1),(79,1.5),(76,2.5),(74,3),(72,3.5),(74,4.5),(76,5),(72,6),(69,7),(71,7.5)]
def section(t0,t1,full=True,drums=True,bass_on=True,gtr=True,brass_on=False,mel=False,jing=True,gain=1.0):
    bar0=int(round((t0-0.0)/BAR))
    t=t0; k=0
    while t<t1-1e-6:
        root,ch=prog[k%8]
        for b in range(4):
            tb=t+b*B
            if tb>=t1: break
            if drums:
                add(kick(),tb,.95*gain)
                if b in (1,3): add(clap(),tb,.55*gain,.05)
                if b==3: add(kick(),tb+B*.5,.6*gain)
                for s in range(4): add(shaker(),tb+s*B/4,(.22 if s%2 else .12)*gain,-.3)
                add(conga(mf(62)),tb+B*.75,.25*gain,.35); add(conga(mf(57)),tb+B*.5,.18*gain,.35)
            if jing: add(jingle(),tb+B*.5,.10*gain,.4); add(jingle(),tb,.05*gain,.4)
        if bass_on:
            for o,d in bass_pat:
                if t+o*B<t1: add(bass(mf(root-12 if o not in (1.5,3.5) else root),d*B),t+o*B,.55*gain)
        if gtr:
            for j,o in enumerate(gtr_pat):
                if t+o*B<t1: add(pluck(mf(ch[j%4]+12),.3,.6),t+o*B,.30*gain,(-.5 if j%2 else .5))
        if brass_on and k%2==1:
            for o in (1.5,2.5,3.5):
                if t+o*B<t1: add(brass([mf(m) for m in ch]),t+o*B,.32*gain,0)
        if mel:
            for m,o in melody:
                if o<4 and k%2==0 and t+o*B<t1: add(glock(mf(m+12)),t+o*B,.16*gain,.2)
                if o>=4 and k%2==1 and t+(o-4)*B<t1: add(glock(mf(m+12)),t+(o-4)*B,.16*gain,.2)
        t+=BAR; k+=1
# timeline
# 0-9.5 logo intro: build (bells+guitar+melody, drums from bar 3)
section(0.0,2*BAR,drums=False,bass_on=False,mel=True)
section(2*BAR,9.15,mel=True,brass_on=False)
# riser into wipe
t=tt(.6); add(np.diff(rng.standard_normal(len(t)),prepend=0)*np.linspace(0,1,len(t))**2*.5,8.55,.5)
# 9.5-16.6 call ringing: music low & filtered (rendered separately then low-passed)
Ls,Rs=L.copy(),R.copy(); L[:]=0; R[:]=0
section(9.5,16.6,brass_on=False,gtr=True,mel=False,gain=.9)
seg=slice(int(9.5*SR),int(16.7*SR)); L[seg]=lp(L[seg],.03)*.55; R[seg]=lp(R[seg],.03)*.55
L+=Ls; R+=Rs
# ringtone (original marimba motif) + vibration buzz
def marimba(f,d=.45): t=tt(d); return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*4*t)*np.exp(-t/.04))*np.exp(-t/.18)*np.minimum(t/.002,1)
motif=[(76,0),(79,.12),(83,.24),(79,.36),(84,.48),(83,.60),(79,.72),(76,.84)]
t0=9.5+0.9
while t0<16.5:
    for m,o in motif:
        if t0+o<16.55: add(marimba(mf(m)),t0+o,.32,(-.2 if m%2 else .2))
    d=min(1.1,16.6-t0); t=tt(d); add((np.sign(np.sin(2*np.pi*155*t))*.5)*np.sin(np.pi*t/d)**.5,t0,.04)
    t0+=2.0
# 16.6 accept: tap + "connect" + DROP
add(np.exp(-tt(.05)/.008)*np.sin(2*np.pi*1800*tt(.05)),16.48,.35)
t=tt(.5); add(np.diff(rng.standard_normal(len(t)),prepend=0)*np.exp(-t/.15)*.6,16.62,.5)  # crash-ish
section(16.62,45.2,brass_on=True,mel=True)
# final hit
add(kick(),45.2,1.0); add(brass([mf(m) for m in (60,64,67,72,76)],.9),45.2,.5); add(glock(mf(96),1.2),45.2,.25)
# scene whooshes (call part)
def whoosh(d=.45):
    n=rng.standard_normal(int(d*SR)); t=tt(d); return lp(n,.25)*np.sin(np.pi*t/d)**1.5
for tw in (21.6,25.2,28.8,32.4,36.4,41.0): add(whoosh(),tw-.22,.18)

# ---- festive SFX: fireworks (thump + crackle) and sparkle on hat drops
def firework():
    t=tt(1.4); thump=np.sin(2*np.pi*np.cumsum(70+60*np.exp(-t/.05))/SR)*np.exp(-t/.12)*.8
    cr=np.zeros(len(t))
    for k in range(45):
        i=int((0.12+rng.random()*1.0)*SR); n=int(.012*SR)
        if i+n<len(t): cr[i:i+n]+=np.diff(rng.standard_normal(n),prepend=0)*np.exp(-np.arange(n)/SR/.003)*(1-i/len(t))
    return thump+cr*.9
for tf in (4.35,4.75,5.05,5.9,6.1,16.65,16.9,17.1,38.65,38.9,41.7,42.0,43.7,45.1,45.4):
    add(firework(),tf-.05,.30,(rng.random()-.5)*.8)
for th in (5.4,10.8,43.3):
    for j,m in enumerate((88,91,95,100)): add(glock(mf(m),.8),th+j*.06,.16,(-.3 if j%2 else .3))

# soft clip + normalize
mx=max(np.abs(L).max(),np.abs(R).max()); L/=mx; R/=mx
L=np.tanh(L*1.6)/np.tanh(1.6); R=np.tanh(R*1.6)/np.tanh(1.6)
fo=int(45.9*SR); L[fo:]*=np.linspace(1,0,N-fo); R[fo:]*=np.linspace(1,0,N-fo)
out=(np.stack([L,R],1)*0.92*32767).astype(np.int16)
w=wave.open('musique_fete_raw.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes()); w.close(); print('ok')
