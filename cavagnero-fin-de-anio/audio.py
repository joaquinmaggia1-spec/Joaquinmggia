"""voces niveladas + ambiente + música editada en compases, con ducking"""
import subprocess,json,re
R='/home/user/Joaquinmggia/cavagnero-fin-de-anio'; F=R+'/fuente/'; A=R+'/assets/'; T=json.load(open(A+'tiempos.json')); B=60/117; TOT=2144/30
def ff(*a): subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
def lufs(f): return float(re.findall(r'I:\s*(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
# nombre, clip, desde, hasta, (fuente, cuadro) de referencia, nivel
V=[('v1','5087',1.42,5.00,T['v1'],-16),('v2','5090',1.56,9.98,T['v2'],-16),('v5','5092',0.42,4.86,T['v5'],-16),('v6','5094',0.62,5.86,T['v6'],-16),('v7','5095',7.02,9.22,T['v7'],-16.5),('r0','5095',1.45,2.75,[1.5,round(24*B*30)],-23)]
ins=[];fl=[];mx=[]
for k,(n,c,a,b,(s,f),L) in enumerate(V):
    ff('-ss',str(a),'-t',f'{b-a:.3f}','-i',f'{F}IMG_{c}.mp4','-vn','-af','highpass=f=85,afftdn=nr=10:nf=-45:tn=1','-ac','1','-ar','48000',A+f'audio/{n}_a.wav')
    g=L-lufs(A+f'audio/{n}_a.wav'); d=b-a
    ff('-i',A+f'audio/{n}_a.wav','-af',f'volume={g:.2f}dB,alimiter=limit=0.8:attack=4:release=60:level=disabled,afade=t=in:d=0.05,afade=t=out:st={d-.12:.3f}:d=0.12',A+f'audio/{n}.wav')
    t=f/30-(s-a); ss=max(0,-t); t=max(t,0); print(n,f'gana {g:.1f} dB en {t:.2f}-{t+d-ss:.2f}')
    ins+=['-ss',f'{ss:.3f}','-i',A+f'audio/{n}.wav']; fl.append(f'[{k}]adelay={round(t*1000)}[a{k}]'); mx.append(f'[a{k}]')
ff(*ins,'-filter_complex',';'.join(fl)+';'+''.join(mx)+f'amix=inputs={len(V)}:normalize=0,apad,atrim=0:{TOT}[o]','-map','[o]','-ar','48000',A+'voz.wav')
# música "Summer Fun" (115 BPM, pulso 0 en 0.5138) llevada a 117 BPM: +1,7 % de velocidad, sin artefactos
p=.005; V_=117/115; m=lambda q:(.5138+q*60/115)/V_   # pulso del tema -> segundos en el archivo a 117
ff('-i',A+'music/summer-fun.mp3','-af',f'aresample=48000,asetrate={48000*V_:.3f},aresample=48000','-ar','48000',A+'music/summer117.wav')
# video 0-71 = tema 56-127; video 71-final = tema 190 hasta su cierre propio (golpe final en el pulso 137 del video)
x=.03; c1=p+71*B
ff('-i',A+'music/summer117.wav','-filter_complex',f'[0]atrim={m(56)-p:.4f}:{m(127)+x/2:.4f},asetpts=PTS-STARTPTS[m0];[0]atrim={m(190)-x/2:.4f}:{m(190)+TOT-c1:.4f},asetpts=PTS-STARTPTS[m1];[m0][m1]acrossfade=d={x},apad,atrim=0:{TOT},afade=t=in:d=0.006,afade=t=out:st={TOT-.5}:d=0.5[mu]','-map','[mu]','-ar','48000',A+'mus_a.wav')
ff('-i',A+'mus_a.wav','-af',f"volume={-10.2-lufs(A+'mus_a.wav'):.2f}dB,alimiter=limit=0.95:level=disabled",A+'mus_ed.wav')
ff('-i',A+'mus_ed.wav','-i',A+'voz.wav','-filter_complex','[1]aformat=channel_layouts=stereo[k];[0][k]sidechaincompress=threshold=0.02:ratio=9:attack=12:release=420:makeup=1[o]','-map','[o]','-b:a','256k',A+'music/musica.mp3')
ff('-i',A+'voz.wav','-b:a','256k',A+'voz.mp3')
