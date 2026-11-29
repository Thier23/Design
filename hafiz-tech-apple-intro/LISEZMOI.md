# Intro motion design « HAFIZ-TECH · Nouveautés Apple 2026 »

Format 1080 × 1920 (9:16, Reels / Stories / TikTok), 30 i/s, 20 s, H.264 + AAC 320 kb/s, son à -14 LUFS.
Fichier final : `../HAFIZ-TECH_Intro_Apple_2026.mp4`

## Découpage (120 BPM, 1 temps = 0,5 s)
| Temps | Séquence |
|---|---|
| 0 – 3 s | Accroche : onde lumineuse, « L'attente est enfin terminée. » en or |
| 3 – 10 s | Carrousel : 7 produits (dont MacBook Pro), 1 s chacun, sur socle holographique |
| 10 – 13 s | Grille de cartes néon : tout l'univers Apple |
| 13 – 16 s | « Toute la boutique dans votre poche » : catalogue sur téléphone, défilement, ajout au panier (réf. Jumia) |
| 16 – 20 s | Appel à l'action : logo HAFIZ-TECH, bouton WhatsApp, 2 numéros, adresse |

## Modifier puis régénérer
1. Éditer `config.json` (numéro WhatsApp, adresse, Instagram, textes, produits).
2. Lancer :
```bash
python3 build.py
node render.js file://$PWD/index.html video_seule.mp4 30 20
python3 sfx.py && ffmpeg -y -i audio_brut.wav -af loudnorm=I=-14:TP=-2.5:LRA=9 -ar 48000 audio.wav
ffmpeg -y -i video_seule.mp4 -i audio.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -shortest -movflags +faststart ../HAFIZ-TECH_Intro_Apple_2026.mp4
```
Aperçu d'images fixes : `node preview.js file://$PWD/index.html <dossier> 1.5 4 13`.

Les produits sont des illustrations vectorielles originales (sans logo Apple). La musique et les effets sonores sont
synthétisés par `sfx.py` et ne contiennent aucun échantillon externe.

Charte : bleu roi HAFIZ-TECH (#1E4FD0, #143A9E, fond #030B26) et cyan (#D6F4FF → #5CC8FF → #2A8FE6).
Le logo `assets/logo_hafiz.png` est extrait de l'affiche fournie (matriciel) : à remplacer par le fichier vectoriel officiel.
Les durées se recalculent selon le nombre de produits de `config.json` ; dans `sfx.py`, ajuster `T_GRID`, `T_APP`, `T_CTA`, `DUR` en conséquence.
