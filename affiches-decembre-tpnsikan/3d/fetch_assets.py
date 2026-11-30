"""Télécharge les ressources Poly Haven (CC0) utilisées par terrain_scene.py."""
import json, os, urllib.request
H = os.path.dirname(os.path.abspath(__file__))
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})).read()
api = lambda a: json.loads(get(f"https://api.polyhaven.com/files/{a}"))
for m in ["island_tree_01", "island_tree_02", "grass_medium_01"]:
    g = api(m)["gltf"]["1k"]["gltf"]; d = os.path.join(H, "models", m); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, os.path.basename(g["url"])), "wb").write(get(g["url"]))
    for rel, f in g["include"].items():
        p = os.path.join(d, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "wb").write(get(f["url"]))
    print("modèle", m)
for t in ["aerial_grass_rock", "dirt_aerial_02", "concrete_block_wall"]:
    f = api(t)
    for k, short in [("Diffuse", "diff"), ("nor_gl", "nor"), ("Rough", "rough")]:
        open(os.path.join(H, "tex", f"{t}_{short}.jpg"), "wb").write(get(f[k]["2k"]["jpg"]["url"]))
    print("texture", t)
h = api("kloofendal_43d_clear_puresky")["hdri"]["2k"]["hdr"]["url"]
open(os.path.join(H, "tex", "sky_2k.hdr"), "wb").write(get(h)); print("hdri ok")
