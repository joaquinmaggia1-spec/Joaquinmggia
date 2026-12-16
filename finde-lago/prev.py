import subprocess,os
from cfg import *
S="/tmp/claude-0/-home-user-Joaquinmggia/d86f7a06-cd21-53d1-9726-7bb86f512dec/scratchpad/finde"
fs=[]
for i,(f,s,b,v,cx) in enumerate(CLIPS):
    for k,fr in enumerate((0.15,0.85)):
        t=s+b*B*v*fr; x=int(min(max(cx*3840-607,0),3840-1215)); o=f"{S}/c{i:02d}{k}.jpg"
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",f"fuente/DJI_{f}.MP4","-frames:v","1","-vf",f"crop=1215:2160:{x}:0,scale=216:384,drawtext=text='{i}':x=5:y=5:fontsize=28:fontcolor=yellow:box=1",o]); fs.append(o)
subprocess.run(["ffmpeg","-v","error","-y"]+sum([["-i",x] for x in fs],[])+["-filter_complex",f"xstack=inputs={len(fs)}:grid=8x4","-frames:v","1",f"{S}/prev.jpg"])
