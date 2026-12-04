import subprocess
cut=[0.0,3.525,6.165,8.895,11.215,14.045,14.935,16.61,21.045,23.04,28.76]
targets=[0.1,3.65,6.32,9.1,12.3,16.25,18.45,20.5,26.65,29.0]
filt=[];labs=[];prev=0
for k,(s,e) in enumerate(zip(cut[:-1],cut[1:])):
    d=e-s; tg=targets[k]; assert tg>=prev-0.01,(k,tg,prev); prev=tg+d
    filt.append(f"[0]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={d-0.02:.3f}:d=0.02,adelay={int(tg*1000)}:all=1[p{k}]"); labs.append(f"[p{k}]")
    print(k,tg,round(tg+d,2))
fc=';'.join(filt)+';'+''.join(labs)+f"amix=inputs={len(labs)}:normalize=0,apad=whole_dur=35,atrim=0:35,highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=90,loudnorm=I=-15:TP=-1.5:LRA=8[v]"
subprocess.run(['ffmpeg','-v','error','-y','-i','assets/voz_raw.mp3','-filter_complex',fc,'-map','[v]','-ar','48000','-ac','1','assets/voz_placed.wav'],check=True)
subprocess.run('ffmpeg -v error -y -i assets/musica.mp3 -i assets/voz_placed.wav -filter_complex "[0][1]sidechaincompress=threshold=0.03:ratio=8:attack=10:release=400[d]" -map "[d]" -b:a 192k assets/musica_duck.mp3 && ffmpeg -v error -y -i assets/voz_placed.wav -b:a 192k assets/voz.mp3',shell=True,check=True)
