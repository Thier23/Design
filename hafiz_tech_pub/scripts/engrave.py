import cv2, numpy as np
def engrave(f, al, ink, occl, tone, k=0.6):
    """Debossed logo, relief confined INSIDE the letterforms (no halo outside the glyphs)."""
    al = np.asarray(al, np.float32); occl = np.asarray(occl, np.float32)
    h = cv2.GaussianBlur(al, (0, 0), 0.7)
    gx = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3)/8; gy = cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3)/8
    inside = np.clip(al*1.4, 0, 1)
    sh = np.clip((gx+gy)*k*4, -0.22, 0.22)*occl*inside   # inner walls: shadow top-left, light bottom-right
    base = f*(1+sh)[..., None]*(1-0.06*al*occl)[..., None]
    A = (al*occl*tone)[..., None]
    return base*(1-A)+ink*A
