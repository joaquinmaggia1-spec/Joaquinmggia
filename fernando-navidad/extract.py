import json,subprocess,sys
R='/home/user/Joaquinmggia/fernando-navidad'
seg=json.load(open(f'{R}/segmentos.json'))
only=set(map(int,sys.argv[1:])) if len(sys.argv)>1 else None
for i,(src,a,b,z,cx,hy,kind,_) in enumerate(seg):
    if only and i not in only: continue
    f=f'{R}/fuente/IMG_{src}'; d=b-a
    hdr=src.endswith('.mov')
    W,H=(2160,3840) if hdr else (720,1280)
    cw=int(W/z)//2*2; ch=int(H/z)//2*2
    x=int(min(max(cx*W-cw/2,0),W-cw)); y=int(min(max(hy*H-0.3*ch,0),H-ch))
    tm=',zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p' if hdr else ''
    vf=f"crop={cw}:{ch}:{x}:{y},scale=1080:1920:flags=lanczos{tm},eq=contrast=1.04:saturation=1.1,fps=30"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-i',f,'-t',f'{d:.3f}','-vf',vf,'-an','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p',f'{R}/assets/seg/s{i:02d}.mp4'],check=True)
    g='0dB' if kind=='v' else '-14dB'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-i',f,'-t',f'{d:.3f}','-vn','-af',f'highpass=f=70,volume={g},afade=t=in:d=0.03,areverse,afade=t=in:d=0.04,areverse','-ac','1','-ar','48000',f'{R}/assets/audio/a{i:02d}.wav'],check=True)
    print(i,f'{d:.2f}',flush=True)
