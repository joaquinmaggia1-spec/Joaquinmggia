#!/bin/bash
# usage: build.sh reelN  -> concat segments, voice, transcript, cut list
set -e
cd /home/user/Joaquinmggia/ivan-alvarez/$1
n=$(ls assets/seg/s*.mp4 | wc -l)
rm -f assets/audio/p*.wav
for i in $(seq -f "%02g" 0 $((n-1))); do vd=$(ffprobe -v error -show_entries format=duration -of csv=p=0 assets/seg/s$i.mp4); ffmpeg -v error -y -i assets/audio/a$i.wav -af "apad=whole_dur=$vd,atrim=0:$vd" assets/audio/p$i.wav; done
for i in $(seq -f "%02g" 0 $((n-1))); do echo "file 'seg/s$i.mp4'"; done > assets/vlist.txt
for i in $(seq -f "%02g" 0 $((n-1))); do echo "file 'audio/p$i.wav'"; done > assets/alist.txt
ffmpeg -v error -y -f concat -safe 0 -i assets/vlist.txt -c copy assets/edit.mp4
ffmpeg -v error -y -f concat -safe 0 -i assets/alist.txt -af "highpass=f=80,afftdn=nf=-28,acompressor=threshold=-20dB:ratio=3:attack=5:release=90,loudnorm=I=-15:TP=-1.5:LRA=8" -ar 48000 assets/voz.wav
ffmpeg -v error -y -i assets/voz.wav -c:a libmp3lame -b:a 192k assets/voz.mp3
ffmpeg -v error -y -i assets/edit.mp4 -vf "tpad=stop_mode=clone:stop_duration=3.6" -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p assets/edit_full.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 assets/edit.mp4); T=$(python3 -c "print(round($D+3.6,2))"); FO=$(python3 -c "print(round($T-2.2,2))")
ffmpeg -v error -y -ss ${2:-25} -i ../../disney-familia/fuente/744.mp3 -i assets/voz.wav -filter_complex "[0:a]atrim=0:$T,afade=t=in:d=0.8,afade=t=out:st=$FO:d=2.2[m];[1:a]apad,atrim=0:$T[k];[m][k]sidechaincompress=threshold=0.03:ratio=8:attack=10:release=400[o]" -map "[o]" -ar 44100 -b:a 192k assets/music/musica.mp3
mkdir -p tmp_tr && cp assets/voz.wav tmp_tr/ && NODE_USE_ENV_PROXY=1 node /root/.claude/skills/hyperframes/scripts/plugin-cli.mjs transcribe tmp_tr/voz.wav -m medium -l es --json >/dev/null 2>&1; mv tmp_tr/transcript.json assets/voz.json; rm -r tmp_tr
python3 -c "
import json,subprocess
w=json.load(open('assets/voz.json'));w=w if isinstance(w,list) else w['words']
print(' '.join(f\"{x['text']}({x['start']:.2f})\" for x in w))
t=0;c=[]
for i in range($n):
  d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'assets/seg/s{i:02d}.mp4'])); c.append(round(t,2)); t+=d
c.append(round(t,2)); print('cuts',c)"
