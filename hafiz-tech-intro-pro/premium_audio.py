# Bande son du film premium (38 s) : musique originale + effets synchronisés + voix off (ducking)
import subprocess
src=open('spot_audio.py').read(); defs=src[:src.index("CH=[[")]
g={}; exec(defs.replace("DUR=20.0","DUR=38.0"),g)
exec(r'''
NOTE=lambda m:440*2**((m-69)/12)
CH=[[52,56,59],[49,52,56],[45,49,52],[47,51,54]]; RT=[40,37,45,47]
def tick(f=1800): x=tt(.06); return np.sin(2*np.pi*f*x)*np.exp(-x*70)
def key(): x=tt(.05); return filt(rng.standard_normal(len(x)),1500,7000)*np.exp(-x*90)*.5
def chime(fs,t0,g=.2):
    for i,f in enumerate(fs): add(bell(f,1.4),t0+i*.07,g,wet=.5)
def zap(d=.4):
    x=tt(d); s=np.sign(np.sin(2*np.pi*np.cumsum(900+700*np.sin(x*60))/SR))*.2+filt(rng.standard_normal(len(x)),2000,9000)*.3
    return s*np.sin(np.pi*np.clip(x/d,0,1))
def drone(f,d): x=tt(d); return filt(sum(np.sin(2*np.pi*f*k*x)/k for k in range(1,8)),40,600)*np.clip(np.minimum(x/1.,(d-x)/1.),0,1)*.35
def shimmer(d): x=tt(d); return filt(rng.standard_normal(len(x)),5000,14000)*np.sin(np.pi*x/d)**2*.25
for b in range(19):
    t0=b*2.0; gg=.16 if t0<4 else (.24 if t0<13 else .3)
    add(pad([NOTE(m) for m in CH[b%4]],2.2),t0,gg,wet=.55)
t=1.0
while t<DUR-1.0:
    st=int(round(t/.125))%16; c=CH[int(t//2)%4]
    if st%(2 if t<13 else 1)==0: add(pluck(NOTE(c[[0,1,2,1][st%4]]+24)),t,.1 if t<13 else .12,(st%2-.5)*.6,.45)
    t+=.125
add(drone(NOTE(28),6.5),13.0,.6)
t=13.0
while t<DUR-1.2:
    b=int(round((t-13)/.5)); r=NOTE(RT[int(t//2)%4]); light=24.5<=t<30
    if not (15.0<=t<16.2) and not (29.5<=t<30.0):
        add(kick(),t,.6 if light else .85); add(hat(),t+.25,1,.3)
        if t>=19: add(bass(r),t+.25,.33)
        if b%2==1 and t>=19: add(clap(),t,.6 if light else 1,wet=.3)
    t+=.5
# LOGO
add(whoosh(.6,200,2500),0,.25); add(whoosh(.45,300,3000),.55,.3); add(pop(700),.95,.3)
add(impact(2.2),1.6,.8,wet=.3); add(bell(1318,2.2),1.62,.3,wet=.5)
for j in range(9): add(tick(1100+90*j),1.75+j*.06,.18,(j/8-.5))
add(zap(.42),2.35,.3); add(bell(2637,1.4),2.75,.22,wet=.5); add(riser(.55),3.45,.45); add(whoosh(.5,300,3000),3.5,.3)
# AIR
add(whoosh(.8,200,2500),5.2,.3); add(bell(1976,1.2),6.0,.18,wet=.5)
for i in range(4): add(tick(1600+120*i),6.1+i*.25,.15,(i-1.5)/2)
add(whoosh(.5,2500,300),8.7,.3)
# APPLE
add(pop(900),9.8,.35); add(whoosh(.6,300,2000),10.0,.25); add(riser(.6),12.3,.45); add(whoosh(.5,2500,300),12.5,.35)
# STACK
add(impact(2.0),13.0,.7,wet=.3); add(whoosh(.8,200,2000),13.6,.3); add(shimmer(1.9),15.3,.7); add(whoosh(.6,3000,400),15.4,.3)
for i in range(3): add(impact(1.2),16.3+i*.2,.45,(i-1)*.5); add(bell(1568+i*200,.9),16.35+i*.2,.12,wet=.5)
add(riser(.5),18.5,.45)
# NEON
for i in range(5):
    s=19.2+i*1.05; add(whoosh(.35,300,4000),s-.05,.35,(i%2-.5)*.6); add(impact(.9),s+.35,.35); add(tick(2000),s+.4,.25)
add(whoosh(.5,2500,300),24.2,.3)
# JUMIA
add(whoosh(.6,300,2500),24.5,.3); add(key(),26.3,.6); add(pop(1500),26.35,.35); add(pop(1100),26.65,.3)
add(key(),27.8,.6); add(pop(1300),27.85,.3); chime([1318,1661,1976,2637],28.0,.2); add(riser(.5),29.5,.45)
# FIN
add(impact(3.0),30.0,.8,wet=.3); chime([1318,1976],30.1,.25)
for i in range(10): add(tick(1200),31.2+i*.6,.12)
for m in [52,56,59,64]: add(pad([NOTE(m)],4.0),DUR-4.2,.22,wet=.6)
''',g)
exec(src[src.index("ir=tt(2.2)"):].replace("'spot_audio.wav'","'premium_musique.wav'"),g)
DUR=38.0
cues=[('v1',2.75),('v2a',5.0),('v3',9.25),('v4',16.2),('v5b',19.3),('v6',25.0),('v7',30.4)]
inp=[];fl=[]
for i,(k,t) in enumerate(cues):
    inp+=['-i',f'vo_premium/{k}.wav']; fl.append(f'[{i}]adelay={int(t*1000)}|{int(t*1000)},apad=whole_dur={DUR}[v{i}]')
n=len(cues); fl.append(''.join(f'[v{i}]' for i in range(n))+f'amix=inputs={n}:normalize=0,volume=1.8,atrim=0:{DUR}[vo]')
subprocess.run(['ffmpeg','-loglevel','error','-y']+inp+['-filter_complex',';'.join(fl),'-map','[vo]','-ac','1','-ar','48000','premium_voix.wav'],check=True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','premium_musique.wav','-i','premium_voix.wav','-filter_complex',
 '[1]asplit=2[sc][vo];[0][sc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=380:makeup=1[duck];[vo]pan=stereo|c0=c0|c1=c0[vos];[duck][vos]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-2:LRA=9[out]',
 '-map','[out]','-ar','48000','premium_audio.wav'],check=True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','premium_musique.wav','-af','loudnorm=I=-14:TP=-2:LRA=9','-ar','48000','premium_audio_sansvoix.wav'],check=True)
print('audio ok')
