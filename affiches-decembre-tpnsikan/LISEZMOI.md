# Série « Décembre » — TP N'SIKAN · Projet Espoir

Affiches 1080×1350 (4:5, Instagram / Facebook), exportées en 2160×2700 + PDF dans `exports/`.

## Série 3D réaliste (Blender / Cycles)
| Fichier | Concept | Scène |
|---|---|---|
| 05_puzzle_3d | La dernière pièce | `3d/puzzle_scene.py` |
| 06_cle_3d | La clé pour conclure (calendrier + clés) | `3d/calendar_scene.py` |
| 07_brique_3d | On pose la dernière brique | `3d/brique_scene.py` |
| 08_plan_3d | Le plan est prêt, à vous de conclure | `3d/plan_scene.py` |

Réglages communs (table, mur, lumière, caméra, clés) : `3d/studio.py`. Textures / HDRI : Poly Haven (CC0).

## Série graphique (2D) : 01 à 04

## Régénérer
```bash
# rendu 3D (bpy 5.x) : SAMPLES=128 SCALE=200 python 3d/brique_scene.py
python3 build.py && node render.js 2
```
Pages imprimées : `3d/calendar_page.html` (node 3d/page.js), `3d/plan_page.html` (node 3d/plan_page.js).
