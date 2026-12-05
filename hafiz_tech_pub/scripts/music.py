# Original pop-rock score (own composition, royalty-free). 120 BPM, D major, I-V-vi-IV. 48 kHz stereo -> music.npy
import numpy as np, sys, json
SR=48000; DUR=float(sys.argv[1]); BPM=120; B=60/BPM; BAR=4*B
MK=json.load(open('markers.json')); DROP=MK['F']; BRK=MK['E']; VERSE=MK['B']; END=MK['END']
N=int(DUR*SR); rng=np.random.default_rng(11)
OFF=DROP-round(DROP/BAR)*BAR            # grid anchored so the chorus lands on a downbeat
bus={k:np.zeros((N,2)) for k in ['dr','gt','gm','bs','ld','cl','fx']}
def nf(m): return 440*2**((m-69)/12)
def put(b,sig,t,pan=0.0,g=1.0):
    i=int(round(t*SR)); 
    if i>=N or i+len(sig)<=0: return
    s=sig; 
    if i<0: s=s[-i:]; i=0
    j=min(N,i+len(s)); s=s[:j-i]*g
    bus[b][i:j,0]+=s*np.sqrt((1-pan)/2); bus[b][i:j,1]+=s*np.sqrt((1+pan)/2)
def T(d): return np.arange(int(d*SR))/SR
def saw(f,d,det=0.0,hmax=40):
    t=T(d); s=np.zeros_like(t); ff=f*2**(det/1200)
    for h in range(1,min(hmax,int(9000/ff))+1): s+=np.sin(2*np.pi*ff*h*t+0.3*h)/h
    return s
def adsr(n,a,d,s,r):
    e=np.full(n,s,float); na=max(1,int(a*SR)); nd=int(d*SR); nr=min(n,int(r*SR))
    e[:na]=np.linspace(0,1,na); e[na:na+nd]=np.linspace(1,s,len(e[na:na+nd])); e[n-nr:]*=np.linspace(1,0,nr); return e
def eq(x,hp=0,lp=20000,peak=None):
    X=np.fft.rfft(x,axis=0); f=np.fft.rfftfreq(len(x),1/SR); g=np.ones_like(f)
    if hp: g*=1/np.sqrt(1+(hp/np.maximum(f,1))**4)
    if lp<20000: g*=1/np.sqrt(1+(f/lp)**4)
    if peak:
        for fc,db,q in peak: g*=1+(10**(db/20)-1)*np.exp(-0.5*(np.log2(np.maximum(f,1)/fc)*q)**2)
    return np.fft.irfft(X*g[:,None],n=len(x),axis=0)
def verb(x,dec=1.4,mix=0.18):
    n=int(dec*SR); ir=rng.standard_normal((n,2))*np.exp(-6.9*np.arange(n)/n)[:,None]; ir[:int(0.012*SR)]=0
    ir=eq(ir,hp=250,lp=7000); L=len(x)+n
    y=np.fft.irfft(np.fft.rfft(x,L,axis=0)*np.fft.rfft(ir,L,axis=0),L,axis=0)[:len(x)]
    return x+y/np.abs(y).max()*np.abs(x).max()*mix if np.abs(y).max()>0 else x
# ---- drums
def kick():
    t=T(0.45); f=48+110*np.exp(-t*28); ph=2*np.pi*np.cumsum(f)/SR
    return np.tanh(2.2*np.sin(ph)*np.exp(-t*7))+0.5*rng.standard_normal(len(t))*np.exp(-t*400)
def snare():
    t=T(0.35); body=np.sin(2*np.pi*190*t)*np.exp(-t*22)+0.5*np.sin(2*np.pi*330*t)*np.exp(-t*30)
    nz=eq(rng.standard_normal((len(t),1)),hp=1500,lp=11000)[:,0]*np.exp(-t*13)
    return np.tanh(1.5*(0.8*body+1.1*nz/np.abs(nz).max()))
def hat(op=False):
    t=T(0.3 if op else 0.06); nz=eq(rng.standard_normal((len(t),1)),hp=7000)[:,0]
    return nz/np.abs(nz).max()*np.exp(-t*(9 if op else 60))
def crash():
    t=T(2.2); nz=eq(rng.standard_normal((len(t),1)),hp=4000,lp=14000)[:,0]
    return nz/np.abs(nz).max()*np.exp(-t*1.8)*adsr(len(t),0.002,0,1,0.2)
def tom(f):
    t=T(0.4); ff=f*(1+0.5*np.exp(-t*20)); return np.sin(2*np.pi*np.cumsum(ff)/SR)*np.exp(-t*8)
K,S,HC,HO,CR=kick(),snare(),hat(),hat(True),crash()
# ---- harmony: D A Bm G (power-chord roots on guitar)
prog=[(50,[62,66,69]),(45,[61,64,69]),(47,[62,66,71]),(43,[62,67,71])]
def pchord(r,d,mute=False,det=0.0):
    s=saw(nf(r),d,det)+saw(nf(r+7),d,det)*0.9+saw(nf(r+12),d,det)*0.6
    s=np.tanh(s*(5 if mute else 7))
    return s*(adsr(len(s),0.003,0.08,0.0,0.02) if mute else adsr(len(s),0.003,0.3,0.75,0.08))
def clean_pluck(m,d=0.9):
    t=T(d); s=sum(np.sin(2*np.pi*nf(m)*h*t)*np.exp(-t*(3+2*h))/h for h in range(1,7)); return s
def bassn(m,d,pick=True):
    s=saw(nf(m),d,hmax=14); s=np.tanh(1.6*s); return s*adsr(len(s),0.004,0.12,0.7,0.03)
def lead(m,d):
    t=T(d); vib=np.where(t>0.18,np.sin(2*np.pi*5.5*t)*12,0); f=nf(m)*2**(vib/1200)
    ph=2*np.pi*np.cumsum(f)/SR; s=sum(np.sin(h*ph)/h for h in range(1,16))+0.4*np.sign(np.sin(ph))
    return np.tanh(1.8*s)*adsr(len(t),0.01,0.1,0.85,0.06)
hook=[[74,None,74,76,78,None,76,None],[76,None,74,None,73,None,69,None],[71,None,71,73,74,None,76,78],[74,None,None,None,None,None,None,None]]
def sec(t):
    if t>=END: return 'out'
    if t>=DROP: return 'cho'
    if t>=BRK: return 'brk'
    if t>=VERSE: return 'ver'
    return 'intro'
nb=int((DUR-OFF)/BAR)+2
for bi in range(-1,nb):
    t0=OFF+bi*BAR
    if t0+BAR<0 or t0>=DUR: continue
    root,ch=prog[bi%4]; s=sec(max(t0,0)+0.01)
    if s=='out' and t0>DUR-3.2: continue
    # last bar before the drop: snare roll + toms
    pre_drop = t0<DROP<=t0+BAR+1e-6
    for k in range(8):                        # eighth-note grid
        t=t0+k*B/2; ss=sec(max(t,0)+1e-3)
        if t<0 or t>=DUR: continue
        beat=k//2; on=k%2==0
        if ss=='intro':
            if on: put('cl',clean_pluck(ch[(k//2)%3]+12),t,(-0.4 if beat%2 else 0.4),0.18)
            if bi>=1 and beat in(0,2) and on: put('dr',K,t,0,0.45)
            if bi>=1: put('dr',HC,t,0.25,0.10)
            if bi>=1 and k==7: put('dr',S,t+B/4,0,0.18)
        elif ss=='ver':
            if beat in(0,2) and on: put('dr',K,t,0,0.9)
            if k==5: put('dr',K,t,0,0.6)
            if beat in(1,3) and on: put('dr',S,t,0,0.75)
            put('dr',HC,t,0.25,0.16 if on else 0.10)
            g=pchord(root,B/2*0.9,True); put('gm',g,t,-0.75,0.30); put('gm',pchord(root,B/2*0.9,True,7),t+0.009,0.75,0.30)
            put('bs',bassn(root-12,B/2*0.95),t,0,0.55)
        elif ss=='brk':
            pass
        elif ss in('cho','out'):
            half= ss=='out'
            if half:
                if k==0: put('dr',K,t,0,0.75)
                if k==4: put('dr',S,t,0,0.55)
                if on: put('dr',HC,t,0.25,0.10)
            else:
                if beat in(0,2) and on: put('dr',K,t,0,1.0)
                if k in(3,5): put('dr',K,t,0,0.55)
                if beat in(1,3) and on: put('dr',S,t,0,0.95)
                put('dr',HO if not on else HC,t,0.25,0.12 if on else 0.09)
            if k==0:
                g=pchord(root,BAR); put('gt',g,t,-0.8,0.32 if not half else 0.22); put('gt',pchord(root,BAR,det=8),t+0.011,0.8,0.32 if not half else 0.22)
            if not half or on: put('bs',bassn(root-12+(12 if (k%4==3 and not half) else 0),B/2*0.95),t,0,0.6)
            if not half:
                m=hook[bi%4][k] if (bi%8)<4 else (hook[bi%4][k]+12 if hook[bi%4][k] and bi%4!=3 else hook[bi%4][k])
                if m:
                    d=B/2; j=k+1
                    while j<8 and hook[bi%4][j] is None: d+=B/2; j+=1
                    put('ld',lead(m,d*0.97),t,0.1,0.16)
    s0=sec(max(t0,0)+0.01)
    if s0 in('cho','ver') and (bi%4==0 or abs(t0-DROP)<1e-3 or abs(t0-VERSE)<0.3): put('dr',CR,t0,0.4,0.35)
    if pre_drop:
        for k in range(16):
            t=t0+k*B/4
            if t>=DROP: break
            put('dr',S,t,0,0.15+0.5*k/16)
        for k,f in enumerate((160,130,100)): put('dr',tom(f),DROP-B+k*B/3,0.4-0.4*k,0.45)
# breakdown: sustained clean chord bed + riser
def padc(ms,d):
    t=T(d); s=sum(saw(nf(m),d,det,8) for m in ms for det in(-6,6)); return s*np.minimum(1,np.minimum(t/0.4,(d-t)/0.6))/len(ms)
put('cl',padc([62,66,69,74],DROP-BRK-B),BRK,0,0.25)
for k in range(int((DROP-BRK)/B)):
    put('cl',clean_pluck([74,78,81,78][k%4]),BRK+k*B,(-0.4 if k%2 else 0.4),0.12)
rt=T(DROP-BRK); nz=eq(rng.standard_normal((len(rt),1)),hp=800)[:,0]; nz/=np.abs(nz).max()
put('fx',nz*(rt/rt[-1])**3,BRK,0,0.18)
# intro -> verse riser
rt=T(2.0); nz=eq(rng.standard_normal((len(rt),1)),hp=1500)[:,0]; nz/=np.abs(nz).max(); put('fx',nz*(rt/rt[-1])**3,VERSE-2.0,0,0.10)
# ending: big final hit + ring out
tf=OFF+int((DUR-3.0-OFF)/BAR)*BAR
put('dr',K,tf,0,1.0); put('dr',S,tf,0,0.8); put('dr',CR,tf,0.4,0.5)
g=pchord(50,DUR-tf); fade=np.linspace(1,0,len(g))**1.5; put('gt',g*fade,tf,-0.8,0.3); put('gt',pchord(50,DUR-tf,det=8)*fade,tf+0.011,0.8,0.3)
put('bs',bassn(38,DUR-tf)*fade,tf,0,0.6)
# ---- mix buses
gt=eq(bus['gt'],hp=90,lp=5200,peak=[(2500,3,1.5),(400,-3,1.2)])
gm=eq(bus['gm'],hp=110,lp=3000,peak=[(1200,2,1.5)])
bs=eq(bus['bs'],hp=35,lp=1800,peak=[(80,3,1.5)])
ld=verb(eq(bus['ld'],hp=200,lp=7000,peak=[(3000,2,1)]),1.6,0.28)
dr=verb(eq(bus['dr'],hp=30,peak=[(60,3,1.5),(5000,2,1)]),0.9,0.12)
cl=verb(eq(bus['cl'],hp=150,lp=9000),2.2,0.35)
fx=eq(bus['fx'],hp=500)
def nrm(x,g): m=np.abs(x).max(); return x/m*g if m>0 else x
mix=nrm(dr,1.0)+nrm(gt,0.62)+nrm(gm,0.45)+nrm(bs,0.62)+nrm(ld,0.42)+nrm(cl,0.40)+nrm(fx,0.22)
# glue: soft clip limiter
mix=np.tanh(mix/np.percentile(np.abs(mix),99.5)*0.9)*0.95
f=np.ones(N); nf2=int(0.6*SR); f[-nf2:]=np.linspace(1,0,nf2); mix*=f[:,None]
np.save('music.npy',mix.astype(np.float32)); print('ok',DUR)
