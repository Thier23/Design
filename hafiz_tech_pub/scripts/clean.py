# Per-frame TikTok watermark detection (template match) + glyph-mask inpainting
import cv2, numpy as np, subprocess, sys, json
V=sys.argv[1]; OUT=sys.argv[2]; S='/tmp/claude-0/s/414186223719/scratchpad/an/'
W,H=576,1024
def tmpl(path,box):
    im=cv2.imread(path); x0,y0,x1,y1=box; return im[y0:y1,x0:x1]
T=[('TL',tmpl(S+'f_0.5.png',(6,464,130,560))),('BR',tmpl(S+'f_25.png',(448,770,574,868)))]
# glyph masks: bright pixels (white text) or saturated (cyan/red logo)
def gmask(t):
    bg=cv2.medianBlur(t,31).astype(int); d=np.abs(t.astype(int)-bg).max(-1)
    m=(d>10).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
    m=cv2.dilate(m,np.ones((3,3),np.uint8),iterations=3)
    return m
M=[gmask(t) for _,t in T]
dec=subprocess.Popen(['ffmpeg','-v','error','-i',V,'-t','52.6','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','ffv1','-pix_fmt','yuv444p',OUT],stdin=subprocess.PIPE)
log=[];n=0;prev=None
while True:
    b=dec.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    f=np.frombuffer(b,np.uint8).reshape(H,W,3).copy()
    best=None
    for k,(name,t) in enumerate(T):
        # restrict search to plausible zones
        r=cv2.matchTemplate(f,t,cv2.TM_CCOEFF_NORMED); _,s,_,loc=cv2.minMaxLoc(r)
        if best is None or s>best[0]: best=(s,k,loc)
    s,k,(x,y)=best
    mask=np.zeros((H,W),np.uint8)
    if s>0.45:
        th,tw=M[k].shape; mask[y:y+th,x:x+tw]=M[k]; prev=(k,x,y)
    elif prev is not None and s>0.25:
        k,x,y=prev; th,tw=M[k].shape; mask[y:y+th,x:x+tw]=M[k]
    if mask.any(): f=cv2.inpaint(f,mask,9,cv2.INPAINT_NS)
    log.append((n,round(float(s),3),T[k][0],x,y)); n+=1
    enc.stdin.write(f.tobytes())
enc.stdin.close(); enc.wait()
json.dump(log,open(OUT+'.json','w'))
low=[l for l in log if l[1]<0.45]; print(n,'frames; low-score',len(low),low[:20])
