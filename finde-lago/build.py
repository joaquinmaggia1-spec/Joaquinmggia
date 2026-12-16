import subprocess,os
from cfg import *
os.makedirs("seg",exist_ok=True); lst=[]
for i,(f,s,b,v,cx) in enumerate(CLIPS):
    dur=b*B; src=dur*v
    if isinstance(cx,tuple):
        a,z=[c*3840-607 for c in cx]; xe=f"{a}+({z}-{a})*t/{src}"
    else: xe=str(int(min(max(cx*3840-607,0),2625)))
    vf=f"crop=1215:2160:'{xe}':0,scale=1080:1920:flags=lanczos,setpts=(PTS-STARTPTS)/{v},fps=30,eq=contrast=1.06:saturation=1.15,trim=duration={dur:.4f}"
    o=f"seg/{i:02d}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(s),"-t",str(src+0.2),"-i",f"fuente/DJI_{f}.MP4","-an","-vf",vf,"-c:v","libx264","-crf","16","-preset","fast","-pix_fmt","yuv420p",o],check=True)
    lst.append(f"file '{o}'")
open("seg/list.txt","w").write("\n".join(l.replace("seg/","") for l in lst))
S0=0.48+146*B
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","seg/list.txt","-ss",str(S0),"-t","60","-i","assets/summer-fun.mp3",
 "-map","0:v","-map","1:a","-c:v","libx264","-crf","20","-maxrate","8M","-bufsize","16M","-preset","slow","-pix_fmt","yuv420p",
 "-af","afade=t=in:d=0.05,afade=t=out:st=58.8:d=1.2,loudnorm=I=-14:TP=-1.5","-ar","48000","-c:a","aac","-b:a","192k","-movflags","+faststart","-t","60","finde-pileta-lago.mp4"],check=True)
