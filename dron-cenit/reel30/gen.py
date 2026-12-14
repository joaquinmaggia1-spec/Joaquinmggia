END=30.0
cuts=[0,2.6,5.2,7.4,9.6,11.8,14.0,16.2,18.4,20.6,23.2]
LAST=30.0
SEC=[ # start, end, kicker, big, size
 (5.25,7.35,"01 / COBERTURA DE","EVENTOS",124),
 (7.45,9.55,"02 / CONTENIDO PARA","EMPRESAS",118),
 (9.65,11.75,"03 / ACTOS Y","DESFILES",118),
 (11.85,13.95,"04 / TURISMO Y","PAISAJES",118),
 (14.05,16.15,"05 / VUELOS FPV","INMERSIVOS",108),
 (16.25,18.35,"06 / FOTOGRAFÍA","AÉREA",130),
 (18.45,20.55,"07 / TOMAS","CENITALES",112),
 (20.65,23.1,"¿TENÉS UN EVENTO O PROYECTO?","CONTRATÁ TU DRON",96),
]
h=f'''<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "JetBrains Mono"; font-weight: 300 700; src: url("assets/fonts/JetBrainsMono-500.woff2") format("woff2"); }}
      @font-face {{ font-family: "JetBrains Mono"; font-weight: 300 700; src: url("assets/fonts/JetBrainsMono-600.woff2") format("woff2"); }}
      @font-face {{ font-family: "Space Grotesk"; font-weight: 300 700; src: url("assets/fonts/SpaceGrotesk-500.woff2") format("woff2"); }}
      @font-face {{ font-family: "Space Grotesk"; font-weight: 300 700; src: url("assets/fonts/SpaceGrotesk-700.woff2") format("woff2"); }}
      :root {{ --azul: #1f4cff; --noche: #0b2071; --lima: #d7ff3a; --sol: #d7ff3a; --tinta: #0b2071; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: var(--tinta); }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--tinta); font-family: "Montserrat", sans-serif; }}
      #vw {{ position: absolute; inset: 0; overflow: hidden; z-index: 1; }}
      #vw video {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      #grad {{ position: absolute; inset: 0; z-index: 2; pointer-events: none;
        background: linear-gradient(180deg, rgba(0,0,0,.35) 0%, rgba(0,0,0,0) 18%, rgba(0,0,0,0) 52%, rgba(0,0,0,.55) 82%, rgba(0,0,0,.35) 100%); }}
      #flash {{ position: absolute; inset: 0; background: #fff; opacity: 0; z-index: 40; }}
      #hook {{ position: absolute; left: 120px; top: 400px; width: 840px; z-index: 30; font-family: "Space Grotesk", sans-serif; font-weight: 700; color: #fff; text-shadow: 0 6px 30px rgba(0,0,0,.6); }}
      #hook .a {{ display: block; font-size: 76px; line-height: 1; }}
      #hook .b {{ display: block; font-size: 104px; line-height: 1; color: var(--sol); text-shadow: 0 4px 0 rgba(11,32,113,.9), 0 8px 30px rgba(0,0,0,.6); }}
      .mark {{ width: 70px; height: 30px; background: var(--lima); border-radius: 9px; transform: rotate(-10deg); box-shadow: 0 6px 24px rgba(0,0,0,.35); }}
      #hud {{ position: absolute; inset: 0; z-index: 20; pointer-events: none; font-family: "JetBrains Mono", monospace; font-weight: 500; font-size: 28px; color: #fff; }}
      #hud .tl, #hud .tr, #hud .bl {{ background: rgba(11,32,113,.72); padding: 6px 14px; border-radius: 8px; }}
      #hud .tl {{ position: absolute; left: 110px; top: 300px; display: flex; align-items: center; gap: 12px; }}
      #hud .dot {{ width: 18px; height: 18px; border-radius: 50%; background: #ff3b3b; }}
      #hud .tr {{ position: absolute; right: 130px; top: 300px; }}
      #hud .bl {{ position: absolute; left: 110px; top: 1470px; }}
      #hud .c {{ position: absolute; width: 54px; height: 54px; border-color: rgba(255,255,255,.85); border-style: solid; border-width: 0; }}
      #hud .c1 {{ left: 70px; top: 220px; border-left-width: 5px; border-top-width: 5px; }}
      #hud .c2 {{ right: 70px; top: 220px; border-right-width: 5px; border-top-width: 5px; }}
      #hud .c3 {{ left: 70px; top: 1610px; border-left-width: 5px; border-bottom-width: 5px; }}
      #hud .c4 {{ right: 70px; top: 1610px; border-right-width: 5px; border-bottom-width: 5px; }}
      #logo {{ position: absolute; left: 0; width: 1080px; top: 860px; z-index: 30; display: flex; flex-direction: column; align-items: center; opacity: 0; }}
      #logo .k {{ font-family: "JetBrains Mono", monospace; font-weight: 500; font-size: 30px; letter-spacing: .4em; color: #fff; margin: 0 0 12px; text-shadow: 0 4px 20px rgba(0,0,0,.7); }}
      #logo .n {{ font-family: "Space Grotesk", sans-serif; font-weight: 700; font-size: 170px; line-height: .9; color: #fff; letter-spacing: -.02em; text-shadow: 0 8px 40px rgba(0,0,0,.6); }}
      #logo .n span {{ color: var(--sol); }}
      #logo .s {{ font-family: "JetBrains Mono", monospace; font-weight: 500; font-size: 32px; color: #fff; margin-top: 18px; letter-spacing: .08em; text-shadow: 0 4px 20px rgba(0,0,0,.8); }}
      .sec {{ position: absolute; left: 120px; width: 840px; top: 960px; z-index: 30; opacity: 0; }}
      .sec .k {{ display: inline-block; background: rgba(11,32,113,.85); padding: 6px 16px 4px; border-radius: 8px; font-family: "JetBrains Mono", monospace; font-weight: 600; font-size: 36px; letter-spacing: .04em; color: var(--sol); text-shadow: 0 4px 20px rgba(0,0,0,.7); }}
      .sec .b {{ font-family: "Space Grotesk", sans-serif; font-weight: 700; color: #fff; line-height: 1; margin-top: 6px; text-shadow: 0 8px 36px rgba(0,0,0,.65); }}
      .sec .bar {{ width: 110px; height: 10px; background: var(--sol); border-radius: 6px; margin-top: 22px; }}
      #endbg {{ position: absolute; inset: 0; z-index: 35; background: rgba(31,76,255,.88); opacity: 0; }}
      #end {{ position: absolute; left: 170px; width: 740px; top: 560px; z-index: 36; text-align: center; opacity: 0; display: flex; flex-direction: column; align-items: center; }}
      #end .n {{ font-family: "Space Grotesk", sans-serif; font-weight: 700; font-size: 170px; letter-spacing: -.02em; line-height: .95; color: #fff; }}
      #end .n span {{ color: var(--sol); }}
      #end .s {{ font-family: "JetBrains Mono", monospace; font-weight: 500; font-size: 32px; color: #fff; margin-top: 20px; letter-spacing: .06em; }}
      #end .l {{ font-family: "Space Grotesk", sans-serif; font-weight: 500; font-size: 32px; color: rgba(255,255,255,.85); margin-top: 40px; line-height: 1.5; }}
      #end .l2 {{ font-family: "Space Grotesk", sans-serif; font-weight: 500; font-size: 34px; color: #fff; margin-top: 30px; }}
      #end .pill {{ margin-top: 56px; font-family: "Space Grotesk", sans-serif; font-weight: 700; font-size: 30px; color: var(--noche); background: var(--lima); padding: 18px 32px 16px; border-radius: 999px; letter-spacing: .04em; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="vw"><video id="v" class="clip" src="assets/edit_full.mp4" data-start="0" data-duration="{END}" data-track-index="0" muted playsinline></video></div>
      <div id="grad"></div>
      <div id="hud" data-layout-ignore data-layout-allow-safe-zone><div class="c c1"></div><div class="c c2"></div><div class="c c3"></div><div class="c c4"></div><div class="tl"><div class="dot"></div>REC</div><div class="tr">4K · 60 FPS</div><div class="bl">ALT 118 M · CENIT</div></div>
      <div id="hook"><span class="a">¿NECESITÁS</span><span class="b">UN DRON?</span></div>
      <div id="logo"><div class="k">SOMOS</div><div class="n">CENIT</div><div class="s">SERVICIOS DE DRON</div></div>
'''
for i,(a,b,k,big,sz) in enumerate(SEC):
    h+=f'      <div class="sec" id="sec{i}"><div class="k">{k}</div><div class="b" style="font-size:{sz}px">{big}</div><div class="bar"></div></div>\n'
h+='''      <div id="endbg"></div>
      <div id="end"><div class="n">CENIT</div><div class="s">SERVICIOS DE DRON</div><div class="l">Eventos · Empresas · Turismo<br />Actos y desfiles · FPV</div><div class="pill">PEDÍ TU PRESUPUESTO POR DM</div><div class="l2">Escribinos y te cotizamos tu vuelo</div></div>
      <div id="flash"></div>
'''
A=[('music','assets/musica.mp3',0,END,0.6)]
sfx=[(0.0,'impact-bass-1',0.5),(2.6,'whoosh',0.5),(cuts[-1],'impact-bass-1',0.55)]
for a,_,_,_,_ in SEC: sfx.append((a-0.05,'whoosh-short',0.3))
dur={'impact-bass-1':1.5,'whoosh-short':0.6,'pop':0.4,'whoosh':0.57}
for i,(t,n,v) in enumerate(sfx): A.append((f'x{i}',f'assets/sfx/{n}.mp3',max(0,t),dur[n],v))
for i,(id_,src,s,d,v) in enumerate(A):
    h+=f'      <audio id="{id_}" src="{src}" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{10+i}" data-volume="{v}"></audio>\n'
h+='    </div>\n    <script>\n      window.__timelines = window.__timelines || {};\n      const tl = gsap.timeline({ paused: true });\n'
for k in range(len(cuts)):
    a=cuts[k]; b=cuts[k+1] if k+1<len(cuts) else END
    h+=f'      tl.fromTo("#v", {{ scale: 1.08 }}, {{ scale: 1.0, duration: {min(0.6,b-a):.2f}, ease: "power3.out", immediateRender: false }}, {a:.2f});\n'
    if k>0: h+=f'      tl.to("#flash", {{ opacity: 0.18, duration: 0.03 }}, {a:.2f}); tl.to("#flash", {{ opacity: 0, duration: 0.18 }}, {a+0.03:.2f});\n'
h+='''      tl.from("#hud", { opacity: 0, duration: 0.4 }, 0.1);
      tl.fromTo("#hud .dot", { opacity: 1 }, { opacity: 0.15, duration: 0.5, repeat: 45, yoyo: true, ease: "steps(1)", immediateRender: false }, 0.1);
      tl.from("#hud .c", { scale: 1.4, opacity: 0, duration: 0.5, ease: "power3.out", stagger: 0.05 }, 0.1);
      tl.from("#hook .a", { y: 50, opacity: 0, duration: 0.4, ease: "power3.out" }, 0.15);
      tl.from("#hook .b", { y: 70, opacity: 0, scale: 0.9, transformOrigin: "left center", duration: 0.45, ease: "back.out(2)" }, 0.45);
      tl.to("#hook", { opacity: 0, y: -30, duration: 0.25, ease: "power2.in" }, 2.35);
      tl.to("#logo", { opacity: 1, duration: 0.01 }, 2.65);
      tl.from("#logo .k", { opacity: 0, y: 20, duration: 0.45, ease: "power3.out" }, 2.75);
      tl.from("#logo .n", { y: 60, opacity: 0, duration: 0.5, ease: "power3.out" }, 2.9);
      tl.from("#logo .s", { y: 20, opacity: 0, duration: 0.4, ease: "power3.out" }, 3.2);
      tl.to("#logo", { opacity: 0, y: -40, duration: 0.3, ease: "power2.in" }, 4.9);
'''
for i,(a,b,k,big,sz) in enumerate(SEC):
    h+=f'''      tl.to("#sec{i}", {{ opacity: 1, duration: 0.01 }}, {a:.2f});
      tl.from("#sec{i} .k", {{ x: -60, opacity: 0, duration: 0.35, ease: "power3.out" }}, {a:.2f});
      tl.from("#sec{i} .b", {{ y: 70, opacity: 0, duration: 0.4, ease: "power3.out" }}, {a+0.1:.2f});
      tl.from("#sec{i} .bar", {{ scaleX: 0, transformOrigin: "left center", duration: 0.35, ease: "power3.out" }}, {a+0.3:.2f});
      tl.to("#sec{i}", {{ opacity: 0, x: -50, duration: 0.25, ease: "power2.in" }}, {b-0.25:.2f});
'''
L=cuts[-1]
h+=f'''      tl.to("#hud", {{ opacity: 0, duration: 0.3 }}, {L+0.1:.2f});
      tl.to("#endbg", {{ opacity: 1, duration: 0.5 }}, {L+0.2:.2f});
      tl.to("#end", {{ opacity: 1, duration: 0.01 }}, {L+0.35:.2f});
      tl.from("#end .n", {{ y: 60, opacity: 0, duration: 0.5, ease: "power3.out" }}, {L+0.5:.2f});
      tl.from("#end .s", {{ y: 30, opacity: 0, duration: 0.4, ease: "power3.out" }}, {L+0.8:.2f});
      tl.from("#end .l", {{ y: 30, opacity: 0, duration: 0.4, ease: "power3.out" }}, {L+1.0:.2f});
      tl.from("#end .pill", {{ scale: 0.6, opacity: 0, duration: 0.45, ease: "back.out(2.5)" }}, {L+1.3:.2f});
      tl.from("#end .l2", {{ y: 20, opacity: 0, duration: 0.4, ease: "power3.out" }}, {L+1.6:.2f});
      tl.to("#end .pill", {{ scale: 1.05, duration: 0.35, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {L+1.9:.2f});
      tl.to("#root", {{ opacity: 1, duration: 0.01 }}, {END-0.05:.2f});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open('index.html','w').write(h)
