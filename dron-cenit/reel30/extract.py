import subprocess,json,sys
# file, src_start, out_dur, speed, cx(0-1), note
S=json.load(open('segmentos.json'))
only=[int(x) for x in sys.argv[1:]]
for i,(f,t,d,sp,cx,note) in enumerate(S):
    if only and i not in only: continue
    src=f'../fuente/{f}'; out=f'seg/s{i:02d}.mp4'
    if f.lower().endswith(('.jpeg','.jpg','.png')):
        n=int(d*30)
        # Ken Burns: crop vertical window panning, slight zoom
        vf=(f"scale=8000:-1,zoompan=z='1.18-0.10*on/{n}':x='(iw-iw/zoom*0.5625*ih/iw*iw/ih*0)+{cx}*(iw-ih*9/16/zoom)+0*on':"
            f"y='(ih-ih/zoom)/2':d={n}:s=1080x1920:fps=30")
        # simpler pan
        vf=(f"scale=-1:3840,crop=2160:3840:'({cx}*(iw-2160))+ (0.08*(iw-2160))*t/{d}':0,scale=1080:1920,fps=30")
        cmd=['ffmpeg','-v','error','-y','-loop','1','-i',src,'-t',str(d),'-vf',vf+',eq=contrast=1.04:saturation=1.1,format=yuv420p','-c:v','libx264','-crf','16','-preset','fast','-an',out]
    else:
        w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip().split(','))
        if w>h:
            crop=f"crop=ih*9/16:ih:{cx}*(iw-ih*9/16):0,"
        else: crop=""
        vf=f"setpts=(PTS-STARTPTS)/{sp},{crop}scale=1080:1920:flags=lanczos,fps=30,eq=contrast=1.05:saturation=1.12,format=yuv420p"
        cmd=['ffmpeg','-v','error','-y','-ss',str(t),'-t',str(d*sp+0.1),'-i',src,'-vf',vf,'-t',str(d),'-c:v','libx264','-crf','16','-preset','fast','-an',out]
    subprocess.run(cmd,check=True); print(i,note,flush=True)
