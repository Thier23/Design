import sys, numpy as np, subprocess
from scipy.io import wavfile
src, out, VA, VB, E = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:6]); XT=list(map(float, sys.argv[6:]))
sr, x = wavfile.read(src); x = x.astype(np.float32) / 32768.0
if x.ndim == 1: x = np.stack([x, x], 1)
def seg(a, b): return x[int(a*sr):int(b*sr)].copy()
a = seg(0.29, 0.29 + VB + 0.05)           # song up to the cut (downbeat VB)
end = seg(178.68 - 0.05, 178.68 + (E - VB) + 0.6)
n = int(0.05 * sr); fo = np.linspace(1, 0, n)[:, None]
y = np.concatenate([a[:-n], a[-n:] * fo + end[:n] * (1 - fo), end[n:]])
y = y[:int(E * sr)]
f = int(0.6 * sr); y[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.5
rng = np.random.default_rng(3)
def whoosh(t, d=0.55, g=0.16):
    m = int(d * sr); nz = rng.standard_normal((m, 2)).astype(np.float32)
    k = np.exp(-((np.linspace(-1, 1, m)) ** 2) * 3)[:, None]
    lp = np.zeros_like(nz); c = 0
    for i in range(m):  # sweeping one-pole lowpass
        al = 0.04 + 0.5 * (i / m); c = c + al * (nz[i] - c); lp[i] = c
    s = int((t - d * .6) * sr); e = min(len(y), s + m); y[s:e] += (lp * k * g)[:e - s]
whoosh(VA); whoosh(VB)
for x_ in XT: whoosh(x_)
wavfile.write(out + '.raw.wav', sr, (np.clip(y, -1, 1) * 32767).astype(np.int16))
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', out + '.raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', out], check=True)
print(out, len(y) / sr)
