"""Rendu 3D photoréaliste (Blender / Cycles) — « La dernière pièce » TP N'SIKAN.
Usage : python puzzle_scene.py  (variables d'env : SAMPLES, SCALE, OUT)
Le rendu ne contient AUCUN texte de mise en page : les titres sont posés ensuite en HTML (net et lisible).
"""
import bpy, math, os, random
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
SAMPLES = int(os.environ.get("SAMPLES", 64))
SCALE = int(os.environ.get("SCALE", 50))
OUT = os.environ.get("OUT", os.path.join(HERE, "render_puzzle.png"))
FONT = os.path.join(HERE, "BarlowCondensed-ExtraBold.ttf")
MONTHS = ["JAN", "FÉV", "MARS", "AVR", "MAI", "JUIN", "JUIL", "AOÛT", "SEPT", "OCT", "NOV", "DÉC"]

def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(((x+0.055)/1.055)**2.4 if x > 0.04045 else x/12.92 for x in c) + (1,)

# ---------------------------------------------------------------- scène
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 1080, 1350
sc.render.resolution_percentage = SCALE
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "None"; sc.view_settings.exposure = -0.35
sc.render.film_transparent = False

# ---------------------------------------------------------------- matières
def mat_card(name, color, rough=0.62, bump=0.12, scale=420):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = srgb(color)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Specular IOR Level"].default_value = 0.35
    n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = 8
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = 0.002
    nt.links.new(n.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m

M_WHITE = mat_card("piece", "#F7F6F3")
M_RED = mat_card("rouge", "#8A0A1F", rough=0.5, bump=0.18)
M_INK = mat_card("encre", "#2E2A27", rough=0.7, bump=0.02)
M_WHITE_INK = mat_card("encre_blanche", "#FFFFFF", rough=0.6, bump=0.02)
M_FLOOR = mat_card("sol", "#EFEBE6", rough=0.85, bump=0.05, scale=180)

# ---------------------------------------------------------------- géométrie
S, T, BEV = 1.0, 0.13, 0.02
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
    """Points (y vers le haut, sens anti-horaire) ; s=+1 tenon extérieur, -1 mortaise, 0 droit."""
    if s == 0: return [p1]
    dx, dy = p1[0]-p0[0], p1[1]-p0[1]; nx, ny = dy, -dx          # normale extérieure (anti-horaire, y haut)
    P = lambda u, v: (p0[0]+dx*u+nx*v*s, p0[1]+dy*u+ny*v*s)
    pts, cur = [P(0.40, 0)], P(0.40, 0)
    for seg in TAB:
        c1, c2, e = (P(*q) for q in seg); pts += bez(cur, c1, c2, e); cur = e
    return pts + [p1]

def outline(r, c):
    """Contour d'une pièce, origine au coin bas-gauche. r=0 : rangée du haut."""
    top = 0 if r == 0 else -hz[r-1][c]; bottom = 0 if r == ROWS-1 else hz[r][c]
    left = 0 if c == 0 else -vt[r][c-1]; right = 0 if c == COLS-1 else vt[r][c]
    # sens anti-horaire (y haut) : bas (G->D), droite (B->H), haut (D->G), gauche (H->B)
    pts = [(0, 0)]
    pts += edge((0, 0), (S, 0), bottom); pts += edge((S, 0), (S, S), right)
    pts += edge((S, S), (0, S), top); pts += edge((0, S), (0, 0), left)
    return pts[:-1]

def make_piece(name, pts, mat):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "2D"; cu.fill_mode = "BOTH"
    cu.extrude = T/2 - BEV; cu.bevel_depth = BEV; cu.bevel_resolution = 4; cu.offset = -BEV*1.15
    sp = cu.splines.new("POLY"); sp.points.add(len(pts)-1)
    for p, (x, y) in zip(sp.points, pts): p.co = (x, y, 0, 1)
    sp.use_cyclic_u = True
    ob = bpy.data.objects.new(name, cu); ob.data.materials.append(mat)
    bpy.context.collection.objects.link(ob)
    return ob

def make_text(body, size, mat, parent, x, y, z):
    cu = bpy.data.curves.new("t_"+body, "FONT"); cu.body = body; cu.size = size
    cu.font = bpy.data.fonts.load(FONT, check_existing=True)
    cu.align_x, cu.align_y = "CENTER", "CENTER"; cu.space_character = 1.12; cu.extrude = 0.0015
    ob = bpy.data.objects.new("t_"+body, cu); ob.data.materials.append(mat)
    bpy.context.collection.objects.link(ob); ob.parent = parent; ob.location = (x, y, z)
    return ob

TOPZ = T/2 + 0.0016
root = bpy.data.objects.new("puzzle", None); bpy.context.collection.objects.link(root)
for r in range(ROWS):
    for c in range(COLS):
        i = r*COLS + c
        if i == 11: continue
        ob = make_piece(MONTHS[i], outline(r, c), M_WHITE)
        ob.parent = root; ob.location = (c*S, (ROWS-1-r)*S, T/2)
        make_text(MONTHS[i], 0.29, M_INK, ob, S/2, S/2, TOPZ)
# empreinte au sol de l'emplacement vide : rien (le sol apparaît)
root.location = (-0.35, -0.55, 0); root.rotation_euler = (0, 0, math.radians(-7))

dec = make_piece("DEC", outline(2, 3), M_RED)
dec.location = (float(os.environ.get("DX", -0.75)), float(os.environ.get("DY", -1.5)), T/2 + 0.002)
dec.rotation_euler = (math.radians(-4), math.radians(7), math.radians(24)); dec.location.z += 0.09
make_text("DÉC", 0.36, M_WHITE_INK, dec, S/2, S/2 - 0.03, TOPZ)

# ---------------------------------------------------------------- sol + lumière + caméra
bpy.ops.mesh.primitive_plane_add(size=60); fl = bpy.context.object; fl.data.materials.append(M_FLOOR)

w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = srgb("#ECEAE7")
w.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.5

sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
sun.data.energy = 4.6; sun.data.angle = math.radians(5); sun.data.color = srgb("#FFFAF4")[:3]
sun.rotation_euler = (math.radians(-46), math.radians(-30), 0)
bpy.context.collection.objects.link(sun)

cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
cam.data.lens = 50; cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 30
bpy.context.collection.objects.link(cam); sc.camera = cam
root.location = (0, 0, 0)
bpy.context.view_layer.update()
GC = root.matrix_world @ Vector((2.0, 1.5, 0))          # centre de la grille
EL, DIST = math.radians(float(os.environ.get("EL", 50))), float(os.environ.get("DIST", 13))
cam.location = GC + Vector((0, -math.cos(EL)*DIST, math.sin(EL)*DIST))
cam.rotation_euler = (GC - cam.location).to_track_quat("-Z", "Y").to_euler()
cam.data.shift_x = float(os.environ.get("SX", -0.136)); cam.data.shift_y = float(os.environ.get("SY", 0.06))
target = GC
cam.data.dof.use_dof = True; cam.data.dof.focus_distance = (target - cam.location).length; cam.data.dof.aperture_fstop = 5.6

from bpy_extras.object_utils import world_to_camera_view as w2c
bpy.context.view_layer.update()
for nm, p in [("grille BG", root.matrix_world @ Vector((0,0,0))), ("grille BD", root.matrix_world @ Vector((4,0,0))),
              ("grille HG", root.matrix_world @ Vector((0,3,0))), ("grille HD", root.matrix_world @ Vector((4,3,0))),
              ("DEC", dec.matrix_world @ Vector((0.5,0.5,0)))]:
    v = w2c(sc, cam, p); print(f"PROJ {nm}: x={v.x:.2f} y={v.y:.2f}")
if os.environ.get("RENDER", "1") == "0": raise SystemExit
sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print("rendu :", OUT)
