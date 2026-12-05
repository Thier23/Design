# Packaging rebrand preview (HAFIZ-TECH private label, "visuels non contractuels"):
# tracked removal of the original wordmarks (FSR texture fill) + HAFIZ-TECH printed in place.
import sys; sys.argv=[sys.argv[0]]+sys.argv[1:]
exec(open('/tmp/claude-0/s/414186223719/scratchpad/work/rebrand_lib.py').read())
exec(open('/tmp/claude-0/s/414186223719/scratchpad/work/engrave.py').read())
from PIL import Image, ImageDraw, ImageFont
def rq(cx,cy,L,h,ang):
    a=np.deg2rad(ang); u=np.array([np.cos(a),np.sin(a)]); v=np.array([-np.sin(a),np.cos(a)]); c=np.array([cx,cy])
    return np.float32([c-u*L/2-v*h/2,c+u*L/2-v*h/2,c+u*L/2+v*h/2,c-u*L/2+v*h/2])
def box(x0,y0,x1,y1): return np.float32([[x0,y0],[x1,y0],[x1,y1],[x0,y1]])
def logo_art(mono, w):
    return logo_small(w, mono)
def text_art(txt, h_px, col=(90,90,90)):
    f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf', h_px*4)
    w=int(f.getlength(txt))+8; im=Image.new('RGBA',(w,int(h_px*4*1.3)),(0,0,0,0)); ImageDraw.Draw(im).text((4,0),txt,font=f,fill=col[::-1]+(255,))
    a=np.array(im).astype(np.float32); bb=Image.fromarray(a[...,3].astype(np.uint8)).getbbox(); a=a[bb[1]:bb[3],bb[0]:bb[2]]
    return a
INST=[
 # frames, key, tracking region, [(erase quad, print quad or None, art)]
 dict(a=982,b=1008,k=1000,reg=(90,520,130,900),
      R=[(box(398,158,522,197), box(418,168,514,189), ('logo',False,'right')),
         (box(160,726,304,780), None, None)]),
 dict(a=361,b=376,k=365,reg=(40,560,300,820),
      R=[(rq(230,564,304,74,31.3), rq(230,566,212,54,31.3), ('logo',False,'center')),
         (rq(217,607,272,46,31.3), rq(226,607,190,16,31.3), ('text','LA TECHNOLOGIE À VOTRE PORTÉE','center'))]),
 dict(a=791,b=818,k=805,reg=(150,520,300,780),
      R=[(rq(313,525,156,50,-12), rq(313,525,118,30,-12), ('logo',True,'center'))]),
]
def fit(art_rgba, quad, align):
    """homography mapping art into quad, keeping aspect (fit inside), aligned"""
    h,w=art_rgba.shape[:2]
    u=quad[1]-quad[0]; v=quad[3]-quad[0]; L=np.linalg.norm(u); Hh=np.linalg.norm(v)
    s=min(L/w, Hh/h); ww,hh=w*s,h*s; uu=u/L; vv=v/Hh
    off=(L-ww) if align=='right' else ((L-ww)/2 if align=='center' else 0)
    p0=quad[0]+uu*off+vv*(Hh-hh)/2
    dst=np.float32([p0,p0+uu*ww,p0+uu*ww+vv*hh,p0+vv*hh])
    return cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),dst)
for I in INST:
    a,b,k=I['a'],I['b'],I['k']; T=track(a,b,k,I['reg'])
    frames=list(range(a,b+1)); ker=np.array([1,2,3,2,1],np.float32); ker/=ker.sum()
    for (eq,pq,art) in I['R']:
        def smooth(q0):
            C=np.array([cv2.perspectiveTransform(q0[None],T[n][0])[0] for n in frames])
            for j in range(4):
                for c in range(2): C[:,j,c]=np.convolve(np.pad(C[:,j,c],2,mode='edge'),ker,'valid')
            return C
        CE=smooth(eq); CP=smooth(pq) if pq is not None else None
        if art is not None:
            if art[0]=='logo': A=logo_art(art[1], 1600)
            else: A=text_art(art[1], 60)
        for i,n in enumerate(frames):
            f=F[n]; sk=skin(f)
            # --- erase original print (FSR texture fill) ---
            m=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(m,CE[i].astype(np.int32),255)
            skx=sk*cv2.GaussianBlur((cv2.cvtColor(f,cv2.COLOR_BGR2HSV)[...,1]<150).astype(np.float32),(0,0),1.0)  # saturated red print/film != skin
            x,y,w_,h_=cv2.boundingRect(CE[i].astype(np.int32)); P=24
            x0,y0,x1,y1=max(0,x-P),max(0,y-P),min(W,x+w_+P),min(H,y+h_+P)
            crop=f[y0:y1,x0:x1].copy(); mm=m[y0:y1,x0:x1]
            bg=cv2.medianBlur(crop,21).astype(int); d=np.abs(crop.astype(int)-bg).max(-1)
            tm=((d>14)&(mm>0)&(skx[y0:y1,x0:x1]<0.5)).astype(np.uint8)*255
            tm=cv2.dilate(tm,np.ones((3,3),np.uint8),iterations=2)&mm
            if tm.any():
                dst=crop.copy(); cv2.xphoto.inpaint(crop,255-tm,dst,cv2.xphoto.INPAINT_FSR_FAST)
                al=cv2.GaussianBlur(tm.astype(np.float32)/255,(0,0),0.8)[...,None]
                f[y0:y1,x0:x1]=np.clip(crop*(1-al)+dst*al,0,255).astype(np.uint8)
            # --- print HAFIZ-TECH ---
            if CP is None: continue
            Hm=fit(A,CP[i],art[2]); Lw=cv2.warpPerspective(A,Hm,(W,H),flags=cv2.INTER_LINEAR)
            if 0<i<len(frames)-1:
                v=(CP[i+1].mean(0)-CP[i-1].mean(0))/2*0.5; Lm=int(round(np.hypot(*v)))
                if Lm>=2:
                    kk=np.zeros((2*Lm+1,2*Lm+1),np.float32); dd=v/np.hypot(*v)
                    cv2.line(kk,(int(Lm-dd[0]*Lm),int(Lm-dd[1]*Lm)),(int(Lm+dd[0]*Lm),int(Lm+dd[1]*Lm)),1.0,1); kk/=kk.sum(); Lw=cv2.filter2D(Lw,-1,kk)
            Lw=cv2.GaussianBlur(Lw,(0,0),0.6); al=Lw[...,3]/255
            ff=f.astype(np.float32); Y=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(np.float32)+1
            shade=np.clip(cv2.GaussianBlur(Y,(0,0),2)/cv2.GaussianBlur(Y,(0,0),18),0.8,1.2)[...,None]
            hf=ff-cv2.GaussianBlur(ff,(0,0),1.2)
            edge=min(1.0,(i+1)/3,(len(frames)-i)/3) if (i==0 or i==len(frames)-1) else 1.0
            tone=(0.6 if art[2]=='right' else 0.5) if art[0]=='logo' else 0.4
            F[n]=np.clip(engrave(ff, al*edge, Lw[...,:3]*shade+hf*0.8, 1-skx, tone),0,255).astype(np.uint8)
    print('inst',a,b,'q',round(float(np.mean([T[n][1] for n in frames])),2),flush=True)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','ffv1','-pix_fmt','yuv444p',OUT],stdin=subprocess.PIPE)
enc.stdin.write(F.tobytes()); enc.stdin.close(); enc.wait(); print('ok')
