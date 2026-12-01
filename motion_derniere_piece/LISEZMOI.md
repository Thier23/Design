# La dernière pièce : affiche de décembre animée

- `LA_DERNIERE_PIECE_decembre_1080x1240.mp4` : H.264 High, 1080×1240 (ratio de l'affiche), 30 i/s, 12,5 s, AAC 48 kHz 192 kb/s, −14 LUFS.
- `index.html` : scène animée. `window.seek(t)` dessine l'image à l'instant t ; la timeline se règle dans l'objet `T`.
- `tools/gen_textures.py` : génère le bois, les ombres de store et le détourage des icônes (à partir de l'affiche source).
- `tools/render.js` : rendu des images (Playwright). `tools/sound.py` : sound design synthétisé, sans droits tiers.

Rendu :
```
python3 tools/gen_textures.py affiche.jpg assets
node tools/render.js /tmp/frames 30
python3 tools/sound.py /tmp/sfx.wav
ffmpeg -framerate 30 -i /tmp/frames/f_%04d.png -i /tmp/sfx.wav -vf "scale=1080:1240:flags=lanczos,format=yuv420p" \
  -c:v libx264 -crf 16 -preset slow -movflags +faststart \
  -af "loudnorm=I=-14:TP=-1.5:LRA=9,volume=3dB,alimiter=limit=0.84:level=false" -c:a aac -b:a 192k out.mp4
```
