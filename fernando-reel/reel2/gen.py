import json
R='/home/user/Joaquinmggia/fernando-reel/reel2'
w=json.load(open(f'{R}/assets/voz.json')); w=w if isinstance(w,list) else w['words']
# --- correcciones de subtítulos (palabra transcripta -> texto en pantalla; None = no se muestra)
fix={'No.':'¡No!','enséñame':'enseñame','Aunque':'Tirate','Un':'En','revivir.':None,'revól':None,'vamos':'¡Vamos!','acá.':'acá.'}
W=[]
for i,x in enumerate(w):
    t=x['text']; s=x['start']; e=x['end']
    if t in fix:
        if fix[t] is None: continue
        t=fix[t]
    W.append([t,s,e])
for x in W:
    if abs(x[1]-24.08)<.05 and x[0]=='te': x[0]=None
    if abs(x[1]-20.28)<.05: x[0]='Acá.'
    if abs(x[1]-62.08)<.05: x[0]='acá,'
    if abs(x[1]-78.37)<.05: x[0]='¡De'
    if abs(x[1]-78.61)<.05: x[0]='nuevo!'
    if abs(x[1]-63.09)<.05: x[0]='empezar'
W=[x for x in W if x[0]]
# agrupar en frases cortas
G=[];cur=[]
for x in W:
    if cur and (len(cur)>=4 or sum(len(y[0])+1 for y in cur)+len(x[0])>19 or x[1]-cur[-1][2]>0.45 or cur[-1][0][-1] in '.,?!' ):
        G.append(cur);cur=[]
    cur.append(x)
G.append(cur)
END=85.7
TAGS=[(12.37,'PASO 1 · EL AGARRE',3.4),(26.30,'ASÍ LANZA NATI',5.6),(32.27,'PASO 2 · LA POSICIÓN',3.4),(49.10,'PASO 3 · EL GIRO',3.4),(70.63,'TURNO DE FER',6.6),(77.50,'SEGUNDO INTENTO',4.2)]
cuts=[0.00,5.00,9.27,12.37,22.27,26.27,32.27,36.93,43.80,49.10,56.90,58.57,65.63,70.63,77.50,82.10]

caps=[]
for k,g in enumerate(G):
    s=g[0][1]-0.06; e=G[k+1][0][1]-0.06 if k+1<len(G) else g[-1][2]+0.5
    e=min(e,g[-1][2]+0.9)
    spans=''.join(f'<span class="w" data-t="{x[1]:.2f}">{x[0]}</span>' for x in g)
    caps.append((s,e,spans))
if caps[-1][1]>82.0: caps[-1]=(caps[-1][0],82.0,caps[-1][2])

html=f'''<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      :root {{ --lima: #c8f53c; --tinta: #0f1210; --blanco: #ffffff; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: var(--tinta); }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--tinta); font-family: "Montserrat", sans-serif; }}
      #vw {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; z-index: 1; }}
      #vw video {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      #grad {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 2; pointer-events: none;
        background: linear-gradient(180deg, rgba(0,0,0,.38) 0%, rgba(0,0,0,0) 16%, rgba(0,0,0,0) 58%, rgba(0,0,0,.5) 100%); }}
      #flash {{ position: absolute; inset: 0; background: #fff; opacity: 0; z-index: 40; }}
      .cap {{ position: absolute; left: 90px; width: 900px; top: 1170px; z-index: 30; text-align: center; opacity: 0;
        font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 64px; line-height: 1.12; color: #fff; text-transform: uppercase;
        letter-spacing: -.01em; text-shadow: 0 4px 0 rgba(0,0,0,.55), 0 10px 30px rgba(0,0,0,.55); }}
      .cap .w {{ display: inline-block; margin: 0 .14em; }}
      .cap .w.on {{ color: var(--lima); }}
      .chip {{ position: absolute; left: 70px; top: 260px; z-index: 31; opacity: 0; font-family: "Poppins", sans-serif; font-weight: 700; font-size: 34px;
        letter-spacing: .08em; color: var(--tinta); background: var(--lima); padding: 12px 26px 10px; border-radius: 999px; }}
      #hook {{ position: absolute; left: 70px; width: 640px; top: 290px; z-index: 31; font-family: "Poppins", sans-serif; font-weight: 800; color: #fff; text-align: left;
        text-shadow: 0 6px 30px rgba(0,0,0,.6); }}
      #hook .l1 {{ font-size: 50px; line-height: 1.05; display:block; }}
      #hook .l2 {{ font-size: 84px; line-height: 1.0; display:block; color: var(--lima); }}
      #name {{ position: absolute; left: 70px; top: 260px; z-index: 31; }}
      #name {{ width: 940px; }}
      #name .k2 {{ color: var(--lima); letter-spacing: .12em; font-size: 32px; margin-bottom: 14px; }}
      #name .n {{ font-family: "Poppins", sans-serif; font-weight: 800; font-size: 78px; color: #fff; line-height: 1; text-shadow: 0 6px 30px rgba(0,0,0,.6); }}
      #name .bar {{ width: 120px; height: 10px; background: var(--lima); border-radius: 6px; margin: 18px 0 16px; }}
      #name .d {{ font-family: "Montserrat", sans-serif; font-weight: 700; font-size: 38px; color: #fff; text-shadow: 0 4px 20px rgba(0,0,0,.7); }}
      #stat {{ position: absolute; left: 70px; top: 250px; z-index: 31; display: flex; align-items: center; gap: 26px; }}
      .num {{ font-family: "Poppins", sans-serif; font-weight: 800; color: #fff; line-height: 1; text-shadow: 0 6px 30px rgba(0,0,0,.6); }}
      .num small {{ font-size: .45em; }}
      #n42 {{ font-size: 120px; opacity: .85; }}
      #arr {{ font-family: "Poppins", sans-serif; font-weight: 800; font-size: 90px; color: var(--lima); }}
      #n47 {{ font-size: 150px; color: var(--lima); }}
      #statl {{ position: absolute; left: 74px; top: 430px; z-index: 31; font-family: "Montserrat", sans-serif; font-weight: 700; font-size: 34px; color: #fff; background: rgba(10,12,10,.55); padding: 8px 18px; border-radius: 12px; opacity:0; }}
      #endbg {{ position: absolute; inset: 0; z-index: 35; background: rgba(10,12,10,.78); opacity: 0; }}
      #end {{ position: absolute; left: 90px; width: 900px; top: 640px; z-index: 36; text-align: center; opacity: 0; }}
      #end .k {{ font-family: "Poppins", sans-serif; font-weight: 700; font-size: 36px; letter-spacing: .14em; color: var(--lima); }}
      #end .t1 {{ font-family: "Poppins", sans-serif; font-weight: 800; font-size: 84px; line-height: 1.02; color: #fff; margin-top: 22px; }}
      #end .t2 {{ font-family: "Montserrat", sans-serif; font-weight: 600; font-size: 42px; line-height: 1.3; color: #fff; margin-top: 40px; opacity: .92; }}
      #end .pill {{ display: inline-block; margin-top: 54px; background: var(--lima); color: var(--tinta); font-family: "Poppins", sans-serif; font-weight: 800; font-size: 40px; letter-spacing: .06em; padding: 20px 44px 18px; border-radius: 999px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="vw"><video id="v" class="clip" src="assets/edit_full.mp4" data-start="0" data-duration="{END}" data-track-index="0" muted playsinline></video></div>
      <div id="grad"></div>
      <div id="hook"><span class="l1">FER QUISO LANZAR EL DISCO</span><span class="l2">Y PASÓ ESTO</span></div>
      <div id="name" style="opacity:0"><div class="d k2">PARTE 2 · SERIE CON NATI</div><div class="n">NATI LE ENSEÑA A FER A LANZAR</div><div class="bar"></div></div>
'''
for i,(t,txt,_) in enumerate(TAGS):
    html+=f'      <div class="chip" id="tag{i}">{txt}</div>\n'
for i,(s,e,sp) in enumerate(caps):
    html+=f'      <div class="cap" id="c{i}">{sp}</div>\n'
html+='''      <div id="endbg"></div>
      <div id="end"><div class="k">PARTE 2 · SERIE CON NATI</div><div class="t1">¿QUÉ NOTA LE PONÉS A FER?</div><div class="t2">Dejala en comentarios, del 1 al 10.</div><div class="pill">SEGUINOS PARA LA PARTE 3</div></div>
      <div id="flash"></div>
'''
# audio
A=[]
A.append(('voz','assets/voz.mp3',0,82.1,1))
A.append(('music','assets/music/musica.mp3',0,85.7,0.32))
sfx=[]
sfx.append((0.0,'impact-bass-1',0.45))
sfx.append((3.0,'whoosh',0.5)); sfx.append((4.4,'pop',0.6))
sfx.append((5.0,'whoosh-short',0.5))
for t,_,_ in TAGS: sfx.append((t,'whoosh-short',0.4))
sfx.append((30.2,'whoosh',0.55)); sfx.append((74.3,'whoosh',0.55)); sfx.append((79.1,'whoosh',0.55))
sfx.append((82.1,'impact-bass-1',0.5))
dur={'impact-bass-1':1.5,'whoosh-short':0.6,'pop':0.4,'whoosh':0.57,'click-soft':0.3}
for i,(t,n,v) in enumerate(sfx): A.append((f'x{i}',f'assets/sfx/{n}.mp3',t,dur[n],v))
for i,(id_,src,s,d,v) in enumerate(A):
    html+=f'      <audio id="{id_}" src="{src}" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{10+i}" data-volume="{v}"></audio>\n'
html+='    </div>\n    <script>\n      window.__timelines = window.__timelines || {};\n      const tl = gsap.timeline({ paused: true });\n'
# empuje suave en cada plano
for k in range(len(cuts)-1):
    a,b=cuts[k],cuts[k+1]
    z0,z1=(1.0,1.05) if k%2==0 else (1.05,1.0)
    html+=f'      tl.fromTo("#v", {{ scale: {z0} }}, {{ scale: {z1}, duration: {b-a:.2f}, ease: "none", immediateRender: false }}, {a:.2f});\n'
html+=f'      tl.fromTo("#v", {{ scale: 1.0 }}, {{ scale: 1.08, duration: 3.6, ease: "none", immediateRender: false }}, 82.10);\n'
# hook
html+='''      tl.from("#hook .l1", { y: 40, opacity: 0, duration: 0.35, ease: "power3.out" }, 0.05);
      tl.from("#hook .l2", { y: 60, opacity: 0, scale: 0.9, transformOrigin: "left center", duration: 0.4, ease: "back.out(2)" }, 0.3);
      tl.to("#hook", { opacity: 0, y: -30, duration: 0.3, ease: "power2.in" }, 4.75);
      tl.to("#flash", { opacity: 0.4, duration: 0.05 }, 4.4); tl.to("#flash", { opacity: 0, duration: 0.25 }, 4.45);
      tl.fromTo("#vw", { x: 0 }, { x: 14, duration: 0.05, yoyo: true, repeat: 5, ease: "none", immediateRender: false }, 4.4);
      tl.to("#name", { opacity: 1, duration: 0.01 }, 5.1);
      tl.from("#name .k2", { y: 20, opacity: 0, duration: 0.3, ease: "power3.out" }, 5.1);
      tl.from("#name .n", { x: -60, opacity: 0, duration: 0.4, ease: "power3.out" }, 5.25);
      tl.from("#name .bar", { scaleX: 0, transformOrigin: "left center", duration: 0.35, ease: "power3.out" }, 5.5);
      tl.to("#name", { opacity: 0, x: -40, duration: 0.3, ease: "power2.in" }, 11.9);
'''
for i,(t,_,hold) in enumerate(TAGS):
    html+=f'      tl.fromTo("#tag{i}", {{ opacity: 0, x: -50 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out", immediateRender: false }}, {t+0.05:.2f});\n'
    html+=f'      tl.to("#tag{i}", {{ opacity: 0, duration: 0.3 }}, {t+hold:.2f});\n'
for i,(s,e,sp) in enumerate(caps):
    html+=f'      tl.fromTo("#c{i}", {{ opacity: 0, y: 18, scale: 0.96 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.12, ease: "power2.out", immediateRender: false }}, {s:.2f});\n'
    html+=f'      tl.set("#c{i}", {{ opacity: 0 }}, {e:.2f});\n'
for i,(st,e,sp) in enumerate(caps):
    import re
    ts=[float(x) for x in re.findall(r'data-t="([0-9.]+)"',sp)]
    for j,t in enumerate(ts):
        off=ts[j+1] if j+1<len(ts) else e
        html+=f'      tl.fromTo("#c{i} .w:nth-child({j+1})", {{ color: "#ffffff", scale: 1 }}, {{ color: "#c8f53c", scale: 1, duration: 0.08, ease: "power1.out", immediateRender: false }}, {t:.2f});\n'
        if j+1<len(ts): html+=f'      tl.to("#c{i} .w:nth-child({j+1})", {{ color: "#ffffff", scale: 1, duration: 0.08 }}, {off:.2f});\n'
html+='''      tl.to("#endbg", { opacity: 1, duration: 0.45 }, 82.10);
      tl.to("#end", { opacity: 1, duration: 0.01 }, 82.27);
      tl.from("#end .k", { y: 30, opacity: 0, duration: 0.35, ease: "power3.out" }, 82.27);
      tl.from("#end .t1", { y: 50, opacity: 0, duration: 0.45, ease: "power3.out" }, 82.42);
      tl.from("#end .t2", { y: 30, opacity: 0, duration: 0.4, ease: "power3.out" }, 82.82);
      tl.from("#end .pill", { scale: 0.6, opacity: 0, duration: 0.4, ease: "back.out(2.5)" }, 83.17);
      tl.to("#end .pill", { scale: 1.06, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }, 83.67);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(f'{R}/index.html','w').write(html)
print(len(caps),'frases')
for s,e,sp in caps[:6]: print(f'{s:.2f}-{e:.2f}', sp.replace('<span class="w"',"").count('data'))
