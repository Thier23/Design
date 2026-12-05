# HAFIZ-TECH — Apple accessories spot. Compositor (base footage + titles + in-screen logo + end card)
# usage: python3 comp.py OUT.mkv [--scale 0.5] [--textless] [--frames a:b]
import cv2, numpy as np, subprocess, sys, math, json, argparse
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ap = argparse.ArgumentParser(); ap.add_argument('out'); ap.add_argument('--scale', type=float, default=1.0)
ap.add_argument('--textless', action='store_true'); ap.add_argument('--frames', default=None)
ap.add_argument('--png', default=None)
A = ap.parse_args()
SC = A.scale; W, H = int(2160*SC)//2*2, int(3840*SC)//2*2; FPS = 30
WK = '/tmp/claude-0/s/414186223719/scratchpad/work/'
FD = '/usr/share/fonts/opentype/inter/'
def font(name, px): return ImageFont.truetype(FD+name, max(8, int(px*SC)))

# ---------------- palette (sampled from official logo) ----------------
BLUE = (18, 49, 148); CYAN = (74, 161, 206); NAVY_TXT = (10, 22, 58); WHITE = (255, 255, 255)
NIGHT0 = (5, 8, 16); NIGHT1 = (9, 30, 86); METAL = (191, 197, 206)

# ---------------- edit decision list (source frames @30fps) ----------------
EDL = [('A', 0, 142, 1.0), ('B', 142, 267, 1.0), ('K', 361, 376, 1.0), ('C1', 399, 432, 1.0), ('C2', 462, 484, 1.0),
       ('L', 575, 608, 0.8), ('T', 664, 682, 1.0), ('S', 735, 788, 1.0), ('R', 791, 818, 1.0), ('E', 886, 886, 'hold'),
       ('F', 887, 975, 1.0), ('X', 982, 1008, 1.0), ('G', 1030, 1577, 1.0)]
E_LEN = 96; END_LEN = 240
plan = []  # per output frame: (seg, src_float)
for name, a, b, sp in EDL:
    if sp == 'hold':
        plan += [(name, float(a))]*E_LEN; continue
    n = int(round((b-a)/sp))
    plan += [(name, a+k*sp) for k in range(n)]
BASE_N = len(plan); TOTAL = BASE_N + END_LEN
starts = {}
for i, (s, _) in enumerate(plan): starts.setdefault(s, i)
T_ = lambda f: f/FPS
markers = {k: round(v/FPS, 3) for k, v in starts.items()}; markers['END'] = round(BASE_N/FPS, 3); markers['TOTAL'] = round(TOTAL/FPS, 3)
json.dump(markers, open(WK+'markers.json', 'w'), indent=1)

# ---------------- easing ----------------
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def eo_expo(x): x = clamp(x); return 1 if x >= 1 else 1-2**(-10*x)
def eio_cubic(x): x = clamp(x); return 4*x**3 if x < .5 else 1-(-2*x+2)**3/2
def ei_cubic(x): x = clamp(x); return x**3
def eo_cubic(x): x = clamp(x); return 1-(1-x)**3
def prog(t, t0, d): return clamp((t-t0)/d)

# ---------------- compositing helpers ----------------
def over(dst, rgba, x, y, opacity=1.0):
    """alpha-over an RGBA uint8 array onto dst (H,W,3 uint8) at integer x,y"""
    h, w = rgba.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(dst.shape[1], x+w), min(dst.shape[0], y+h)
    if x1 <= x0 or y1 <= y0 or opacity <= 0: return
    s = rgba[y0-y:y1-y, x0-x:x1-x]; a = s[..., 3:4].astype(np.float32)/255*opacity
    d = dst[y0:y1, x0:x1].astype(np.float32)
    dst[y0:y1, x0:x1] = (d*(1-a)+s[..., :3].astype(np.float32)*a+.5).astype(np.uint8)

# ---------------- logo layers ----------------
LOGO = {k: np.array(Image.open(WK+f'logo/{k}.png')) for k in ['H', 'AFIZ', 'TECH', 'PLUG']}
BB = (148, 219, 3798, 1154)  # bbox in 3x logo space
for k in LOGO: LOGO[k] = LOGO[k][BB[1]:BB[3], BB[0]:BB[2]]
LW, LH = BB[2]-BB[0], BB[3]-BB[1]
# cable path in cropped 3x logo space (plug -> cable -> down into the H of TECH)
CABLE = np.array([[2800, 135], [3300, 135], [3540, 135], [3610, 180], [3628, 260], [3628, 560]], float)

def render_logo(width, t, tl):
    """timeline tl: dict with H, AFIZ, TECH, PLUG start times; sweep time"""
    s = width/LW; hh = int(LH*s)
    out = np.zeros((hh, width, 4), np.float32)
    xs = np.linspace(0, 1, width)[None, :]
    def comp(layer, m):
        L = cv2.resize(LOGO[layer], (width, hh), interpolation=cv2.INTER_AREA).astype(np.float32)
        a = (L[..., 3]/255)*m
        out[..., :3] = out[..., :3]*(1-a[..., None])+L[..., :3]*a[..., None]
        out[..., 3] = 1-(1-out[..., 3])*(1-a)
    # H: radial-ish reveal (scale from its centre) + opacity
    pH = eo_expo(prog(t, tl['H'], 0.7))
    if pH > 0:
        comp('H', np.full((hh, width), pH, np.float32))
    pP = eo_cubic(prog(t, tl['PLUG'], 0.5))
    if pP > 0: comp('PLUG', np.full((hh, width), pP, np.float32))
    for layer, key, x0, x1 in (('AFIZ', 'AFIZ', 0.11, 0.62), ('TECH', 'TECH', 0.60, 1.0)):
        p = eio_cubic(prog(t, tl[key], 0.7))
        if p > 0:
            soft = 0.06; e = x0+(x1-x0+soft)*p
            comp(layer, np.clip((e-xs)/soft, 0, 1).repeat(hh, 0))
    rgba = np.dstack([out[..., :3], out[..., 3:]*255])
    # light sweep (adds luminance inside the logo alpha only)
    ps = prog(t, tl['sweep'], 0.55)
    if 0 < ps < 1:
        yy = np.linspace(0, 1, hh)[:, None]
        pos = -0.3+1.6*eio_cubic(ps)
        band = np.exp(-((xs+yy*0.35-pos)/0.06)**2)
        rgba[..., :3] += (255-rgba[..., :3])*(band[..., None]*0.75)*(rgba[..., 3:]/255)
    return np.clip(rgba, 0, 255).astype(np.uint8), s

def cable_pulse(width, t, t0, dur=0.6):
    """glowing dot travelling along the USB cable; returns (x,y,intensity) in logo px"""
    p = prog(t, t0, dur)
    if p <= 0 or p >= 1: return None
    pts = CABLE*(width/LW); seg = np.linalg.norm(np.diff(pts, axis=0), axis=1); cum = np.r_[0, np.cumsum(seg)]
    d = eio_cubic(p)*cum[-1]; k = min(len(seg)-1, np.searchsorted(cum, d)-1); k = max(k, 0)
    f = (d-cum[k])/max(seg[k], 1e-6); xy = pts[k]+(pts[k+1]-pts[k])*f
    return xy, math.sin(math.pi*p)

# ---------------- H contour for the beam trace ----------------
Hal = LOGO['H'][..., 3]
_c, _ = cv2.findContours((Hal > 128).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
HCONT = max(_c, key=cv2.contourArea).reshape(-1, 2).astype(np.float32)

# ---------------- titles ----------------
class Title:
    def __init__(self, lines, t_in, t_out, x, y, size=150, color=NAVY_TXT, label='HAFIZ-TECH', stagger_line=0.12):
        self.t_in, self.t_out = t_in, t_out; self.x, self.y = int(x*SC), int(y*SC)
        self.f = font('InterDisplay-Bold.otf', size); self.lf = font('Inter-SemiBold.otf', 40)
        self.color = color; self.label = label; self.size = size*SC; self.stl = stagger_line
        self.lines = []
        for ln in lines:
            chars = []; cx = 0
            for ch in ln:
                bb = self.f.getbbox(ch); adv = self.f.getlength(ch) - 0.01*size*SC
                if ch != ' ':
                    im = Image.new('RGBA', (int(self.f.getlength(ch))+int(10*SC), int(self.size*1.35)), (0, 0, 0, 0))
                    ImageDraw.Draw(im).text((int(4*SC), 0), ch, font=self.f, fill=color+(255,))
                    chars.append((cx, np.array(im)))
                cx += adv
            self.lines.append((chars, int(cx)))
        # label
        txt = ' '.join(label) if label else ''
        im = Image.new('RGBA', (int(self.lf.getlength(txt))+20, int(60*SC)), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((0, 0), txt, font=self.lf, fill=CYAN+(255,)); self.lab = np.array(im)
    def draw(self, fr, t):
        if t < self.t_in-0.01 or t > self.t_out+0.6: return
        lt = t-self.t_in; ex = ei_cubic(prog(t, self.t_out, 0.45))
        lh = int(self.size*1.08); y0 = self.y + int(70*SC)
        # accent bar + label
        pb = eo_expo(prog(lt, 0.0, 0.8)); bw = int(90*SC*pb)
        if bw > 0:
            a = 1-ex
            if a > 0.02:
                bar = np.zeros((max(2, int(7*SC)), bw, 4), np.uint8); bar[..., :3] = CYAN; bar[..., 3] = 255
                over(fr, bar, self.x, self.y+int(16*SC), a)
            over(fr, self.lab, self.x+int(120*SC)+int(30*SC*(1-pb)), self.y, opacity=pb*(1-ex))
        for li, (chars, wline) in enumerate(self.lines):
            yb = y0+li*lh-int(60*SC*ex)
            for ci, (cx, im) in enumerate(chars):
                p = eo_expo(prog(lt, 0.15+li*self.stl+ci*0.022, 0.9))
                if p <= 0: continue
                dy = int((1-p)*self.size*0.9)
                h = im.shape[0]; vis = h-dy  # clip at line box bottom -> rise-from-mask
                if vis <= 0: continue
                over(fr, im[:vis], self.x+int(cx), yb+dy, opacity=min(1, p*1.4)*(1-ex))


class Lower:
    """single-line kinetic words on a frosted-glass pill (legible over any footage)"""
    def __init__(self, words, t_in, t_out, y, size=104, gap=' ', step=0.12):
        self.t_in, self.t_out = t_in, t_out; f = font('InterDisplay-Bold.otf', size); self.size = size*SC; self.step = step
        gap = f.getlength(gap); self.words = []; x = 0
        for w in words:
            im = text_img(w, f, NAVY_TXT); self.words.append((x, im)); x += im.shape[1]+gap
        self.tw = int(x-gap); self.th = int(self.size*1.35)
        px, py = int(70*SC), int(38*SC); self.pw, self.ph = self.tw+2*px, self.th+2*py
        self.x = (W-self.pw)//2; self.y = int(y*SC); self.px, self.py = px, py
        m = Image.new('L', (self.pw*2, self.ph*2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, self.pw*2-1, self.ph*2-1), radius=self.ph, fill=255)
        self.m = np.array(m.resize((self.pw, self.ph), Image.LANCZOS)).astype(np.float32)[..., None]/255
    def draw(self, fr, t):
        if t < self.t_in or t > self.t_out+0.5: return
        lt = t-self.t_in; pin = eo_expo(prog(lt, 0, 0.8)); ex = ei_cubic(prog(t, self.t_out, 0.4)); op = pin*(1-ex)
        x, y = self.x, self.y+int((1-pin)*30*SC)
        reg = fr[y:y+self.ph, x:x+self.pw].astype(np.float32)
        bl = cv2.GaussianBlur(reg, (0, 0), 28*SC)
        glass = bl*0.42+np.array([246, 248, 252], np.float32)*0.58
        a = self.m*op
        fr[y:y+self.ph, x:x+self.pw] = np.clip(reg*(1-a)+glass*a, 0, 255).astype(np.uint8)
        # hairline highlight on top edge
        for i, (wx, im) in enumerate(self.words):
            p = eo_expo(prog(lt, 0.25+i*self.step, 0.8))
            if p > 0: over(fr, im, x+self.px+int(wx), y+self.py+int((1-p)*18*SC), p*(1-ex))
        # cyan dots between words

# ---------------- in-screen logo animation (shot E) ----------------
QS = np.load(WK+'quad_src.npy')*(W/576)  # TL,TR,BR,BL in output px
SW, SH = int(900*SC), int(1950*SC)
inset = 0.028
src_q = np.float32([[-SW*inset, -SH*inset*0.46], [SW*(1+inset), -SH*inset*0.46], [SW*(1+inset), SH*(1+inset*0.46)], [-SW*inset, SH*(1+inset*0.46)]])
HM = cv2.getPerspectiveTransform(src_q, QS.astype(np.float32))
smask = np.zeros((SH, SW), np.uint8); r = int(SW*0.14)
cv2.rectangle(smask, (r, 0), (SW-r, SH), 255, -1); cv2.rectangle(smask, (0, r), (SW, SH-r), 255, -1)
for cx, cy in ((r, r), (SW-r, r), (r, SH-r), (SW-r, SH-r)): cv2.circle(smask, (cx, cy), r, 255, -1, cv2.LINE_AA)
SMASK_W = cv2.warpPerspective(smask, HM, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32)/255
SCR_TL = dict(H=1.05, PLUG=1.55, AFIZ=1.45, TECH=1.75, sweep=2.35)
def screen_content(t):
    """t: local time in shot E (0..3.2s). returns RGB float screen image (SH,SW,3) and emissive level"""
    img = np.zeros((SH, SW, 3), np.float32)
    lw = int(SW*0.80); lx = (SW-lw)//2; s = lw/LW; lh = int(LH*s); ly = int(SH*0.47)-lh//2
    # white bloom from H centre: 1.30 -> 1.85
    pb = eio_cubic(prog(t, 1.30, 0.6))
    if pb > 0:
        cx, cy = lx+int(0.06*lw), ly+lh//2
        yy, xx = np.mgrid[0:SH, 0:SW]; d = np.hypot(xx-cx, (yy-cy)*0.85)
        R = pb*SH*1.15; edge = np.clip((R-d)/(SW*0.25), 0, 1)
        bg = np.array([250, 251, 253], np.float32)
        img = img*(1-edge[..., None])+bg*edge[..., None]
    # cyan beam: thin horizontal line expanding from centre, 0.30 -> 0.85, then collapses into the H trace
    pbeam = prog(t, 0.30, 0.55); fade = 1-prog(t, 0.85, 0.35)
    if pbeam > 0 and fade > 0:
        half = eo_expo(pbeam)*SW*0.42; yb = ly+lh//2
        beam = np.zeros((SH, SW), np.float32); cv2.line(beam, (int(SW/2-half), yb), (int(SW/2+half), yb), 1.0, max(1, int(3*SC)), cv2.LINE_AA)
        glow = cv2.GaussianBlur(beam, (0, 0), 14*SC)*3.0
        img += (beam+glow)[..., None]*np.array(CYAN, np.float32)[None, None]*fade*1.3
    # H contour trace 0.55 -> 1.35 (cyan, glowing), fades as fill arrives
    ptr = prog(t, 0.55, 0.8); ftr = 1-prog(t, 1.35, 0.4)
    if ptr > 0 and ftr > 0:
        pts = HCONT*s+[lx, ly]; n = max(2, int(len(pts)*eio_cubic(ptr)))
        tr = np.zeros((SH, SW), np.float32)
        cv2.polylines(tr, [pts[:n].astype(np.int32)], False, 1.0, max(1, int(3*SC)), cv2.LINE_AA)
        head = pts[n-1]; cv2.circle(tr, (int(head[0]), int(head[1])), int(6*SC), 1.0, -1, cv2.LINE_AA)
        glow = cv2.GaussianBlur(tr, (0, 0), 10*SC)*2.5
        col = np.array(CYAN, np.float32)
        img = img + (tr+glow)[..., None]*col*ftr*(1-0.6*pb)
    # logo
    if t >= SCR_TL['H']:
        L, _ = render_logo(lw, t, SCR_TL)
        a = L[..., 3:4].astype(np.float32)/255
        reg = img[ly:ly+L.shape[0], lx:lx+lw]
        img[ly:ly+L.shape[0], lx:lx+lw] = reg*(1-a)+L[..., :3]*a
        pp = cable_pulse(lw, t, 1.85, 0.6)
        if pp:
            (px, py), inten = pp; g = np.zeros((SH, SW), np.float32)
            cv2.circle(g, (int(lx+px), int(ly+py)), int(5*SC), 1.0, -1, cv2.LINE_AA)
            g = g + cv2.GaussianBlur(g, (0, 0), 9*SC)*3
            img += g[..., None]*np.array([150, 230, 255], np.float32)*inten
    # transition: dim to match the always-on lock screen of the next shot (2.95 -> 3.2)
    dim = 1-0.82*eio_cubic(prog(t, 2.92, 0.28))
    return np.clip(img*dim, 0, 255), pb

def shot_E(fr, t):
    sc, pb = screen_content(t)
    warped = cv2.warpPerspective(sc, HM, (W, H), flags=cv2.INTER_LINEAR)
    m = SMASK_W[..., None]
    base = fr.astype(np.float32)
    refl = base*m  # glass reflections of the black plate are kept additively
    out = base*(1-m)+warped*m+refl*0.55
    # light spill on table/bezel (emissive)
    lum = warped.mean(-1, keepdims=True)
    if lum.max() > 5:
        small = cv2.resize(warped*m, (W//8, H//8), interpolation=cv2.INTER_AREA)
        spill = cv2.resize(cv2.GaussianBlur(small, (0, 0), 18), (W, H))
        out += spill*0.22*(1-m)
    out = np.clip(out, 0, 255)
    # slow push-in toward the screen
    z = 1.0+0.075*eio_cubic(t/3.2); cx, cy = QS[:, 0].mean(), QS[:, 1].mean()*0.85+H*0.5*0.15
    M = np.float32([[z, 0, cx*(1-z)], [0, z, cy*(1-z)]])
    return cv2.warpAffine(out.astype(np.uint8), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

# ---------------- end card ----------------
def icon_pin(px, col):
    k = 4; S = px*k; im = Image.new('L', (S, int(S*1.3)), 0); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, S, S), fill=255); d.polygon([(S*0.12, S*0.68), (S*0.88, S*0.68), (S*0.5, S*1.28)], fill=255)
    d.ellipse((S*0.31, S*0.31, S*0.69, S*0.69), fill=0)
    a = np.array(im.resize((px, int(px*1.3)), Image.LANCZOS)); return np.dstack([np.full(a.shape+(3,), col, np.uint8), a])
def icon_phone(px, col):
    k = 4; S = px*k; w = int(S*0.62); im = Image.new('L', (S, S), 0); d = ImageDraw.Draw(im)
    x0 = (S-w)//2; lw = int(S*0.13)
    d.rounded_rectangle((x0, 0, x0+w, S-1), radius=int(S*0.14), fill=255)
    d.rounded_rectangle((x0+lw, lw, x0+w-lw, S-1-lw), radius=int(S*0.08), fill=0)
    d.rounded_rectangle((S//2-int(S*0.1), int(lw*1.6), S//2+int(S*0.1), int(lw*2.4)), radius=int(S*0.03), fill=255)
    a = np.array(im.resize((px, px), Image.LANCZOS)); return np.dstack([np.full(a.shape+(3,), col, np.uint8), a])
def text_img(txt, f, col, track=0.0):
    w = int(f.getlength(txt)+len(txt)*abs(track)+20); h = int(f.size*1.4)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if track == 0: d.text((0, 0), txt, font=f, fill=col+(255,))
    else:
        x = 0
        for ch in txt: d.text((x, 0), ch, font=f, fill=col+(255,)); x += f.getlength(ch)+track
    a = np.array(im); bb = Image.fromarray(a[..., 3]).getbbox()
    return a[:, :bb[2]+2] if bb else a

# QR (WhatsApp) extracted from the poster: crop + binarise + nearest-neighbour upscale (no regeneration)
_p = cv2.imread('/root/.claude/uploads/7b4fe2c7-b471-5ad3-a35d-1620941e28da/220de5d0-image.png', cv2.IMREAD_GRAYSCALE)
_q = _p[905:1035, 680:800]
_ys, _xs = np.where(_q < 110); _q = _q[_ys.min():_ys.max()+1, _xs.min():_xs.max()+1]
QRBIN = ((_q > 128)*255).astype(np.uint8)

class EndCard:
    def __init__(self):
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        g = (yy/H)[..., None]
        bg = np.array(NIGHT1, np.float32)*(1-g)**1.3+np.array(NIGHT0, np.float32)*(1-(1-g)**1.3)
        self.bg = bg; self.yy, self.xx = yy, xx
        # tech lines layer (static), pulses animated along them
        L = np.zeros((H, W), np.float32); rng = np.random.default_rng(3); self.paths = []
        for i in range(9):
            y = rng.uniform(0.1, 0.95)*H; x = rng.choice([-50, W+50]); pts = [(x, y)]
            dirx = 1 if x < 0 else -1
            for _ in range(4):
                x += dirx*rng.uniform(0.12, 0.35)*W
                pts.append((x, y))
                if rng.random() < 0.6:
                    dy = rng.choice([-1, 1])*rng.uniform(0.03, 0.08)*H; x += dirx*abs(dy); y += dy; pts.append((x, y))
            pts = np.array(pts, np.float32); self.paths.append(pts)
            cv2.polylines(L, [pts.astype(np.int32)], False, 1.0, max(1, int(2*SC)), cv2.LINE_AA)
            for p in pts[1:-1]: cv2.circle(L, (int(p[0]), int(p[1])), int(5*SC), 1.0, max(1, int(2*SC)), cv2.LINE_AA)
        self.lines = L
        # typography
        f1 = font('InterDisplay-Bold.otf', 128); f2 = font('Inter-SemiBold.otf', 92); f3 = font('Inter-Medium.otf', 72)
        fl = font('Inter-SemiBold.otf', 46)
        self.items = []  # (rgba, x, y, t_in)
        cx = W//2
        def add(img, y, t_in, x=None):
            xx = cx-img.shape[1]//2 if x is None else int(x*SC)
            self.items.append([img, xx, int(y*SC), t_in])
        add(text_img('POUR VOUS EN PROCURER,', f1, WHITE), 1370, 1.25)
        add(text_img('UNE SEULE ADRESSE !', f1, CYAN), 1525, 1.40)
        add(text_img('A D R E S S E', fl, METAL), 1810, 1.85)
        add(icon_pin(int(78*SC), CYAN), 1905, 1.95)
        add(text_img('Gare SAMSUNG – Treichville', f2, WHITE), 2035, 2.05)
        add(text_img('Box 315-316', f2, WHITE), 2155, 2.15)
        add(text_img("Abidjan – Côte d’Ivoire", f3, METAL), 2280, 2.25)
        # contacts: QR left, numbers right (left-aligned)
        NX = 640
        add(icon_phone(int(60*SC), CYAN), 2528, 2.45, x=NX)
        add(text_img('C O N T A C T S', fl, METAL), 2536, 2.45, x=NX+80)
        sz = 124
        while font('InterDisplay-Bold.otf', sz).getlength('+225 07 07 97 62 94') > 1220*SC: sz -= 2
        fp = font('InterDisplay-Bold.otf', sz)
        add(text_img('+225 07 07 97 62 94', fp, WHITE), 2640, 2.60, x=NX)
        add(text_img('+225 01 01 01 28 95', fp, WHITE), 2800, 2.75, x=NX)
        self.div = (int(1745*SC), int(2440*SC))
        self.cw, self.ch = int(1640*SC), int(560*SC); self.cy = int(600*SC)
        card = Image.new('L', (self.cw*2, self.ch*2), 0); ImageDraw.Draw(card).rounded_rectangle((0, 0, self.cw*2-1, self.ch*2-1), radius=int(70*SC*2), fill=255)
        self.card_a = np.array(card.resize((self.cw, self.ch), Image.LANCZOS)).astype(np.float32)/255
        sh = np.zeros((self.ch+int(300*SC), self.cw+int(300*SC)), np.float32)
        sh[int(190*SC):int(190*SC)+self.ch, int(150*SC):int(150*SC)+self.cw] = self.card_a
        self.shadow = cv2.GaussianBlur(sh, (0, 0), 45*SC)
        self.ltl = dict(H=0.55, PLUG=1.05, AFIZ=0.85, TECH=1.1, sweep=1.75)
        # WhatsApp QR block
        qs = int(300*SC); q = cv2.resize(QRBIN, (qs, qs), interpolation=cv2.INTER_NEAREST)
        pad = int(22*SC); blk = np.full((qs+2*pad, qs+2*pad, 4), 255, np.uint8); blk[pad:pad+qs, pad:pad+qs, :3] = q[..., None]
        m = Image.new('L', (blk.shape[1]*2, blk.shape[0]*2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, blk.shape[1]*2-1, blk.shape[0]*2-1), radius=int(24*SC*2), fill=255)
        blk[..., 3] = np.array(m.resize((blk.shape[1], blk.shape[0]), Image.LANCZOS)); self.qr = blk
        self.qrlab = text_img('WhatsApp', font('Inter-SemiBold.otf', 44), WHITE)
    def draw(self, t):
        fr = self.bg.copy()
        # drifting cyan glow behind logo
        gx = W*0.5+math.sin(t*0.6)*W*0.06; gy = self.cy+self.ch*0.5
        glow = np.exp(-(((self.xx-gx)/(W*0.55))**2+((self.yy-gy)/(H*0.22))**2))
        fr += glow[..., None]*np.array(CYAN, np.float32)*0.22*eo_cubic(prog(t, 0, 1.2))
        # tech lines with travelling pulses
        la = 0.07*eo_cubic(prog(t, 0.2, 1.5))
        fr += self.lines[..., None]*np.array(CYAN, np.float32)*la
        pul = np.zeros((H//4, W//4), np.float32)
        for i, pts in enumerate(self.paths):
            seg = np.linalg.norm(np.diff(pts, axis=0), axis=1); cum = np.r_[0, np.cumsum(seg)]
            d = ((t*0.35+i*0.137) % 1.0)*cum[-1]; k = max(0, min(len(seg)-1, np.searchsorted(cum, d)-1))
            p = pts[k]+(pts[k+1]-pts[k])*((d-cum[k])/max(seg[k], 1e-6))
            cv2.circle(pul, (int(p[0]/4), int(p[1]/4)), max(1, int(3*SC)), 1.0, -1, cv2.LINE_AA)
        pul = cv2.resize(cv2.GaussianBlur(pul, (0, 0), 3), (W, H))
        fr += pul[..., None]*np.array(CYAN, np.float32)*0.9*la/0.07
        fr = np.clip(fr, 0, 255).astype(np.uint8)
        # card: rises 40px + scale-in feel via opacity, 0.15 -> 0.85
        pc = eo_expo(prog(t, 0.15, 0.9)); cy = self.cy+int((1-pc)*60*SC); cx = (W-self.cw)//2
        if pc > 0:
            sh = self.shadow; sx, sy = cx-int(150*SC), cy-int(150*SC)
            shr = np.dstack([np.zeros(sh.shape+(3,), np.uint8), (np.clip(sh*0.55*pc, 0, 1)*255).astype(np.uint8)])
            over(fr, shr, sx, sy)
            card = np.dstack([np.full((self.ch, self.cw, 3), 255, np.uint8), (self.card_a*255).astype(np.uint8)])
            over(fr, card, cx, cy, pc)
            lw = int(self.cw*0.86); L, s = render_logo(lw, t, self.ltl)
            over(fr, L, cx+(self.cw-lw)//2, cy+(self.ch-L.shape[0])//2, pc)
            pp = cable_pulse(lw, t, 1.3, 0.55)
            if pp:
                (px, py), inten = pp; g = np.zeros((int(80*SC), int(80*SC)), np.float32); c = g.shape[0]//2
                cv2.circle(g, (c, c), int(7*SC), 1.0, -1, cv2.LINE_AA); g = np.clip(g+cv2.GaussianBlur(g, (0, 0), 10*SC)*2, 0, 1)
                gl = np.dstack([np.full(g.shape+(3,), (170, 235, 255), np.uint8), (g*255*inten).astype(np.uint8)])
                over(fr, gl, cx+(self.cw-lw)//2+int(px)-c, cy+(self.ch-L.shape[0])//2+int(py)-c)
        # text items: rise + fade
        for img, x, y, t_in in self.items:
            p = eo_expo(prog(t, t_in, 0.9))
            if p > 0: over(fr, img, x, y+int((1-p)*40*SC), p)
        # dividers
        for yv, t0 in ((self.div[0], 1.7), (self.div[1], 2.35)):
            p = eo_expo(prog(t, t0, 0.9)); hw = int(260*SC*p)
            if hw > 0: cv2.line(fr, (W//2-hw, yv), (W//2+hw, yv), (60, 90, 140), max(1, int(2*SC)), cv2.LINE_AA)
        # QR
        pq = eo_expo(prog(t, 2.6, 0.9))
        if pq > 0:
            qx = int(200*SC); qy = int(2540*SC); over(fr, self.qr, qx, qy+int((1-pq)*30*SC), pq)
            over(fr, self.qrlab, qx+(self.qr.shape[1]-self.qrlab.shape[1])//2, qy+self.qr.shape[0]+int(16*SC), pq)
        return fr

# ---------------- source decoding: cleaned plate -> restoration -> upscale -> grade ----------------
VF = ("hqdn3d=1.2:1.2:3.5:3.5,scale=1152:2048:flags=lanczos,cas=0.55,"
      f"scale={W}:{H}:flags=lanczos,curves=all='0/0 0.25/0.225 0.62/0.76 1/1',eq=saturation=1.04,unsharp=5:5:0.35:5:5:0")
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', WK+'clean5.mkv', '-vf', VF, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
FS = W*H*3; cur = -1; buf = {}
def get_src(i):
    global cur
    while cur < i:
        b = dec.stdout.read(FS)
        if len(b) < FS: return buf[cur]
        cur += 1; buf[cur] = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        for k in list(buf):
            if k < cur-2: del buf[k]
    return buf[i]

# grain: precomputed luminance grain plates (subtle 35mm-like)
rng = np.random.default_rng(11)
GR = [cv2.GaussianBlur(rng.standard_normal((H, W)).astype(np.float32), (0, 0), 0.7*SC+0.3)*2.6 for _ in range(6)]
GR = [g.astype(np.int16)[..., None] for g in GR]

G0 = markers['G']
titles = [] if A.textless else [
    Lower('L’excellence technologique'.split(), 0.6, 4.35, 2780),
    Lower('Chaque détail compte'.split(), markers['B']+0.3, markers['B']+3.1, 2780),
    Lower('Protégez ce qui compte'.split(), markers['C1']+0.2, markers['L']+1.9, 2780),
]
words = [] if A.textless else [Lower(['Technologie.', 'Protection.', 'Élégance.'], markers['F']+0.35, G0+1.15, 2780, gap='   ', step=0.5)]
END = EndCard()
_lf = font('Inter-Medium.otf', 34); MENTION = text_img('Visuels non contractuels', _lf, (70, 74, 82))
MENTION_SEGS = {'K', 'R', 'X', 'G'}

enc = None
if not A.png:
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '5.2',
                            '-x264-params', 'aq-mode=3:deblock=-1,-1', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
                            '-movflags', '+faststart', A.out], stdin=subprocess.PIPE)
fa, fb = (0, TOTAL) if not A.frames else map(int, A.frames.split(':'))
TRANS = 18  # radial reveal G -> end card (frames)
for n in range(TOTAL):
    if n < BASE_N:
        seg, sf = plan[n]; i0 = int(math.floor(sf)); a = sf-i0
        f0 = get_src(i0)
        if a > 1e-3:
            f1 = get_src(i0+1); fr = cv2.addWeighted(f0, 1-a, f1, a, 0)
        else: fr = f0.copy()
    if n < fa: continue
    if n >= fb: break
    t = n/FPS
    if n < BASE_N:
        if seg == 'E': fr = shot_E(fr, t-markers['E'])
    else:
        fr = END.draw(t-markers['END'])
    # transition into end card: circular reveal from the phone, with thin cyan rim
    if BASE_N-TRANS <= n < BASE_N+6:
        p = eio_cubic((n-(BASE_N-TRANS))/(TRANS+6))
        ec = END.draw(max(0, t-markers['END'])) if n < BASE_N else fr
        if n < BASE_N:
            cx, cy = W*0.5, H*0.47; R = p*math.hypot(W, H)*0.62
            d = np.hypot(END.xx-cx, END.yy-cy); m = np.clip((R-d)/(60*SC), 0, 1)[..., None]
            rim = np.exp(-((d-R)/(10*SC))**2)[..., None]*np.array(CYAN, np.float32)*0.9
            fr = np.clip(fr*(1-m)+ec*m+rim, 0, 255).astype(np.uint8)
    for T in titles+words: T.draw(fr, t)
    if (not A.textless) and n < BASE_N and plan[n][0] in MENTION_SEGS:
        over(fr, MENTION, int(160*SC), int(560*SC), 0.75)
    fr = np.clip(fr.astype(np.int16)+GR[n % 6], 0, 255).astype(np.uint8)
    if A.png: Image.fromarray(fr).save(f'{A.png}_{n:04d}.png')
    else: enc.stdin.write(fr.tobytes())
    if n % 100 == 0: print('frame', n, '/', TOTAL, flush=True)
if enc: enc.stdin.close(); enc.wait()
dec.kill(); print('done', TOTAL, json.dumps(markers))
