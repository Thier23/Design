# Assemble la voix off aux bons instants et mixe avec la musique (ducking)
import subprocess
NA,NS,SEG=6,5,1.8; T_A=9.0; T_SB=T_A+NA*SEG; T_S=T_SB+1.0; T_R=T_S+NS*SEG; T_AC=T_R+8.5; T_T=T_AC+4.2; T_M=T_T+5.2; T_G=T_M+5.2; T_C=T_G+1.2; DUR=T_C+10.2
cues=[('logo',2.55),('nouv',4.05)]+[(f'a{i}',T_A+i*SEG+.05) for i in range(NA)]+[('sam',T_SB+.1)]+[(f's{i}',T_S+i*SEG+.05) for i in range(NS)]+\
 [('rep1',T_R+.15),('rep2',T_R+2.95),('rep3',T_R+5.0),('acc',T_AC+.2),('trust',T_T+.3),('map',T_M+.3),('cta1',T_C+.5),('cta2',T_C+6.95)]
inp=[];fl=[]
for i,(k,t) in enumerate(cues):
    inp+=['-i',f'vo/{k}.wav']; fl.append(f'[{i}]adelay={int(t*1000)}|{int(t*1000)},apad=whole_dur={DUR}[v{i}]')
n=len(cues); fl.append(''.join(f'[v{i}]' for i in range(n))+f'amix=inputs={n}:normalize=0,volume=1.6,atrim=0:{DUR}[vo]')
subprocess.run(['ffmpeg','-loglevel','error','-y']+inp+['-filter_complex',';'.join(fl),'-map','[vo]','-ac','1','-ar','48000','voix_off_v4.wav'],check=True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','musique_v4.wav','-i','voix_off_v4.wav','-filter_complex',
 '[1]asplit=2[sc][vo];[0][sc]sidechaincompress=threshold=0.025:ratio=8:attack=20:release=350:makeup=1[duck];[vo]pan=stereo|c0=c0|c1=c0[vos];[duck][vos]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-2:LRA=9[out]',
 '-map','[out]','-ar','48000','audio_v4.wav'],check=True)
print('mix ok')
