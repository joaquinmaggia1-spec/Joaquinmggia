#!/usr/bin/env python3
"""Saludo de fin de año de Guillermina (Evolución 360). Estilo «El círculo 360»: ver ESTILO.md.
Tiempos en segundos del video final = tiempo del original - T0."""
import math, json
T0=.70; FINV=31.5; END=36.0
INK,ROSA,ROSAC,MARFIL='#0D4A4F','#D94468','#FFB1C0','#FBF6EC'
h=[];d=[];j=[];trazos=[]
f3=lambda v:f'{v:.3f}'
def ft(sel,a,b,t): j.append(f'tl.fromTo("{sel}", {a}, {b[:-1]}, immediateRender: false}}, {f3(t)});')
def to(sel,b,t): j.append(f'tl.to("{sel}", {b}, {f3(t)});')
def trazo(sel,t,dur,ruido=True,ease='power2.inOut'):
    """dibuja una línea como con lápiz (pathLength=1)"""
    j.append(f'tl.set("{sel}", {{opacity: 1}}, {f3(t)});'); ft(sel,'{strokeDashoffset: 1}',f'{{strokeDashoffset: 0, duration: {dur}, ease: "{ease}"}}',t)
    if ruido: trazos.append((round(t,3),dur))
def pl(id_,dd,cls=''): return f'<path id="{id_}" class="ln {cls}" pathLength="1" d="{dd}"/>'

# ---------- cámara: acercamiento muy lento; la pared dibujada se mueve con el video
def cam(z,x,y): return f'{{x: {-x*1080*z:.2f}, y: {-y*1920*z:.2f}, scale: {z}}}'
a,b=cam(1.22,.02,.145),cam(1.29,.03,.154)
ft('#mundo',a,b[:-1]+f', duration: {FINV+.5:.2f}, ease: "sine.inOut"}}',0)

# ---------- el círculo en la pared
CX,CY,R=216,715,146
def pt(g,r=R,cx=CX,cy=CY): q=math.radians(g-90); return cx+r*math.cos(q),cy+r*math.sin(q)
def arco(g0,g1,r=R,cx=CX,cy=CY):
    (x0,y0),(x1,y1)=pt(g0,r,cx,cy),pt(g1,r,cx,cy); return f'M{x0:.1f},{y0:.1f} A{r},{r} 0 {1 if g1-g0>180 else 0} 1 {x1:.1f},{y1:.1f}'
def circ(r=R,cx=CX,cy=CY): return f'M{cx},{cy-r} A{r},{r} 0 1 1 {cx-.01},{cy-r}'
W=[f'<circle id="guia" cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="1 9.2" stroke-linecap="round" opacity="0.55"/>']
ICO={   # íconos de una sola línea, centrados en 0,0 (±90)
'claridad':[('','M-88,42 H88'),('','M-42,42 A42,42 0 0 1 42,42')]+[('ac',f'M{58*math.cos(math.radians(g)):.1f},{42-58*math.sin(math.radians(g)):.1f} L{82*math.cos(math.radians(g)):.1f},{42-82*math.sin(math.radians(g)):.1f}') for g in (25,57.5,90,122.5,155)],
'preguntas':[('','M-36,-34 C-36,-84 40,-86 40,-36 C40,2 2,-2 2,36'),('ac','M2,68 L2.1,68')],
'mirada':[('','M-88,0 C-46,-60 46,-60 88,0 C46,60 -46,60 -88,0'),('','M0,-27 A27,27 0 1 1 -0.1,-27'),('ac','M0,-1 L.1,-1')],
'decisiones':[('','M0,86 C0,60 0,46 0,26 C0,-14 -52,-14 -54,-62'),('ac','M0,26 C0,-14 52,-14 54,-62'),('ac','M35,-50 L54,-72 L73,-50')],
'prioridades':[('ac pt','M-74,-52 h.1'),('ac','M-42,-52 H78'),('pt','M-74,2 h.1'),('','M-42,2 H52'),('pt','M-74,56 h.1'),('','M-42,56 H26')],
'transformar':[('ac','M0,-34 V46'),('ac','M0,-34 C-4,-60 -16,-70 -30,-74'),('ac','M0,-34 C4,-60 16,-70 30,-74'),
  ('','M0,-24 C-18,-78 -92,-76 -86,-26 C-82,8 -30,12 0,4'),('','M0,-24 C18,-78 92,-76 86,-26 C82,8 30,12 0,4'),('','M0,4 C-30,8 -68,22 -56,56 C-46,82 -10,60 0,34'),('','M0,4 C30,8 68,22 56,56 C46,82 10,60 0,34')]}
DUR={'claridad':(.5,.35,.14,.14,.14,.14,.14),'preguntas':(.6,.1),'mirada':(.55,.35,.1),'decisiones':(.55,.35,.2),'prioridades':(.08,.3,.08,.28,.08,.24),'transformar':(.2,.15,.15,.34,.34,.26,.26)}
DESEOS=[('claridad',10.8,14.35),('preguntas',15.2,16.55),('mirada',16.8,18.95),('decisiones',19.2,21.35),('prioridades',21.6,23.4),('transformar',23.6,25.45)]
for k,(n,t,e) in enumerate(DESEOS):
    W.append(f'<g id="g{k}" transform="translate({CX} {CY}) scale(.98)"><g id="i{k}">'+''.join(pl(f'i{k}_{q}',dd,c) for q,(c,dd) in enumerate(ICO[n]))+'</g></g>')
    u=t-.12
    for q,dq in enumerate(DUR[n]): trazo(f'#i{k}_{q}',u,dq,dq>.1 and (q<3 or n=='prioridades')); u+=dq*(.62 if dq>.2 else .5)
    W.append(pl(f's{k}',arco(k*60+(3 if k else 3),(k+1)*60-3),'arc')); trazo(f'#s{k}',t,.6,False)
    x,y=pt((k+1)*60); W.append(f'<circle id="p{k}" cx="{x:.1f}" cy="{y:.1f}" r="7.5" fill="{ROSA}" opacity="0"/>')
    ft(f'#p{k}','{scale: 0, opacity: 1, transformOrigin: "50% 50%"}','{scale: 1, opacity: 1, duration: 0.35, ease: "back.out(2.5)"}',t+.5)
    to(f'#i{k}','{opacity: 0, duration: 0.22, ease: "power1.in"}',e)
ft('#i5','{scaleX: 1, svgOrigin: "0 0"}','{scaleX: 0.72, duration: 0.22, yoyo: true, repeat: 1, ease: "sine.inOut"}',24.75)

# ---------- gancho dentro del círculo + enredo que se calma
W.append(f'<g id="gan"><text x="{CX}" y="{CY-8}" class="n6">6</text><text x="{CX}" y="{CY+38}" class="tg">deseos para</text><text x="{CX}" y="{CY+78}" class="tg">tu 2027</text></g>')
W.append(pl('c0',circ(),'arc'))
j.append(f'tl.set("#c0", {{opacity: 1, strokeDashoffset: 0}}, 0);'); j.append('tl.set("#gan", {opacity: 1}, 0);')
to('#gan','{opacity: 0, duration: 0.3}',2.85)
N=150
def curva(fn): return 'M'+' L'.join(f'{CX+x:.1f},{CY+y:.1f}' for x,y in (fn(i/N) for i in range(N+1)))
enredo=curva(lambda s:(-94+188*s+62*math.sin(s*math.pi)*math.cos(s*37+.4),82*math.sin(s*math.pi)**.55*math.sin(s*37+.9*math.sin(s*7))))
olas=curva(lambda s:(-94+188*s,34*math.sin(s*math.pi)*math.sin(s*math.pi*6)))
calma=curva(lambda s:(-94+188*s,5*math.sin(s*math.pi*2)))
W.append(pl('enr',enredo)); trazo('#enr',3.0,.95,True,'power1.inOut')
j.append(f'tl.to("#enr", {{attr: {{d: "{olas}"}}, duration: 0.75, ease: "sine.inOut"}}, 4.000);'); j.append(f'tl.to("#enr", {{attr: {{d: "{calma}"}}, duration: 0.85, ease: "sine.inOut"}}, 4.750);')
to('#enr','{opacity: 0, duration: 0.25}',5.7)
# Evolución 360: el número se escribe y el círculo se vacía para empezar a llenarse
def num(pref,cifras,x0,y0,esc,paso):
    G={'2':'M1,14 C1,-6 37,-6 37,16 C37,34 4,44 1,60 H38','0':'M19,0 C-5,0 -5,60 19,60 C43,60 43,0 19,0','7':'M0,0 H37 C25,20 16,40 13,60','3':'M3,8 C11,-5 36,-3 35,15 C34,28 19,29 14,29 C25,29 38,32 37,45 C35,65 7,64 1,50','6':'M31,0 C13,10 1,26 1,41 C1,66 37,66 37,41 C37,22 8,21 2,36','°':'M7,0 A7,7 0 1 1 6.9,0'}
    o='';x=0
    for q,c in enumerate(cifras): o+=f'<g transform="translate({x} 0)">{pl(f"{pref}{q}",G[c],"ac" if c=="°" else "")}</g>'; x+=paso
    return f'<g id="{pref}"><g transform="translate({x0} {y0}) scale({esc})">{o}</g></g>'
W.append(num('n360','360°',CX-83,CY-36,1.18,47))
for q in range(4): trazo(f'#n360{q}',5.95+q*.24,.38 if q<3 else .2)
to('#n360','{opacity: 0, duration: 0.25}',9.3)
j.append('tl.set("#c0", {strokeDashoffset: 0}, 8.150);'); to('#c0','{strokeDashoffset: -1, duration: 1.7, ease: "power2.inOut"}',8.2); to('#c0','{opacity: 0, duration: 0.05}',9.88)
# cierre: el círculo se completa y se escribe 2027
W.append(pl('c1',circ(),'arc')); trazo('#c1',25.5,.9,True)
W.append(num('n27','2027',CX-93,CY-30,1.01,49))
for q in range(4): trazo(f'#n27{q}',26.35+q*.26,.42)
ft('#aro','{scale: 1, svgOrigin: "'+f'{CX} {CY}'+'"}','{scale: 1.05, duration: 0.3, yoyo: true, repeat: 1, ease: "sine.inOut"}',26.2)
orden=['guia','c0','s0','s1','s2','s3','s4','s5','c1','p0','p1','p2','p3','p4','p5']
idd=lambda s:s.split('id="',1)[1].split('"',1)[0]
aro=''.join(sorted([w for w in W if idd(w) in orden],key=lambda w:orden.index(idd(w)))); resto=''.join(w for w in W if idd(w) not in orden)
h.append(f'''<div id="mundo"><video id="v" class="clip" src="assets/video/guillermina.mp4" data-start="0" data-duration="{FINV}" data-media-start="{T0}" data-track-index="0" muted playsinline></video>
<div id="fz" class="clip" data-start="{FINV-.034:.3f}" data-duration="0.6" data-track-index="1"><img src="assets/video/ultimo.jpg" alt=""></div>
<svg id="pared" class="clip" data-start="0" data-duration="32" data-track-index="2" viewBox="0 0 1080 1920" data-layout-allow-overflow><g id="aro">{aro}</g>{resto}</svg></div>''')

# ---------- subtítulos: una frase por vez; la idea clave en rosa con subrayado a mano
C=[(.08,3.08,'Empieza un nuevo año<br>y es un momento ideal',0),(3.16,5.62,'para mirar hacia adelante<br>con *calma.*',4.5),
(5.86,8.0,'Desde *Evolución 360*',6.1),(8.06,11.72,'te deseo un 2027<br>lleno de *claridad,*',10.86),(11.84,14.36,'para que puedas mirar<br>lo que estás viviendo,',0),
(14.42,16.32,'hacerte *nuevas preguntas*',15.0),(16.42,17.95,'y *ampliar tu mirada.*',16.7),(18.06,21.02,'Que sea un año de *decisiones*<br>que te representen,',19.0),
(21.16,23.42,'que puedas *priorizar*<br>tus necesidades',21.5),(23.46,25.42,'y *transformar* lo necesario.',23.6),(25.64,28.8,'Te deseo un *muy buen año*<br>para vos,',26.8),(28.86,31.0,'tu equipo<br>y tus proyectos.',0)]
SUB='M2,9 C40,3 74,12 118,6 C150,2 176,9 198,5'
for k,(s,e,t,kt) in enumerate(C):
    p=t.split('*'); t=p[0]+(f'<b>{p[1]}<svg viewBox="0 0 200 14" preserveAspectRatio="none"><path id="u{k}" class="sub" pathLength="1" d="{SUB}"/></svg></b>{p[2]}' if len(p)>1 else '')
    h.append(f'<div id="c{k}" class="clip cap" data-start="{f3(s)}" data-duration="{f3(e-s)}" data-track-index="10"><div class="in">{t}</div></div>')
    ft(f'#c{k} .in','{y: 16, opacity: 0}','{y: 0, opacity: 1, duration: 0.24, ease: "power2.out"}',s)
    to(f'#c{k} .in','{opacity: 0, duration: 0.12}',e-.125)
    if kt: trazo(f'#u{k}',kt,.45,False)
# ---------- presentación
h.append('<div id="tag" class="clip" data-start="6.35" data-duration="5.3" data-track-index="11"><div class="in"><b>Guillermina</b><i></i>Coaching de liderazgo y neurociencia</div></div>')
ft('#tag .in','{y: 24, opacity: 0}','{y: 0, opacity: 1, duration: 0.4, ease: "power3.out"}',6.35); to('#tag .in','{opacity: 0, duration: 0.25}',11.38)

# ---------- placa final: se abre desde el mismo círculo
z=1.29; px,py=(CX-.03*1080)*z,(CY-.154*1920)*z; C0=31.0
EX,EY,ER=540,865,240
nod='';nom=['Claridad','Preguntas','Mirada','Decisiones','Prioridades','Cambio']
for k,(n,_,_) in enumerate(DESEOS):
    x,y=pt(k*60,ER,EX,EY)
    lx,ly,an=[(0,-72,'middle'),(66,13,'start'),(66,13,'start'),(0,98,'middle'),(-66,13,'end'),(-66,13,'end')][k]
    nod+=f'<g id="k{k}"><circle cx="{x:.1f}" cy="{y:.1f}" r="64" fill="{MARFIL}"/><g transform="translate({x:.1f} {y:.1f}) scale(.54)" class="mini">'+''.join(f'<path class="{c}" d="{dd}"/>' for c,dd in ICO[n])+f'</g><text x="{x+lx:.1f}" y="{y+ly:.1f}" class="nn" style="text-anchor:{an}">{nom[k]}</text></g>'
h.append(f'''<div id="fin" class="clip" data-start="{C0}" data-duration="{END-C0}" data-track-index="12"><div class="in"><svg viewBox="0 0 1080 1920">
<text x="540" y="435" class="t1" id="ft1">¡Muy buen año!</text>{pl("fc",circ(ER,EX,EY),"arc")}<g id="ftx"><text x="540" y="{EY-4}" class="t2">Tu 2027</text><text x="540" y="{EY+74}" class="t3">en 360°</text></g>{nod}
<g id="fm"><text x="540" y="1390" class="t4">Evolución 360</text><text x="540" y="1457" class="t5">Guillermina · Coaching de liderazgo y neurociencia</text></g></svg></div></div>''')
ft('#fin .in',f'{{clipPath: "circle(0px at {px:.0f}px {py:.0f}px)"}}',f'{{clipPath: "circle(1950px at {px:.0f}px {py:.0f}px)", duration: 0.8, ease: "power2.in"}}',C0)
trazo('#fc',31.45,1.0)
ft('#ft1','{opacity: 0, y: 24}','{opacity: 1, y: 0, duration: 0.45, ease: "power3.out"}',31.55)
ft('#ftx','{opacity: 0, scale: 0.9, svgOrigin: "'+f'{EX} {EY}'+'"}','{opacity: 1, scale: 1, duration: 0.45, ease: "power3.out"}',31.75)
for k in range(6):
    x,y=pt(k*60,ER,EX,EY); ft(f'#k{k}',f'{{opacity: 0, scale: 0.6, svgOrigin: "{x:.0f} {y:.0f}"}}','{opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.7)"}',31.7+k*.13)
ft('#fm','{opacity: 0, y: 24}','{opacity: 1, y: 0, duration: 0.5, ease: "power3.out"}',32.5)
json.dump({'trazos':trazos,'fin':C0,'T0':T0,'END':END},open('assets/trazos.json','w'))

css=f'''@font-face{{font-family:"Figtree";src:url("assets/fonts/figtree.woff2") format("woff2");font-weight:300 900}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:{MARFIL}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{MARFIL};font-family:"Figtree",sans-serif}}
#mundo{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0}}
#v,#fz,#fz img,#pared{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}}
#pared{{overflow:visible;mix-blend-mode:multiply}}
.ln{{fill:none;stroke:{INK};stroke-width:7;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1 1.2;stroke-dashoffset:1;opacity:0}}
.ln.ac{{stroke:{ROSA}}}.ln.arc{{stroke-width:9}}.ln.pt{{stroke-width:17}}#i1_1{{stroke-width:19}}#i2_2{{stroke-width:24}}
#gan text{{text-anchor:middle;fill:{INK};font-family:"Figtree"}}.n6{{font-weight:800;font-size:116px;letter-spacing:-4px}}.tg{{font-weight:700;font-size:39px;letter-spacing:-.6px}}
.cap{{position:absolute;left:60px;width:960px;top:1350px;height:230px;display:flex;align-items:center;justify-content:center;z-index:20}}
.cap .in{{background:{INK};color:{MARFIL};font-weight:600;font-size:57px;line-height:1.24;letter-spacing:-.8px;text-align:center;padding:24px 44px 30px;border-radius:30px;opacity:0;white-space:nowrap}}
.cap b{{font-weight:800;color:{ROSAC};position:relative;display:inline-block}}.cap b svg{{position:absolute;left:0;bottom:-10px;width:100%;height:14px;overflow:visible}}
.sub{{fill:none;stroke:{ROSAC};stroke-width:5;stroke-linecap:round;stroke-dasharray:1 1.2;stroke-dashoffset:1;opacity:0;vector-effect:none}}
#tag{{position:absolute;left:60px;width:960px;top:1272px;display:flex;justify-content:center;z-index:21}}
#tag .in{{background:{MARFIL};color:{INK};font-size:33px;font-weight:500;letter-spacing:-.2px;padding:13px 30px 15px;border-radius:999px;display:flex;align-items:center;gap:16px;opacity:0;white-space:nowrap}}
#tag b{{font-weight:800}}#tag i{{width:9px;height:9px;border-radius:50%;background:{ROSA}}}
#fin{{position:absolute;inset:0;z-index:40}}#fin .in{{position:absolute;inset:0;background:{MARFIL};clip-path:circle(0px at {px:.0f}px {py:.0f}px)}}#fin svg{{position:absolute;inset:0;width:1080px;height:1920px}}
#fin text{{text-anchor:middle;fill:{INK};font-family:"Figtree"}}.t1{{font-weight:800;font-size:92px;letter-spacing:-2.5px}}.t2{{font-weight:600;font-size:56px;letter-spacing:-1px}}#fin .t3{{font-weight:800;font-size:84px;letter-spacing:-2.4px;fill:{ROSA}}}
.nn{{font-weight:700;font-size:38px;letter-spacing:-.4px}}.t4{{font-weight:800;font-size:76px;letter-spacing:-2px}}.t5{{font-weight:500;font-size:38px;letter-spacing:-.3px}}
.mini path{{fill:none;stroke:{INK};stroke-width:9;stroke-linecap:round;stroke-linejoin:round}}.mini path.ac{{stroke:{ROSA}}}#fc{{stroke-width:7}}
.mini path.pt{{stroke-width:20}}#k1 path.ac{{stroke-width:22}}#k2 path.ac{{stroke-width:26}}#ft1,#ftx,#fm,#k0,#k1,#k2,#k3,#k4,#k5{{opacity:0}}'''
open('index.html','w').write(f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=1080, height=1920"><title>Guillermina · Saludo de fin de año</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>{css}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
{chr(10).join(h)}
<audio id="mez" class="clip" src="assets/mezcla.wav" data-start="0" data-duration="{END}" data-track-index="20" data-volume="1"></audio>
</div><script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(j)}
window.__timelines["main"] = tl;
</script></body></html>''')
print('ok',len(j),'movimientos,',len(trazos),'trazos con sonido')
