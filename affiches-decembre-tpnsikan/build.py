"""Série « Décembre » — TP N'SIKAN · Projet Espoir.
Génère 4 affiches 1080x1350 (4:5) : 01_puzzle, 02_brique, 03_calendrier, 04_plan.
Modifier CONFIG puis : python3 build.py && node render.js
"""
import random, calendar

CONFIG = {
    "annee": 2026,
    "telephone": "+225 07 00 07 77 66",
    "email": "info@tpnsikan.com",
    "signature": "Nous bâtissons la maison de vos rêves",
}
# Couleurs relevées sur le logo
BX, BX_L, BX_D = "#8A0A1F", "#A3132C", "#5E0614"   # bordeaux
VE, VE_D = "#48A431", "#2F7D1F"                     # vert
GR, GR_D = "#73716D", "#545250"                     # gris
INK, PAPER = "#1A1718", "#F3EFEA"
W, H = 1080, 1350
A = CONFIG["annee"]
MONTHS = ["JAN", "FÉV", "MARS", "AVR", "MAI", "JUIN", "JUIL", "AOÛT", "SEPT", "OCT", "NOV", "DÉC"]

HEAD = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=IBM+Plex+Mono:wght@400;500;600&display=block" rel="stylesheet">
<style>
{''.join(f"@font-face{{font-family:Pop;font-weight:{w};src:url(assets/fonts/poppins-latin-{w}-normal.woff2)}}" for w in (400,500,600,700,800))}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#ddd}}
.poster{{position:relative;width:{W}px;height:{H}px;overflow:hidden;font-family:Pop,sans-serif;color:{INK}}}
.abs{{position:absolute}}
.disp{{font-family:'Barlow Condensed',sans-serif;font-weight:800;text-transform:uppercase;line-height:.9;letter-spacing:-.5px}}
.eyebrow{{font:600 19px Pop;letter-spacing:5px;text-transform:uppercase}}
.grain{{position:absolute;inset:0;pointer-events:none;opacity:.5;mix-blend-mode:multiply}}
</style></head><body>'''
GRAIN = '''<svg class="grain" width="1080" height="1350"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .09 0"/></filter><rect width="100%" height="100%" filter="url(#gn)"/></svg>'''

def ico_phone(c, s=22):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
def ico_mail(c, s=22):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg>'
def ico_house(c, s=40, sw=2.2):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 48 48" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"><path d="M4 22 24 6l20 16"/><path d="M10 18v24h28V18"/><path d="M20 42V30h8v12"/></svg>'

def contacts(c, accent, size=20, gap=34):
    return (f'<div style="display:flex;align-items:center;gap:{gap}px;font:500 {size}px Pop;color:{c};letter-spacing:.3px">'
            f'<span style="display:flex;align-items:center;gap:10px">{ico_phone(accent)}{CONFIG["telephone"]}</span>'
            f'<span style="display:flex;align-items:center;gap:10px">{ico_mail(accent)}{CONFIG["email"]}</span></div>')

def page(body):
    return HEAD + f'<div class="poster" id="poster">{body}</div></body></html>'

# =====================================================================
# 01 — LA DERNIÈRE PIÈCE (puzzle)
# =====================================================================
def puzzle():
    S, COLS, ROWS = 166, 4, 3
    GX, GY, ROT = 96, 560, -4
    random.seed(12)
    hz = [[random.choice([1, -1]) for _ in range(COLS)] for _ in range(ROWS - 1)]
    vt = [[random.choice([1, -1]) for _ in range(COLS - 1)] for _ in range(ROWS)]
    hz[1][3], vt[2][2] = -1, 1
    TAB = [(0.40, 0), ((0.44, 0), (0.45, 0.05), (0.41, 0.09)), ((0.35, 0.17), (0.39, 0.25), (0.5, 0.25)),
           ((0.61, 0.25), (0.65, 0.17), (0.59, 0.09)), ((0.55, 0.05), (0.56, 0), (0.60, 0))]
    def edge(p0, p1, s):
        if s == 0: return f"L{p1[0]:.1f},{p1[1]:.1f}"
        dx, dy = p1[0]-p0[0], p1[1]-p0[1]; nx, ny = dy, -dx
        P = lambda u, v: (p0[0]+dx*u+nx*v*s, p0[1]+dy*u+ny*v*s)
        a = P(*TAB[0]); o = f"L{a[0]:.1f},{a[1]:.1f}"
        for seg in TAB[1:]: o += "C" + " ".join("%.1f,%.1f" % P(*q) for q in seg)
        return o + f"L{p1[0]:.1f},{p1[1]:.1f}"
    def path(r, c, x, y):
        t = 0 if r == 0 else -hz[r-1][c]; b = 0 if r == ROWS-1 else hz[r][c]
        l = 0 if c == 0 else -vt[r][c-1]; rt = 0 if c == COLS-1 else vt[r][c]
        return f"M{x},{y}"+edge((x,y),(x+S,y),t)+edge((x+S,y),(x+S,y+S),rt)+edge((x+S,y+S),(x,y+S),b)+edge((x,y+S),(x,y),l)+"Z"
    pcs, txt = [], []
    for r in range(ROWS):
        for c in range(COLS):
            i = r*COLS+c
            if i == 11: continue
            x, y = GX+c*S, GY+r*S
            pcs.append(f'<path d="{path(r,c,x,y)}" fill="#FBF9F6" stroke="#D3CBC0" stroke-width="1.3"/>')
            txt.append(f'<text x="{x+S/2}" y="{y+S/2+9}" fill="#fff" class="m">{MONTHS[i]}</text>'
                       f'<text x="{x+S/2}" y="{y+S/2+8}" fill="#C8BFB3" class="m">{MONTHS[i]}</text>')
    slot = path(2, 3, GX+3*S, GY+2*S); dec = path(2, 3, -S/2, -S/2)
    gcx, gcy = GX+COLS*S/2, GY+ROWS*S/2
    svg = f'''<svg class="abs" style="left:0;top:0" width="{W}" height="{H}">
<defs><style>.m{{font:700 22px 'Barlow Condensed';letter-spacing:3px;text-anchor:middle}}</style>
<filter id="s1" x="-10%" y="-10%" width="120%" height="125%"><feDropShadow dx="0" dy="3" stdDeviation="2.5" flood-color="#3A2E22" flood-opacity=".16"/><feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#3A2E22" flood-opacity=".10"/></filter>
<filter id="s2" x="-60%" y="-60%" width="220%" height="220%"><feDropShadow dx="10" dy="26" stdDeviation="18" flood-color="#2A0A0A" flood-opacity=".32"/><feDropShadow dx="2" dy="5" stdDeviation="3" flood-color="#2A0A0A" flood-opacity=".22"/></filter>
<linearGradient id="rg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BX_L}"/><stop offset="1" stop-color="{BX_D}"/></linearGradient></defs>
<g transform="rotate({ROT} {gcx} {gcy})"><path d="{slot}" fill="#E1D9CF" stroke="#D0C6B9"/><g filter="url(#s1)">{''.join(pcs)}</g>{''.join(txt)}</g>
<g transform="translate(893 1030) rotate(13)"><path d="{dec}" fill="url(#rg)" filter="url(#s2)"/>
<path d="{dec}" fill="none" stroke="#E0505A" stroke-opacity=".4" stroke-width="1.2"/>
<g transform="translate(-22 -48)">{ico_house("#fff", 44, 2.6).replace('<svg ','<svg x="0" y="0" ')}</g>
<text x="0" y="40" font-family="Barlow Condensed" font-weight="800" font-size="36" letter-spacing="5" fill="#fff" text-anchor="middle">DÉC</text></g></svg>'''
    body = f'''<div class="abs" style="inset:0;background:radial-gradient(120% 90% at 50% 40%,#F6F2EC 55%,#E6DFD5)"></div>{GRAIN}
<img class="abs" src="assets/logo.png" style="right:80px;top:58px;width:190px">
<div class="abs eyebrow" style="left:96px;top:96px;display:flex;align-items:center;gap:14px"><span style="width:34px;height:3px;background:{VE}"></span>Décembre {A}</div>
<div class="abs disp" style="left:90px;top:150px;font-size:150px">La dernière<br>pièce<span style="color:{BX}">.</span></div>
<div class="abs" style="left:96px;top:440px;font:500 30px Pop">Le moment idéal pour <b style="color:{BX};font-weight:700">conclure</b>.</div>
{svg}
<div class="abs" style="left:96px;top:1150px;width:700px">
  <div class="disp" style="font-size:44px;letter-spacing:1px;line-height:1">Bon mois de décembre<span style="color:{BX}">.</span></div>
  <div style="font:400 21px/1.5 Pop;color:#4A4543;margin-top:10px">Acheter, construire, finaliser : terminez l’année en beauté<br>et profitez de nos <b style="color:{INK};font-weight:600">dernières offres de l’année</b>.</div></div>
<div class="abs" style="left:96px;right:96px;top:1272px;border-top:1px solid rgba(26,23,24,.18);padding-top:20px;display:flex;justify-content:space-between;align-items:center">
  {contacts(INK, BX, 19)}<span style="font:600 15px Pop;letter-spacing:2px;color:{GR}">TP N’SIKAN · PROJET ESPOIR</span></div>'''
    return page(body)

# =====================================================================
# 02 — LA DERNIÈRE BRIQUE (mur aux couleurs du logo)
# =====================================================================
def brique():
    B, G = 150, 12                  # taille d'un bloc, joint
    cols = [BX, VE, GR]
    shade = {BX: (BX_L, BX_D), VE: ("#56B83C", VE_D), GR: ("#85837F", GR_D)}
    x0 = (W - (4*B + 3*G))//2
    rows_y = [892, 892-B-G, 892-2*(B+G)]   # bas -> haut (on construit de bas en haut)
    offs = [-30, 30, -30]
    blocks, k = [], 0
    for r in range(3):
        for c in range(4):
            i = r*4+c
            col = cols[(c + r) % 3]
            x, y = x0+offs[r]+c*(B+G), rows_y[r]
            if i == 11:
                slot = (x, y); continue
            l, d = shade[col]
            blocks.append(f'<g filter="url(#bs)"><rect x="{x}" y="{y}" width="{B}" height="{B}" rx="3" fill="url(#g{k})"/></g>'
                          f'<linearGradient id="g{k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{l}"/><stop offset="1" stop-color="{d}"/></linearGradient>'
                          f'<text x="{x+B/2}" y="{y+B/2+12}" class="bm">{MONTHS[i]}</text>')
            k += 1
    sx, sy = slot
    roof_y, apex = rows_y[2] - 40, 268
    svg = f'''<svg class="abs" style="left:0;top:0" width="{W}" height="{H}">
<defs><style>.bm{{font:800 34px 'Barlow Condensed';letter-spacing:3px;fill:rgba(255,255,255,.92);text-anchor:middle}}</style>
<filter id="bs" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#2A1A1A" flood-opacity=".22"/></filter>
<filter id="fs" x="-60%" y="-60%" width="220%" height="240%"><feDropShadow dx="6" dy="34" stdDeviation="20" flood-color="#2A0A0A" flood-opacity=".35"/></filter>
<linearGradient id="roof" x1="0" x2="1"><stop offset="0" stop-color="{BX_D}"/><stop offset=".5" stop-color="{BX_L}"/><stop offset="1" stop-color="{BX_D}"/></linearGradient>
<linearGradient id="dg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#B8183A"/><stop offset="1" stop-color="{BX_D}"/></linearGradient></defs>
<path d="M118 {roof_y} L540 {apex} L962 {roof_y}" fill="none" stroke="url(#roof)" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="{sx+3}" y="{sy+3}" width="{B-6}" height="{B-6}" rx="3" fill="none" stroke="{BX}" stroke-width="2.5" stroke-dasharray="9 8" opacity=".55"/>
{''.join(blocks)}
<line x1="{sx+B/2}" y1="{sy-118}" x2="{sx+B/2}" y2="{sy-14}" stroke="{BX}" stroke-width="2" stroke-dasharray="3 7" stroke-linecap="round" opacity=".7"/>
<path d="M{sx+B/2-9} {sy-26} l9 12 9-12" fill="none" stroke="{BX}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/>
<g transform="translate({sx+B/2+34} {sy-206}) rotate(9)" filter="url(#fs)">
<rect x="{-B/2}" y="{-B/2}" width="{B}" height="{B}" rx="3" fill="url(#dg)"/>
<text x="0" y="8" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="64" fill="#fff" letter-spacing="3">DÉC</text>
<text x="0" y="44" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="22" fill="rgba(255,255,255,.75)" letter-spacing="3">12 / 12</text></g>
</svg>'''
    body = f'''<div class="abs" style="inset:0;background:radial-gradient(110% 80% at 50% 45%,#FFFFFF 40%,#ECE7E1)"></div>{GRAIN}
<img class="abs" src="assets/logo.png" style="left:80px;top:62px;width:200px">
<div class="abs eyebrow" style="right:80px;top:96px;color:{GR_D};text-align:right">Bon mois<br>de <span style="color:{BX}">décembre</span></div>
{svg}
<div class="abs" style="left:80px;right:80px;top:1080px;text-align:center">
  <div class="disp" style="font-size:78px;line-height:.95">On pose la <span style="color:{BX}">dernière brique</span>.</div>
  <div style="font:400 22px/1.5 Pop;color:#4A4543;margin-top:16px">Achat, construction, finitions : décembre est le moment idéal pour <b style="color:{INK};font-weight:600">conclure votre projet</b> et profiter de nos dernières offres.</div></div>
<div class="abs" style="left:0;right:0;bottom:0;height:76px;background:{BX};display:flex;justify-content:center;align-items:center">{contacts("#fff", "#9BE07F", 19, 48)}</div>'''
    return page(body)

# =====================================================================
# 03 — CALENDRIER + VILLA (photo du catalogue)
# =====================================================================
def calendrier():
    first, ndays = calendar.monthrange(A, 12)       # lundi=0
    cells = [""]*first + [str(d) for d in range(1, ndays+1)]
    cells += [""]*(-len(cells) % 7)
    days = "".join(f'<div style="font:700 15px Pop;color:{GR};text-align:center">{d}</div>' for d in "LMMJVSD")
    grid = ""
    for i, d in enumerate(cells):
        st = f"color:{BX}" if i % 7 == 6 else ""
        if d == "1":
            grid += f'<div style="display:grid;place-items:center"><span style="background:{VE};color:#fff;border-radius:6px;width:40px;height:40px;display:grid;place-items:center">1</span></div>'
        elif d == str(ndays):
            grid += f'<div style="display:grid;place-items:center"><span style="border:2.5px solid {BX};color:{BX};border-radius:50%;width:44px;height:44px;display:grid;place-items:center">{d}</span></div>'
        else:
            grid += f'<div style="display:grid;place-items:center;{st}">{d}</div>'
    rings = "".join(f'<span style="width:12px;height:30px;border-radius:6px;background:linear-gradient(90deg,#9a9a9a,#f0f0f0 45%,#8a8a8a);box-shadow:0 2px 2px rgba(0,0,0,.3)"></span>' for _ in range(14))
    body = f'''<div class="abs" style="inset:0;background:{BX}"></div>
<div class="abs" style="left:0;top:0;width:{W}px;height:150px;background:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 72px">
  <img src="assets/logo.png" style="height:96px">
  <div class="eyebrow" style="color:{GR_D};text-align:right">Nouveau mois<br><span style="color:{BX}">Décembre {A}</span></div></div>
<div class="abs" style="left:0;top:150px;width:{W}px;height:620px;background:url(assets/villa.webp) 38% 60%/cover"></div>
<div class="abs" style="left:0;top:610px;width:{W}px;height:162px;background:linear-gradient(180deg,rgba(138,10,31,0),{BX})"></div>
<div class="abs" style="left:0;top:150px;width:{W}px;height:6px;background:{VE}"></div>
<!-- carte calendrier -->
<div class="abs" style="left:590px;top:610px;width:420px;height:420px;background:#fff;border-radius:14px;box-shadow:0 30px 60px rgba(30,0,5,.45),0 4px 10px rgba(30,0,5,.3);padding:40px 30px 26px">
  <div class="abs" style="left:26px;right:26px;top:-14px;display:flex;justify-content:space-between">{rings}</div>
  <div style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid {INK};padding-bottom:10px">
    <div class="disp" style="font-size:52px;color:{BX}">Décembre</div><div style="font:600 22px Pop;color:{GR}">{A}</div></div>
  <div style="display:grid;grid-template-columns:repeat(7,1fr);row-gap:9px;margin-top:14px;font:600 19px Pop;color:{INK}">{days}{grid}</div>
  <div style="display:flex;gap:18px;margin-top:14px;font:500 13px Pop;color:{GR}">
    <span style="display:flex;align-items:center;gap:6px"><i style="width:12px;height:12px;background:{VE};border-radius:3px"></i>On démarre</span>
    <span style="display:flex;align-items:center;gap:6px"><i style="width:12px;height:12px;border:2px solid {BX};border-radius:50%"></i>Projet conclu</span></div></div>
<div class="abs" style="left:72px;top:800px;width:480px;color:#fff">
  <div class="eyebrow" style="color:#9BE07F;font-size:17px">Bon mois de décembre</div>
  <div class="disp" style="font-size:86px;margin-top:16px;line-height:.92">Le dernier<br>mois pour<br><span style="color:#fff;background:{VE};padding:0 12px;margin-left:-6px;line-height:1.08;display:inline-block">concrétiser.</span></div>
  <div style="font:400 21px/1.5 Pop;color:rgba(255,255,255,.88);margin-top:22px">Votre maison, achat ou construction : profitez de nos <b style="color:#fff;font-weight:600">dernières offres de l’année</b>.</div></div>
<div class="abs" style="left:72px;right:72px;top:1240px;border-top:1px solid rgba(255,255,255,.25);padding-top:26px;display:flex;justify-content:space-between;align-items:center">
  {contacts("#fff", "#9BE07F", 19, 36)}</div>
<div class="abs" style="right:72px;top:1196px;font:500 italic 14px Pop;color:rgba(255,255,255,.55)">Visuel : villa Douceur, illustration non contractuelle</div>'''
    return page(body)

# =====================================================================
# 04 — LE PLAN EST PRÊT (planche d'architecte)
# =====================================================================
def plan():
    body = f'''<div class="abs" style="inset:0;background:radial-gradient(90% 70% at 50% 45%,{BX_L} 0%,{BX} 45%,{BX_D} 100%)"></div>{GRAIN}
<div class="abs eyebrow" style="left:90px;top:84px;color:#fff;display:flex;align-items:center;gap:14px"><span style="width:34px;height:3px;background:{VE}"></span>Bon mois de décembre</div>
<div class="abs" style="right:90px;top:84px;font:500 15px 'IBM Plex Mono';letter-spacing:3px;color:rgba(255,255,255,.7)">FEUILLE 12 / 12</div>
<!-- planche -->
<div class="abs" id="sheet" style="left:90px;top:150px;width:900px;height:880px;background:#F7F3EC;box-shadow:0 40px 80px rgba(20,0,4,.55),0 6px 14px rgba(20,0,4,.35);
     background-image:linear-gradient(rgba(115,113,109,.10) 1px,transparent 1px),linear-gradient(90deg,rgba(115,113,109,.10) 1px,transparent 1px);background-size:30px 30px">
  <div class="abs" style="inset:22px;border:1.5px solid {INK}"></div><div class="abs" style="inset:28px;border:.8px solid {INK}"></div>
  <svg class="abs" id="draw" style="left:0;top:0" width="900" height="880">
    <defs><pattern id="hatch" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="9" stroke="{BX}" stroke-width="2.2"/></pattern>
      <marker id="ar" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 1 L9 5 L0 9" fill="none" stroke="{INK}" stroke-width="1.4"/></marker></defs>
    <text x="450" y="112" text-anchor="middle" font-family="IBM Plex Mono" font-weight="500" font-size="24" letter-spacing="6" fill="{INK}">PLANNING {A} — PHASE FINALE</text>
    <g id="guides" stroke="{INK}" stroke-width=".9" opacity=".75"></g>
    <text id="big" x="450" y="430" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="330" letter-spacing="6" fill="url(#hatch)" stroke="{BX}" stroke-width="2.4">DÉC.</text>
    <g id="dim"></g>
    <!-- élévation de villa au trait -->
    <g transform="translate(70 560)" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round">
      <path d="M0 230 H420" stroke-width="2"/>
      <rect x="20" y="70" width="170" height="160"/><rect x="190" y="20" width="200" height="210"/>
      <path d="M10 70 H200 M180 20 H400" stroke-width="5"/>
      <rect x="45" y="110" width="50" height="60"/><rect x="120" y="150" width="45" height="80"/>
      <rect x="215" y="50" width="70" height="55"/><rect x="305" y="50" width="60" height="55"/>
      <rect x="215" y="140" width="150" height="90"/><path d="M290 140 V230 M215 125 H365" />
      <path d="M200 110 H390" stroke-dasharray="4 4" opacity=".5"/>
      <path d="M-14 0 V230 M-20 0 H-8 M-20 230 H-8" stroke-width="1"/>
    </g>
    <g font-family="IBM Plex Mono" font-size="13" fill="{INK}" letter-spacing="1"><text x="70" y="830">ÉLÉVATION PRINCIPALE — ÉCH. 1/100</text></g>
  </svg>
  <!-- cartouche -->
  <div class="abs" style="right:28px;bottom:28px;width:340px;border-left:1.5px solid {INK};border-top:1.5px solid {INK};background:#fff;font:500 13px/1.25 'IBM Plex Mono';color:{INK};letter-spacing:.5px">
    <div style="padding:14px 16px;border-bottom:1px solid {INK};display:flex;justify-content:center"><img src="assets/logo.png" style="height:74px"></div>
    <div style="display:grid;grid-template-columns:118px 1fr">
      <div style="padding:8px 12px;border-bottom:1px solid {INK};border-right:1px solid {INK};color:{GR}">PROJET</div><div style="padding:8px 12px;border-bottom:1px solid {INK};font-weight:600">VOTRE MAISON</div>
      <div style="padding:8px 12px;border-bottom:1px solid {INK};border-right:1px solid {INK};color:{GR}">PHASE</div><div style="padding:8px 12px;border-bottom:1px solid {INK};font-weight:600">FINALISATION</div>
      <div style="padding:8px 12px;border-bottom:1px solid {INK};border-right:1px solid {INK};color:{GR}">DATE</div><div style="padding:8px 12px;border-bottom:1px solid {INK};font-weight:600">01.12.{A}</div>
      <div style="padding:8px 12px;border-right:1px solid {INK};color:{GR}">STATUT</div><div style="padding:8px 12px;font-weight:600;color:#fff;background:{VE}">PRÊT À CONCLURE ✓</div></div></div>
</div>
<div class="abs" style="left:90px;right:90px;top:1072px;color:#fff">
  <div class="disp" style="font-size:72px;line-height:.95">Le plan est prêt.<br><span style="color:#fff;opacity:.62">Il ne reste qu’à conclure.</span></div>
  <div style="font:400 21px/1.5 Pop;color:rgba(255,255,255,.85);margin-top:14px">Décembre, le moment idéal pour finaliser votre projet immobilier.</div></div>
<div class="abs" style="left:90px;right:90px;top:1262px;border-top:1px solid rgba(255,255,255,.28);padding-top:22px">{contacts("#fff", "#9BE07F", 19, 40)}</div>
<script>
document.fonts.ready.then(()=>{{
  const t=document.getElementById('big'), b=t.getBBox(), g=document.getElementById('guides'), NS='http://www.w3.org/2000/svg';
  const top=b.y+b.height*0.17, base=b.y+b.height*0.80;
  const L=(x1,y1,x2,y2)=>{{const l=document.createElementNS(NS,'line');[['x1',x1],['y1',y1],['x2',x2],['y2',y2]].forEach(([k,v])=>l.setAttribute(k,v));g.appendChild(l);}};
  L(40,top,860,top); L(40,base,860,base);
  // repères verticaux sur les bords de chaque lettre
  const n=t.getNumberOfChars();
  for(let i=0;i<n;i++){{const e=t.getExtentOfChar(i); L(e.x+6,top-28,e.x+6,base+40); }}
  L(b.x+b.width-6,top-28,b.x+b.width-6,base+40);
  const d=document.getElementById('dim'), y=base+70;
  d.innerHTML=`<line x1="${{b.x+6}}" y1="${{y}}" x2="${{b.x+b.width-6}}" y2="${{y}}" stroke="{INK}" stroke-width="1.2" marker-start="url(#ar)" marker-end="url(#ar)"/>
  <rect x="${{450-120}}" y="${{y-14}}" width="240" height="28" fill="#F7F3EC"/>
  <text x="450" y="${{y+6}}" text-anchor="middle" font-family="IBM Plex Mono" font-size="17" font-weight="600" fill="{INK}" letter-spacing="2">01 → 31 JOURS</text>`;
  document.body.dataset.ready=1;
}});
</script>'''
    return page(body)

# =====================================================================
# SÉRIE 3D (rendus Blender/Cycles dans 3d/) — données communes HTML + SVG (kit.py)
# Chaque affiche = 3 calques : #fond (rendu 3D), #entete (titres), #pied (logo + contacts)
# Segments de texte : (texte, style) avec style None | "acc" (accent) | "dim" (atténué) | "b" (gras)
# =====================================================================
SERIES3D = {
    "05_puzzle_3d": dict(render="render_puzzle_2160x2700.png", shade=(600, .55, "25,14,8"), dark=False, title_px=136,
        title=[[("La dernière", None)], [("pièce", None), (".", "acc")]],
        sub_top=408, sub=[[("Décembre, le moment idéal pour ", None), ("conclure", "b")], [("votre projet", "b"), (".", None)]]),
    "06_cle_3d": dict(render="render_calendrier_2160x2700.png", shade=(560, .45, "40,0,8"), dark=False, title_px=136,
        title=[[("La clé pour", None)], [("conclure", None), (".", "acc")]],
        sub_top=408, sub=[[("Achat ou construction : profitez de nos", None)], [("dernières offres de l’année", "b"), (".", None)]]),
    "07_brique_3d": dict(render="render_brique_2160x2700.png", shade=None, dark=True, title_px=124,
        title=[[("On pose la", None)], [("dernière brique", "acc"), (".", None)]],
        sub_top=384, sub=[[("Achat, construction, finitions : profitez de", None)], [("nos ", None), ("dernières offres de l’année", "b"), (".", None)]]),
    "08_plan_3d": dict(render="render_plan_2160x2700.png", shade=(560, .6, "25,14,8"), dark=False, title_px=104,
        title=[[("Le plan est prêt", None), (".", "acc")], [("À vous de conclure.", "dim")]],
        sub_top=360, sub=[[("Décembre : signature et remise des clés.", None)]]),
    "10_terrain_3d": dict(render="render_terrain_2160x2700.png", shade=(620, .6, "10,20,8"), dark=False, title_px=136,
        title=[[("Offrez-vous", None)], [("votre terrain", None), (".", "acc")]],
        sub_top=408, sub=[[("Le plus beau cadeau de décembre. Profitez", None)], [("de nos ", None), ("dernières offres de l’année", "b"), (".", None)]]),
    "11_vision_3d": dict(render="render_vision_2160x2700.png", shade=(720, .78, "15,25,40"), dark=False, title_px=136,
        title=[[("Votre villa", None)], [("commence ici", None), (".", "acc")]],
        sub_top=408, sub=[[("Décembre, le bon moment pour ", None), ("lancer", "b")], [("votre construction", "b"), (".", None)]]),
}
EYEBROW = "BON MOIS DE DÉCEMBRE"
def colors3d(d):
    return dict(c=INK if d["dark"] else "#FFFFFF", acc=BX if d["dark"] else "#7FD45E", bar=VE if d["dark"] else "#7FD45E")

def seg_html(segs, acc):
    out = ""
    for t, st in segs:
        if st == "acc": out += f'<span style="color:{acc}">{t}</span>'
        elif st == "dim": out += f'<span style="opacity:.7">{t}</span>'
        elif st == "b": out += f'<b style="font-weight:700">{t}</b>'
        else: out += t
    return out

def band3d():
    return (f'<div id="pied" class="abs" style="left:0;right:0;bottom:0;height:118px;background:#fff;display:flex;justify-content:space-between;align-items:center;padding:0 64px">'
            f'<img src="assets/logo.png" style="height:76px">'
            + contacts(INK, BX, 23, 34).replace('gap:34px', 'gap:34px;flex-direction:column;align-items:flex-end;gap:6px') + '</div>')

def poster3d(name):
    d = SERIES3D[name]; k = colors3d(d)
    sh = "" if d["dark"] else "text-shadow:0 4px 24px rgba(20,8,4,.45);"
    shade = ""
    if d["shade"]:
        h, a, rgb = d["shade"]
        shade = f'<div class="abs" style="left:0;right:0;top:0;height:{h}px;background:linear-gradient(180deg,rgba({rgb},{a}),rgba({rgb},0))"></div>'
    title = "<br>".join(seg_html(l, k["acc"]) for l in d["title"])
    sub = "<br>".join(seg_html(l, k["acc"]) for l in d["sub"])
    body = f'''<div id="fond" class="abs" style="inset:0;background:url(3d/{d["render"]}) center/cover"></div>
<div id="entete" class="abs" style="inset:0">{shade}
<div class="abs" style="left:80px;top:86px;display:flex;align-items:center;gap:14px;font:700 22px Pop;letter-spacing:5px;color:{k["c"]};{sh}"><span style="width:40px;height:4px;background:{k["bar"]}"></span>{EYEBROW}</div>
<div class="abs disp" style="left:74px;top:144px;font-size:{d["title_px"]}px;color:{k["c"]};{sh}">{title}</div>
<div class="abs" style="left:80px;top:{d["sub_top"]}px;white-space:nowrap;font:500 27px/1.4 Pop;color:{k["c"]};{sh}">{sub}</div></div>
{band3d()}'''
    return page(body)

def puzzle3d(): return poster3d("05_puzzle_3d")
def calendrier3d(): return poster3d("06_cle_3d")
def brique3d(): return poster3d("07_brique_3d")
def plan3d(): return poster3d("08_plan_3d")
def terrain3d(): return poster3d("10_terrain_3d")
def vision3d(): return poster3d("11_vision_3d")


# =====================================================================
# 09 — DÉCEMBRE EST LÀ (style chantier, photo réelle du gros œuvre)
# =====================================================================
def chantier():
    lines = f'''<svg class="abs" style="left:0;top:0" width="{W}" height="{H}" fill="none" stroke-linecap="square">
<polyline points="-20,1040 470,962 1100,1010" stroke="{VE}" stroke-width="5"/>
<polyline points="160,-20 160,640 1100,560" stroke="#fff" stroke-width="3" opacity=".9"/>
<polyline points="760,-20 980,380 980,1000" stroke="{VE}" stroke-width="4"/>
<polyline points="-20,690 610,760" stroke="#fff" stroke-width="2.5" opacity=".85"/>
<rect x="944" y="1170" width="36" height="36" fill="{VE}" stroke="none"/>
<line x1="96" y1="1188" x2="944" y2="1188" stroke="{VE}" stroke-width="4"/></svg>'''
    body = f'''<div class="abs" style="inset:0;background:url(assets/chantier.webp) 46% 50%/auto 1350px"></div>
<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(20,8,10,.55) 0%,rgba(20,8,10,.05) 38%,rgba(20,8,10,0) 55%,rgba(60,4,14,.55) 72%,rgba(94,6,20,.96) 86%)"></div>
{lines}
<div class="abs" style="left:72px;top:64px;background:#fff;padding:14px 18px;border-radius:4px"><img src="assets/logo.png" style="height:70px;display:block"></div>
<div class="abs" style="left:66px;top:300px;transform:skewY(-4deg);transform-origin:left">
  <div style="font:800 168px/0.86 Pop;letter-spacing:-6px;color:#fff;text-shadow:0 10px 40px rgba(0,0,0,.45)">DÉCEMBRE</div>
  <div style="font:800 168px/0.86 Pop;letter-spacing:-6px;color:#fff;text-shadow:0 10px 40px rgba(0,0,0,.45)">EST <span style="color:#7FD45E">LÀ.</span></div></div>
<div class="abs" style="left:96px;top:1046px;width:820px;font:500 27px/1.45 Pop;color:#fff;letter-spacing:.3px">
  Et sur nos chantiers, on pose les dernières pierres : <b style="font-weight:700">finitions, signature, remise des clés.</b> Bon mois de décembre&nbsp;!</div>
<div class="abs" style="left:96px;right:96px;top:1236px;display:flex;justify-content:space-between;align-items:center">{contacts("#fff", "#9BE07F", 22, 36)}</div>'''
    return page(body)

if __name__ == "__main__":
    for name, fn in [("01_puzzle", puzzle), ("02_brique", brique), ("03_calendrier", calendrier), ("04_plan", plan), ("05_puzzle_3d", puzzle3d), ("06_cle_3d", calendrier3d), ("07_brique_3d", brique3d), ("08_plan_3d", plan3d), ("09_chantier", chantier), ("10_terrain_3d", terrain3d), ("11_vision_3d", vision3d)]:
        open(f"{name}.html", "w", encoding="utf-8").write(fn())
    print("ok")
