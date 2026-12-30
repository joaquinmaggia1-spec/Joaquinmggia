#!/usr/bin/env python3
"""Voz sin procesar (solo volumen) + piano propio + roce de lápiz en cada trazo -> assets/mezcla.wav"""
import json, subprocess, sys, numpy as np
V=sys.argv[1]; J=json.load(open('assets/trazos.json')); T0,END,FIN=J['T0'],J['END'],J['fin']; SR=48000; n=int(END*SR)
def lee(f,ss=0): 
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f,'-vn','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    x=np.frombuffer(r,np.float32).reshape(-1,2)[:n]; return np.vstack([x,np.zeros((n-len(x),2),np.float32)]).astype(float)
t=np.arange(n)/SR; env=lambda ks: np.interp(t,*zip(*ks))[:,None]
voz=lee(V,T0)*env([(0,0),(.06,1),(30.75,1),(31.35,0),(END,0)])
mus=lee('assets/music/piano.wav')*env([(0,.5),(.6,.28),(25.4,.28),(26.2,.36),(28.6,.3),(30.4,.3),(31.5,1.25),(34.4,1.25),(35.9,0),(END,0)])
rng=np.random.default_rng(360); lap=np.zeros(n)
def banda(m,a,b): 
    F=np.fft.rfft(rng.standard_normal(m)); f=np.fft.rfftfreq(m,1/SR); F*=np.exp(-((np.log2(np.maximum(f,1)/np.sqrt(a*b)))/(np.log2(b/a)/2))**2); x=np.fft.irfft(F,m); return x/np.abs(x).std()
for (s,dur) in J['trazos']:
    m=int((dur+.05)*SR); k=int(s*SR); u=np.arange(m)/m
    g=np.sin(np.pi*np.clip(u,0,1))**.6*(.65+.35*np.interp(np.arange(m),np.arange(0,m+900,900),rng.random(len(np.arange(0,m+900,900))))); lap[k:k+m]+=(banda(m,1800,5200)*g)[:max(0,n-k)]
lap*=10**(-49/20)
mix=voz*10**(-5.6/20)+mus*10**(.5/20)+lap[:,None]
pk=np.abs(mix).max(); print('pico antes %.2f'%(20*np.log10(pk)))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','aresample=192000,alimiter=limit=0.84:attack=3:release=60:level=disabled,aresample=48000','-c:a','pcm_s16le','assets/mezcla.wav'],input=mix.astype(np.float32).tobytes(),check=True)
db=lambda x,a,b:20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9)
print('voz %.1f dB | piano debajo %.1f dB | lápiz %.1f dB | piano en la placa %.1f dB'%(db(voz*10**(-5.6/20),8,25),db(mus,8,25),db(lap,15.1,15.6),db(mus,32,34)))
