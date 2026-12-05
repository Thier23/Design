# HAFIZ-TECH "printed" on the case backs: KLT planar tracking (homography) per shot, print shading from the
# material, finger occlusion (YCrCb skin matte), footage-matched softness + motion blur. Works on the cleaned
# source plate (576x1024) so the print goes through the same restoration/upscale/grade as the footage.
import cv2, numpy as np, subprocess, sys, json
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

