import subprocess,json,os
root='/home/user/Joaquinmggia/ucasal-varillas'
S=json.load(open(f'{root}/escenas.json'))
os.makedirs(f'{root}/assets/seg',exist_ok=True)
lst=[]
for i,s in enumerate(S):
    src=f"{root}/clips/{s['clip']}.mp4"
    w,h=map(int,subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',src]).decode().split(','))
    cw=int(h*9/16)//2*2; x=int(min(max(s['cx']*w-cw/2,0),w-cw))
    out=f'{root}/assets/seg/e{i:02d}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s['ss']),'-i',src,'-t',str(s['dur']),'-vf',f"crop={cw}:{h}:{x}:0,scale=1080:1920:flags=lanczos,fps=30,setsar=1,eq=saturation=1.05",'-an','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p',out],check=True)
    lst.append(f"file 'seg/e{i:02d}.mp4'")
open(f'{root}/assets/vlist.txt','w').write('\n'.join(lst)+'\n')
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{root}/assets/vlist.txt','-c','copy',f'{root}/assets/fondo.mp4'],check=True)
print(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{root}/assets/fondo.mp4']).decode())
