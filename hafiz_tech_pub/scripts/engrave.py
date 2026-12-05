import cv2, numpy as np
def engrave(f, al, ink, occl, tone, k=0.75):
    """Debossed (engraved) logo: relief shading from the logo height map, lit from top-left,
    recess ambient occlusion, light tone-on-tone ink. f float32 HxWx3, al HxW 0..1 (already faded), occl HxW."""
    al = np.asarray(al, np.float32); occl = np.asarray(occl, np.float32)
    h = cv2.GaussianBlur(al, (0, 0), 0.9)
    gx = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3)/8; gy = cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3)/8
    sh = np.clip(-(gx+gy)*k*4, -0.38, 0.38)*occl          # walls of the recess
    base = f*(1+sh)[..., None]*(1-0.07*h*occl)[..., None]  # lit edges + floor slightly darker
    A = (al*occl*tone)[..., None]
    return base*(1-A)+ink*A
