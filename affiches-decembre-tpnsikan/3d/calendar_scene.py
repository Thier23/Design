"""Rendu 3D photoréaliste (Blender/Cycles) — « Décembre, la clé pour conclure » TP N'SIKAN.
Calendrier de bureau (page = tex/calendar_page.png) + trousseau de clés, table en noyer, mur bordeaux,
lumière de fenêtre filtrée par des stores. Textures/HDRI : Poly Haven (CC0).
Usage : python calendar_scene.py   (env : SAMPLES, SCALE, OUT, RENDER=0 pour cadrage seul)
"""
import bpy, math, os
from mathutils import Vector, Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(HERE, "tex")
E = lambda k, d: type(d)(os.environ.get("C_" + k, os.environ.get(k, d) if k in ("SAMPLES", "SCALE", "OUT", "RENDER") else d))
SAMPLES, SCALE = E("SAMPLES", 64), E("SCALE", 50)
OUT = E("OUT", os.path.join(HERE, "render_calendrier_2160x2700.png"))

def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(((x+0.055)/1.055)**2.4 if x > 0.04045 else x/12.92 for x in c) + (1,)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
sc.cycles.samples = SAMPLES; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 1080, 1350
sc.render.resolution_percentage = SCALE
sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"
sc.view_settings.exposure = E("EXPO", -0.3)
coll = bpy.context.collection

# ------------------------------------------------------------------ matières
def principled(name, color, rough=0.5, metal=0.0, spec=0.5):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = lin(color); b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal; b.inputs["Specular IOR Level"].default_value = spec
    return m, b, m.node_tree

def add_bump(nt, bsdf, scale, strength, dist=0.0005):
    n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = 10
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = strength; bp.inputs["Distance"].default_value = dist
    nt.links.new(n.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], bsdf.inputs["Normal"])

def img(nt, path, noncolor=False):
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(path)
    if noncolor: t.image.colorspace_settings.name = "Non-Color"
    return t

# bois (noyer)
M_WOOD, b, nt = principled("noyer", "#6B4A33", 0.4)
tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
mp.inputs["Scale"].default_value = (1.6, 1.6, 1.6); nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
d, r, n = img(nt, f"{TEX}/walnut_diff.jpg"), img(nt, f"{TEX}/walnut_rough.jpg", True), img(nt, f"{TEX}/walnut_nor_gl.jpg", True)
for t in (d, r, n): nt.links.new(mp.outputs["Vector"], t.inputs["Vector"])
nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = 0.6
rmap = nt.nodes.new("ShaderNodeMapRange"); rmap.inputs["To Min"].default_value = 0.22; rmap.inputs["To Max"].default_value = 0.55
hs = nt.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = 1.6; hs.inputs["Value"].default_value = 1.45
nt.links.new(d.outputs["Color"], hs.inputs["Color"]); nt.links.new(hs.outputs["Color"], b.inputs["Base Color"]); nt.links.new(r.outputs["Color"], rmap.inputs["Value"])
nt.links.new(rmap.outputs["Result"], b.inputs["Roughness"]); nt.links.new(n.outputs["Color"], nm.inputs["Color"])
nt.links.new(nm.outputs["Normal"], b.inputs["Normal"])

M_WALL, b, nt = principled("mur", "#7A0A1D", 0.92, spec=0.3); add_bump(nt, b, 90, 0.25, 0.002)
# le mur garde sa couleur à la caméra, mais renvoie une lumière neutre (évite la dominante rose sur la scène)
_n = nt.nodes.new("ShaderNodeBsdfDiffuse"); _n.inputs["Color"].default_value = lin("#6A5A55")
_lp = nt.nodes.new("ShaderNodeLightPath"); _mx = nt.nodes.new("ShaderNodeMixShader"); _out = nt.nodes["Material Output"]
nt.links.new(_lp.outputs["Is Camera Ray"], _mx.inputs["Fac"]); nt.links.new(_n.outputs["BSDF"], _mx.inputs[1])
nt.links.new(b.outputs["BSDF"], _mx.inputs[2]); nt.links.new(_mx.outputs["Shader"], _out.inputs["Surface"])
M_CARD, b, nt = principled("carton", "#F4F2EE", 0.75, spec=0.3); add_bump(nt, b, 600, 0.08)
M_STAND, b, nt = principled("socle", "#8A0A1F", 0.55, spec=0.4); add_bump(nt, b, 500, 0.06)
M_STEEL, *_ = principled("acier", "#D9D9DC", 0.18, 1.0)
M_BRASS, *_ = principled("laiton", "#E2B65E", 0.22, 1.0)
M_GOLD, b, nt = principled("dore", "#E8C27A", 0.28, 1.0); add_bump(nt, b, 900, 0.05)
M_PAGE, b, nt = principled("page", "#FFFFFF", 0.55, spec=0.35)
t = img(nt, f"{TEX}/calendar_page.png"); nt.links.new(t.outputs["Color"], b.inputs["Base Color"])
add_bump(nt, b, 700, 0.04)

def link(ob, mat=None):
    if ob.name not in coll.objects: coll.objects.link(ob)
    if mat: ob.data.materials.clear(); ob.data.materials.append(mat)
    return ob

# ------------------------------------------------------------------ décor
bpy.ops.mesh.primitive_plane_add(size=4, location=(0, 0, 0)); link(bpy.context.object, M_WOOD)
bpy.ops.mesh.primitive_plane_add(size=4, location=(0, 0.42, 2), rotation=(math.radians(90), 0, 0)); link(bpy.context.object, M_WALL)

# ------------------------------------------------------------------ calendrier de bureau
CW, H, D, TH = 0.215, 0.168, 0.058, 0.0035          # largeur, hauteur, demi-empattement, épaisseur carton
L = math.hypot(H, D); a = math.atan2(H, D)
CX, CY = E("CX", 0.045), E("CY", 0.02)
def board(front=True):
    ang = a if front else math.pi - a
    mid = Vector((CX, CY + (-D/2 if front else D/2), H/2))
    bpy.ops.mesh.primitive_cube_add(size=1, location=mid, rotation=(ang, 0, 0))
    ob = bpy.context.object; ob.scale = (CW, L, TH); link(ob, M_CARD)
    bv = ob.modifiers.new("bev", "BEVEL"); bv.width = 0.0008; bv.segments = 2
    return ob, mid, ang
fb, fmid, fang = board(True); board(False)
# page imprimée (légèrement en avant de la planche)
nrm = Vector((0, -math.sin(fang), math.cos(fang)))
bpy.ops.mesh.primitive_plane_add(size=1, location=fmid + nrm*(TH/2 + 0.0004), rotation=(fang, 0, 0))
pg = bpy.context.object; pg.scale = (CW*0.985, CW*0.985/1.2727, 1); link(pg, M_PAGE)
pg.location += Vector((0, math.cos(fang), math.sin(fang))) * (-(L - CW*0.985/1.2727)/2 + 0.004)
# feuillets empilés (épaisseur visible sous la page)
bpy.ops.mesh.primitive_cube_add(size=1, location=fmid + nrm*(TH/2 + 0.0002), rotation=(fang, 0, 0))
st = bpy.context.object; st.scale = (CW*0.985, CW*0.985/1.2727, 0.0006); link(st, M_CARD)
st.location = pg.location - nrm*0.00045
# spirale métallique
for i in range(24):
    x = CX - CW*0.46 + i*(CW*0.92/23)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.0062, minor_radius=0.00085, major_segments=32, minor_segments=10,
                                     location=(x, CY, H - 0.0035), rotation=(0, math.radians(90), 0))
    link(bpy.context.object, M_STEEL); bpy.ops.object.shade_smooth()

# ------------------------------------------------------------------ trousseau de clés
def flat(name, outer, holes=(), thick=0.0012, bev=0.00035, mat=M_STEEL):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "2D"; cu.fill_mode = "BOTH"
    cu.extrude = thick/2 - bev; cu.bevel_depth = bev; cu.bevel_resolution = 3; cu.offset = -bev
    for poly in (outer, *holes):
        sp = cu.splines.new("POLY"); sp.points.add(len(poly)-1)
        for p, (x, y) in zip(sp.points, poly): p.co = (x, y, 0, 1)
        sp.use_cyclic_u = True
    ob = bpy.data.objects.new(name, cu); return link(ob, mat)

def circle(cx, cy, r, n=48):
    return [(cx + r*math.cos(2*math.pi*i/n), cy + r*math.sin(2*math.pi*i/n)) for i in range(n)]

def key(name, mat, length=0.062):
    bow = flat(name+"_tete", circle(0, 0, 0.0135), [circle(-0.006, 0, 0.0034)], 0.0022, mat=mat)
    blade = [(0.010, 0.0042), (length, 0.0042), (length+0.004, 0.0005), (length, -0.0028)]
    teeth = [(0.052, -0.0028), (0.049, -0.0062), (0.045, -0.0062), (0.042, -0.0035), (0.038, -0.0035),
             (0.035, -0.0068), (0.031, -0.0068), (0.028, -0.0040), (0.023, -0.0040), (0.020, -0.0060), (0.016, -0.0060), (0.016, -0.0042), (0.010, -0.0042)]
    bl = flat(name+"_lame", blade + teeth, thick=0.0018, mat=mat)
    col = flat(name+"_col", [(0.010, 0.0062), (0.016, 0.0062), (0.016, -0.0062), (0.010, -0.0062)], thick=0.0026, mat=mat)
    root = bpy.data.objects.new(name, None); coll.objects.link(root)
    for o in (bow, bl, col): o.parent = root
    return root

def house_tag():
    out = [(-0.017, -0.019), (0.017, -0.019), (0.017, 0.006), (0.0, 0.021), (-0.017, 0.006)]
    hole = circle(0.0, 0.012, 0.0024, 24)
    door = [(-0.004, -0.019+0.004), (0.004, -0.015), (0.004, -0.004), (-0.004, -0.004)]
    door = [(-0.004, -0.0145), (0.004, -0.0145), (0.004, -0.004), (-0.004, -0.004)]
    win = [(0.006, 0.0), (0.012, 0.0), (0.012, -0.006), (0.006, -0.006)]
    return flat("maison", out, [hole, door[::-1], win[::-1]], 0.0042, 0.0006, M_GOLD)

KX, KY, KR, KS = E("KX", -0.055), E("KY", -0.075), E("KR", 18.0), E("KS", 1.5)
trousseau = bpy.data.objects.new("trousseau", None); coll.objects.link(trousseau)
ring_c = Vector((0, 0, 0.0013))
bpy.ops.mesh.primitive_torus_add(major_radius=0.0155, minor_radius=0.0011, major_segments=64, minor_segments=12,
                                 location=ring_c, rotation=(math.radians(4), 0, 0))
ring = link(bpy.context.object, M_STEEL); bpy.ops.object.shade_smooth()
def place(ob, ang_deg, dist, z, tilt=0.0):
    ang = math.radians(ang_deg)
    ob.location = Vector((math.cos(ang)*dist, math.sin(ang)*dist, z))
    ob.rotation_euler = (math.radians(tilt), 0, ang)
k1 = key("cle_laiton", M_BRASS); place(k1, -20, 0.0215, 0.0011, tilt=2)
k2 = key("cle_acier", M_STEEL, 0.056); place(k2, 35, 0.0215, 0.0011, tilt=-3)
tag = house_tag(); tag.location = (-0.024, 0.006, 0.0021); tag.rotation_euler = (0, 0, math.radians(140))
for o in (ring, k1, k2, tag): o.parent = trousseau
trousseau.location = (KX, KY, 0); trousseau.rotation_euler = (0, 0, math.radians(KR)); trousseau.scale = (KS, KS, KS)
ring_c = Vector((KX, KY, 0))

# ------------------------------------------------------------------ lumière
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; wn = w.node_tree
env = wn.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(f"{TEX}/studio_2k.hdr")
wn.links.new(env.outputs["Color"], wn.nodes["Background"].inputs["Color"])
wn.nodes["Background"].inputs["Strength"].default_value = E("HDRI", 0.8)
mpw = wn.nodes.new("ShaderNodeMapping"); tcw = wn.nodes.new("ShaderNodeTexCoord")
wn.links.new(tcw.outputs["Generated"], mpw.inputs["Vector"]); wn.links.new(mpw.outputs["Vector"], env.inputs["Vector"])
mpw.inputs["Rotation"].default_value = (0, 0, math.radians(E("HROT", 120.0)))

sun_dir = Vector((E("SDX", 0.72), E("SDY", 0.5), E("SDZ", -0.46))).normalized()
sun = bpy.data.objects.new("soleil", bpy.data.lights.new("soleil", "SUN")); coll.objects.link(sun)
sun.data.energy = E("SUN", 6.5); sun.data.angle = math.radians(1.2); sun.data.color = lin("#FFDDB2")[:3]
sun.rotation_euler = sun_dir.to_track_quat("-Z", "Y").to_euler()
# stores vénitiens hors champ, entre le soleil et la scène
if E("BLINDS", 1):
    center = Vector((0.0, 0.1, 0.1)) - sun_dir * 0.9
    q = sun_dir.to_track_quat("-Z", "Y")
    for i in range(-9, 10):
        off = q @ Vector((0, i*0.075, 0))
        bpy.ops.mesh.primitive_cube_add(size=1, location=center + off, rotation=q.to_euler())
        s = bpy.context.object; s.scale = (2.0, 0.03, 0.004); s.visible_camera = False; link(s, M_CARD)

# ------------------------------------------------------------------ caméra
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); coll.objects.link(cam); sc.camera = cam
cam.data.lens = E("LENS", 45.0); cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 30
tgt = Vector((E("TX", 0.0), E("TY", 0.0), E("TZ", 0.07)))
el, dist = math.radians(E("EL", 16.0)), E("DIST", 0.62)
cam.location = tgt + Vector((E("CAMX", 0.03), -math.cos(el)*dist, math.sin(el)*dist))
cam.rotation_euler = (tgt - cam.location).to_track_quat("-Z", "Y").to_euler()
cam.data.shift_x, cam.data.shift_y = E("SX", 0.0), E("SY", 0.14)
cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = E("FSTOP", 4.0)
cam.data.dof.focus_distance = (Vector((CX, CY - D/2, H*0.45)) - cam.location).length

from bpy_extras.object_utils import world_to_camera_view as w2c
bpy.context.view_layer.update()
for nm_, p in [("cal haut", Vector((CX, CY, H))), ("cal bas G", Vector((CX-CW/2, CY-D, 0))), ("cal bas D", Vector((CX+CW/2, CY-D, 0))),
               ("cles", ring_c), ("mur bas", Vector((0, 0.42, 0)))]:
    v = w2c(sc, cam, p); print(f"PROJ {nm_}: x={v.x:.2f} y={v.y:.2f}")
if E("RENDER", 1) == 0: raise SystemExit
sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print("rendu :", OUT)
