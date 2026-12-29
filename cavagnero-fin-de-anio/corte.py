"""Corta cada plano a cuadros exactos (30 fps) sobre la grilla de la música (117 BPM)."""
import subprocess,json,sys,os
from concurrent.futures import ThreadPoolExecutor
R='/home/user/Joaquinmggia/cavagnero-fin-de-anio'; F=R+'/fuente/'; M=F+'mat/'; B=60/117
b=lambda j:round(j*B*30)
# (archivo, inicio_fuente, cuadro_reel_inicio, zoom, cx, cy, velocidad)
V=[]
def add(src,s,f,z=1.0,cx=.5,cy=.5,v=1.0): V.append([src,s,f,z,cx,cy,v])
V1=(1.50,3)                   # 5087: fuente 1.50 -> cuadro 3 (0.10 s)
add(F+'IMG_5087.mp4',1.40,0)
f2=106                        # 5090: fuente 1.68 -> cuadro 106 (3.533 s)
g=lambda s:f2+round((s-1.68)*30)
add(F+'IMG_5090.mp4',1.68-2/30,104,1.0)
add(F+'IMG_5090.mp4',6.16,g(6.16),1.1,.5,.42)
# --- mejores momentos (drop en el pulso 24)
L=[(F+'IMG_5095.mp4',1.5,2,1.0,.5,.5,1),(M+'c7417.mov',5.0,1,1.0,.5,.5,1),(M+'br7384.mov',3.9,1,1.0,.5,.5,1),(M+'c7421.mp4',6.2,1,1.0,.5,.5,1),
(M+'m8452.mp4',0.0,1,1.0,.5,.5,1),(M+'m8460.mp4',0.8,1,1.0,.5,.5,1),(M+'ev214040.mp4',0.2,1,1.0,.5,.5,1),(M+'ev214040.mp4',3.7,3,1.0,.5,.5,1),
(M+'ev210345.mp4',4.5,2,1.0,.5,.5,1),(M+'ev194355.mp4',4.6,2,1.0,.5,.5,4),(M+'ev200534.mp4',2.0,1,1.0,.5,.5,2),(M+'ev203548.mp4',8.75,1,1.2,.5,.62,1),
(M+'ev203358.mp4',0.2,2,1.0,.5,.5,1),(M+'ev203940.mp4',3.3,1,1.0,.5,.5,1),(M+'ev203920.mp4',3.3,1,1.0,.5,.5,1),(M+'ev204503.mp4',1.6,1,1.0,.5,.5,1),
(M+'ev204706.mp4',6.5,2,1.0,.5,.5,1),(M+'ev211759.mp4',8.0,1,1.35,.6,.66,1),(M+'ev211840.mp4',5.3,1,1.35,.62,.66,1),(M+'ev211924.mp4',12.4,2,1.3,.62,.66,1),
(M+'ev212032.mp4',1.2,4,1.0,.5,.5,1.6)]
j=24
for s,t,n,z,cx,cy,v in L: add(s,t,b(j),z,cx,cy,v); j+=n
J_WEB=j                       # pulso donde entra la página web
add(M+'m8473.mp4',2.0,b(j),1.0); 
f5=b(71)+3                    # 5092
add(F+'IMG_5092.mp4',0.50,f5); f5e=f5+round(4.30*30)
f6=f5e+2                      # 5094
add(F+'IMG_5094.mp4',0.70,f6); f6e=f6+195   # 6,5 s: incluye el beso del final
END=b(97)                     # empieza la lluvia
s7=6.93   # después del «¡ahora!» de quien graba
add(F+'IMG_5095.mp4',s7,f6e)
json.dump(dict(v1=[1.50,3],v2=[1.68,f2],v5=[0.50,f5],v6=[0.70,f6],v7=[s7,f6e],end=END,web=b(J_WEB),jweb=J_WEB,cortes=[x[2] for x in V]+[END]),open(R+'/assets/tiempos.json','w'))
TM='zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:param=0.5:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=1.06:saturation=1.08'
TE='zscale=t=linear:npl=140,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=1.09:saturation=0.95'
def one(i):
    src,s,f,z,cx,cy,v=V[i]; n=(V[i+1][2] if i+1<len(V) else END)-f; out=f'{R}/assets/seg/{i:02d}.mp4'
    key=json.dumps([src,s,n,z,cx,cy,v]+(['TE'] if '/ev' in src else [])); kf=out+'.k'
    if os.path.exists(out) and os.path.exists(kf) and open(kf).read()==key: return
    enc=['-frames:v',str(n),'-an','-r','30','-c:v','libx264','-crf','12','-preset','veryfast','-g','15','-pix_fmt','yuv420p','-video_track_timescale','30000',out]
    if src.startswith('foto:'):
        x=f"scale=2160:3840:force_original_aspect_ratio=increase:flags=lanczos,crop=2160:3840:(iw-2160)*{cx}:(ih-3840)*{cy},zoompan=z='1.03+0.0016*on':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d={n}:s=1080x1920:fps=30,format=yuv420p"
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'{F}fotos/f{src[5:]}.jpg','-vf',x]+enc,check=True)
    else:
        w,h=map(int,subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',src]).decode().strip().strip(',').split(',')[:2]); w,h=min(w,h),max(w,h)
        cw=int(w/z)//2*2; ch=int(h/z)//2*2; x=int(min(max(cx*w-cw/2,0),w-cw)); y=int(min(max(cy*h-ch/2,0),h-ch))
        hdr=w==2160; vf=f"setpts=(PTS-STARTPTS)/{v},fps=30,crop={cw}:{ch}:{x}:{y},scale=1080:1920:flags=lanczos,"+(TE if '/ev' in src else TM if hdr else ('unsharp=5:5:0.45:3:3:0,eq=contrast=1.04:saturation=1.06' if 'IMG_50' in src else 'eq=contrast=1.08:saturation=1.12:gamma=1.04')+',scale=out_range=tv,format=yuv420p')
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{max(s,0):.3f}','-t',f'{n/30*v+.6:.3f}','-i',src,'-vf',vf]+enc,check=True)
    open(kf,'w').write(key)
if __name__=='__main__':
    with ThreadPoolExecutor(3) as ex: list(ex.map(one,range(len(V))))
    print(len(V),'planos',END,'cuadros; web en',J_WEB,b(J_WEB)/30,'s7',s7,[f6e/30,f5/30,f6/30])
