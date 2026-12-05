# HAFIZ-TECH "printed" on the case backs: KLT planar tracking (homography) per shot, print shading from the
# material, finger occlusion (YCrCb skin matte), footage-matched softness + motion blur. Works on the cleaned
# source plate (576x1024) so the print goes through the same restoration/upscale/grade as the footage.
import cv2, numpy as np, subprocess, sys, json
exec(open('/tmp/claude-0/s/414186223719/scratchpad/work/engrave.py').read())
WK = '/tmp/claude-0/s/414186223719/scratchpad/work/'
IN, OUT = sys.argv[1], sys.argv[2]; QC = len(sys.argv) > 3
W, H = 576, 1024
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', IN, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).copy(); N = len(F)
G = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in F]

# logo assets (cropped to bbox, 3x space)
BB = (148, 219, 3798, 1154)
lay = {k: cv2.imread(WK+f'logo/{k}.png', cv2.IMREAD_UNCHANGED)[BB[1]:BB[3], BB[0]:BB[2]] for k in ['H', 'AFIZ', 'TECH', 'PLUG']}
full = np.zeros_like(lay['H'], np.float32)
for k in ['H', 'AFIZ', 'TECH', 'PLUG']:
    L = lay[k].astype(np.float32); a = L[..., 3:4]/255
    full[..., :3] = full[..., :3]*(1-a)+L[..., :3]*a; full[..., 3:4] = 255*(1-(1-full[..., 3:4]/255)*(1-a))
LH, LW = full.shape[:2]
def logo_small(w, mono):
    h = int(round(w*LH/LW)); im = cv2.resize(full, (w, h), interpolation=cv2.INTER_AREA)
    if mono: im[..., :3] = 238  # white ink
    return im

# shots: (first, last, keyframe, logo centre x, centre y, logo width, case region x0,x1,y0,y1 at keyframe, mono)
SHOTS = [
    (1071, 1115, 1100, 316, 806, 124, 140, 470, 300, 850, True),    # blue
    (1126, 1189, 1170, 304, 792, 120, 140, 465, 300, 830, True),    # plum
    (1199, 1231, 1210, 300, 792, 124, 140, 480, 300, 830, False),   # frost grey: official colours
    (1245, 1281, 1265, 300, 800, 124, 140, 480, 300, 846, False),   # frost grey, 2nd angle
    (1301, 1364, 1340, 306, 774, 120, 150, 470, 300, 820, True),    # black
]
lk = dict(winSize=(21, 21), maxLevel=3, criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 30, 0.01))
def feats(g, poly):
    m = np.zeros_like(g); cv2.fillConvexPoly(m, poly.astype(np.int32), 255)
    p = cv2.goodFeaturesToTrack(g, 300, 0.01, 6, mask=m, blockSize=7)
    return p if p is not None else np.zeros((0, 1, 2), np.float32)

def track(a, b, k, region):
    """returns {frame: H(key->frame), quality}"""
    x0, x1, y0, y1 = region
    poly0 = np.float32([[x0, y0], [x1, y0], [x1, y1], [x0, y1]])
    res = {k: (np.eye(3), 1.0)}
    for step, end in ((1, b), (-1, a)):
        Hc = np.eye(3); pts = feats(G[k], poly0); prev = k
        for n in range(k+step, end+step, step):
            if len(pts) < 20:
                poly = cv2.perspectiveTransform(poly0[None], Hc)[0]; pts = feats(G[prev], poly)
            nxt, st, _ = cv2.calcOpticalFlowPyrLK(G[prev], G[n], pts, None, **lk)
            back, st2, _ = cv2.calcOpticalFlowPyrLK(G[n], G[prev], nxt, None, **lk)
            ok = (st[:, 0] == 1) & (st2[:, 0] == 1) & (np.linalg.norm(back-pts, axis=2)[:, 0] < 1.0)
            p0, p1 = pts[ok], nxt[ok]
            q = 0.0
            if len(p0) >= 12:
                Hs, inl = cv2.findHomography(p0, p1, cv2.RANSAC, 1.5)
                if Hs is not None:
                    q = float(inl.sum())/max(1, len(p0)); Hc = Hs@Hc; p1 = p1[inl[:, 0] == 1]
            res[n] = (Hc.copy(), q if len(p0) >= 12 else 0.0)
            pts = p1.reshape(-1, 1, 2); prev = n
            if (n-k) % 8 == 0:  # refresh features inside tracked region
                poly = cv2.perspectiveTransform(poly0[None], Hc)[0]; pts = feats(G[n], poly)
    return res

def skin(f):
    ycc = cv2.cvtColor(f, cv2.COLOR_BGR2YCrCb); cr, cb = ycc[..., 1].astype(int), ycc[..., 2].astype(int)
    m = ((cr > 138) & (cr < 180) & (cb > 85) & (cb < 128)).astype(np.float32)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    return cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3), np.uint8)), (0, 0), 1.0)

qc = []; log = {}
for (a, b, k, cx, cy, lw, x0, x1, y0, y1, mono) in SHOTS:
    T = track(a, b, k, (x0, x1, y0, y1))
    # logo quad at keyframe (axis aligned on the case back), corners tracked + temporally smoothed
    S = 4  # supersample factor for the warp
    lg = logo_small(lw*S, mono); lh = lg.shape[0]/S
    quad0 = np.float32([[cx-lw/2, cy-lh/2], [cx+lw/2, cy-lh/2], [cx+lw/2, cy+lh/2], [cx-lw/2, cy+lh/2]])
    frames = list(range(a, b+1))
    C = np.array([cv2.perspectiveTransform(quad0[None], T[n][0])[0] for n in frames])  # (n,4,2)
    Q = np.array([T[n][1] for n in frames])
    ker = np.array([1, 2, 3, 2, 1], np.float32); ker /= ker.sum()
    Cs = C.copy()
    for j in range(4):
        for c in range(2):
            Cs[:, j, c] = np.convolve(np.pad(C[:, j, c], 2, mode='edge'), ker, 'valid')
    src = np.float32([[0, 0], [lg.shape[1], 0], [lg.shape[1], lg.shape[0]], [0, lg.shape[0]]])
    for i, n in enumerate(frames):
        # fade in/out at shot edges and when tracking quality collapses (extreme angles / whips)
        edge = min(1.0, (i+1)/4, (len(frames)-i)/4)
        qual = np.clip((Q[max(0, i-2):i+3].min()-0.35)/0.3, 0, 1) if n != k else 1
        alpha_g = edge*qual
        quad = Cs[i]
        # reject degenerate quads (seen edge-on)
        area = cv2.contourArea(quad.astype(np.float32)); a0 = cv2.contourArea(quad0)
        if area < 0.35*a0 or alpha_g <= 0.01:
            log[n] = 0.0; continue
        Hm = cv2.getPerspectiveTransform(src, quad.astype(np.float32))
        Lw = cv2.warpPerspective(lg, Hm, (W, H), flags=cv2.INTER_AREA if False else cv2.INTER_LINEAR)
        al = Lw[..., 3]/255
        # motion blur along the logo's screen motion (180° shutter)
        if 0 < i < len(frames)-1:
            v = (Cs[i+1].mean(0)-Cs[i-1].mean(0))/2*0.5
            L = int(round(np.hypot(*v)))
            if L >= 2:
                kk = np.zeros((2*L+1, 2*L+1), np.float32); d = v/np.hypot(*v)
                cv2.line(kk, (int(L-d[0]*L), int(L-d[1]*L)), (int(L+d[0]*L), int(L+d[1]*L)), 1.0, 1)
                kk /= kk.sum(); Lw = cv2.filter2D(Lw, -1, kk); al = Lw[..., 3]/255
        # footage-matched softness
        Lw = cv2.GaussianBlur(Lw, (0, 0), 0.55); al = Lw[..., 3]/255
        f = F[n].astype(np.float32)
        # print shading: local light on the case modulates the ink (keeps folds, reflections, gradients)
        Y = cv2.cvtColor(F[n], cv2.COLOR_BGR2GRAY).astype(np.float32)+1
        shade = np.clip(cv2.GaussianBlur(Y, (0, 0), 2)/cv2.GaussianBlur(Y, (0, 0), 18), 0.75, 1.25)[..., None]
        ink = Lw[..., :3]*shade
        # material grain on top of the ink (print sits under the case's own texture/noise)
        hf = f-cv2.GaussianBlur(f, (0, 0), 1.2)
        occl = 1-skin(F[n])
        cover = al > 0.05
        if cover.any():
            hsv = cv2.cvtColor(F[n], cv2.COLOR_BGR2HSV)
            bgtab = (hsv[..., 2] > 200) & (hsv[..., 1] < 25)
            bad = (bgtab | (occl < 0.5))[cover].mean()
            if bad > 0.45: log[n] = 0.0; continue
        out = engrave(f, al*alpha_g, ink+hf*0.8, occl, 0.30 if mono else 0.45)
        F[n] = np.clip(out, 0, 255).astype(np.uint8)
        log[n] = float(alpha_g)
    print('shot', a, b, 'min q', round(float(Q.min()), 2), 'mean q', round(float(Q.mean()), 2), flush=True)
json.dump(log, open(OUT+'.json', 'w'))
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'ffv1', '-pix_fmt', 'yuv444p', OUT], stdin=subprocess.PIPE)
enc.stdin.write(F.tobytes()); enc.stdin.close(); enc.wait(); print('ok')
