# HAFIZ-TECH — Spot accessoires Apple (9:16, 4K)

## Livrables

| Fichier | Contenu |
|---|---|
| `renders/HAFIZ-TECH_9x16_4K.mp4` | Master diffusion : 2160×3840, 30 fps, H.264 High 5.2, Rec.709, AAC 48 kHz 320 kb/s, −14 LUFS / −1 dBTP |
| `renders/HAFIZ-TECH_9x16_1080p.mp4` | Version réseaux légère (1080×1920) |
| `renders/HAFIZ-TECH_9x16_4K_SANS_TEXTE.mp4` | Même montage, sans titres (l'écran final et le logo animé dans l'écran restent) |
| `audio/HAFIZ-TECH_mix_-14LUFS.wav` | Mix final musique + sound design, 48 kHz / 16 bits |
| `audio/HAFIZ-TECH_musique_seule.wav` | Musique seule (pour poser la voix off) |
| `after_effects/HAFIZ_TECH_rebuild.jsx` | Reconstruction AE : LOGO_ANIM, SCREEN_LOGO (corner pin), titres éditables, END_CARD |
| `assets/logo/*.png` | Logo officiel détouré, 4 calques séparés (H, AFIZ, TECH, prise USB), 3960×1416 |
| `scripts/` | Pipeline complet (nettoyage, compositing, musique, sound design) |
| `qc/` | Planches de contrôle |

Durée : **49,1 s**. La version avec voix off n'est pas livrée : voir « Limites ».

## Découpage (temps de sortie)

| TC | Séquence | Source (s) | Traitement |
|---|---|---|---|
| 00:00.0–04.7 | 1. Déballage iPhone | 0.0–4.7 | « L'excellence technologique » |
| 04.7–08.9 | 2. Découverte (objectifs, finitions) | 4.7–8.9 | « Chaque détail compte » |
| 08.9–09.4 | 2b. Fourreau du kit HAFIZ-TECH | 12.0–12.5 | Logo et signature gravés (débossés) dans le fourreau |
| 09.4–13.2 | 3. Nettoyage et protection des objectifs, plateau d'installation | 13.3–14.4 / 15.4–16.1 / 19.2–20.3 (0,8×) / 22.1–22.7 | « Protégez ce qui compte » |
| 13.2–15.0 | 3b. Préparation de l'écran | 24.5–26.3 | – |
| 15.0–15.9 | 3c. Film de pose HAFIZ-TECH | 26.4–27.3 | Logo gravé dans le film rouge |
| 15.9–19.1 | 4. Allumage + logo HAFIZ-TECH dans l'écran | plaque 29.53 s, tenue 3,2 s + push-in 7,5 % | Corner pin, reflets du verre gardés, débord lumineux sur la table |
| 19.1–22.0 | 4b. Écran de verrouillage d'origine | 29.57–32.5 | Reprise du beat · « Technologie. Protection. Élégance. » |
| 22.0–22.9 | 5a. Boîte de coque HAFIZ-TECH | 32.7–33.6 | Logo gravé dans la boîte |
| 22.9–41.1 | 5. Coques HAFIZ-TECH et accessoires | 34.3–52.6 | Logo gravé dans chaque coque |
| 41.1–49.1 | 6. Écran final | – | Révélation circulaire, coordonnées affichées 6,2 s |

## Nettoyage et marques
- **TikTok** : le logo (à gauche puis à droite) et le pseudo « @flolabofficial » sont retirés sur toutes les images, et l'outro TikTok (52,6 s → fin) est supprimée. Méthode : détection image par image, puis masque sur les glyphes et l'ombre. La zone est reconstruite par patchs (FSR), avec une stabilisation temporelle. **Contrôle automatique final : aucune occurrence détectée.**
- **Présentation de la gamme HAFIZ-TECH (en commande)** : sur les emballages et accessoires montrés, les marques d'origine sont effacées et le logo HAFIZ-TECH est **gravé (débossé) dans la matière**, comme un marquage de fabrication.
  - Supports : boîte de coque, fourreau du kit (avec la signature « LA TECHNOLOGIE À VOTRE PORTÉE »), film de pose, coques.
  - Tracking : KLT avec homographie, coins lissés dans le temps.
  - Effacement : reconstruction FSR de la matière (carton, film, coque).
  - Gravure : le relief du logo est éclairé par la lumière de la scène (arête claire en haut à gauche, ombre portée en bas à droite) avec un fond de gravure légèrement assombri et une encre ton sur ton (`scripts/engrave.py`). La lumière du support passe sur le marquage, le grain du matériau passe par-dessus, avec le flou du plan et un flou de mouvement à 180°. Les doigts passent devant le logo (matte peau).
  - Les plans dont le support est trop complexe à traiter proprement (carte NanoArmour, plateau OneTime, pile de boîtes en mouvement, sachets) sont retirés au montage. Aucune marque tierce n'est visible.
  - La mention **« Visuels non contractuels »** apparaît sur les plans produits (à retirer quand la gamme est livrée : `--textless` ou `MENTION_SEGS` dans `comp.py`).
- Apple et son logo sont intacts. Le téléphone n'est pas modifié.

## Écran final
Textes exacts du brief, plus pictogrammes de localisation et de téléphone. Les QR codes ont été extraits de l'affiche sans être régénérés, puis décodés pour vérification :
- **WhatsApp** → `https://wa.me/message/7MJQAPG22CCQJ1`. Il est intégré et décode correctement dans le rendu final.
- **Facebook** → `https://www.facebook.com/waliyastore`. Ce lien pointe vers une page au nom de **« waliyastore »** et non HAFIZ-TECH, donc il n'est **pas intégré**. Envoyer le bon lien pour l'ajouter.

## Étalonnage, restauration, upscale
Ordre de la chaîne : `hqdn3d 1.2:1.2:3.5:3.5` (débruitage temporel) → Lanczos 2× → CAS 0,55 → Lanczos jusqu'à 2160×3840 → courbe `0/0 0.25/0.225 0.62/0.76 1/1` (blancs propres, noirs tenus) → saturation 1,04 → unsharp 0,35 → grain luminance fin (σ 2,6) pour masquer l'interpolation.
Source d'origine : 576×1024. Aucun détail n'est inventé : il n'y a pas d'upscale génératif.

## Son
Musique originale pop-rock composée et synthétisée pour ce spot : 120 BPM, Ré majeur, grille I–V–vi–IV (Ré–La–Si m–Sol). Batterie, guitares saturées doublées gauche/droite, basse au médiator, mélodie lead. Elle ne dépend d'aucun catalogue tiers, donc l'usage commercial est libre.
Structure : intro en guitare claire, puis couplet saturé à 4,7 s. Break sur l'allumage (15,9 s) avec un roulement de caisse claire. Le refrain plein démarre avec la mélodie sur l'écran de verrouillage (19,1 s). Outro en demi-tempo sous l'écran final, puis accord final.
Sound design synthétisé : glissement d'emballage, whooshes des titres, faisceau, pose du « H » (sub + carillon), impulsion USB, light sweep, montée et impact de l'écran final, ticks typographiques.

## Voix off : texte et calage
Voix masculine africaine francophone, posée et chaleureuse. Enregistrer à 48 kHz, puis compresser en 3:1 et dé-esser.

| TC | Texte |
|---|---|
| 00:00.8 → 00:05.0 | « L'excellence technologique se reconnaît dans chaque détail. » |
| 00:09.2 → 00:13.8 | « Découvrez l'univers Apple et ses accessoires chez Hafiz Tech. » |
| 00:37.9 → 00:45.5 | « Pour vous en procurer, une seule adresse : Hafiz Tech, à la gare Samsung de Treichville, box 315 et 316. » |
| 00:45.9 → 00:48.8 | « Hafiz Tech, la technologie à votre portée. » |

Mix : voix à −16 LUFS court terme et musique baissée de 7 dB sous la voix (sidechain, attaque 20 ms, relâche 250 ms). Exporter ensuite avec `loudnorm=I=-14:TP=-1`.

Pose sur le master :
```
ffmpeg -i renders/HAFIZ-TECH_9x16_4K.mp4 -i vo.wav -i audio/HAFIZ-TECH_musique_seule.wav \
 -filter_complex "[2:a][1:a]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=250[m];[m][1:a]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1[a]" \
 -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 320k HAFIZ-TECH_9x16_4K_VO.mp4
```

## Limites (non réalisables dans cet environnement)
1. **Mains à peau noire** : il faut un modèle vidéo génératif avec cohérence temporelle, qui n'est pas disponible ici. Procédure :
   - **Runway Gen-4 Aleph** (video-to-video), par plan, sur la version `SANS_TEXTE` découpée aux TC ci-dessus.
     Prompt : *« Replace the hands with the hands of a Black African man, deep brown skin, natural texture, clean short nails, identical gestures and finger positions, same lighting, keep the iPhone and every object unchanged. »*
     Plans ≤ 5 s, seed fixe, même prompt partout.
   - Alternatives : **Kling 2.x** (Elements, référence main) ou **Wan 2.1 VACE** (local, avec masque des mains via SAM 2).
   - Réintégration : roto SAM 2 / Rotobrush 3 des mains générées, puis compositing sur la plaque d'origine pour garder le téléphone pixel-exact. Contrôle image par image (morphologie, scintillement, teint).
2. **Version avec voix off** : il n'y a pas de comédien ni de synthèse vocale naturelle ici, et une voix robotique est exclue par le brief. Utiliser le texte et le calage ci-dessus.
3. **ProRes 422 HQ** : non exporté (≈ 5 Go). Commande :
   `ffmpeg -i renders/HAFIZ-TECH_9x16_4K.mp4 -c:v prores_ks -profile:v 3 -pix_fmt yuv422p10le -c:a pcm_s24le HAFIZ-TECH_master_PRHQ.mov`
   (Pour un vrai master, relancer `scripts/comp.py` en sortie ProRes plutôt que de transcoder le H.264.)

## Reconstruire
```
python3 scripts/clean.py <source.mp4> clean.mkv        # détection TikTok (positions -> clean.mkv.json)
python3 scripts/clean3.py <source.mp4> clean.mkv.json clean3.mkv   # reconstruction FSR + stabilisation
python3 scripts/logo.py                                # calques du logo
python3 scripts/case_logo.py clean3.mkv clean4.mkv   # logo imprimé sur les coques
python3 scripts/rebrand.py clean4.mkv clean5.mkv     # emballages : effacement + impression HAFIZ-TECH
python3 scripts/comp.py out.mp4 [--textless] [--scale 0.5]
python3 scripts/music.py 49.1 0 && python3 scripts/sfx.py   # musique pop-rock + sound design
ffmpeg -i mix_raw.wav -af loudnorm=I=-14:TP=-1:LRA=9 mix.wav
```
Les chemins de travail sont en tête de chaque script (`WK`) et sont à adapter.
