"""« On pose la dernière brique » — blocs laqués aux couleurs du logo, rendu Cycles."""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio import *
from mathutils import Vector

sc = setup()
MONTHS = ["JAN", "FÉV", "MARS", "AVR", "MAI", "JUIN", "JUIL", "AOÛT", "SEPT", "OCT", "NOV", "DÉC"]
def lacquer(name, col):
    m, b, nt = principled(name, col, 0.32, spec=0.5, coat=0.35); add_bump(nt, b, 400, 0.04); return m
M = {"bx": lacquer("bordeaux", "#8A0A1F"), "ve": lacquer("vert", "#3E9A2A"), "gr": lacquer("gris", "#6E6C69")}
INK = principled("blanc", "#FFFFFF", 0.5)[0]
INK2 = principled("blanc2", "#F2D6DA", 0.5)[0]
table(); wall(color="#E6DED3")

B, G = 0.056, 0.0035
cycle = ["bx", "ve", "gr"]
offs = [-B*0.25, B*0.25, -B*0.25]
x0 = -(4*B + 3*G)/2
def block(name, mat, loc, rot=(0, 0, 0), labels=()):
    bpy.ops.mesh.primitive_cube_add(size=B, location=loc, rotation=rot)
    ob = link(bpy.context.object, mat); ob.name = name
    bv = ob.modifiers.new("bev", "BEVEL"); bv.width = 0.0035; bv.segments = 4
    bpy.ops.object.shade_smooth()
    for txt, size, dz, m in labels:   # texte imprimé sur la face avant (-Y)
        text3d(txt, size, m, (0, -B/2 - 0.00012, dz), rot=(math.radians(90), 0, 0), parent=ob, extrude=0.00008)
    return ob

slot = None
for r in range(3):
    for c in range(4):
        i = r*4 + c
        loc = Vector((x0 + offs[r] + B/2 + c*(B+G), 0, B/2 + r*(B + 0.0008)))
        if i == 11: slot = loc; continue
        block(MONTHS[i], M[cycle[(c + r) % 3]], loc, labels=[(MONTHS[i], 0.0165, 0, INK)])

# bloc DÉCEMBRE en train d'être posé
dec_loc = slot + Vector((0.012, -0.004, E("LIFT", 0.072)))
block("DEC", M["bx"], dec_loc, rot=(math.radians(-6), math.radians(-11), math.radians(8)),
      labels=[("DÉC", 0.021, 0.004, INK), ("12 / 12", 0.0085, -0.0145, INK2)])
# empreinte de l'emplacement : rien, le vide se lit par l'ombre

lights(sc, sun_dir=(0.70, 0.55, -0.45), sun=6.5)
cam = camera(sc, (0.0, 0.0, 0.085), E("EL", 14.0), E("DIST", 0.9), lens=E("LENS", 50.0), az_deg=E("AZ", -8.0),
             shift=(E("SX", 0.0), E("SY", 0.13)), fstop=4.5, focus=(0, -B/2, 0.09))
report(sc, cam, [("haut pile", (0, 0, 3*B)), ("DEC", tuple(dec_loc)), ("bas G", (x0, -B/2, 0)), ("bas D", (-x0, -B/2, 0))])
render(sc, os.path.join(HERE, "render_brique_2160x2700.png"))
