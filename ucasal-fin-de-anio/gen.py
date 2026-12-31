#!/usr/bin/env python3
"""UCASAL Las Varillas: saludo de fin de año. Mismo sistema visual que ucasal-varillas (logo, títulos, recuadros rojos, degradé azul)."""
import json, random
CUT,FV=7.3,517/30; BEAT=60/108.95; FIN=round(CUT+18*BEAT,3); END=21.0   # cierre en pulso
rnd=random.Random(2027); h=[];j=[];sfx=[]
ft=lambda s,a,b,t: j.append(f'tl.fromTo("{s}", {a}, {b[:-1]}, immediateRender: false}}, {t:.3f});')
to=lambda s,b,t: j.append(f'tl.to("{s}", {b}, {t:.3f});')
# cámara: acercamiento lento; después de la unión, un encuadre más cerrado para que no se note el salto
ft('#vw','{scale: 1.0}',f'{{scale: 1.05, duration: {CUT}, ease: "none"}}',0)
ft('#vw','{scale: 1.13}',f'{{scale: 1.07, duration: {FV-CUT:.3f}, ease: "none"}}',CUT)
k_=lambda t:f'<div class="kick">{t}</div>'; l_='<div class="linea"></div>'; t_=lambda t,px=92:f'<div class="tit" style="font-size:{px}px">{t}</div>'; s_=lambda t:f'<div class="sub">{t}</div>'; r_=lambda t:f'<span class="r">{t}</span>'
NUM='<div id="num">202<span id="rod"><span id="rc"><span>6</span><span>7</span></span></span></div>'
E=[(0,2.0,k_('UCASAL Las Varillas')+t_('¡Gracias por<br>este '+r_('2026!'),104)),
(2.02,3.2,l_+s_('A todos los')+t_(r_('estudiantes'),104)),
(3.22,4.98,l_+t_('e '+r_('ingresantes')+'<br>del 2026')),
(5.0,7.14,l_+s_('Y a los que nos acompañan')+t_('de años<br>'+r_('anteriores'))),
(7.36,8.42,l_+t_('Y un próspero<br>'+r_('año nuevo')+'',104)),
(8.44,9.62,l_+s_('Para que sigamos')+t_('caminando<br>'+r_('juntos'),100)),
(9.64,10.98,l_+s_('en el')+NUM),
(11.0,12.5,l_+t_(r_('Esperamos')+'<br>a todos aquellos',88)),
(12.52,13.88,l_+s_('que quieran comenzar')+t_(r_('a estudiar'),104)),
(13.9,14.86,l_+s_('en nuestra')+t_(r_('universidad'),104)),
(14.9,FIN-.1,l_+t_(r_('¡Felices')+'<br>fiestas!',116))]
for i,(a,b,t) in enumerate(E):
    h.append(f'<div class="clip esc" id="e{i}" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="10"><div class="in">{t}</div></div>')
    c='.kick' if 'kick' in t else '.linea'
    if i: ft(f'#e{i} {c}','{x: -80, opacity: 0}','{x: 0, opacity: 1, duration: 0.24, ease: "power3.out"}',a)
    else: ft(f'#e0 {c}','{x: -40, opacity: 1}','{x: 0, opacity: 1, duration: 0.24, ease: "power3.out"}',0)
    if 'class="sub"' in t: ft(f'#e{i} .sub','{y: 26, opacity: 0}','{y: 0, opacity: 1, duration: 0.24, ease: "power2.out"}',a+.02)
    if 'class="tit"' in t:
        ft(f'#e{i} .tit',('{y: 24, opacity: 1}' if i==0 else '{y: 56, opacity: 0}'),'{y: 0, opacity: 1, duration: 0.3, ease: "power3.out"}',a+(.04 if i else 0))
        if i: j.append(f'tl.set("#e{i} .tit .r .bg", {{scaleX: 0}}, 0);')
        ft(f'#e{i} .tit .r .bg',('{scaleX: 0.6}' if i==0 else '{scaleX: 0}'),'{scaleX: 1, duration: 0.28, ease: "power2.out"}',a+(.14 if i else 0))
        sfx.append((a+.14,'pop' if i in(0,1,2,4,5,8,10) else 'click-soft',.32))
    to(f'#e{i} .in','{opacity: 0, y: -22, duration: 0.13, ease: "power2.in"}',b-.135)
# 2026 -> 2027
ft('#num','{y: 60, opacity: 0}','{y: 0, opacity: 1, duration: 0.28, ease: "back.out(1.6)"}',9.68)
ft('#rc','{yPercent: 0}','{yPercent: -50, duration: 0.42, ease: "back.inOut(1.5)"}',9.98); ft('#rod','{backgroundColor: "rgba(215,38,46,0)"}','{backgroundColor: "rgba(215,38,46,1)", duration: 0.2}',10.24)
sfx+=[(9.98,'whoosh-short',.4),(10.32,'impact-bass-1',.4)]
# logo fijo
ft('#logo','{y: -26, opacity: 1}','{y: 0, opacity: 1, duration: 0.5, ease: "back.out(1.8)"}',0)
# barrido diagonal: tapa la unión y abre el cierre
def barrido(pid,t,quieto=False):
    h.append(f'<div class="clip wipe" id="{pid}" data-start="{t-.36:.3f}" data-duration="{.72 if not quieto else .5:.3f}" data-track-index="14"><div class="in"><i class="w1"></i><i class="w2"></i><i class="w3"></i></div></div>')
    ft(f'#{pid} .in','{x: -2300}','{x: 0, duration: 0.32, ease: "power2.in"}',t-.36)
    if not quieto: to(f'#{pid} .in','{x: 2300, duration: 0.32, ease: "power2.out"}',t+.03)
    sfx.append((t-.3,'whoosh',.5))
barrido('wa',CUT); barrido('wb',FIN,True)
sfx+=[(CUT+.02,'impact-bass-1',.42),(FIN,'impact-bass-1',.5)]
# papelitos con los colores de la marca, solo a los costados
def conf(pid,a,b,n,z,todo=False):
    s=''
    for q in range(n):
        x=rnd.randrange(10,1060) if todo else rnd.choice([rnd.randrange(2,50),rnd.randrange(845,1065),rnd.randrange(870,1065)]); w=rnd.choice([12,16,20,24]); c=rnd.choice(['#d7262e','#ffffff','#0d2f6e','#ffffff','#d7262e'])
        s+=f'<i class="cf" id="{pid}{q}" style="left:{x}px;width:{w}px;height:{w*rnd.choice([.55,1.4]):.0f}px;background:{c}"></i>'
        d=rnd.uniform(1.5,2.3); t=a+rnd.uniform(0,max(.05,b-a-d)); ft(f'#{pid}{q}','{y: -60, rotation: 0, opacity: 1}',f'{{y: 2000, x: {rnd.randrange(-50,50)}, rotation: {rnd.randrange(-700,700)}, opacity: 1, duration: {d:.2f}, ease: "none"}}',t)
    h.append(f'<div class="clip conf" id="{pid}" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="{z}">{s}</div>')
conf('ca',CUT+.05,10.6,30,8); conf('cb',FIN+.35,END,34,16,True)
# cierre
h.append(f'<div id="cbg" class="clip" data-start="{FIN:.3f}" data-duration="{END-FIN:.3f}" data-track-index="13"></div>')
h.append(f'''<div id="cierre" class="clip" data-start="{FIN:.3f}" data-duration="{END-FIN:.3f}" data-track-index="15"><div class="card"><img src="assets/logo.png" alt="UCASAL"><div class="uni">UNIVERSIDAD CATÓLICA DE SALTA</div></div>
<div class="feliz">¡Feliz <span class="r"><span class="bg"></span><span class="tx">2027!</span></span></div><div class="sedeg">SEDE LAS VARILLAS</div><div class="dir">Pbro. J. T. Luque 121<br>Tel. 03533 418511</div><div class="cta">¡TE ESPERAMOS!</div></div>''')
ft('#cierre .card','{scale: 0.8, opacity: 0}','{scale: 1, opacity: 1, duration: 0.45, ease: "back.out(1.7)"}',FIN+.03)
ft('#cierre .feliz','{y: 60, opacity: 0}','{y: 0, opacity: 1, duration: 0.4, ease: "power3.out"}',FIN+.2); j.append('tl.set("#cierre .feliz .bg", {scaleX: 0}, 0);'); ft('#cierre .feliz .bg','{scaleX: 0}','{scaleX: 1, duration: 0.3, ease: "power2.out"}',FIN+.42)
ft('#cierre .sedeg','{y: 40, opacity: 0}','{y: 0, opacity: 1, duration: 0.4, ease: "power3.out"}',FIN+.5); ft('#cierre .dir','{y: 30, opacity: 0}','{y: 0, opacity: 1, duration: 0.4, ease: "power3.out"}',FIN+.65)
ft('#cierre .cta','{scale: 0.5, opacity: 0}','{scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2.2)"}',FIN+2*BEAT); to('#cierre .cta','{scale: 1.05, duration: '+f'{BEAT/2:.3f}'+', yoyo: true, repeat: 3, ease: "sine.inOut"}',FIN+3*BEAT)
sfx+=[(FIN+.42,'pop',.4),(FIN+2*BEAT,'pop',.45)]
json.dump({'sfx':sorted(sfx),'CUT':CUT,'FIN':FIN,'END':END},open('assets/pistas.json','w'))
H='\n'.join(h).replace('<span class="r">','<span class="r"><span class="bg"></span><span class="tx">'); H=H.replace('<span class="bg"></span><span class="tx"><span class="bg"></span><span class="tx">','<span class="bg"></span><span class="tx">')
import re; H=re.sub(r'(<span class="r"><span class="bg"></span><span class="tx">[^<]*</span>)(?!</span>)',r'\1</span>',H)
css='''*{margin:0;padding:0;box-sizing:border-box}:root{--azul:#0d2f6e;--osc:#071a3f;--rojo:#d7262e}body{background:var(--osc)}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:var(--osc);font-family:"Montserrat",sans-serif;color:#fff}
#vw{position:absolute;inset:0;transform-origin:50% 38%}#vw video{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}
#grad{position:absolute;left:0;right:0;bottom:0;height:900px;background:linear-gradient(to top,rgba(7,26,63,.9) 0%,rgba(7,26,63,.66) 45%,rgba(7,26,63,0) 100%)}
#topgrad{position:absolute;left:0;right:0;top:0;height:330px;background:linear-gradient(to bottom,rgba(7,26,63,.42),rgba(7,26,63,0))}
#lw{position:absolute;top:126px;left:0;width:1080px;display:flex;justify-content:center;z-index:31}
#logo{background:#fff;padding:18px 34px 15px;border-radius:16px;box-shadow:0 10px 30px rgba(0,0,0,.28);display:flex;flex-direction:column;align-items:center}
#logo img{display:block;width:350px;height:auto}#logo .sede{font-weight:700;font-size:22px;letter-spacing:4px;color:var(--rojo);margin-top:8px}
.esc{position:absolute;left:70px;width:950px;top:1000px;height:560px;z-index:10}.esc .in{position:absolute;left:0;bottom:0;width:100%}
.kick{display:inline-block;font-weight:800;font-size:32px;letter-spacing:3px;background:var(--rojo);padding:11px 20px 9px;border-radius:6px;margin-bottom:22px;text-transform:uppercase}
.linea{width:160px;height:10px;background:var(--rojo);border-radius:5px;margin-bottom:24px}
.tit{font-family:"Poppins",sans-serif;font-weight:800;line-height:1.08;text-transform:uppercase;letter-spacing:-1px;white-space:nowrap}
.r{position:relative;display:inline-block;padding:0 16px;margin-left:-2px}.r .bg{position:absolute;inset:2px 0 4px;background:var(--rojo);border-radius:8px;transform-origin:0 50%}.r .tx{position:relative}
.sub{font-weight:700;font-size:50px;line-height:1.2;margin-bottom:10px}
#num{font-family:"Poppins",sans-serif;font-weight:800;font-size:250px;line-height:1;letter-spacing:-4px;display:flex;height:250px}
#rod{display:block;height:250px;overflow:hidden;border-radius:18px;padding:0 14px 0 12px;margin-left:6px}#rc{display:block}#rc span{display:block;height:250px;line-height:256px}
.wipe{position:absolute;inset:0;z-index:30;overflow:hidden}.wipe .in{position:absolute;inset:0}.wipe i{position:absolute;top:-60px;height:2040px;transform:skewX(-14deg)}
.w1{left:-700px;width:2300px;background:var(--azul)}.w2{left:1580px;width:60px;background:#fff}.w3{left:1636px;width:230px;background:var(--rojo)}
.conf{position:absolute;inset:0;z-index:9;overflow:hidden}#cb{z-index:41}.cf{position:absolute;top:0;border-radius:3px;opacity:0}
#cbg{position:absolute;inset:0;z-index:40;background:linear-gradient(160deg,#0d2f6e,#071a3f)}#cierre>*{opacity:0}
#cierre{position:absolute;inset:0;z-index:42;display:flex;flex-direction:column;align-items:center;padding-top:400px;text-align:center}
#cierre .card{background:#fff;border-radius:24px;padding:40px 60px 32px;box-shadow:0 20px 60px rgba(0,0,0,.35)}#cierre .card img{width:620px;display:block}
#cierre .uni{font-weight:700;font-size:28px;letter-spacing:3px;color:var(--azul);margin-top:18px}
#cierre .feliz{font-family:"Poppins",sans-serif;font-weight:800;font-size:138px;line-height:1.1;letter-spacing:-3px;margin-top:80px;white-space:nowrap;text-transform:uppercase}#cierre .feliz .r{padding:0 22px}
#cierre .sedeg{font-family:"Poppins",sans-serif;font-weight:800;font-size:62px;margin-top:62px;line-height:1}#cierre .dir{font-weight:600;font-size:44px;margin-top:26px;line-height:1.35}
#cierre .cta{font-family:"Poppins",sans-serif;font-weight:800;font-size:52px;background:var(--rojo);padding:22px 50px 18px;border-radius:60px;margin-top:56px;letter-spacing:1px}'''
open('index.html','w').write(f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=1080, height=1920"><title>UCASAL Las Varillas · Fin de año</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>{css}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<div id="vw"><video id="fondo" class="clip" src="assets/fondo.mp4" data-start="0" data-duration="{FV:.3f}" data-track-index="0" muted playsinline></video></div>
<div id="topgrad"></div><div id="grad"></div><div id="lw" class="clip" data-start="0" data-duration="{FIN:.3f}" data-track-index="12"><div id="logo"><img src="assets/logo.png" alt="UCASAL"><div class="sede">SEDE LAS VARILLAS</div></div></div>
{H}
<audio id="mez" class="clip" src="assets/mezcla.wav" data-start="0" data-duration="{END}" data-track-index="20" data-volume="1"></audio>
</div><script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(j)}
window.__timelines["main"] = tl;
</script></body></html>'''); print('ok cierre',FIN,'movimientos',len(j))
