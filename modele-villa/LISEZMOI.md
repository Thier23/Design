# Modèle vidéo « Villa » — TP N'SIKAN · Projet Espoir

Structure : intro officielle (0 – 9,5 s, reprise de la vidéo d'origine) + présentation animée (9,5 – 54,25 s)
calée sur la musique et les effets sonores d'origine.

## Créer la vidéo d'une nouvelle villa
1. Remplacer les images dans `assets/` (format paysage 3:2, même angle de vue pour l'avant/après) :
   - `finie.webp` : rendu de la villa terminée
   - `gros_oeuvre.webp` : photo / rendu du gros œuvre
2. Modifier `config.json` : nom de la villa, prix, téléphone, e-mail, mention légale.
3. Générer :
```bash
python3 build.py
node render.js file://$PWD/index.html corps.mp4 285 1626
ffmpeg -i video_origine.mp4 -i corps.mp4 -filter_complex "[0:v]trim=end_frame=285,setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1:a=0[v]" -map "[v]" -map 0:a -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a copy Villa.mp4
```
`video_origine.mp4` = la vidéo contenant l'intro et la bande son officielles (Projet_Elixir_1.mp4).
