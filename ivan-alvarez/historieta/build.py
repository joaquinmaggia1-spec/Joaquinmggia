import json,subprocess,os
root='/home/user/Joaquinmggia/ivan-alvarez'; here=f'{root}/historieta'
seg=json.load(open(f'{here}/segmentos.json')); W,H=2160,3840
TM="zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=1.04:saturation=1.08"
def run(*a): subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
parts=[]; t=0; info=[]
for i,s in enumerate(seg):
    z=s['z']; cw=int(W/z)//2*2; ch=int(H/z)//2*2
    x=int(min(max(s['cx']*W-cw/2,0),W-cw)); y=int(min(max(s['hy']*H-0.15*ch,0),H-ch))
    vf=f"crop={cw}:{ch}:{x}:{y},scale=1080:1920:flags=lanczos,{TM}"
    src=f"{root}/fuente/IMG_{s['src']}.MOV"
    pts=sorted(s['fr']); cur=s['a']; k=0; segstart=t
    plan=[]
    for f,d in pts:
        if f>cur: plan.append(('p',cur,f))
        plan.append(('f',f,d)); cur=max(cur,f)
    if s['b']>cur: plan.append(('p',cur,s['b']))
    for kind,p,q in plan:
        o=f"{here}/assets/seg/s{i:02d}_{k}"
        if kind=='p':
            run('-ss',str(p),'-i',src,'-t',f'{q-p:.3f}','-vf',vf+',fps=30','-an','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p',o+'.mp4')
            run('-ss',str(p),'-i',src,'-t',f'{q-p:.3f}','-vn','-af','afade=t=in:d=0.03,areverse,afade=t=in:d=0.04,areverse','-ac','1','-ar','48000',o+'.wav')
            d=q-p
        else:
            fr=min(p,s['b']-0.04) if p>=s['b'] else p
            run('-ss',f'{max(fr-0.0,0):.3f}','-i',src,'-frames:v','1','-vf',vf,o+'.png')
            run('-loop','1','-i',o+'.png','-t',f'{q:.3f}','-vf','fps=30,format=yuv420p','-c:v','libx264','-crf','16','-preset','medium',o+'.mp4')
            run('-f','lavfi','-i','anullsrc=r=48000:cl=mono','-t',f'{q:.3f}',o+'.wav')
            d=q
        dd=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',o+'.mp4']))
        info.append((i,k,kind,round(t,3),round(dd,3))); t+=dd; parts.append(o); k+=1
    print(i,s['n'],'start',round(segstart,2),'end',round(t,2),flush=True)
open(f'{here}/assets/vlist.txt','w').write(''.join(f"file '{p}.mp4'\n" for p in parts))
open(f'{here}/assets/alist.txt','w').write(''.join(f"file '{p}.wav'\n" for p in parts))
run('-f','concat','-safe','0','-i',f'{here}/assets/vlist.txt','-c','copy',f'{here}/assets/edit.mp4')
run('-f','concat','-safe','0','-i',f'{here}/assets/alist.txt','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar','48000',f'{here}/assets/voz.wav')
run('-i',f'{here}/assets/voz.wav','-c:a','libmp3lame','-b:a','192k',f'{here}/assets/voz.mp3')
json.dump(info,open(f'{here}/assets/timing.json','w'))
for r in info: print(r)
