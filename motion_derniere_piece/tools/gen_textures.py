"""Génère les textures procédurales : plateau bois, ombres de store (light leak), icônes détourées."""
import sys, numpy as np
from PIL import Image, ImageFilter
src, out = sys.argv[1], sys.argv[2]
rng = np.random.default_rng(7)

def smooth_noise(h, w, sy, sx):
    g = rng.standard_normal((h // sy + 3, w // sx + 3)).astype(np.float32)
    im = Image.fromarray(((g - g.min()) / (g.max() - g.min()) * 255).astype(np.uint8))
    im = im.resize(((w // sx + 3) * sx, (h // sy + 3) * sy), Image.BICUBIC).crop((0, 0, w, h))
    return np.asarray(im).astype(np.float32) / 255.0

# ---------- Bois (1300 x 1480 pour la parallaxe) ----------
W, H = 1300, 1480
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
warp = (smooth_noise(H, W, 220, 420) - .5) * 26
fib = smooth_noise(H, W, 2, 180) * .55 + smooth_noise(H, W, 1, 60) * .45
rings = .5 + .5 * np.sin((yy + warp) * 0.045 + smooth_noise(H, W, 30, 500) * 9)
streak = np.clip((smooth_noise(H, W, 3, 420) - .62) * 4, 0, 1)
fine = smooth_noise(H, W, 1, 14)
v = 0.5 * fib + 0.12 * rings ** 2 + 0.38 * fine - 0.35 * streak
v = (v - v.mean()) / v.std()
patch = smooth_noise(H, W, 300, 400) - .5
base = np.array([158, 140, 119], np.float32)
cool = np.array([128, 120, 112], np.float32)
mixc = np.clip(.5 + patch * 1.2, 0, 1)[..., None]
col = base * mixc + cool * (1 - mixc)
col = col * (1 + v[..., None] * 0.075)
grain = rng.standard_normal((H, W, 1)).astype(np.float32) * 3.0
col = np.clip(col + grain, 0, 255).astype(np.uint8)
Image.fromarray(col).save(f"{out}/wood.jpg", quality=93)

# ---------- Ombres de store : bandes diagonales douces ----------
SW, SH = 2000, 2000
yy, xx = np.mgrid[0:SH, 0:SW].astype(np.float32)
ang = np.deg2rad(-33)
u = xx * np.cos(ang) - yy * np.sin(ang)
period = 470.0
ph = (u % period) / period
band = np.clip((np.abs(ph - .5) - .14) / .16, 0, 1)   # 1 = ombre
a = (band * 255).astype(np.uint8)
sh = Image.fromarray(a).filter(ImageFilter.GaussianBlur(40))
rgba = np.zeros((SH, SW, 4), np.uint8); rgba[..., 0:3] = (22, 16, 12); rgba[..., 3] = (np.asarray(sh) * .56).astype(np.uint8)
Image.fromarray(rgba).save(f"{out}/blinds.png", optimize=True)

# ---------- Icônes réseaux sociaux détourées depuis l'affiche ----------
im = Image.open(src).convert("RGB")
for i, cx in enumerate([867, 925, 982, 1040]):
    sa = np.array(im.crop((cx - 32, 1207, cx + 32, 1271)).convert("RGBA"))
    dist = (255 - sa[:, :, :3].astype(int)).max(2)
    sa[:, :, 3] = np.clip(dist * 3, 0, 255).astype(np.uint8)
    Image.fromarray(sa).save(f"{out}/icon_{i}.png")
print("ok")
