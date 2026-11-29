"""Affiche « La dernière pièce » — Décembre. Génère poster.svg + poster.html (1080x1350, 4:5)."""
import math, random

W, H = 1080, 1350
S = 168                 # taille d'une pièce
COLS, ROWS = 4, 3
GX, GY = 92, 540        # origine de la grille
ROT = -4                # rotation de la grille (degrés)
MONTHS = ["JAN", "FÉV", "MARS", "AVR", "MAI", "JUIN", "JUIL", "AOÛT", "SEPT", "OCT", "NOV", "DÉC"]

RED, RED_D = "#B3121D", "#8C0D15"
INK, PAPER, PIECE = "#141414", "#EEE9E2", "#FAF8F4"

# Tenons : +1 = la pièce du haut/gauche porte le tenon
random.seed(12)
hz = [[random.choice([1, -1]) for c in range(COLS)] for r in range(ROWS - 1)]
vt = [[random.choice([1, -1]) for c in range(COLS - 1)] for r in range(ROWS)]
# Fixe la forme de DÉC : tenon vers le haut, mortaise à gauche → silhouette lisible
hz[1][3] = -1   # bas de NOV -> mortaise, donc DÉC a un tenon vers le haut
vt[2][2] = 1    # NOV->DÉC : OCT porte le tenon, DÉC a une mortaise à gauche

TAB = [(0.40, 0), ("C", (0.44, 0), (0.45, 0.05), (0.41, 0.09)),
       ("C", (0.35, 0.17), (0.39, 0.25), (0.5, 0.25)),
       ("C", (0.61, 0.25), (0.65, 0.17), (0.59, 0.09)),
       ("C", (0.55, 0.05), (0.56, 0), (0.60, 0))]

def edge(p0, p1, s):
    """Segment p0->p1 ; s=+1 tenon vers l'extérieur (sens horaire), -1 mortaise, 0 bord droit."""
    if s == 0:
        return f"L{p1[0]:.2f},{p1[1]:.2f}"
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    nx, ny = dy, -dx                       # normale extérieure (y vers le bas, sens horaire)
    P = lambda u, v: (p0[0] + dx*u + nx*v*s, p0[1] + dy*u + ny*v*s)
    out = []
    a = P(*TAB[0]); out.append(f"L{a[0]:.2f},{a[1]:.2f}")
    for seg in TAB[1:]:
        pts = [P(*q) for q in seg[1:]]
        out.append("C" + " ".join(f"{x:.2f},{y:.2f}" for x, y in pts))
    out.append(f"L{p1[0]:.2f},{p1[1]:.2f}")
    return "".join(out)

def piece_path(r, c, ox=0, oy=0):
    x, y = ox, oy
    top = 0 if r == 0 else -hz[r-1][c]
    bottom = 0 if r == ROWS-1 else hz[r][c]
    left = 0 if c == 0 else -vt[r][c-1]
    right = 0 if c == COLS-1 else vt[r][c]
    return (f"M{x},{y}" + edge((x, y), (x+S, y), top) + edge((x+S, y), (x+S, y+S), right)
            + edge((x+S, y+S), (x, y+S), bottom) + edge((x, y+S), (x, y), left) + "Z")

def house_icon(cx, cy, k=1.0, col="#fff"):
    # pictogramme maison + clé de voûte (porte) — trait
    w = 46*k
    return (f'<g fill="none" stroke="{col}" stroke-width="{3.2*k:.1f}" stroke-linejoin="round" stroke-linecap="round">'
            f'<path d="M{cx-w/2},{cy} L{cx},{cy-w*0.48} L{cx+w/2},{cy}"/>'
            f'<path d="M{cx-w*0.36},{cy-w*0.12} V{cy+w*0.42} H{cx+w*0.36} V{cy-w*0.12}"/>'
            f'<path d="M{cx-w*0.1},{cy+w*0.42} V{cy+w*0.14} H{cx+w*0.1} V{cy+w*0.42}"/></g>')

# ---------- Pièces de la grille ----------
grid = []
for r in range(ROWS):
    for c in range(COLS):
        i = r*COLS + c
        if i == 11:
            continue
        x, y = GX + c*S, GY + r*S
        d = piece_path(r, c, x, y)
        cx, cy = x + S/2, y + S/2
        grid.append(f'<path d="{d}" class="pc"/>')
        grid.append(f'<text x="{cx}" y="{cy+11}" class="m-hi">{MONTHS[i]}</text>'
                    f'<text x="{cx}" y="{cy+10}" class="m">{MONTHS[i]}</text>')
# Empreinte de l'emplacement vide (DÉC)
slot = piece_path(2, 3, GX + 3*S, GY + 2*S)

gcx, gcy = GX + COLS*S/2, GY + ROWS*S/2
# ---------- Pièce DÉCEMBRE (flottante) ----------
dec_local = piece_path(2, 3, -S/2, -S/2)
DX, DY, DR = 895, 1035, 13

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>
  <style>
    .pc {{ fill:{PIECE}; stroke:#D0C8BC; stroke-width:1.3; }}
    .m  {{ font:600 21px 'Barlow Condensed', 'Inter', sans-serif; letter-spacing:3px; fill:#C9C1B6; text-anchor:middle; }}
    .m-hi {{ font:600 21px 'Barlow Condensed', 'Inter', sans-serif; letter-spacing:3px; fill:#FFFFFF; text-anchor:middle; }}
    .eyebrow {{ font:600 20px 'Inter', sans-serif; letter-spacing:5px; fill:{INK}; }}
    .h1 {{ font:700 148px 'Barlow Condensed', sans-serif; letter-spacing:-1px; fill:{INK}; }}
    .sub {{ font:500 31px 'Inter', sans-serif; letter-spacing:.2px; fill:{INK}; }}
    .body {{ font:400 23px 'Inter', sans-serif; fill:#4A4642; }}
    .cta-h {{ font:700 40px 'Barlow Condensed', sans-serif; letter-spacing:1.5px; fill:{INK}; }}
    .cta {{ font:400 22px 'Inter', sans-serif; fill:#4A4642; }}
    .small {{ font:600 17px 'Inter', sans-serif; letter-spacing:3px; fill:{INK}; }}
    .brand {{ font:700 22px 'Barlow Condensed', sans-serif; letter-spacing:4px; fill:{INK}; }}
    .red {{ fill:{RED}; }}
  </style>
  <filter id="sh-grid" x="-10%" y="-10%" width="120%" height="125%">
    <feDropShadow dx="0" dy="3" stdDeviation="2.5" flood-color="#3A2E22" flood-opacity=".16"/>
    <feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#3A2E22" flood-opacity=".10"/>
  </filter>
  <filter id="sh-dec" x="-60%" y="-60%" width="220%" height="220%">
    <feDropShadow dx="10" dy="26" stdDeviation="18" flood-color="#2A0A0A" flood-opacity=".30"/>
    <feDropShadow dx="2" dy="5" stdDeviation="3" flood-color="#2A0A0A" flood-opacity=".22"/>
  </filter>
  <linearGradient id="red-g" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#C8202A"/><stop offset="1" stop-color="{RED_D}"/>
  </linearGradient>
  <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/>
    <feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .05 0"/></filter>
  <radialGradient id="vig" cx=".5" cy=".45" r=".75">
    <stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#3A2E22" stop-opacity=".10"/>
  </radialGradient>
</defs>

<!-- FOND -->
<rect width="{W}" height="{H}" fill="{PAPER}"/>
<rect width="{W}" height="{H}" filter="url(#grain)"/>
<rect width="{W}" height="{H}" fill="url(#vig)"/>

<!-- BLOC TITRE -->
<g id="titre">
  <rect x="92" y="104" width="34" height="3" class="red"/>
  <text x="140" y="113" class="eyebrow">DÉCEMBRE 2026</text>
  <text x="86" y="262" class="h1">LA DERNIÈRE</text>
  <text x="86" y="396" class="h1">PIÈCE<tspan class="red">.</tspan></text>
  <text x="92" y="462" class="sub">Le moment idéal pour <tspan class="red" font-weight="700">conclure</tspan>.</text>
</g>

<!-- PUZZLE : 11 mois assemblés -->
<g id="puzzle" transform="rotate({ROT} {gcx} {gcy})">
  <path d="{slot}" fill="#E2DBD1" stroke="#D3CABD" stroke-width="1"/>
  <g filter="url(#sh-grid)">
    {''.join(g for g in grid if g.startswith('<path'))}
  </g>
  {''.join(g for g in grid if g.startswith('<text'))}
</g>

<!-- PIÈCE DÉCEMBRE -->
<g id="decembre" transform="translate({DX} {DY}) rotate({DR})">
  <path d="{dec_local}" fill="url(#red-g)" filter="url(#sh-dec)"/>
  <path d="{dec_local}" fill="none" stroke="#E0505A" stroke-opacity=".45" stroke-width="1.2"/>
  {house_icon(0, -14, 0.95)}
  <text x="0" y="52" font-family="Barlow Condensed, sans-serif" font-weight="700" font-size="34" letter-spacing="5" fill="#fff" text-anchor="middle">DÉC</text>
</g>

<!-- MESSAGE + CTA -->
<g id="message">
  <text x="92" y="1188" class="cta-h">BON MOIS DE DÉCEMBRE<tspan class="red">.</tspan></text>
  <text x="92" y="1226" class="cta">Acheter, construire, finaliser : terminez l’année en beauté</text>
  <text x="92" y="1256" class="cta">et profitez de nos <tspan font-weight="700" fill="{INK}">dernières offres de l’année</tspan>.</text>
</g>

<!-- SIGNATURE (à remplacer par le logo et les coordonnées réelles) -->
<g id="signature">
  <line x1="92" y1="1288" x2="{W-92}" y2="1288" stroke="{INK}" stroke-opacity=".18"/>
  {house_icon(108, 1318, 0.55, INK)}
  <text x="132" y="1325" class="brand">VOTRE AGENCE</text>
  <text x="{W-92}" y="1325" class="small" text-anchor="end">+000 00 000 00 00  ·  VOTRESITE.COM</text>
</g>
</svg>'''

open("poster.svg", "w", encoding="utf-8").write(svg)
html = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Inter:wght@400;500;600;700&display=block" rel="stylesheet">
<style>html,body{{margin:0;background:{PAPER}}} svg{{display:block}}</style></head><body>{svg}</body></html>'''
open("poster.html", "w", encoding="utf-8").write(html)
print("ok")
