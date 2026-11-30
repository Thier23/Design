"""Studio commun aux scènes 3D TP N'SIKAN (Blender/Cycles).
Table en noyer, mur bordeaux, HDRI studio neutre, soleil doré filtré par des stores, caméra, trousseau de clés.
Textures/HDRI : Poly Haven (CC0) dans tex/.
"""
import bpy, math, os
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(HERE, "tex")
FONT = os.path.join(HERE, "BarlowCondensed-ExtraBold.ttf")

def E(k, d):
    """Paramètre surchargeable par variable d'environnement (préfixe C_, sauf SAMPLES/SCALE/OUT/RENDER)."""
    if k in ("SAMPLES", "SCALE", "OUT", "RENDER"):
        return type(d)(os.environ.get(k, d))
    return type(d)(os.environ.get("C_" + k, d))

def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(((x+0.055)/1.055)**2.4 if x > 0.04045 else x/12.92 for x in c) + (1,)

def setup(expo=-0.3):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
    sc.cycles.samples = E("SAMPLES", 64); sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1350
    sc.render.resolution_percentage = E("SCALE", 50)
    sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"
    sc.view_settings.exposure = E("EXPO", expo)
    return sc

def coll():
    return bpy.context.collection

def link(ob, mat=None):
    if ob.name not in coll().objects: coll().objects.link(ob)
    if mat is not None and ob.data is not None:
        ob.data.materials.clear(); ob.data.materials.append(mat)
    return ob

# ------------------------------------------------------------------ matières
def principled(name, color, rough=0.5, metal=0.0, spec=0.5, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = lin(color); b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal; b.inputs["Specular IOR Level"].default_value = spec
    if coat: b.inputs["Coat Weight"].default_value = coat
    return m, b, m.node_tree

def add_bump(nt, bsdf, scale, strength, dist=0.0005):
    n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = 10
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = strength; bp.inputs["Distance"].default_value = dist
    nt.links.new(n.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], bsdf.inputs["Normal"])

def img(nt, path, noncolor=False):
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(path)
    if noncolor: t.image.colorspace_settings.name = "Non-Color"
    return t

def mat_wood(scale=1.6):
    m, b, nt = principled("noyer", "#6B4A33", 0.4)
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (scale, scale, scale); nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    d, r, n = img(nt, f"{TEX}/walnut_diff.jpg"), img(nt, f"{TEX}/walnut_rough.jpg", True), img(nt, f"{TEX}/walnut_nor_gl.jpg", True)
    for t in (d, r, n): nt.links.new(mp.outputs["Vector"], t.inputs["Vector"])
    hs = nt.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = 1.6; hs.inputs["Value"].default_value = 1.45
    nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = 0.6
    rm = nt.nodes.new("ShaderNodeMapRange"); rm.inputs["To Min"].default_value = 0.22; rm.inputs["To Max"].default_value = 0.55
    nt.links.new(d.outputs["Color"], hs.inputs["Color"]); nt.links.new(hs.outputs["Color"], b.inputs["Base Color"])
    nt.links.new(r.outputs["Color"], rm.inputs["Value"]); nt.links.new(rm.outputs["Result"], b.inputs["Roughness"])
    nt.links.new(n.outputs["Color"], nm.inputs["Color"]); nt.links.new(nm.outputs["Normal"], b.inputs["Normal"])
    return m

def mat_wall(color="#7A0A1D"):
    """Couleur à la caméra, rebond neutre (évite les dominantes)."""
    m, b, nt = principled("mur", color, 0.92, spec=0.3); add_bump(nt, b, 90, 0.25, 0.002)
    dif = nt.nodes.new("ShaderNodeBsdfDiffuse"); dif.inputs["Color"].default_value = lin("#6A5A55")
    lp = nt.nodes.new("ShaderNodeLightPath"); mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(lp.outputs["Is Camera Ray"], mx.inputs["Fac"]); nt.links.new(dif.outputs["BSDF"], mx.inputs[1])
    nt.links.new(b.outputs["BSDF"], mx.inputs[2]); nt.links.new(mx.outputs["Shader"], nt.nodes["Material Output"].inputs["Surface"])
    return m

def mat_image(name, path, rough=0.55, bump=0.04):
    m, b, nt = principled(name, "#FFFFFF", rough, spec=0.35)
    t = img(nt, path); nt.links.new(t.outputs["Color"], b.inputs["Base Color"])
    if bump: add_bump(nt, b, 700, bump)
    return m

def metals():
    return {"acier": principled("acier", "#D9D9DC", 0.18, 1.0)[0],
            "laiton": principled("laiton", "#E2B65E", 0.22, 1.0)[0],
            "dore": principled("dore", "#E8C27A", 0.28, 1.0)[0]}

# ------------------------------------------------------------------ décor
def table(mat=None, size=4):
    bpy.ops.mesh.primitive_plane_add(size=size, location=(0, 0, 0))
    return link(bpy.context.object, mat or mat_wood())

def wall(y=0.42, color="#7A0A1D"):
    bpy.ops.mesh.primitive_plane_add(size=4, location=(0, y, 2), rotation=(math.radians(90), 0, 0))
    return link(bpy.context.object, mat_wall(color))

def lights(sc, sun_dir=(0.72, 0.5, -0.46), sun=6.5, hdri=0.8, blinds=True, center=(0, 0.1, 0.1), spacing=0.075):
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; wn = w.node_tree
    env = wn.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(f"{TEX}/studio_2k.hdr")
    wn.links.new(env.outputs["Color"], wn.nodes["Background"].inputs["Color"])
    wn.nodes["Background"].inputs["Strength"].default_value = E("HDRI", hdri)
    d = Vector(sun_dir).normalized()
    s = bpy.data.objects.new("soleil", bpy.data.lights.new("soleil", "SUN")); coll().objects.link(s)
    s.data.energy = E("SUN", sun); s.data.angle = math.radians(1.2); s.data.color = lin("#FFDDB2")[:3]
    s.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    if blinds:
        slat = principled("lame", "#F4F2EE", 0.8)[0]
        c = Vector(center) - d*0.9; q = d.to_track_quat("-Z", "Y")
        for i in range(-12, 13):
            bpy.ops.mesh.primitive_cube_add(size=1, location=c + q @ Vector((0, i*spacing, 0)), rotation=q.to_euler())
            o = bpy.context.object; o.scale = (2.5, spacing*0.4, 0.004); o.visible_camera = False; link(o, slat)

def camera(sc, target, el_deg, dist, lens=45.0, az_deg=0.0, shift=(0.0, 0.0), fstop=4.0, focus=None):
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); coll().objects.link(cam); sc.camera = cam
    cam.data.lens = lens; cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 30
    t = Vector(target); el, az = math.radians(el_deg), math.radians(az_deg)
    cam.location = t + Vector((math.sin(az)*math.cos(el)*dist, -math.cos(az)*math.cos(el)*dist, math.sin(el)*dist))
    up = "Y"
    cam.rotation_euler = (t - cam.location).to_track_quat("-Z", up).to_euler()
    if el_deg >= 89.9: cam.rotation_euler = (0, 0, az)
    cam.data.shift_x, cam.data.shift_y = shift
    cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = fstop
    cam.data.dof.focus_distance = ((Vector(focus) if focus else t) - cam.location).length
    return cam

def report(sc, cam, pts):
    from bpy_extras.object_utils import world_to_camera_view as w2c
    bpy.context.view_layer.update()
    for n, p in pts:
        v = w2c(sc, cam, Vector(p)); print(f"PROJ {n}: x={v.x:.2f} y={v.y:.2f}")

def render(sc, out):
    if E("RENDER", 1) == 0: return
    sc.render.filepath = E("OUT", out)
    bpy.ops.render.render(write_still=True)
    print("rendu :", sc.render.filepath)

# ------------------------------------------------------------------ objets plats (courbes extrudées)
def flat(name, outer, holes=(), thick=0.0012, bev=0.00035, mat=None):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "2D"; cu.fill_mode = "BOTH"
    cu.extrude = max(thick/2 - bev, 0.00001); cu.bevel_depth = bev; cu.bevel_resolution = 3; cu.offset = -bev
    for poly in (outer, *holes):
        sp = cu.splines.new("POLY"); sp.points.add(len(poly)-1)
        for p, (x, y) in zip(sp.points, poly): p.co = (x, y, 0, 1)
        sp.use_cyclic_u = True
    return link(bpy.data.objects.new(name, cu), mat)

def circle(cx, cy, r, n=48):
    return [(cx + r*math.cos(2*math.pi*i/n), cy + r*math.sin(2*math.pi*i/n)) for i in range(n)]

def text3d(body, size, mat, loc, rot=(0, 0, 0), extrude=0.0002, parent=None, spacing=1.1):
    cu = bpy.data.curves.new("t_"+body, "FONT"); cu.body = body; cu.size = size
    cu.font = bpy.data.fonts.load(FONT, check_existing=True)
    cu.align_x, cu.align_y = "CENTER", "CENTER"; cu.space_character = spacing; cu.extrude = extrude
    ob = link(bpy.data.objects.new("t_"+body, cu), mat)
    if parent: ob.parent = parent
    ob.location = loc; ob.rotation_euler = rot
    return ob

def key(name, mat, length=0.062):
    bow = flat(name+"_tete", circle(0, 0, 0.0135), [circle(-0.006, 0, 0.0034)], 0.0022, mat=mat)
    blade = [(0.010, 0.0042), (length, 0.0042), (length+0.004, 0.0005), (length, -0.0028)]
    teeth = [(0.052, -0.0028), (0.049, -0.0062), (0.045, -0.0062), (0.042, -0.0035), (0.038, -0.0035),
             (0.035, -0.0068), (0.031, -0.0068), (0.028, -0.0040), (0.023, -0.0040), (0.020, -0.0060),
             (0.016, -0.0060), (0.016, -0.0042), (0.010, -0.0042)]
    bl = flat(name+"_lame", blade + teeth, thick=0.0018, mat=mat)
    col = flat(name+"_col", [(0.010, 0.0062), (0.016, 0.0062), (0.016, -0.0062), (0.010, -0.0062)], thick=0.0026, mat=mat)
    root = bpy.data.objects.new(name, None); coll().objects.link(root)
    for o in (bow, bl, col): o.parent = root
    return root

def keyring(loc, rot_deg=18.0, scale=1.5):
    M = metals()
    root = bpy.data.objects.new("trousseau", None); coll().objects.link(root)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.0155, minor_radius=0.0011, major_segments=64, minor_segments=12,
                                     location=(0, 0, 0.0013), rotation=(math.radians(4), 0, 0))
    ring = link(bpy.context.object, M["acier"]); bpy.ops.object.shade_smooth()
    def place(ob, a, dist, z, tilt):
        a = math.radians(a); ob.location = (math.cos(a)*dist, math.sin(a)*dist, z); ob.rotation_euler = (math.radians(tilt), 0, a)
    k1 = key("cle_laiton", M["laiton"]); place(k1, -20, 0.0215, 0.0011, 2)
    k2 = key("cle_acier", M["acier"], 0.056); place(k2, 35, 0.0215, 0.0011, -3)
    out = [(-0.017, -0.019), (0.017, -0.019), (0.017, 0.006), (0.0, 0.021), (-0.017, 0.006)]
    door = [(-0.004, -0.0145), (0.004, -0.0145), (0.004, -0.004), (-0.004, -0.004)]
    win = [(0.006, 0.0), (0.012, 0.0), (0.012, -0.006), (0.006, -0.006)]
    tag = flat("maison", out, [circle(0.0, 0.012, 0.0024, 24), door[::-1], win[::-1]], 0.0042, 0.0006, M["dore"])
    tag.location = (-0.024, 0.006, 0.0021); tag.rotation_euler = (0, 0, math.radians(140))
    for o in (ring, k1, k2, tag): o.parent = root
    root.location = loc; root.rotation_euler = (0, 0, math.radians(rot_deg)); root.scale = (scale,)*3
    return root

# ------------------------------------------------------------------ extérieurs (terrain, végétation)
def tex_mat(name, base, scale, nor=1.0, hue=None):
    """Matière Poly Haven tex/<base>_diff|rough|nor.jpg, projetée en coordonnées objet."""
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

def load_gltf(name):
    """Importe models/<name>/<name>_1k.gltf, masqué : sert de source pour instance()."""
    d = os.path.join(HERE, "models", name); before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(d, f"{name}_1k.gltf"))
    objs = [o for o in bpy.data.objects if o not in before]
    for o in objs: o.hide_render = True; o.hide_viewport = True; o.location = (1000, 1000, -1000)
    return objs

def instance(objs, loc, rot, s):
    for o in objs:
        if o.type != "MESH" or (o.parent and o.parent.type == "MESH"): continue
        c = o.copy(); c.hide_render = False; c.hide_viewport = False; coll().objects.link(c)
        c.location = Vector(loc); c.rotation_euler = (o.rotation_euler.x, 0, rot); c.scale = tuple(v*s for v in o.scale)
