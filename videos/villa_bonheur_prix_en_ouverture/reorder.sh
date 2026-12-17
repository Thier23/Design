#!/bin/bash
# usage: reorder.sh video_in audio_src out   (price 1199-1399 | intro 0-284 | body 285-1198 | close 1400-end)
V=$1; A=$2; O=$3
ffmpeg -loglevel error -y -i "$V" -i "$A" -filter_complex "\
[0:v]split=4[v0][v1][v2][v3];\
[v0]trim=start_frame=1199:end_frame=1400,setpts=PTS-STARTPTS[p];\
[v1]trim=start_frame=0:end_frame=285,setpts=PTS-STARTPTS[i];\
[v2]trim=start_frame=285:end_frame=1199,setpts=PTS-STARTPTS[b];\
[v3]trim=start_frame=1400,setpts=PTS-STARTPTS[c];\
[p][i][b][c]concat=n=4:v=1:a=0[vo];\
[1:a]asplit=4[a0][a1][a2][a3];\
[a0]atrim=39.966667:46.666667,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=6.68:d=0.02[pa];\
[a1]atrim=0:9.5,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=9.48:d=0.02[ia];\
[a2]atrim=9.5:39.966667,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=30.446:d=0.02[ba];\
[a3]atrim=46.666667,asetpts=PTS-STARTPTS,afade=t=in:d=0.02[ca];\
[pa][ia][ba][ca]concat=n=4:v=0:a=1[ao]" -map "[vo]" -map "[ao]" -c:v libx264 -preset slow -crf 14 -pix_fmt yuv420p -r 30 -c:a aac -b:a 256k -movflags +faststart "$O"
echo "$O $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 "$O") $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$O")"
