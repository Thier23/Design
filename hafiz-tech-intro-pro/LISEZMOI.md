# HAFIZ-TECH · Film pro 2026-2027 (Apple · Samsung · Réparation)

- `../HAFIZ-TECH_Film_Pro_2026-2027.mp4` : film complet 1080×1920, 35,5 s, -14 LUFS (version 2, `index_v2.html` + `sfx_v2.py`).
- `../HAFIZ-TECH_Intro_Logo.mp4` : intro logo seule (4 s).
- `../HAFIZ-TECH_Intro_Pro_Apple_Samsung_2026.mp4` : version 1 (24 s, `index.html` + `sfx.py`).

## Découpage (v2, 120 BPM)
| Temps | Séquence |
|---|---|
| 0 – 4 s | Intro logo : H en deux moitiés qui se verrouillent, onde de choc, lettres, câble USB électrique, reflet chromé |
| 4 – 6 s | « Les nouveautés 2026-2027 » (titres qui claquent, aberration chromatique) |
| 6 – 7 s | Écran partagé Apple & Samsung |
| 7 – 9 s | Lifestyle : client + gamme iPhone 18 Pro |
| 9 – 15 s | 6 produits Apple sortis par sélection depuis le dock |
| 15 – 20,5 s | Rupture Samsung + 5 produits Samsung |
| 20,5 – 24,5 s | Réparation & diagnostic (photos réelles) |
| 24,5 – 29 s | Confiance / SAV : « Achat ou réparation : vous n'êtes jamais seul » |
| 29 – 30,5 s | Mosaïque |
| 30,5 – 35,5 s | Appel à l'action |

## Régénérer
Servir le dossier en HTTP (les masques CSS l'exigent) : `python3 -m http.server 8765`, puis
`node render.js http://127.0.0.1:8765/index_v2.html video_v2.mp4 30 35.5`, `python3 sfx_v2.py`,
normaliser (`loudnorm=I=-14:TP=-2.5`) et assembler avec ffmpeg.

Photos produits : Apple Newsroom / apple.com et Samsung Newsroom. Personnes : Pexels (voir `assets/people/CREDITS.md`).
