import json,subprocess,sys
root='/home/user/Joaquinmggia/fernando-reel'
out=sys.argv[1]; seg=json.load(open(f'{root}/{out}/segmentos.json'))
W,H=4320,7680
only=set(map(int,sys.argv[2:])) if len(sys.argv)>2 else None
for i,(src,a,b,z,cx,hy,_) in enumerate(seg):
    if only and i not in only: continue
    cw=int(W/z)//2*2; ch=int(H/z)//2*2
    x=int(min(max(cx*W-cw/2,0),W-cw)); y=int(min(max(hy*H-0.15*ch,0),H-ch))
    d=b-a
    vf=f"crop={cw}:{ch}:{x}:{y},scale=1080:1920:flags=lanczos,eq=contrast=1.04:saturation=1.08,fps=30"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-i',f'{root}/fuente/20261127_{src}.mp4','-t',f'{d:.3f}',
      '-vf',vf,'-an','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p',f'{root}/{out}/assets/seg/s{i:02d}.mp4'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-i',f'{root}/fuente/20261127_{src}.mp4','-t',f'{d:.3f}',
      '-vn','-af','afade=t=in:d=0.02,areverse,afade=t=in:d=0.03,areverse','-ac','1','-ar','48000',f'{root}/{out}/assets/audio/a{i:02d}.wav'],check=True)
    print(i,f'{d:.2f}',flush=True)
