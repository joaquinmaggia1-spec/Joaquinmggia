#!/usr/bin/env python3
"""Música propia de Guillermina: piano suave en Re mayor, 75 BPM (compás = 3,2 s).
Seis notas que suben, una por deseo; la séptima cierra el círculo. Suena con FluidR3 (licencia MIT)."""
import struct, subprocess, random
BPM=75; TPQ=480; SEG=60/BPM
DESEOS=[(10.8,74),(15.2,78),(16.8,79),(19.2,81),(21.6,83),(23.6,85)]   # Re Fa# Sol La Si Do#
CIERRE=(25.6,86)                                                       # Re: se completa el 360
n={'D':(38,[57,62,66,76]),'Bm':(35,[47,54,62,66]),'G':(43,[55,62,69,71]),'D/F#':(42,[57,62,66,74]),'A':(45,[57,61,64,71]),'Asus':(45,[57,62,64,71])}
COMP=['D','G','Asus','D','D/F#','G','D','A','G','A','D']
random.seed(7); ev=[]
def nota(canal,t,dur,alto,vel):
    t=max(0,t); ev.append((t,1,0x90|canal,alto,vel)); ev.append((t+dur,0,0x80|canal,alto,0))
hum=lambda a=.012: random.uniform(-a,a)
for i,c in enumerate(COMP):
    t0=i*3.2; bajo,ac=n[c]; ult=i==len(COMP)-1
    if c=='Asus': ac2=n['A'][1]
    fuerza=34 if i<3 else 38 if i<8 else 43
    nota(0,t0+abs(hum()),3.1 if not ult else 6,bajo,fuerza+6)
    pat=[0,1,2,3,2,1,2,1] if not ult else [0,1,2,3]
    for k,p in enumerate(pat):
        a=ac2 if c=='Asus' and k>=4 else ac
        nota(0,t0+k*.4+abs(hum()) if not ult else t0+k*.2,1.5 if not ult else 6-k*.2,a[p],fuerza-3+(3 if k==0 else 0)-(4 if k%2 else 0)+random.randint(-2,2))
    for a in ac[1:]: nota(1,t0,3.3 if not ult else 4.2,a,40)            # colchón
for t,a in [(.8,81),(1.6,78),(4.0,83),(4.8,81),(7.2,76),(8.0,81)]: nota(0,t+abs(hum()),1.5,a,42)   # entrada
for t,a in DESEOS: nota(0,t,2.2,a,58); nota(0,t+.02,2.2,a-12,38)
t,a=CIERRE; nota(0,t,3,a,64); nota(0,t+.02,3,a-12,46); nota(0,t+.05,3,a-5,40)
for t,a in [(28.8,81),(29.6,85),(30.4,83),(32.0,86),(32.8,90)]: nota(0,t,2.6,a,50)                     # despedida
ev.sort(key=lambda e:(e[0],e[1]))
def vl(v):
    b=[v&127]; v>>=7
    while v: b.append(v&127|128); v>>=7
    return bytes(b[::-1])
d=vl(0)+b'\xff\x51\x03'+struct.pack('>I',int(60e6/BPM))[1:]+vl(0)+bytes([0xC0,0])+vl(0)+bytes([0xC1,89])+vl(0)+bytes([0xB1,7,52])+vl(0)+bytes([0xB0,91,70])+vl(0)+bytes([0xB1,91,90])
u=0
for t,_,s,a,v in ev:
    k=round(t/SEG*TPQ); d+=vl(k-u)+bytes([s,a,v]); u=k
d+=vl(TPQ*4)+b'\xff\x2f\x00'
open('/tmp/claude-0/s/830566955553/scratchpad/gui/pi.mid','wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,TPQ)+b'MTrk'+struct.pack('>I',len(d))+d)
subprocess.run(['fluidsynth','-ni','-q','-g','0.9','-r','48000','-o','synth.reverb.room-size=0.75','-o','synth.reverb.level=0.7','-o','synth.chorus.active=0','-F','/tmp/claude-0/s/830566955553/scratchpad/gui/pi.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2','/tmp/claude-0/s/830566955553/scratchpad/gui/pi.mid'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/claude-0/s/830566955553/scratchpad/gui/pi.wav','-af','highpass=f=45,lowpass=f=5200,afade=t=out:st=34:d=2,atrim=0:36,loudnorm=I=-20:TP=-3:LRA=9,aresample=48000','-c:a','pcm_s16le','assets/music/piano.wav'],check=True)
