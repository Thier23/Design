"""Sound design synthétisé (aucune banque externe -> droits libres) calé sur la timeline de index.html."""
import sys, wave, numpy as np
SR, DUR = 48000, 12.5
N = int(SR * DUR)
L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(3)
t_all = np.arange(N) / SR

def add(sig, at, pan=0.0, gain=1.0):
    i = int(at * SR); sig = sig[: max(0, N - i)]
    gl, gr = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    L[i:i + len(sig)] += sig * gain * gl * 1.414; R[i:i + len(sig)] += sig * gain * gr * 1.414

def onepole(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); s = 0.0
    for i in range(len(x)): s = (1 - a) * x[i] + a * s; y[i] = s
    return y

def sweep_lp(x, f0, f1):  # filtre passe-bas à fréquence variable (whoosh)
    fc = np.geomspace(f0, f1, len(x)); a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); s = 0.0
    for i in range(len(x)): s = (1 - a[i]) * x[i] + a[i] * s; y[i] = s
    return y

def whoosh(d, f0, f1, peak=.6):
    n = int(d * SR); x = rng.standard_normal(n)
    y = sweep_lp(x, f0, f1) - onepole(x, 120)
    tt = np.linspace(0, 1, n); env = np.where(tt < peak, (tt / peak) ** 2, ((1 - tt) / (1 - peak)) ** 1.5)
    return y * env / (np.abs(y).max() + 1e-9)

def tok(f=880, d=.12):  # clic bois : bruit filtré + mode résonant
    n = int(d * SR); tt = np.arange(n) / SR
    body = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 55) + .5 * np.sin(2 * np.pi * f * 2.37 * tt) * np.exp(-tt * 80)
    click = onepole(rng.standard_normal(n), 3500) * np.exp(-tt * 260)
    return .7 * body + 1.6 * click

def bell(f, d=2.5, bright=1.0):
    n = int(d * SR); tt = np.arange(n) / SR; y = np.zeros(n)
    for r, a, k in [(1, 1, 2.2), (2.0, .45 * bright, 3.5), (3.01, .25 * bright, 5), (4.17, .12 * bright, 7)]:
        y += a * np.sin(2 * np.pi * f * r * tt) * np.exp(-tt * k)
    return y * np.minimum(1, tt / .003)

def thump(d=.5):
    n = int(d * SR); tt = np.arange(n) / SR
    f = 95 * np.exp(-tt * 9) + 48
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 7)

# --- Pad d'ambiance (ré majeur 9, chaleureux) ---
pad = np.zeros(N)
for f, a in [(73.42, .5), (146.83, .5), (220.0, .35), (277.18, .25), (329.63, .22), (369.99, .2)]:
    for det in (-0.6, 0.6):
        pad += a * np.sin(2 * np.pi * (f + det) * t_all + rng.uniform(0, 6))
pad *= (1 + .15 * np.sin(2 * np.pi * .25 * t_all))
pad_env = np.clip(t_all / 1.8, 0, 1) * np.clip((DUR - t_all) / 1.2, 0, 1)
pad_env *= 1 + .5 * np.clip((t_all - 9.25) / .6, 0, 1)      # s'ouvre après l'emboîtement
add(pad / np.abs(pad).max() * pad_env, 0, 0, .16)
shimmer = np.zeros(N)
for f in (739.99, 880.0, 1108.73):
    shimmer += np.sin(2 * np.pi * f * t_all) * (1 + np.sin(2 * np.pi * .4 * t_all + f)) / 2
add(shimmer / 3 * np.clip((t_all - 9.25) / 1.5, 0, 1) * np.clip((DUR - t_all) / 1.2, 0, 1), 0, 0, .035)

# --- Événements ---
add(whoosh(.6, 300, 3000, .7), .2, -.5, .32)                       # logo
add(whoosh(.35, 1500, 7000, .5), .55, -.2, .14)                    # filet vert
add(whoosh(.9, 2500, 9000, .35), .65, .2, .1)                      # surtitre
add(whoosh(.55, 150, 1200, .6), .85, 0, .3)                        # bandeau
for i in range(4): add(tok(1300 + 140 * i, .08), 1.6 + i * .09 + .12, .3 + .15 * i, .22)  # icônes
for i in range(11):                                                # pièces JAN -> NOV
    col = i % 4
    add(tok(700 + rng.uniform(-60, 60), .14), 1.45 + i * .19 + .3, -.45 + .3 * col, .42)
add(whoosh(.75, 400, 6000, .8), 3.5, 0, .36)                        # titre
add(bell(1174.66, 1.6, .6), 4.52, .4, .1)                          # point vert
add(whoosh(1.0, 200, 2600, .55), 5.2, .6, .42)                      # entrée DÉC
add(whoosh(.95, 300, 5000, .92), 8.33, .5, .32)                     # anticipation + trajectoire
add(thump(.6), 9.25, 0, .75)                                        # impact
add(tok(520, .2), 9.25, .3, .7)
for f, d in [(587.33, 0), (880.0, .03), (1174.66, .06), (1479.98, .09)]:
    add(bell(f, 3.2, .8), 9.27 + d, rng.uniform(-.4, .4), .085)

# --- Bus master : réverb légère + limiteur doux ---
def reverb(x):
    y = x.copy()
    for dly, g in [(.031, .22), (.047, .18), (.071, .14), (.113, .1), (.163, .07), (.229, .05)]:
        k = int(dly * SR); y[k:] += x[:-k] * g
    return y
L, R = reverb(L), reverb(np.roll(R, 37))
m = max(np.abs(L).max(), np.abs(R).max())
L, R = np.tanh(L / m * 1.3) * .89, np.tanh(R / m * 1.3) * .89
st = (np.stack([L, R], 1) * 32767).astype('<i2')
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
print('wav ok')
