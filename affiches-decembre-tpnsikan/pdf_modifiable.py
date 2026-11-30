"""PDF modifiables (Illustrator) : titres en texte vectoriel (polices incorporées), visuel HD,
en-tête + pied de page VECTORIELS repris de assets/PAGE_CONCEPTION.pdf.
Usage : node pdf_layers.js && python pdf_modifiable.py   (Python avec pikepdf)
"""
import os, sys
import pikepdf
from pikepdf import Name

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "exports", "_sans_charte")
OUT = os.path.join(HERE, "exports", "pdf_modifiables")
CHARTE = os.path.join(HERE, "assets", "PAGE_CONCEPTION.pdf")

# Charte : page 595,276 x 515,395 pt ; en-tête = 271/2148 de la hauteur, pied = à partir de 1892/2148
CW, CH = 595.276, 515.395
HEAD = CH * 272 / 2148
FOOT = CH * (2148 - 1891) / 2148

def build(name):
    pdf = pikepdf.open(os.path.join(SRC, f"{name}.pdf"))
    page = pdf.pages[0]
    x0, y0, x1, y1 = [float(v) for v in page.mediabox]
    PW, PH = x1 - x0, y1 - y0
    s = PW / CW
    charte = pikepdf.open(CHARTE)
    fx = pdf.copy_foreign(charte.pages[0].as_form_xobject())
    nm = page.add_resource(fx, Name.XObject, prefix="Charte")
    page.contents_add(pdf.make_stream(b"q\n"), prepend=True)
    ops = (f"Q\n"
           f"q {x0:.3f} {y0 + PH - HEAD*s:.3f} {PW:.3f} {HEAD*s:.3f} re W n {s:.6f} 0 0 {s:.6f} {x0:.3f} {y0 + PH - CH*s:.3f} cm {nm} Do Q\n"
           f"q {x0:.3f} {y0:.3f} {PW:.3f} {FOOT*s:.3f} re W n {s:.6f} 0 0 {s:.6f} {x0:.3f} {y0:.3f} cm {nm} Do Q\n")
    page.contents_add(pdf.make_stream(ops.encode()), prepend=False)
    pdf.docinfo["/Title"] = f"TP N'SIKAN - {name}"
    pdf.docinfo["/Creator"] = "TP N'SIKAN · Projet Espoir"
    os.makedirs(OUT, exist_ok=True)
    pdf.save(os.path.join(OUT, f"{name}.pdf"))
    print("PDF :", name, f"{PW:.1f} x {PH:.1f} pt")

if __name__ == "__main__":
    names = sys.argv[1:] or sorted(f[:-4] for f in os.listdir(SRC) if f.endswith(".pdf"))
    for n in names: build(n)
