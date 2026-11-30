"""« Le plus beau cadeau de décembre : votre terrain » — terrain clos de parpaings, ruban bordeaux + nœud,
vue aérienne oblique, végétation tropicale. Rendu Cycles. Ressources : python fetch_assets.py (Poly Haven, CC0).
"""
import bpy, math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio import *
from mathutils import Vector, Matrix

sc = setup(expo=E("EXPO", 0.0))
sc.cycles.max_bounces = 6; sc.cycles.transparent_max_bounces = 16
random.seed(7)

# ------------------------------------------------------------------ matières texturées
def tex_mat(name, base, scale, nor=1.0, hue=None):
    m, b, nt = principled(name, "#808080", 0.8)
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (scale, scale, scale); nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    d, r, n = img(nt, f"{TEX}/{base}_diff.jpg"), img(nt, f"{TEX}/{base}_rough.jpg", True), img(nt, f"{TEX}/{base}_nor.jpg", True)
    for t in (d, r, n): nt.links.new(mp.outputs["Vector"], t.inputs["Vector"])
    col = d.outputs["Color"]
    if hue:
        hs = nt.nodes.new("ShaderNodeHueSaturation")
        hs.inputs["Hue"].default_value, hs.inputs["Saturation"].default_value, hs.inputs["Value"].default_value = hue
        nt.links.new(col, hs.inputs["Color"]); col = hs.outputs["Color"]
    nt.links.new(col, b.inputs["Base Color"]); nt.links.new(r.outputs["Color"], b.inputs["Roughness"])
    nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = nor
    nt.links.new(n.outputs["Color"], nm.inputs["Color"]); nt.links.new(nm.outputs["Normal"], b.inputs["Normal"])
    return m

M_GRASS = tex_mat("herbe", "aerial_grass_rock", 0.12, hue=(0.56, 1.5, 0.85))
M_DIRT = tex_mat("terre", "dirt_aerial_02", 0.16, hue=(0.49, 1.05, 0.95))
M_BLOCK = tex_mat("parpaing", "concrete_block_wall", 0.45, hue=(0.5, 0.5, 1.7))
sat = principled("satin", "#8A0A1F", 0.28, spec=0.6, coat=0.25)
sat[1].inputs["Anisotropic"].default_value = 0.6
sat[1].inputs["Sheen Weight"].default_value = 0.35; sat[1].inputs["Sheen Tint"].default_value = lin("#E06070")
M_SATIN = sat[0]
M_GOLD_TXT = principled("txt", "#F3E2C0", 0.5)[0]

# ------------------------------------------------------------------ sol
bpy.ops.mesh.primitive_plane_add(size=220, location=(0, 0, 0)); link(bpy.context.object, M_GRASS)
LX, LY, WH, WT = 18.0, 12.0, 0.6, 0.2              # terrain 18 x 12 m, mur 0,60 m (3 rangs), 0,20 m
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0.01)); f = link(bpy.context.object, M_DIRT); f.scale = (LX, LY, 1)
def wall_box(cx, cy, sx, sy):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(cx, cy, WH/2)); o = link(bpy.context.object, M_BLOCK)
    o.scale = (sx, sy, WH); bv = o.modifiers.new("b", "BEVEL"); bv.width = 0.01
for s in (-1, 1):
    wall_box(0, s*(LY/2 + WT/2), LX + 2*WT, WT)
    wall_box(s*(LX/2 + WT/2), 0, WT, LY)

# ------------------------------------------------------------------ ruban (bandes maillées)
def strip(name, pts, side, width, thick=0.006):
    """Bande de largeur `width` le long de pts ; `side` = vecteur largeur (constant ou par point)."""
    verts, faces = [], []
    for i, p in enumerate(pts):
        s = side[i] if isinstance(side, list) else side
        s = Vector(s).normalized() * width/2
        verts += [tuple(Vector(p) - s), tuple(Vector(p) + s)]
        if i: faces.append((2*i-2, 2*i-1, 2*i+1, 2*i))
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    o = link(bpy.data.objects.new(name, me), M_SATIN)
    so = o.modifiers.new("ep", "SOLIDIFY"); so.thickness = thick
    sub = o.modifiers.new("sub", "SUBSURF"); sub.levels = sub.render_levels = 2
    for p in me.polygons: p.use_smooth = True
    return o

RW = 1.5
def over_wall_path(axis, half, out):
    """Chemin au sol d'un côté à l'autre, passant par-dessus les deux murs."""
    z0, zt = 0.015, WH + 0.012
    stops = [-(half + out), -(half + WT + 0.25), -(half + WT + 0.02), -(half - 0.02), -(half - 0.25),
             half - 0.25, half - 0.02, half + WT + 0.02, half + WT + 0.25, half + out]
    zs = [z0, z0, zt, zt, z0, z0, zt, zt, z0, z0]
    pts = []
    for a in range(len(stops) - 1):
        for k in range(8):
            t = k/8; v = stops[a] + (stops[a+1]-stops[a])*t; z = zs[a] + (zs[a+1]-zs[a])*(3*t*t - 2*t*t*t)
            pts.append((v, 0, z) if axis == "x" else (0, v, z))
    pts.append((stops[-1], 0, z0) if axis == "x" else (0, stops[-1], z0))
    return pts
strip("ruban_x", over_wall_path("x", LX/2, 3.0), (0, 1, 0), RW)
ry = [(x, y, z + 0.008) for x, y, z in over_wall_path("y", LY/2, 3.0)]
strip("ruban_y", ry, (1, 0, 0), RW)

# nœud : deux boucles, deux pans, un nœud central
C = Vector((0, 0, 0.03))
def loop(yaw, L=3.6, Hh=1.4, lift=32):
    pts, sides = [], []
    R = Matrix.Rotation(math.radians(yaw), 3, "Z") @ Matrix.Rotation(math.radians(-lift), 3, "Y")
    for i in range(49):
        t = 2*math.pi*i/48
        p = Vector((L*(1-math.cos(t))/2, 0, Hh*math.sin(t)*0.5 + Hh*0.5*(1-math.cos(t))*0.15))
        pts.append(tuple(C + Vector((0, 0, 0.18)) + R @ p)); sides.append(tuple(R @ Vector((0, 1, 0.25*math.sin(t)))))
    return pts, sides
for yaw in (25, 205):
    p, s = loop(yaw); strip(f"boucle_{yaw}", p, s, RW*0.92, 0.008)
def tail(yaw, L=3.6):
    R = Matrix.Rotation(math.radians(yaw), 3, "Z"); pts = []
    for i in range(17):
        t = i/16; pts.append(tuple(C + R @ Vector((L*t, 0.25*math.sin(t*3), 0.2*(1-t)**2 + 0.02))))
    return pts, tuple(R @ Vector((0, 1, 0)))
for yaw in (-60, 140):
    p, s = tail(yaw); strip(f"pan_{yaw}", p, s, RW*0.9, 0.007)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.5, location=C + Vector((0, 0, 0.3))); kn = link(bpy.context.object, M_SATIN)
kn.scale = (1.25, 0.95, 0.75); bpy.ops.object.shade_smooth()

# inscription imprimée sur le ruban (côté avant)
text3d(E("RTXT", "VOTRE TERRAIN"), 0.62, M_GOLD_TXT, (0, -4.2, 0.035), rot=(0, 0, math.radians(-90)), extrude=0.001, spacing=1.15)

# ------------------------------------------------------------------ végétation
def load_gltf(name):
    d = os.path.join(HERE, "models", name)
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(d, f"{name}_1k.gltf"))
    objs = [o for o in bpy.data.objects if o not in before]
    for o in objs: o.hide_render = True; o.hide_viewport = True; o.location = (1000, 1000, -1000)
    return objs
def instance(objs, loc, rot, s):
    for o in objs:
        if o.type != "MESH" or o.parent and o.parent.type == "MESH": continue
        c = o.copy(); c.hide_render = False; c.hide_viewport = False; coll().objects.link(c)
        c.location = Vector(loc); c.rotation_euler = (o.rotation_euler.x, 0, rot); c.scale = tuple(v*s for v in o.scale)
trees = [load_gltf("island_tree_01"), load_gltf("island_tree_02")]
# arbres en couronne autour du terrain (hors champ du nœud)
for i in range(170):
    a = random.uniform(0, 2*math.pi); r = random.uniform(12.5, 36)
    x, y = r*math.cos(a)*1.15, r*math.sin(a)*0.95
    if abs(x) < LX/2 + 3.5 and abs(y) < LY/2 + 3.5: continue
    instance(random.choice(trees), (x, y, 0), random.uniform(0, 6.28), random.uniform(1.4, 2.4))
# touffes d'herbe : dans le terrain (rares) et autour (denses)
for i in range(0):
    x, y = random.uniform(-26, 26), random.uniform(-20, 24)
    inside = abs(x) < LX/2 and abs(y) < LY/2
    if inside and random.random() > 0.12: continue
    if abs(x) < 0.9 or abs(y) < 0.9: continue          # pas sur le ruban
    instance(grass, (x, y, 0), random.uniform(0, 6.28), random.uniform(1.4, 2.6) * (0.6 if inside else 1))

# ------------------------------------------------------------------ lumière + caméra
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; wn = w.node_tree
env = wn.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(f"{TEX}/sky_2k.hdr")
wn.links.new(env.outputs["Color"], wn.nodes["Background"].inputs["Color"]); wn.nodes["Background"].inputs["Strength"].default_value = E("HDRI", 0.6)
sun = bpy.data.objects.new("soleil", bpy.data.lights.new("soleil", "SUN")); coll().objects.link(sun)
sun.data.energy = E("SUN", 4.2); sun.data.angle = math.radians(1.5); sun.data.color = lin("#FFE4C0")[:3]
sun.rotation_euler = Vector((E("SDX", 0.55), E("SDY", -0.35), E("SDZ", -0.55))).normalized().to_track_quat("-Z", "Y").to_euler()

cam = camera(sc, (E("TX", 0.0), E("TY", 0.5), 0.0), E("EL", 42.0), E("DIST", 31.0), lens=E("LENS", 35.0), az_deg=E("AZ", -18.0),
             shift=(E("SX", 0.03), E("SY", 0.0)), fstop=11.0)
report(sc, cam, [("coin AG", (-LX/2, LY/2, 0)), ("coin AD", (LX/2, LY/2, 0)), ("coin BG", (-LX/2, -LY/2, 0)), ("coin BD", (LX/2, -LY/2, 0)), ("noeud", tuple(C))])
render(sc, os.path.join(HERE, "render_terrain_2160x2700.png"))
