#!/usr/bin/env python3
"""voz (solo volumen y retumbe grave de viento afuera) + música UCASAL + efectos -> assets/mezcla.wav"""
import json,subprocess,sys,re,numpy as np
J=json.load(open('assets/pistas.json')); CUT,FIN,END=J['CUT'],J['FIN'],J['END']; SR=48000; n=int(END*SR); t=np.arange(n)/SR
def lee(f,af='anull'): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-af',af,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
env=lambda ks:np.interp(t,*zip(*ks))[:,None]
def pon(x,a,g=1.): o=np.zeros((n,2)); k=round(a*SR); m=min(len(x),n-k); o[k:k+m]=x[:m]*g; return o
v=lee(sys.argv[1],'highpass=f=70'); IA,IB=52/30,316/30-CUT
corta=lambda a,b,i:v[round((a+i)*SR):round((b+i)*SR)].copy()
A=corta(0,CUT-.02,IA); B=corta(CUT-.014,517/30,IB)
f=lambda m:np.linspace(0,1,int(m*SR))[:,None]
A[:len(f(.03))]*=f(.03); A[-len(f(.05)):]*=f(.05)[::-1]; B[:len(f(.014))]*=f(.014); B[-len(f(.5)):]*=f(.5)[::-1]
voz=pon(A,0)+pon(B,CUT-.014)
mus=pon(lee('assets/music/musica.mp3'),.151)*env([(0,.9),(1.7,.5),(FIN-1.3,.5),(FIN-.2,1.7),(END-1.3,1.7),(END-.03,0),(END,0)])
fx=sum(pon(lee(f'assets/sfx/{s}.mp3'),max(a,0),g) for a,s,g in J['sfx'])
def lufs(x):
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode(); return float(re.findall(r'I:\s*(-?[\d.]+)',e)[-1])
gv=10**((-14.2-lufs(voz[:int(16*SR)]))/20); voz*=gv; gm=10**((-29.5-lufs(mus[int(2*SR):int(14*SR)]))/20); mus*=gm; fx*=.42
mix=voz+mus+fx; print('ganancia voz %.1f dB, pico voz %.1f dB, pico mezcla %.1f dB'%(20*np.log10(gv),20*np.log10(abs(voz).max()),20*np.log10(abs(mix).max())),'música placa',lufs(mus[int(FIN*SR):int((END-1)*SR)]))
print('muestras de voz por encima del límite: %.3f %%'%(100*(abs(voz)>.84).mean()))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','aresample=192000,alimiter=limit=0.78:attack=4:release=80:level=disabled,aresample=48000','-c:a','pcm_s16le','assets/mezcla.wav'],input=mix.astype(np.float32).tobytes(),check=True)
