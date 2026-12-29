"""mezcla final: voz + música con ducking suave + efectos -> assets/mezcla.wav (-14 LUFS)"""
import subprocess,json,re
R='/home/user/Joaquinmggia/cavagnero-fin-de-anio/'; A=json.load(open(R+'assets/pistas.json'))
def ff(*a): subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
def lufs(f):
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s*(-?[\d.]+) LUFS',e)[-1]),float(re.findall(r'Peak:\s*(-?[\d.]+) dBFS',e)[-1])
ins=['-i',R+'assets/voz.wav','-i',R+'assets/mus_ed.wav']; fl=['[0]aformat=sample_rates=48000:channel_layouts=stereo,asplit[v][k]','[1]aformat=sample_rates=48000:channel_layouts=stereo[m0]','[m0][k]sidechaincompress=threshold=0.018:ratio=4.2:attack=25:release=550:knee=6[m1]','[m1]volume=0.47[m]']; mx='[v][m]'
fx=[a for a in A if a[0] not in('voz','musica')]
for q,(i,s,t,d,v) in enumerate(fx):
    ins+=['-i',R+s]; fl.append(f'[{q+2}]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{d:.3f},afade=t=out:st={max(d-.05,0):.3f}:d=0.05,volume={v},adelay={round(t*1000)}|{round(t*1000)}[x{q}]'); mx+=f'[x{q}]'
fl.append(f'{mx}amix=inputs={len(fx)+2}:normalize=0,atrim=0:71.4667,afade=t=out:st=70.9:d=0.56[o]')
ff(*ins,'-filter_complex',';'.join(fl),'-map','[o]','-ar','48000',R+'assets/mezcla_raw.wav')
i,p=lufs(R+'assets/mezcla_raw.wav'); g=-13.6-i
ff('-i',R+'assets/mezcla_raw.wav','-af',f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.78:attack=4:release=60:level=disabled,aresample=48000',R+'assets/mezcla.wav')
print('antes',i,p,'final',lufs(R+'assets/mezcla.wav'))
