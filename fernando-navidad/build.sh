#!/bin/bash
# concat segments + voice + ducked music
set -e
cd /home/user/Joaquinmggia/fernando-navidad
n=$(ls assets/seg/s*.mp4 | wc -l)
rm -f assets/audio/p*.wav
for i in $(seq -f "%02g" 0 $((n-1))); do vd=$(ffprobe -v error -show_entries format=duration -of csv=p=0 assets/seg/s$i.mp4); ffmpeg -v error -y -i assets/audio/a$i.wav -af "apad=whole_dur=$vd,atrim=0:$vd" assets/audio/p$i.wav; done
for i in $(seq -f "%02g" 0 $((n-1))); do echo "file 'seg/s$i.mp4'"; done > assets/vlist.txt
for i in $(seq -f "%02g" 0 $((n-1))); do echo "file 'audio/p$i.wav'"; done > assets/alist.txt
ffmpeg -v error -y -f concat -safe 0 -i assets/vlist.txt -c copy assets/edit.mp4
ffmpeg -v error -y -f concat -safe 0 -i assets/alist.txt -ar 48000 assets/voz_raw.wav
../ivan-alvarez/normlin.sh assets/voz_raw.wav assets/voz.wav -16 -ar 48000
ffmpeg -v error -y -i assets/voz.wav -c:a libmp3lame -b:a 256k assets/voz.mp3
ffmpeg -v error -y -i assets/edit.mp4 -vf "tpad=stop_mode=clone:stop_duration=2.2" -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p assets/edit_full.mp4
T=$(ffprobe -v error -show_entries format=duration -of csv=p=0 assets/edit_full.mp4); FO=$(python3 -c "print(round($T-2.0,2))")
ffmpeg -v error -y -ss ${1:-0} -i assets/music/510.mp3 -i assets/voz.wav -filter_complex "[0:a]atrim=0:$T,afade=t=in:d=0.6,afade=t=out:st=$FO:d=2.0[m];[1:a]apad,atrim=0:$T[k];[m][k]sidechaincompress=threshold=0.03:ratio=8:attack=10:release=400[o]" -map "[o]" -ar 44100 -b:a 192k assets/music/musica.mp3
python3 -c "
import subprocess
t=0;c=[]
for i in range($n):
  d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'assets/seg/s{i:02d}.mp4'])); c.append(round(t,3)); t+=d
c.append(round(t,3)); print(c)" > assets/cuts.json
cat assets/cuts.json
