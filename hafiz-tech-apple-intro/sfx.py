# Bande son originale synthétisée (aucun échantillon externe, libre de droits) — 120 BPM, 16 s.
# python3 sfx.py  → audio_brut.wav (normalisé ensuite à -14 LUFS par ffmpeg)
import numpy as np, wave
SR = 48000; DUR = 20.0; N = int(SR * DUR)
rng = np.random.default_rng(7)
L = np.zeros(N); Rt = np.zeros(N)
BEAT = 0.5; T_CAR, T_GRID, T_APP, T_CTA = 3.0, 10.0, 13.0, 16.0

def add(sig, t, gain=1.0, pan=0.0):
    i = int(t * SR); sig = sig[: max(0, N - i)]
    l, r = np.sqrt((1 - pan) / 2), np.sqrt((1 + pan) / 2)
    L[i:i + len(sig)] += sig * gain * l; Rt[i:i + len(sig)] += sig * gain * r

def tt(d): return np.arange(int(d * SR)) / SR
def env(d, a, rel):
    x = tt(d); e = np.minimum(1, x / max(a, 1e-4)); return e * np.exp(-x / rel)

def lowpass(x, fc):  # filtre FFT doux
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / np.sqrt(1 + (f / fc) ** 4), len(x))
def bandpass(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / np.sqrt(1 + (lo / np.maximum(f, 1)) ** 4) / np.sqrt(1 + (f / hi) ** 4), len(x))

# ---------- instruments ----------
def kick():
    x = tt(.45); f = 48 + 110 * np.exp(-x * 28); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-x * 7) + .25 * np.sin(ph * 2) * np.exp(-x * 30)
def hat():
    x = tt(.06); n = rng.standard_normal(len(x)); n = np.diff(n, prepend=0); return n * np.exp(-x * 70) * .5
def clap():
    x = tt(.25); n = bandpass(rng.standard_normal(len(x)), 900, 5000)
    e = np.exp(-x * 18) + .6 * np.exp(-np.maximum(0, x - .012) * 40) * (x > .012)
    return n * e * .9
def impact(d=2.2):
    x = tt(d); f = 34 + 70 * np.exp(-x * 9); boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 2.2)
    n = lowpass(rng.standard_normal(len(x)), 2500) * np.exp(-x * 5) * .5
    return boom + n
def whoosh(d=.55, f0=400, f1=2600):
    x = tt(d); n = rng.standard_normal(len(x)); out = np.zeros(len(x))
    segs = 24; edges = np.linspace(0, len(x), segs + 1).astype(int)
    for k in range(segs):  # bande glissante
        c = f0 * (f1 / f0) ** (k / segs); seg = bandpass(n, c * .6, c * 1.6)[edges[k]:edges[k + 1]]
        out[edges[k]:edges[k + 1]] = seg
    e = np.sin(np.pi * np.clip(x / d, 0, 1)) ** 2
    return out * e * 1.4
def riser(d):
    x = tt(d); f = 180 * (8 ** (x / d)); s = np.sin(2 * np.pi * np.cumsum(f) / SR) * .25
    n = bandpass(rng.standard_normal(len(x)), 1500, 9000) * .35
    return (s + n) * (x / d) ** 2.2
def bell(f=1760, d=1.6):
    x = tt(d); return sum(a * np.sin(2 * np.pi * f * m * x) * np.exp(-x * k) for a, m, k in [(1, 1, 3), (.5, 2.76, 5), (.3, 5.4, 8)]) * .35
def pop(f=900):
    x = tt(.09); return np.sin(2 * np.pi * (f + 500 * np.exp(-x * 60)) * x) * np.exp(-x * 45)
def tone(f, d, a=.02, r=.3):
    x = tt(d); s = sum(np.sin(2 * np.pi * f * h * x + h) / h ** 1.4 for h in range(1, 6))
    e = np.minimum(1, x / a) * np.minimum(1, (d - x) / r); return s * np.clip(e, 0, 1)

# ---------- musique ----------
NOTE = lambda m: 440 * 2 ** ((m - 69) / 12)
CHORDS = {'A': [57, 61, 64, 69], 'F#m': [54, 57, 61, 66], 'D': [50, 57, 62, 66], 'E': [52, 56, 59, 64]}
PROG = ['A', 'A', 'F#m', 'D', 'A', 'F#m', 'D', 'A', 'F#m', 'E']  # 10 mesures de 2 s
for b, ch in enumerate(PROG):
    t0 = b * 2.0
    for m in CHORDS[ch]:
        add(lowpass(tone(NOTE(m), 2.15, a=.35, r=.4), 1800) * .045, t0, pan=(m % 3 - 1) * .4)
    root = NOTE(CHORDS[ch][0] - 24)
    if t0 >= T_CAR:
        for k in range(8):  # basse en croches
            add(lowpass(tone(root, .22, a=.005, r=.12), 400) * .22, t0 + k * .25)
add(lowpass(tone(NOTE(57), 1.4, a=.3, r=1.0), 1500) * .06, 18.6)  # accord final
for m in [61, 64, 69]: add(lowpass(tone(NOTE(m), 1.4, a=.3, r=1.0), 1500) * .045, 18.6)

# batterie : temps forts + hi-hat sur contretemps, coupure de tension avant le CTA
t = T_CAR
while t < 19.5 - 1e-6:
    if not (T_CTA - 1 <= t < T_CTA):
        add(kick(), t, .85)
        add(hat(), t + .25, .22, pan=.3)
        if int(round((t - T_CAR) / BEAT)) % 2 == 1: add(clap(), t, .32, pan=-.1)
    t += BEAT

# ---------- design sonore calé sur l'image ----------
add(impact(), 0.0, .9); add(bell(1318, 2.0), 0.02, .25)
add(whoosh(.5, 300, 2200), 0.5, .35, -.4)
add(bell(1760), 1.7, .32, .2)                          # reflet doré sur l'accroche
add(riser(1.1), 1.9, .5)
add(whoosh(.45, 2400, 300), 2.55, .35, .4)
add(impact(1.6), T_CAR, .75)
for i in range(7):                                     # entrée de chaque produit
    add(whoosh(.42, 500, 3200), T_CAR - .12 + i, .42, .6 if i % 2 else -.6)
add(pop(1600), T_CAR + 1.1, .12)                       # dépliage iPhone Duo
add(whoosh(.5, 3000, 400), T_GRID - .25, .4)
for i in range(7): add(pop(820 + 90 * i), T_GRID + .15 + i * .07 + .05, .22, (i % 3 - 1) * .5)
add(bell(2093, 1.2), T_GRID + .8, .2)
add(whoosh(.5, 2600, 400), T_APP - .25, .38); add(impact(1.2), T_APP, .45)
add(whoosh(.6, 300, 1800), T_APP + .1, .3, .5)                 # le téléphone entre
add(whoosh(1.0, 1800, 500), T_APP + 1.0, .16, -.2)             # défilement du catalogue
add(pop(1500), T_APP + .75, .2)                                # pastille
add(pop(2200), T_APP + 2.3, .3); add(bell(2637, .8), T_APP + 2.45, .22)  # tap + ajout au panier
add(riser(1.0), T_CTA - 1, .55); add(whoosh(.45, 2600, 400), T_CTA - .35, .35)
add(impact(2.4), T_CTA, .95); add(bell(1318, 2.2), T_CTA + .02, .3)
add(bell(1760), T_CTA + .9, .28, -.2)                  # reflet sur le logo
add(pop(1200), T_CTA + .75, .25)                       # apparition du bouton
for i in range(3): add(pop(700 + 120 * i), T_CTA + 1.0 + i * .12, .15, .3)

# ---------- réverbération légère + master ----------
ir_t = tt(1.4); ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 4.5); ir[0] = 0; ir /= np.sqrt((ir ** 2).sum())
def conv(x):
    n = len(x) + len(ir); F = np.fft.rfft(x, n) * np.fft.rfft(ir, n); return np.fft.irfft(F, n)[:len(x)]
L = L + .22 * conv(L); Rt = Rt + .22 * conv(Rt)
fade = np.ones(N); k = int(.5 * SR); fade[-k:] = np.linspace(1, 0, k) ** 2
st = np.stack([L * fade, Rt * fade], 1); st = np.tanh(st * 1.2) / 1.2
st /= np.abs(st).max() / .89
with wave.open('audio_brut.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype('<i2').tobytes())
print('audio_brut.wav ok')
