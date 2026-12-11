import numpy as np, json, subprocess, sys, math
from PIL import Image, ImageFilter
from scipy.ndimage import gaussian_filter, maximum_filter, minimum_filter
W, H = 1920, 1080
D_ = '/tmp/claude-0/-home-user-Design/bbf59fbf-3476-51ff-a2f8-25befe56fa4e/scratchpad/espoir/'
SRC = sys.argv[1]; OUT = sys.argv[2]
ONLY = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
a = np.memmap(D_ + 'all.rgb', dtype=np.uint8, mode='r').reshape(-1, H, W, 3)
N = a.shape[0]
REF = 330
ref = a[REF].astype(np.float32)

def redness(f): return f[..., 0] - np.maximum(f[..., 1], f[..., 2])
def lum(f): return f.mean(-1)
def close3(m):
    im = Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8))
    c = im.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3))
    return np.maximum(m, np.asarray(c).astype(np.float32) / 255)

# ---------- reference alphas ----------
redA = np.zeros((H, W), np.float32)
r = redness(ref)
redA[670:784, 590:1500] = np.clip((r[670:784, 590:1500] - 4) / 26, 0, 1)
redA = close3(redA)
plate_ref = np.load(D_ + 'plate330.npy')
grayA = np.zeros((H, W), np.float32)
Dr = plate_ref - lum(ref)
grayA[572:664, 1139:1212] = np.clip((Dr[572:664, 1139:1212] - 28) / 40, 0, 1)
grayA[:, 1211:] = 0
grayA = close3(grayA)

def rows_of(A, x0, x1):
    ys = np.where(A[:, x0:x1 + 1].max(1) > 0.5)[0]; return ys.min(), ys.max()
Oy0, Oy1 = rows_of(redA, 764, 845)
Sy0, Sy1 = rows_of(grayA, 1142, 1209)
sS = (Oy1 - Oy0) / (Sy1 - Sy0)
print('O rows', Oy0, Oy1, 'S rows', Sy0, Sy1, 'scale', sS)

# letters: (kind, src x0, src x1, target dx)   red letters keep same rows
L = [('r', 1101, 1172, 0.9),      # E (ELIXIR E)
     ('s', 1140, 1211, None),     # S from N'SIKAN
     ('r', 603, 676, 654.5),      # P
     ('r', 763, 848, 571.5),      # O
     ('r', 1361, 1389, 67.2),     # I
     ('r', 1393, 1479, 65.6)]     # R
# S mapping: target ref coords -> source ref coords
S_tl = 1178.1; S_tr = 1248.2
S_scx = (1142 + 1209) / 2; S_tcx = (S_tl + S_tr) / 2
def S_src(x, y):
    return S_scx + (x - S_tcx) / sS, Sy1 + (y - Oy1) / sS
def S_box():
    return S_tcx + (1140 - S_scx) * sS - 2, S_tcx + (1211 - S_scx) * sS + 2, Oy1 - (Sy1 - 572) * sS, Oy1 + (664 - Sy1) * sS

def target_box(k):
    kind, x0, x1, dx = L[k]
    if kind == 's': return S_box()
    return x0 + dx, x1 + dx, 670, 784

# ---------- bilinear sampling ----------
def bil(img, X, Y):
    X = np.clip(X, 0, img.shape[1] - 1.001); Y = np.clip(Y, 0, img.shape[0] - 1.001)
    x0 = X.astype(np.int32); y0 = Y.astype(np.int32); fx = X - x0; fy = Y - y0
    if img.ndim == 3: fx = fx[..., None]; fy = fy[..., None]
    a00 = img[y0, x0]; a01 = img[y0, x0 + 1]; a10 = img[y0 + 1, x0]; a11 = img[y0 + 1, x0 + 1]
    return (a00 * (1 - fx) + a01 * fx) * (1 - fy) + (a10 * (1 - fx) + a11 * fx) * fy

# ---------- ESPOIR alpha in ref coords + ghosts per letter ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def letter_alpha_ref(k, X, Y):
    kind, x0, x1, dx = L[k]
    bx0, bx1, by0, by1 = target_box(k)
    inside = (X >= bx0) & (X <= bx1) & (Y >= by0) & (Y <= by1)
    if kind == 's':
        sx, sy = S_src(X, Y); A = bil(grayA, sx, sy)
    else:
        sx, sy = X - dx, Y; A = bil(redA, sx, sy) * ((sx >= x0) & (sx <= x1))
    return A * inside, sx, sy

GS, GDX, GDY, GK = 0.89, 16, 29, 16.5
ghosts = []
for k in range(6):
    A, _, _ = letter_alpha_ref(k, xx, yy)
    rx = (xx - 960 - GDX) / GS + 960; ry = (yy - 540 - GDY) / GS + 540
    g = bil(A, rx, ry)
    g = np.asarray(Image.fromarray((g * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))).astype(np.float32) / 255
    ghosts.append(g * GK)
ghosts = np.stack(ghosts, -1)
AEL = redA.copy(); AEL[:, :1090] = 0
rx_ = (xx - 960 - GDX) / GS + 960; ry_ = (yy - 540 - GDY) / GS + 540
gEL = gaussian_filter(bil(AEL, rx_, ry_), 2) * GK

# interior sample points for LUT
pr_y, pr_x = np.where(redA[:, 600:1070] > 0.99); pr_x = pr_x + 600
sel = np.linspace(0, len(pr_x) - 1, 2500).astype(int); pr_x, pr_y = pr_x[sel].astype(np.float32), pr_y[sel].astype(np.float32)
ps_y, ps_x = np.where(grayA > 0.99)
sel = np.linspace(0, len(ps_x) - 1, 1200).astype(int); ps_x, ps_y = ps_x[sel].astype(np.float32), ps_y[sel].astype(np.float32)

# ---------- camera transform (ref -> frame) from P letter ----------
def p_moments(f, box):
    x0, x1, y0, y1 = box
    c = f[y0:y1, x0:x1].astype(np.float32)
    A = np.clip((redness(c) - 4) / 26, 0, 1)
    ys, xs = np.mgrid[y0:y1, x0:x1]
    w = A.sum(); cx = (A * xs).sum() / w; cy = (A * ys).sum() / w
    sx = np.sqrt((A * (xs - cx) ** 2).sum() / w); sy = np.sqrt((A * (ys - cy) ** 2).sum() / w)
    return cx, cy, sx, sy
tr = json.load(open(D_ + 'track.json'))
ref_m = p_moments(a[REF], (600, 680, 670, 772))
T = {}
for i in range(246, N):
    o = tr[str(i)]
    m = p_moments(a[i], (o['px0'] - 4, o['px1'] + 5, o['pt'] - 4, o['pb'] + 5))
    s = (m[2] / ref_m[2] + m[3] / ref_m[3]) / 2
    T[i] = [m[0], m[1], s]
arr = np.array([T[i] for i in range(246, N)])
sm = arr.copy()
for j in range(len(arr)):
    lo, hi = max(0, j - 3), min(len(arr), j + 4); sm[j] = arr[lo:hi].mean(0)
for j, i in enumerate(range(246, N)): T[i] = sm[j]
c0 = np.array([T[i] for i in range(246, 250)]).mean(0)
for i in range(200, 246): T[i] = c0
def fwd(i, x, y):
    cx, cy, s = T[i]; return cx + s * (x - ref_m[0]), cy + s * (y - ref_m[1])
def inv(i, X, Y):
    cx, cy, s = T[i]; return ref_m[0] + (X - cx) / s, ref_m[1] + (Y - cy) / s

# ---------- entry animation ----------
F0 = 214
def anim(k, t):
    s0 = F0 / 60 + 0.045 * k; d = 0.22
    p = min(1, max(0, (t - s0) / d)); e = 1 - (1 - p) ** 3
    return p, e

def ease_params(k, t):
    p, e = anim(k, t)
    return e, math.radians(20) * (1 - e), -18 * (1 - e), 1 + 0.12 * (1 - e)

def process(i):
    f = a[i].astype(np.float32)
    t = i / 60
    s = T[i][2]
    # work region in frame coords
    X0, Y0 = fwd(i, 1060, 560); X1, Y1 = fwd(i, 1720, 880)
    X0, Y0, X1, Y1 = int(X0), int(Y0), int(X1) + 1, int(Y1) + 1
    X0 = max(X0, 0); Y0 = max(Y0, 0); X1 = min(X1, W); Y1 = min(Y1, H)
    reg = f[Y0:Y1, X0:X1].copy()
    gy, gx = np.mgrid[Y0:Y1, X0:X1].astype(np.float32)
    rx, ry = inv(i, gx, gy)
    # plate: local cubic fit on a bigger window
    wx0, wy0 = fwd(i, 1000, 560); wx1, wy1 = fwd(i, 1720, 920)
    wx0, wy0, wx1, wy1 = max(int(wx0), 0), max(int(wy0), 0), min(int(wx1), W), min(int(wy1), H)
    win = f[wy0:wy1:3, wx0:wx1:3]; Lw = lum(win); Sw = win.max(-1) - win.min(-1)
    sy_, sx_ = np.mgrid[wy0:wy1:3, wx0:wx1:3].astype(np.float32)
    def B(x, y):
        x = (x - 1350) / 400; y = (y - 740) / 200
        return np.stack([np.ones_like(x), x, y, x * x, x * y, y * y, x ** 3, x * x * y, x * y * y, y ** 3], -1)
    msk = Sw < 9
    for it in range(5):
        cfit, *_ = np.linalg.lstsq(B(sx_[msk], sy_[msk]), Lw[msk], rcond=None)
        pred = B(sx_, sy_) @ cfit
        msk = (Sw < 9) & (np.abs(Lw - pred) < 2.5)
    pl = B(gx, gy) @ cfit
    tint = (win[msk].mean(0) - Lw[msk].mean())  # small RGB tint of the background
    plate = pl[..., None] + tint[None, None, :]
    # erase masks
    rr = redness(reg); sat = reg.max(-1) - reg.min(-1)
    redzone = (rx >= 1075) & (rx <= 1600) & (ry >= 630) & (ry <= 870)
    if i < 250: redzone = (rx >= 1075) & (rx <= 1710) & (ry >= 560) & (ry <= 875)
    overlay = (sat > 40) & (rr < 15) & (i >= 380)
    let = np.clip((rr - 4) / 18, 0, 1) * redzone if i >= 250 else np.clip((rr - 2) / 6, 0, 1) * redzone
    er = maximum_filter(let, 7)
    gx_ = bil(gEL, rx, ry)
    er = np.maximum(er, maximum_filter((gx_ > 0.6).astype(np.float32), 5))
    if i < 250:
        rect = ((rx >= 1075) & (rx <= 1710) & (ry >= 670) & (ry <= 840)).astype(np.float32)
        er = np.maximum(er, rect)
    er = np.clip(gaussian_filter(er, 1.0) * 1.6, 0, 1)
    er[overlay] = 0
    res = reg - plate
    bgm = (np.abs(res.mean(-1)) < 22) & (sat < 15)
    w = (1 - er) * bgm
    corr = gaussian_filter(res * w[..., None], (14, 14, 0)) / (gaussian_filter(w, 14)[..., None] + 1e-4)
    fill = plate + corr
    out = reg * (1 - er[..., None]) + fill * er[..., None]
    # letters
    op_ghost = np.zeros(reg.shape[:2], np.float32)
    # LUT for S recolor from current frame
    qx, qy = fwd(i, pr_x, pr_y); rc = bil(f, qx, qy); rl = lum(rc)
    qx2, qy2 = fwd(i, ps_x, ps_y); sl = lum(bil(f, qx2, qy2))
    P = np.linspace(2, 98, 25)
    srcp = np.percentile(sl, P); dstp = np.percentile(rl, P)
    order = np.argsort(rl); rl_s = rl[order]; rc_s = rc[order]
    bins = np.linspace(rl_s[0], rl_s[-1], 40)
    lut = np.array([rc_s[(rl_s >= bins[j]) & (rl_s <= bins[j + 1])].mean(0) if ((rl_s >= bins[j]) & (rl_s <= bins[j + 1])).any() else [np.nan] * 3 for j in range(39)])
    bc = (bins[:-1] + bins[1:]) / 2; ok = ~np.isnan(lut[:, 0]); lut = lut[ok]; bc = bc[ok]
    pc = [np.polyfit(rl, rc[:, c], 3) for c in range(3)]
    gain = rl.mean() / max(1, lum(bil(ref, pr_x, pr_y)).mean())
    for k in range(6):
        e, th, ty, sc = ease_params(k, t)
        if e <= 0: continue
        kind, x0, x1, dx = L[k]
        bx0, bx1, by0, by1 = target_box(k)
        px, py = (bx0 + bx1) / 2, by1 - 6   # pivot bottom centre
        # inverse of anim: r = pivot + R(th)*sc*(r0 - pivot) + (0,ty)
        ux, uy = rx - px, ry - py - ty
        cth, sth = math.cos(-th), math.sin(-th)
        r0x = px + (cth * ux - sth * uy) / sc; r0y = py + (sth * ux + cth * uy) / sc
        A, sx, sy = letter_alpha_ref(k, r0x, r0y)
        A = A * e
        if A.max() <= 0: continue
        qx, qy = fwd(i, sx, sy)
        col = bil(f, qx, qy)
        if kind == 's':
            pv = bil(plate.mean(-1), qx - X0, qy - Y0)
            Acur = np.clip((pv - lum(col) - 28) / 40, 0, 1) * (A > 0)
            A = np.where(A > 0, np.minimum(1, Acur) * e, 0) if i < 290 else A
            l = np.interp(gaussian_filter(lum(col), 0.8), srcp, dstp)
            l = np.clip(l, dstp[0], dstp[-1])
            col = np.stack([np.polyval(pc[c], l) for c in range(3)], -1)
        else:
            sc_ = col.max(-1) - col.min(-1)
            cont = (sc_ > 40) & (redness(col) < 15)
            Acur = np.clip((redness(col) - 4) / 26, 0, 1) * e
            A = np.where(cont, A, np.maximum(np.minimum(Acur, maximum_filter(A, 3)), minimum_filter(A, 5)))
            bad = (redness(col) < 20)
            if bad.any():
                rcol = bil(ref, sx, sy) * gain
                col[bad] = rcol[bad]
        g = bil(ghosts[..., k], rx, ry) * e
        out = out - (g * (1 - A))[..., None] * 0  # ghost added below
        op_ghost += g
        out = out * (1 - A[..., None]) + col * A[..., None]
    # ghost: darken background only where no ESPOIR letter covers (recompute total alpha)
    Atot = np.zeros(reg.shape[:2], np.float32)
    for k in range(6):
        e, th, ty, sc = ease_params(k, t)
        if e <= 0: continue
        bx0, bx1, by0, by1 = target_box(k); px, py = (bx0 + bx1) / 2, by1 - 6
        ux, uy = rx - px, ry - py - ty; cth, sth = math.cos(-th), math.sin(-th)
        r0x = px + (cth * ux - sth * uy) / sc; r0y = py + (sth * ux + cth * uy) / sc
        A, _, _ = letter_alpha_ref(k, r0x, r0y); Atot = np.maximum(Atot, A * e)
    gmask = (1 - Atot) * (~overlay)
    out = out - (op_ghost * gmask)[..., None]
    # overlays on top
    out[overlay] = reg[overlay]
    f[Y0:Y1, X0:X1] = out
    return np.clip(f, 0, 255).astype(np.uint8)

if ONLY:
    for i in ONLY:
        Image.fromarray(process(i)).save(D_ + f'o_{i}.png')
    sys.exit()
ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '60', '-i', '-',
                       '-i', SRC, '-map', '0:v', '-map', '1:a', '-c:v', 'ffv1', '-pix_fmt', 'rgb24', '-c:a', 'copy', OUT], stdin=subprocess.PIPE)
for i in range(N):
    fr = process(i) if i >= F0 else np.asarray(a[i])
    ff.stdin.write(fr.tobytes())
    if i % 60 == 0: print(i, flush=True)
ff.stdin.close(); ff.wait()
