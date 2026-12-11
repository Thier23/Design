import numpy as np, wave
SR=48000; DUR=34.0; N=int(SR*DUR)
L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(3)
def add(sig,t0,gain=1.0,pan=0.0):
    i=int(t0*SR); n=min(len(sig),N-i)
    if n<=0: return
    L[i:i+n]+=sig[:n]*gain*np.sqrt((1-pan)/2*2) if False else sig[:n]*gain*(1-max(pan,0))
    R[i:i+n]+=sig[:n]*gain*(1+min(pan,0))
def tt(d): return np.arange(int(d*SR))/SR
def env(d,a=.005,dec=1.0):
    t=tt(d); return np.minimum(t/a,1)*np.exp(-t/dec)
def midi(m): return 440*2**((m-69)/12)
def marimba(f,d=.45,dec=.18):
    t=tt(d); return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*4*t)*np.exp(-t/.04)+.15*np.sin(2*np.pi*f*10*t)*np.exp(-t/.015))*env(d,.002,dec)
def bell(f,d=1.6,dec=.6):
    t=tt(d); s=np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t/.25)+.25*np.sin(2*np.pi*f*5.4*t)*np.exp(-t/.1)
    return s*env(d,.002,dec)
def pad(freqs,d,att=.4,rel=.6):
    t=tt(d); s=sum(np.sin(2*np.pi*f*t+np.sin(2*np.pi*.3*t)*.4)+.3*np.sin(2*np.pi*f*2.001*t) for f in freqs)/len(freqs)
    e=np.minimum(t/att,1)*np.minimum((d-t)/rel,1); return s*np.clip(e,0,1)
def noise(d): return rng.standard_normal(int(d*SR))
def bandsweep(d,f0,f1,q=.15):
    # crude swept band-pass via FFT per small blocks
    n=noise(d); out=np.zeros_like(n); B=1024
    for i in range(0,len(n),B):
        seg=n[i:i+B]; F=np.fft.rfft(seg); fr=np.fft.rfftfreq(len(seg),1/SR)
        fc=f0*(f1/f0)**(i/len(n)); F*=np.exp(-((np.log(fr+1)-np.log(fc))**2)/(2*q*q*4)); out[i:i+B]=np.fft.irfft(F,len(seg))
    t=tt(d); e=np.sin(np.pi*np.clip(t/d,0,1))**1.5
    return out/np.max(np.abs(out)+1e-9)*e
# ---- ringtone 0.9 - 7.6 : original marimba motif, bursts every 2.0 s
motif=[(76,0),(79,.12),(83,.24),(79,.36),(84,.48),(83,.60),(79,.72),(76,.84)]
t0=0.9
while t0<7.5:
    for m,o in motif:
        if t0+o<7.55: add(marimba(midi(m)),t0+o,.20,(-.2 if m%2 else .2))
    t0+=2.0
# vibration buzz synced with screen shake (bursts of 1.1 s)
t0=0.9
while t0<7.5:
    d=min(1.1,7.6-t0); t=tt(d); s=np.sign(np.sin(2*np.pi*155*t))*.5+np.sin(2*np.pi*310*t)*.3
    s*=np.sin(np.pi*t/d)**.5; add(s,t0,.05); t0+=2.0
# tap + connect chime
add(np.exp(-tt(.05)/.008)*np.sin(2*np.pi*1800*tt(.05)),7.38,.35)
add(bell(midi(84),1.2,.35),7.62,.28,-.2); add(bell(midi(91),1.4,.4),7.76,.25,.2)
# ---- music bed 7.8 - 34 : warm festive pad + bells + soft pulse (100 bpm)
beat=60/100; bar=4*beat
prog=[[48,55,64,71,74],[45,52,60,67,71],[41,48,57,64,67],[43,50,59,62,69]]  # Cmaj9 Am9 Fmaj9 G6/9
t=8.0; k=0
while t<34:
    ch=prog[k%4]; d=min(bar+.5,34.2-t)
    add(pad([midi(m) for m in ch],d,.5,.7),t,.19)
    add(pad([midi(ch[0]-12)],d,.3,.6),t,.15)
    # bell arpeggio (8ths) on upper chord tones
    up=[ch[2]+12,ch[3]+12,ch[4]+12,ch[3]+12]
    for j in range(8):
        tj=t+j*beat/2
        if tj<33.6: add(bell(midi(up[j%4]),.9,.28),tj,.10*(1 if j%2==0 else .7),(-.35 if j%2 else .35))
    # soft kick on beats, shaker on off-beats
    for j in range(4):
        tj=t+j*beat
        if tj<33.4:
            kt=tt(.25); kick=np.sin(2*np.pi*(55+70*np.exp(-kt/.03))*kt)*np.exp(-kt/.12)
            add(kick,tj,.30)
            sh=noise(.09)*np.exp(-tt(.09)/.025); add(np.diff(sh,prepend=0),tj+beat/2,.09)
    t+=bar; k+=1
# whooshes on scene changes + bubble pops
for tw in (12.6,16.8,21.0,25.2,29.6): add(bandsweep(.5,500,5000),tw-.25,.12)
pops=[8.4,9.6,12.7,16.9,21.1,25.3]
for tp in pops:
    pt=tt(.09); f=900*np.exp(-pt/.03)+380; add(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-pt/.035),tp,.22)
# price counter ticks + ding
for i in range(14):
    tp=26.3+i*0.105; add(np.sin(2*np.pi*2600*tt(.02))*np.exp(-tt(.02)/.004),tp,.06)
add(bell(midi(88),1.8,.6),27.8,.22); add(bell(midi(95),1.8,.6),27.9,.14)
# outro sparkle
add(bell(midi(96),2.0,.7),29.8,.12,.3); add(bell(midi(100),2.0,.7),30.0,.10,-.3)
# fades
fade=np.ones(N); fi=int(7.8*SR); fo=int(32.6*SR)
fade[fo:]=np.linspace(1,0,N-fo)
L*=fade; R*=fade
m=max(np.abs(L).max(),np.abs(R).max()); L/=m*1.12; R/=m*1.12
out=(np.stack([L,R],1)*32767).astype(np.int16)
w=wave.open('bande_son_raw.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes()); w.close()
print('ok')
