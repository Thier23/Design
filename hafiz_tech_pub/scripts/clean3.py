# TikTok watermark removal v3: per-frame glyph+shadow mask -> FSR patch-based inpainting (texture-preserving)
# + temporal stabilisation of the low frequencies (no flicker). Parallel over 4 cores.
import cv2, numpy as np, subprocess, sys, json
from multiprocessing import Pool
V, LOGF, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
S='/tmp/claude-0/s/414186223719/scratchpad/an/'; W,H=576,1024; P=30
def tmpl(p,b): im=cv2.imread(p); return im[b[1]:b[3],b[0]:b[2]]
T=[tmpl(S+'f_0.5.png',(6,464,130,560)),tmpl(S+'f_25.png',(448,770,574,868))]
def gmask(t):
    bg=cv2.medianBlur(t,31).astype(int); d=np.abs(t.astype(int)-bg).max(-1)
    return cv2.dilate((d>5).astype(np.uint8)*255,np.ones((3,3),np.uint8),iterations=6)
MK=[gmask(t) for t in T]; LOG=json.load(open(LOGF))
raw=subprocess.run(['ffmpeg','-v','error','-i',V,'-frames:v','1578','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
O=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3); N=len(O)
def job(n):
    _,s,k,x,y=LOG[n]
    if s<=0.25: return n,None
    mm=MK[0 if k=='TL' else 1]; th,tw=mm.shape
    y0,y1,x0,x1=max(0,y-P),min(H,y+th+P),max(0,x-P),min(W,x+tw+P)
    m=np.zeros((y1-y0,x1-x0),np.uint8); m[y-y0:y-y0+th,x-x0:x-x0+tw]=mm
    sub=O[n][y0:y1,x0:x1].copy(); dst=sub.copy()
    cv2.xphoto.inpaint(sub,(255-m),dst,cv2.xphoto.INPAINT_FSR_FAST)
    return n,(y0,y1,x0,x1,dst,m)
if __name__=='__main__':
    with Pool(4) as p: res=dict(p.map(job,range(N),chunksize=8))
    out=O.copy(); prev=None; prevbox=None
    for n in range(N):
        r=res[n]
        if r is None: prev=None; continue
        y0,y1,x0,x1,dst,m=r; d=dst.astype(np.float32); a=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),1.5)[...,None]
        lf=cv2.GaussianBlur(d,(0,0),5)
        if prev is not None and prevbox==(y0,y1,x0,x1) and np.abs(lf-prev).mean()<4.0 and np.abs(lf-prev).max()<25:
            lfs=0.55*lf+0.45*prev
        else: lfs=lf
        prev=lfs; prevbox=(y0,y1,x0,x1)
        fill=lfs+(d-lf)
        fill+=np.random.default_rng(n).standard_normal(fill.shape[:2]).astype(np.float32)[...,None]*1.6
        base=O[n][y0:y1,x0:x1].astype(np.float32)
        out[n][y0:y1,x0:x1]=np.clip(base*(1-a)+fill*a,0,255).astype(np.uint8)
    enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','ffv1','-pix_fmt','yuv444p',OUT],stdin=subprocess.PIPE)
    enc.stdin.write(out.tobytes()); enc.stdin.close(); enc.wait(); print('ok',N)
