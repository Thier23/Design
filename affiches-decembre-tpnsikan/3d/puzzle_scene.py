"""« La dernière pièce » — puzzle des 12 mois sur table en noyer, pièce DÉC tenue au-dessus de sa place. Rendu Cycles."""
import bpy, math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio import *
from mathutils import Vector

sc = setup(expo=-0.25)
table(mat_wood(scale=1.3))
MONTHS = ["JAN", "FÉV", "MARS", "AVR", "MAI", "JUIN", "JUIL", "AOÛT", "SEPT", "OCT", "NOV", "DÉC"]
S, T, BEV = 0.068, 0.0055, 0.0008
COLS, ROWS = 4, 3
random.seed(12)
hz = [[random.choice([1, -1]) for _ in range(COLS)] for _ in range(ROWS - 1)]
vt = [[random.choice([1, -1]) for _ in range(COLS - 1)] for _ in range(ROWS)]
hz[1][3], vt[2][2] = -1, 1   # DÉC : tenon vers le haut, mortaise à gauche
TAB = [((0.44, 0), (0.45, 0.05), (0.41, 0.09)), ((0.35, 0.17), (0.39, 0.25), (0.5, 0.25)),
       ((0.61, 0.25), (0.65, 0.17), (0.59, 0.09)), ((0.55, 0.05), (0.56, 0), (0.60, 0))]

def bez(p0, p1, p2, p3, n=14):
    return [tuple((1-t)**3*a + 3*(1-t)**2*t*b + 3*(1-t)*t**2*c + t**3*d for a, b, c, d in zip(p0, p1, p2, p3))
            for t in (i/n for i in range(1, n+1))]

def edge(p0, p1, s):
    if s == 0: return [p1]
    dx, dy = p1[0]-p0[0], p1[1]-p0[1]; nx, ny = dy, -dx
    P = lambda u, v: (p0[0]+dx*u+nx*v*s, p0[1]+dy*u+ny*v*s)
    pts, cur = [P(0.40, 0)], P(0.40, 0)
    for seg in TAB:
        c1, c2, e = (P(*q) for q in seg); pts += bez(cur, c1, c2, e); cur = e
    return pts + [p1]

def outline(r, c):
    top = 0 if r == 0 else -hz[r-1][c]; bottom = 0 if r == ROWS-1 else hz[r][c]
    left = 0 if c == 0 else -vt[r][c-1]; right = 0 if c == COLS-1 else vt[r][c]
    pts = [(0, 0)]
    pts += edge((0, 0), (S, 0), bottom); pts += edge((S, 0), (S, S), right)
    pts += edge((S, S), (0, S), top); pts += edge((0, S), (0, 0), left)
    return [(x - S/2, y - S/2) for x, y in pts[:-1]]          # origine au centre de la pièce

card = principled("carton", "#F6F4EF", 0.7, spec=0.35); add_bump(card[2], card[1], 900, 0.08)
red = principled("rouge", "#8A0A1F", 0.45, spec=0.45, coat=0.15); add_bump(red[2], red[1], 900, 0.08)
ink = principled("encre", "#2B2826", 0.6)[0]; white = principled("blanc", "#FFFFFF", 0.5)[0]

def piece(name, r, c, mat):
    ob = flat(name, outline(r, c), thick=T, bev=BEV, mat=mat); ob.data.offset = -BEV*2.4; return ob

root = bpy.data.objects.new("puzzle", None); coll().objects.link(root)
for r in range(ROWS):
    for c in range(COLS):
        i = r*COLS + c
        if i == 11: continue
        ob = piece(MONTHS[i], r, c, card[0]); ob.parent = root
        ob.location = (c*S, (ROWS-1-r)*S, T/2)
        text3d(MONTHS[i], 0.0165, ink, (0, 0, T/2 + 0.00006), parent=ob, extrude=0.00003, spacing=1.12)
gx, gy = -1.5*S, -1.0*S
root.location = (gx, gy, 0); root.rotation_euler = (0, 0, math.radians(E("GROT", -6.0)))
bpy.context.view_layer.update()
slot = root.matrix_world @ Vector((3*S, 0, 0))

dec = piece("DEC", 2, 3, red[0])
dec.location = slot + Vector((E("DDX", -0.03), E("DDY", -0.085), E("LIFT", 0.05)))
dec.rotation_euler = (math.radians(E("TX", 18.0)), math.radians(E("TY", -14.0)), math.radians(E("TZ", 10.0)))
text3d("DÉC", 0.022, white, (0, -0.002, T/2 + 0.00006), parent=dec, extrude=0.00003, spacing=1.12)

lights(sc, sun_dir=(0.62, 0.55, -0.56), sun=6.0, center=(0, 0, 0.05), spacing=0.085)
tgt = (0.0, 0.0, 0.0)
cam = camera(sc, tgt, E("EL", 52.0), E("DIST", 0.78), lens=E("LENS", 50.0), az_deg=E("AZ", -6.0),
             shift=(E("SX", 0.0), E("SY", 0.03)), fstop=E("FSTOP", 3.5), focus=tuple(slot))
report(sc, cam, [("grille HG", tuple(root.matrix_world @ Vector((-S/2, 2.5*S, 0)))),
                 ("grille BD", tuple(root.matrix_world @ Vector((3.5*S, -S/2, 0)))),
                 ("grille BG", tuple(root.matrix_world @ Vector((-S/2, -S/2, 0)))), ("DEC", tuple(dec.location))])
render(sc, os.path.join(HERE, "render_puzzle_2160x2700.png"))
