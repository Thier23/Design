"""« Le plan est prêt » — mise à plat (vue du dessus) : plan A3, crayon, trousseau de clés. Rendu Cycles."""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio import *
from mathutils import Vector

sc = setup(expo=-0.2)
table(mat_wood(scale=1.2))
PW, PH = 0.42, 0.297
ROT = math.radians(E("PROT", -4.0))

# feuille dessous (léger décalage) + plan imprimé
paper = principled("papier", "#F3F0EA", 0.8, spec=0.3); add_bump(paper[2], paper[1], 300, 0.06)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0.008, 0.012, 0.0003), rotation=(0, 0, ROT + math.radians(3)))
o = link(bpy.context.object, paper[0]); o.scale = (PW, PH, 0.0004)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0.0008), rotation=(0, 0, ROT))
pl = link(bpy.context.object, mat_image("plan", f"{TEX}/plan_page.png", rough=0.7, bump=0.05)); pl.scale = (PW, PH, 1)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.0005), rotation=(0, 0, ROT))
o = link(bpy.context.object, paper[0]); o.scale = (PW*0.999, PH*0.999, 0.0005)

# crayon (corps hexagonal laqué vert, bois taillé, mine graphite)
def pencil(loc, ang):
    body = principled("crayon", "#2E7A21", 0.35, coat=0.4)[0]
    wood = principled("bois", "#D8B48A", 0.7)[0]; lead = principled("mine", "#2A2A2C", 0.35, metal=0.4)[0]
    L, R = 0.16, 0.0042
    root = bpy.data.objects.new("crayon", None); coll().objects.link(root)
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=R, depth=L, location=(0, 0, 0), rotation=(0, math.radians(90), 0))
    b = link(bpy.context.object, body); bv = b.modifiers.new("bev", "BEVEL"); bv.width = 0.0004; bv.segments = 2
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=R*0.98, radius2=0.0011, depth=0.018, location=(L/2 + 0.009, 0, 0), rotation=(0, math.radians(90), 0))
    w = link(bpy.context.object, wood); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.00115, radius2=0.0001, depth=0.004, location=(L/2 + 0.02, 0, 0), rotation=(0, math.radians(90), 0))
    g = link(bpy.context.object, lead); bpy.ops.object.shade_smooth()
    for x in (b, w, g): x.parent = root
    root.location = loc; root.rotation_euler = (0, 0, math.radians(ang))
    return root
pencil((E("PX", 0.06), E("PY", -0.14), 0.0042), E("PA", 14.0))

keyring((E("KX", -0.15), E("KY", -0.135), 0.0), rot_deg=E("KR", -30.0), scale=1.5)

lights(sc, sun_dir=(0.6, 0.45, -0.66), sun=6.0, center=(0, 0, 0.05), spacing=0.09)
cam = camera(sc, (0.0, 0.0, 0.0), 90.0, E("DIST", 0.98), lens=E("LENS", 50.0), az_deg=0.0,
             shift=(E("SX", 0.0), E("SY", 0.10)), fstop=8.0, focus=(0, 0, 0))
report(sc, cam, [("plan HG", (-PW/2, PH/2, 0)), ("plan BD", (PW/2, -PH/2, 0)), ("cles", (E("KX", -0.15), E("KY", -0.135), 0))])
render(sc, os.path.join(HERE, "render_plan_2160x2700.png"))
