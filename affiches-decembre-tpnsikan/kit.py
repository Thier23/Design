"""Kit modifiable de la série 3D : pour chaque affiche, dans kit/<affiche>/
  fond.jpg (rendu 3D sans texte) · entete.png / pied.png (calques transparents, via kit_layers.js)
  <affiche>.svg (Illustrator : groupes Fond 3D / En-tête / Bas de page, textes éditables) · apercu.jpg
Usage : node kit_layers.js && python kit.py   (Python avec Pillow)
"""
import base64, io, os, shutil
from PIL import Image, ImageFont
import build as b

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(HERE, "kit")
FT = os.path.join(HERE, "assets", "fonts_ttf")
W, H, SC = 1080, 1350, 2

def b64(path, fmt=None, quality=92):
    im = Image.open(path)
    buf = io.BytesIO()
    if fmt == "JPEG": im.convert("RGB").save(buf, "JPEG", quality=quality); mime = "image/jpeg"
    else: im.save(buf, "PNG"); mime = "image/png"
    return f"data:{mime};base64," + base64.b64encode(buf.getvalue()).decode()

def esc(t): return t.replace("&", "&amp;").replace("<", "&lt;")

def metrics(ttf, px):
    a, d = ImageFont.truetype(ttf, px).getmetrics(); return a, d

def width(ttf, px, text, ls=0.0):
    return ImageFont.truetype(ttf, px).getlength(text) + ls*len(text)

PHONE = "M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"
MAIL = '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>'

def svg_for(name, d):
    k = b.colors3d(d)
    BAR, POPM, POPB = os.path.join(FT, "BarlowCondensed-ExtraBold.ttf"), os.path.join(FT, "Poppins-Medium.ttf"), os.path.join(FT, "Poppins-Bold.ttf")
    shadow = '' if d["dark"] else ' filter="url(#ombre)"'
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W*SC}" height="{H*SC}" viewBox="0 0 {W} {H}">',
           '<defs><filter id="ombre" x="-10%" y="-30%" width="120%" height="160%"><feDropShadow dx="0" dy="4" stdDeviation="10" flood-color="#140804" flood-opacity=".45"/></filter>']
    if d["shade"]:
        h, a, rgb = d["shade"]
        out.append(f'<linearGradient id="voile" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="rgb({rgb})" stop-opacity="{a}"/><stop offset="1" stop-color="rgb({rgb})" stop-opacity="0"/></linearGradient>')
    out.append('</defs>')
    # --- calque FOND
    out.append(f'<g id="Fond_3D"><image width="{W}" height="{H}" xlink:href="{b64(os.path.join(HERE, "3d", d["render"]), "JPEG")}"/></g>')
    # --- calque EN-TÊTE
    out.append('<g id="En-tete">')
    if d["shade"]: out.append(f'<rect id="voile" width="{W}" height="{d["shade"][0]}" fill="url(#voile)"/>')
    a, de = metrics(POPB, 22); line = a + de; base = 86 + a
    out.append(f'<rect x="80" y="{86 + line/2 - 2:.1f}" width="40" height="4" fill="{k["bar"]}"/>')
    out.append(f'<text x="134" y="{base:.1f}" font-family="Poppins" font-weight="700" font-size="22" letter-spacing="5" fill="{k["c"]}"{shadow}>{b.EYEBROW}</text>')
    px = d["title_px"]; a, de = metrics(BAR, px); lh = 0.9*px
    for i, segs in enumerate(d["title"]):
        y = 144 + i*lh + (lh - (a + de))/2 + a
        spans = ""
        for t, st in segs:
            t = esc(t.upper())
            if st == "acc": spans += f'<tspan fill="{k["acc"]}">{t}</tspan>'
            elif st == "dim": spans += f'<tspan fill-opacity=".7">{t}</tspan>'
            else: spans += f'<tspan>{t}</tspan>'
        out.append(f'<text x="74" y="{y:.1f}" font-family="Barlow Condensed" font-weight="800" font-size="{px}" letter-spacing="-0.5" fill="{k["c"]}"{shadow}>{spans}</text>')
    a, de = metrics(POPM, 27); lh = 1.4*27
    for i, segs in enumerate(d["sub"]):
        y = d["sub_top"] + i*lh + (lh - (a + de))/2 + a
        spans = "".join(f'<tspan font-weight="700">{esc(t)}</tspan>' if st == "b" else f'<tspan>{esc(t)}</tspan>' for t, st in segs)
        out.append(f'<text x="80" y="{y:.1f}" font-family="Poppins" font-weight="500" font-size="27" fill="{k["c"]}"{shadow} xml:space="preserve">{spans}</text>')
    out.append('</g>')
    # --- calque BAS DE PAGE
    lw = 76*1262/644
    out.append(f'<g id="Bas_de_page"><rect y="{H-118}" width="{W}" height="118" fill="#FFFFFF"/>')
    out.append(f'<image x="64" y="{H-118+21}" width="{lw:.1f}" height="76" xlink:href="{b64(os.path.join(HERE, "assets", "logo.png"))}"/>')
    a, de = metrics(POPM, 23); lh = a + de
    rows = [(b.CONFIG["telephone"], "tel"), (b.CONFIG["email"], "mail")]
    top = H - 118 + (118 - (2*lh + 6))/2
    for i, (t, ic) in enumerate(rows):
        y0 = top + i*(lh + 6); tw = width(POPM, 23, t, 0.3); x = W - 64 - tw
        out.append(f'<text x="{x:.1f}" y="{y0 + a:.1f}" font-family="Poppins" font-weight="500" font-size="23" letter-spacing="0.3" fill="{b.INK}">{esc(t)}</text>')
        gx, gy = x - 10 - 22, y0 + (lh - 22)/2
        inner = f'<path d="{PHONE}"/>' if ic == "tel" else MAIL
        out.append(f'<g transform="translate({gx:.1f} {gy:.1f}) scale({22/24:.4f})" fill="none" stroke="{b.BX}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{inner}</g>')
    out.append('</g></svg>')
    return "\n".join(out)

def main():
    for name, d in b.SERIES3D.items():
        dst = os.path.join(KIT, name); os.makedirs(dst, exist_ok=True)
        fond = Image.open(os.path.join(HERE, "3d", d["render"])).convert("RGB")
        fond.save(os.path.join(dst, "fond.jpg"), quality=95)
        psd = os.path.join(dst, f"{name}.psd")
        if os.path.exists(psd): os.remove(psd)
        open(os.path.join(dst, f"{name}.svg"), "w", encoding="utf-8").write(svg_for(name, d))
        Image.open(os.path.join(HERE, "exports", f"{name}_2160x2700.png")).convert("RGB").save(os.path.join(dst, "apercu.jpg"), quality=92)
        if os.path.exists(os.path.join(dst, "apercu.png")): os.remove(os.path.join(dst, "apercu.png"))
        print("kit :", name)
    for sub in ("polices", "logo"): os.makedirs(os.path.join(KIT, sub), exist_ok=True)
    for f in os.listdir(FT): shutil.copy(os.path.join(FT, f), os.path.join(KIT, "polices", f))
    shutil.copy(os.path.join(HERE, "assets", "logo.png"), os.path.join(KIT, "logo", "logo_tp_nsikan.png"))

if __name__ == "__main__":
    main()
