# Sound design (synthesised, original) + mix with score -> 48 kHz stereo WAV
import numpy as np, json, wave
SR=48000; MK=json.load(open('markers.json')); DUR=MK['TOTAL']; N=int(DUR*SR)
mus=np.load('music.npy')[:N]; mus=np.pad(mus,((0,N-len(mus)),(0,0)))
fx=np.zeros((N,2)); rng=np.random.default_rng(5)
def add(sig,t,g=1.0,pan=0.0):
    i=int(t*SR); j=min(N,i+len(sig))
    if i>=N or j<=i: return
    s=sig[:j-i]*g
    if s.ndim==1: s=np.stack([s*np.sqrt((1-pan)/2),s*np.sqrt((1+pan)/2)],1)*1.414
    fx[i:j]+=s
def bandnoise(d,f0,f1,q=0.15):
    n=int(d*SR); x=rng.standard_normal(n); X=np.fft.rfft(x); fr=np.fft.rfftfreq(n,1/SR)
    # time-varying band handled by splitting into chunks
    out=np.zeros(n); K=24
    for k in range(K):
        a,b=k*n//K,(k+1)*n//K; fc=f0*(f1/f0)**(k/(K-1))
        Xk=np.fft.rfft(x[a:b]*np.hanning(b-a)); frk=np.fft.rfftfreq(b-a,1/SR)
        Xk*=np.exp(-((np.log(frk+1)-np.log(fc))/(q*2))**2); out[a:b]+=np.fft.irfft(Xk,b-a)
    return out/ (np.abs(out).max()+1e-9)
def whoosh(d=0.6,f0=500,f1=3500):
    s=bandnoise(d,f0,f1,0.25); t=np.linspace(0,1,len(s)); e=np.sin(np.pi*t**0.7)**2; return s*e
def shimmer(d=0.8,base=1760):
    n=int(d*SR); t=np.arange(n)/SR; s=np.zeros(n)
    for k,h in enumerate([1,1.5,2,3,4]): s+=np.sin(2*np.pi*base*h*t*(1+0.02*t)+k)*np.exp(-t*(2+k))/(k+1)
    e=np.minimum(1,t/0.05); return s*e*np.exp(-t*1.5)
def sub(d=0.9,f=55):
    n=int(d*SR); t=np.arange(n)/SR; ff=f+60*np.exp(-t*20); return np.sin(2*np.pi*np.cumsum(ff)/SR)*np.exp(-t*4)
def chime(f=1318.5):
    n=int(2.2*SR); t=np.arange(n)/SR
    s=sum(np.sin(2*np.pi*f*r*t)*np.exp(-t*d)*a for r,a,d in [(1,1,2.2),(2.01,.35,3.5),(3.0,.18,5),(0.5,.4,1.8)])
    return s*np.minimum(1,t/0.004)
def tick():
    n=int(0.04*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*3200*t)*np.exp(-t*160)+0.4*rng.standard_normal(n)*np.exp(-t*400)
def riser(d=1.0):
    s=bandnoise(d,300,6000,0.3); t=np.linspace(0,1,len(s)); return s*t**2.2
def paper(d=0.7):
    s=bandnoise(d,1800,2600,0.6); t=np.linspace(0,1,len(s)); return s*np.sin(np.pi*t)*(0.7+0.3*np.sin(2*np.pi*9*t))
B=MK['B'];C1=MK['C1'];E=MK['E'];F=MK['F'];G=MK['G'];END=MK['END']
add(paper(0.9),0.9,0.10,-0.2)                     # packaging slide / lid
for t in (2.35,B+0.22,C1+0.12): add(whoosh(0.55,400,3000),t,0.16,0.25)
add(whoosh(0.5,600,4000),G+0.9,0.14,-0.2)
for i in range(3): add(tick(),G+1.25+i*0.55,0.10,(-0.3,0,0.3)[i])
# power-on signature
add(shimmer(0.9,880),E+0.30,0.10)                  # beam
add(bandnoise(0.8,2000,7000,0.2)*np.hanning(int(0.8*SR)),E+0.55,0.05)  # trace sparkle
add(sub(),E+1.05,0.35); add(chime(1318.5),E+1.08,0.11)   # H lands
add(chime(1975.5),E+1.80,0.06,0.3)                 # USB pulse
add(shimmer(0.7,2637),E+2.35,0.06)                 # light sweep
add(whoosh(0.35,3000,800),E+2.95,0.08)            # screen dims -> lock screen
# end card
add(riser(1.0),END-1.0,0.12); add(sub(1.2,48),END-0.02,0.42); add(whoosh(0.7,3000,300),END-0.25,0.12)
add(chime(1174.7),END+0.55,0.12); add(chime(1760),END+1.35,0.07,-0.2)
for k,t in enumerate([1.25,1.4,1.95,2.45,2.6,2.75]): add(tick(),END+t,0.05,(-0.2,0.2)[k%2])
# mix: duck score under signature moments
duck=np.ones(N)
for t0,t1 in ((E+0.3,E+3.2),):
    i0,i1=int(t0*SR),int(t1*SR); duck[i0:i1]=0.55
duck=np.convolve(duck,np.ones(4800)/4800,'same')
mix=mus*duck[:,None]*1.0+fx
mix/= np.abs(mix).max()*1.12
pcm=(mix*32767).astype(np.int16)
w=wave.open('mix_raw.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
print('ok',DUR)
