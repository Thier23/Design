"""« Votre villa commence ici » — terrain vierge + villa dessinée en traits blancs (esquisse 3D), Rendu Cycles.
Ressources : python fetch_assets.py (Poly Haven, CC0).
"""
import bpy, math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio import *
from mathutils import Vector

sc = setup(expo=E("EXPO", 0.0))
random.seed(3)

M_GRASS = tex_mat("herbe", "aerial_grass_rock", 0.12, hue=(0.56, 1.5, 0.85))
M_DIRT = tex_mat("terre", "dirt_aerial_02", 0.16, hue=(0.49, 1.05, 0.95))
bpy.ops.mesh.primitive_plane_add(size=300); link(bpy.context.object, M_GRASS)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -2, 0.01)); d = link(bpy.context.object, M_DIRT); d.scale = (26, 30, 1)

# ------------------------------------------------------------------ villa en traits blancs
LINE = principled("trait", "#FFFFFF", 0.5)
em = LINE[2].nodes.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = E("GLOW", 1.6)
mx = LINE[2].nodes.new("ShaderNodeMixShader"); mx.inputs["Fac"].default_value = 0.65
LINE[2].links.new(LINE[1].outputs["BSDF"], mx.inputs[1]); LINE[2].links.new(em.outputs["Emission"], mx.inputs[2])
LINE[2].links.new(mx.outputs["Shader"], LINE[2].nodes["Material Output"].inputs["Surface"])
LW = E("LW", 0.07)
def wire_box(x0, x1, y0, y1, z0, z1):
    bpy.ops.mesh.primitive_cube_add(size=1, location=((x0+x1)/2, (y0+y1)/2, (z0+z1)/2))
    o = link(bpy.context.object, LINE[0]); o.scale = (x1-x0, y1-y0, z1-z0)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    w = o.modifiers.new("w", "WIREFRAME"); w.thickness = LW; w.use_even_offset = True
    o.visible_shadow = False
def wire_rect_front(x0, x1, z0, z1, y):
    bpy.ops.mesh.primitive_plane_add(size=1, location=((x0+x1)/2, y, (z0+z1)/2), rotation=(math.radians(90), 0, 0))
    o = link(bpy.context.object, LINE[0]); o.scale = (x1-x0, z1-z0, 1)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    w = o.modifiers.new("w", "WIREFRAME"); w.thickness = LW*0.8; o.visible_shadow = False
def mullion(x, z0, z1, y):
    wire_rect_front(x - 0.001, x + 0.001, z0, z1, y)
# volumes (d'après la villa Douceur, simplifiée)
wire_box(-6.0, 1.0, -4.0, 4.0, 0.0, 3.2)          # RDC gauche
wire_box(1.0, 6.0, -3.0, 4.0, 0.0, 3.2)           # RDC droite (en retrait)
wire_box(-4.5, 4.5, -3.6, 4.0, 3.2, 6.4)          # étage
wire_box(-6.4, 1.4, -4.4, 4.4, 3.2, 3.45)         # dalle débordante RDC
wire_box(-4.9, 4.9, -4.0, 4.4, 6.4, 6.65)         # dalle de toit
wire_box(-0.6, 1.0, -4.0, -3.6, 0.0, 6.4)         # poteau / pierre
wire_box(-1.6, 1.6, -4.9, -4.0, 0.0, 0.18)        # perron
wire_box(1.2, 4.3, -4.6, -3.6, 3.45, 3.55)        # balcon (dalle)
wire_box(1.2, 4.3, -4.6, -4.55, 3.55, 4.5)        # garde-corps vitré
# baies
wire_rect_front(-5.3, -3.3, 0.9, 2.5, -4.01); mullion(-4.3, 0.9, 2.5, -4.02)
wire_rect_front(-2.6, -1.0, 0.0, 2.6, -4.01)                                   # porte
wire_rect_front(1.6, 5.2, 0.0, 2.6, -3.01); mullion(3.4, 0.0, 2.6, -3.02)       # baie vitrée
wire_rect_front(-3.8, -1.6, 4.3, 5.6, -3.61)
wire_rect_front(1.4, 4.1, 3.6, 5.9, -3.61); mullion(2.75, 3.6, 5.9, -3.62)

# allée en pointillés vers la porte
DOT = principled("pointille", "#FFFFFF", 0.6)[0]
for side in (-1.9, -0.6):
    for i in range(26):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.09, depth=0.02, location=(side + 0.0*i, -5.2 - i*0.55, 0.02))
        link(bpy.context.object, DOT)
for i in range(26):
    for x in (-1.55, -1.25, -0.95):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.06, depth=0.02, location=(x, -5.2 - i*0.55 - 0.27, 0.02)); link(bpy.context.object, DOT)
# bornes du terrain (piquets)
for x, y in [(-11, -16), (11, -16), (-11, 9), (11, 9)]:
    bpy.ops.mesh.primitive_cylinder_add(radius=0.05, depth=0.9, location=(x, y, 0.45)); link(bpy.context.object, DOT)

# ------------------------------------------------------------------ végétation
trees = [load_gltf("island_tree_01"), load_gltf("island_tree_02")]
for i in range(140):
    x, y = random.uniform(-70, 70), random.uniform(14, 90)
    if abs(x) < 9 and y < 22: continue
    instance(random.choice(trees), (x, y, 0), random.uniform(0, 6.28), random.uniform(1.4, 2.6))
for i in range(40):                                  # arbustes latéraux
    x = random.choice((-1, 1))*random.uniform(16, 40); y = random.uniform(-30, 14)
    instance(random.choice(trees), (x, y, 0), random.uniform(0, 6.28), random.uniform(1.0, 2.0))

# ------------------------------------------------------------------ ciel, soleil, caméra
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; wn = w.node_tree
env = wn.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(f"{TEX}/sky_2k.hdr")
mp = wn.nodes.new("ShaderNodeMapping"); tc = wn.nodes.new("ShaderNodeTexCoord")
wn.links.new(tc.outputs["Generated"], mp.inputs["Vector"]); wn.links.new(mp.outputs["Vector"], env.inputs["Vector"])
mp.inputs["Rotation"].default_value = (0, 0, math.radians(E("HROT", 200.0)))
wn.links.new(env.outputs["Color"], wn.nodes["Background"].inputs["Color"]); wn.nodes["Background"].inputs["Strength"].default_value = E("HDRI", 0.8)
sun = bpy.data.objects.new("soleil", bpy.data.lights.new("soleil", "SUN")); coll().objects.link(sun)
sun.data.energy = E("SUN", 4.0); sun.data.angle = math.radians(1.5); sun.data.color = lin("#FFE4C0")[:3]
sun.rotation_euler = Vector((E("SDX", 0.5), E("SDY", 0.6), E("SDZ", -0.45))).normalized().to_track_quat("-Z", "Y").to_euler()

cam = camera(sc, (E("TX", 0.0), E("TY", 0.0), E("TZ", 3.0)), E("EL", 9.0), E("DIST", 22.0), lens=E("LENS", 32.0), az_deg=E("AZ", -12.0),
             shift=(E("SX", 0.0), E("SY", 0.05)), fstop=16.0)
report(sc, cam, [("toit G", (-4.9, -4, 6.65)), ("toit D", (4.9, -4, 6.65)), ("sol G", (-6, -4, 0)), ("sol D", (6, -3, 0)), ("allee", (-1.2, -19, 0))])
render(sc, os.path.join(HERE, "render_vision_2160x2700.png"))
