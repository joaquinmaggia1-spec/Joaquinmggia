"""voces niveladas + ambiente + música editada en compases, con ducking"""
import subprocess,json,re
R='/home/user/Joaquinmggia/cavagnero-fin-de-anio'; F=R+'/fuente/'; A=R+'/assets/'; T=json.load(open(A+'tiempos.json')); B=60/117; TOT=90.0
def ff(*a): subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
def lufs(f): return float(re.findall(r'I:\s*(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
# nombre, clip, desde, hasta, (fuente, cuadro) de referencia, nivel
V=[('v1','5087',1.42,5.00,T['v1'],-16),('v2','5090',1.56,9.98,T['v2'],-16),('v5','5092',0.42,4.86,T['v5'],-16),('v6','5094',0.62,5.86,T['v6'],-16),('v7','5095',4.30,9.00,T['v7'],-16.5),('r0','5095',1.45,2.75,[1.5,round(24*B*30)],-23)]
ins=[];fl=[];mx=[]
for k,(n,c,a,b,(s,f),L) in enumerate(V):
    ff('-ss',str(a),'-t',f'{b-a:.3f}','-i',f'{F}IMG_{c}.mp4','-vn','-af','highpass=f=85,afftdn=nr=10:nf=-45:tn=1','-ac','1','-ar','48000',A+f'audio/{n}_a.wav')
    g=L-lufs(A+f'audio/{n}_a.wav'); d=b-a
    ff('-i',A+f'audio/{n}_a.wav','-af',f'volume={g:.2f}dB,alimiter=limit=0.8:attack=4:release=60:level=disabled,afade=t=in:d=0.05,afade=t=out:st={d-.12:.3f}:d=0.12',A+f'audio/{n}.wav')
    t=f/30-(s-a); ss=max(0,-t); t=max(t,0); print(n,f'gana {g:.1f} dB en {t:.2f}-{t+d-ss:.2f}')
    ins+=['-ss',f'{ss:.3f}','-i',A+f'audio/{n}.wav']; fl.append(f'[{k}]adelay={round(t*1000)}[a{k}]'); mx.append(f'[a{k}]')
ff(*ins,'-filter_complex',';'.join(fl)+';'+''.join(mx)+f'amix=inputs={len(V)}:normalize=0,apad,atrim=0:{TOT}[o]','-map','[o]','-ar','48000',A+'voz.wav')
# música 510 (117 BPM, pulso 0 en 0.1596): [desde_pulso_video, hasta, desde_pulso_musica]
p=.1596; m=lambda x:round((x-p)/B)
SEG=[(0,71,m(13.49)),(71,83,m(49.90)),(83,176,m(62.21))]
fl=[];x=.012
for k,(a,b,q) in enumerate(SEG):
    s=p+q*B-(.02 if k==0 else x); e=p+(q+b-a)*B; s=max(s,0)
    fl.append(f'[0]atrim={s:.4f}:{e:.4f},asetpts=PTS-STARTPTS[m{k}]')
fl.append(f'[m0][m1]acrossfade=d={x}[n];[n][m2]acrossfade=d={x},adelay=0,atrim=0:{TOT},afade=t=in:d=0.15,afade=t=out:st={TOT-2.6}:d=2.6[mu]')
ff('-i',A+'music/510.mp3','-filter_complex',';'.join(fl),'-map','[mu]','-ar','48000',A+'mus_ed.wav')
ff('-i',A+'mus_ed.wav','-i',A+'voz.wav','-filter_complex','[1]aformat=channel_layouts=stereo[k];[0][k]sidechaincompress=threshold=0.02:ratio=9:attack=12:release=420:makeup=1[o]','-map','[o]','-b:a','256k',A+'music/musica.mp3')
ff('-i',A+'voz.wav','-b:a','256k',A+'voz.mp3')
