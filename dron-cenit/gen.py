END=35.0
cuts=[0,3.0,6.0,8.0,10.2,12.2,14.2,16.2,18.4,20.4,22.6,24.6,26.6,28.8]
LAST=33.4
SEC=[ # start, end, kicker, big, size
 (6.05,7.85,"VUELOS FPV","INMERSIVOS",108),
 (8.05,12.05,"TURISMO Y","PAISAJES",118),
 (12.25,16.05,"FOTOGRAFÍA","AÉREA",130),
 (16.25,18.25,"COBERTURA DE","EVENTOS",124),
 (18.45,20.25,"EMPRESAS Y","LANZAMIENTOS",88),
 (20.45,26.45,"ACTOS Y","DESFILES",118),
 (26.65,28.65,"TOMAS","CENITALES",112),
]
h=f'''<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      :root {{ --sol: #ffba53; --tinta: #0b0f14; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: var(--tinta); }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--tinta); font-family: "Montserrat", sans-serif; }}
      #vw {{ position: absolute; inset: 0; overflow: hidden; z-index: 1; }}
      #vw video {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      #grad {{ position: absolute; inset: 0; z-index: 2; pointer-events: none;
        background: linear-gradient(180deg, rgba(0,0,0,.35) 0%, rgba(0,0,0,0) 18%, rgba(0,0,0,0) 52%, rgba(0,0,0,.55) 82%, rgba(0,0,0,.35) 100%); }}
      #flash {{ position: absolute; inset: 0; background: #fff; opacity: 0; z-index: 40; }}
      #hook {{ position: absolute; left: 120px; top: 330px; width: 840px; z-index: 30; font-family: "Poppins", sans-serif; font-weight: 800; color: #fff; text-shadow: 0 6px 30px rgba(0,0,0,.6); }}
      #hook .a {{ display: block; font-size: 76px; line-height: 1; }}
      #hook .b {{ display: block; font-size: 104px; line-height: 1; color: var(--sol); }}
      .mark {{ width: 64px; height: 64px; border: 7px solid var(--sol); border-radius: 50%; position: relative; }}
      .mark::before {{ content: ""; position: absolute; left: 50%; top: -30px; width: 7px; height: 30px; margin-left: -3.5px; background: var(--sol); border-radius: 4px; }}
      .mark::after {{ content: ""; position: absolute; left: 50%; top: 50%; width: 16px; height: 16px; margin: -8px 0 0 -8px; background: #fff; border-radius: 50%; }}
      #logo {{ position: absolute; left: 0; width: 1080px; top: 860px; z-index: 30; display: flex; flex-direction: column; align-items: center; opacity: 0; }}
      #logo .k {{ font-family: "Montserrat", sans-serif; font-weight: 700; font-size: 30px; letter-spacing: .4em; color: #fff; margin: 26px 0 12px; text-shadow: 0 4px 20px rgba(0,0,0,.7); }}
      #logo .n {{ font-family: "Poppins", sans-serif; font-weight: 800; font-size: 112px; line-height: .95; color: #fff; letter-spacing: 0; text-shadow: 0 8px 40px rgba(0,0,0,.6); }}
      #logo .n span {{ color: var(--sol); }}
      #logo .s {{ font-family: "Montserrat", sans-serif; font-weight: 700; font-size: 38px; color: #fff; margin-top: 18px; letter-spacing: .08em; text-shadow: 0 4px 20px rgba(0,0,0,.8); }}
      .sec {{ position: absolute; left: 120px; width: 840px; top: 960px; z-index: 30; opacity: 0; }}
      .sec .k {{ font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 42px; letter-spacing: .14em; color: var(--sol); text-shadow: 0 4px 20px rgba(0,0,0,.7); }}
      .sec .b {{ font-family: "Poppins", sans-serif; font-weight: 800; color: #fff; line-height: 1; margin-top: 6px; text-shadow: 0 8px 36px rgba(0,0,0,.65); }}
      .sec .bar {{ width: 110px; height: 10px; background: var(--sol); border-radius: 6px; margin-top: 22px; }}
      #endbg {{ position: absolute; inset: 0; z-index: 35; background: rgba(8,11,16,.74); opacity: 0; }}
      #end {{ position: absolute; left: 170px; width: 740px; top: 560px; z-index: 36; text-align: center; opacity: 0; display: flex; flex-direction: column; align-items: center; }}
      #end .n {{ font-family: "Poppins", sans-serif; font-weight: 800; font-size: 112px; line-height: .95; color: #fff; margin-top: 34px; }}
      #end .n span {{ color: var(--sol); }}
      #end .s {{ font-family: "Montserrat", sans-serif; font-weight: 700; font-size: 40px; color: #fff; margin-top: 20px; letter-spacing: .06em; }}
      #end .l {{ font-family: "Montserrat", sans-serif; font-weight: 600; font-size: 32px; color: rgba(255,255,255,.85); margin-top: 40px; line-height: 1.5; }}
      #end .pill {{ margin-top: 56px; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 30px; color: var(--tinta); background: var(--sol); padding: 18px 32px 14px; border-radius: 999px; letter-spacing: .04em; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="vw"><video id="v" class="clip" src="assets/edit_full.mp4" data-start="0" data-duration="{END}" data-track-index="0" muted playsinline></video></div>
      <div id="grad"></div>
      <div id="hook"><span class="a">TU MUNDO,</span><span class="b">DESDE ARRIBA</span></div>
      <div id="logo"><div class="mark"></div><div class="k">PRESENTAMOS</div><div class="n">DRON <span>CENIT</span></div><div class="s">FOTO Y VIDEO AÉREO</div></div>
'''
for i,(a,b,k,big,sz) in enumerate(SEC):
    h+=f'      <div class="sec" id="sec{i}"><div class="k">{k}</div><div class="b" style="font-size:{sz}px">{big}</div><div class="bar"></div></div>\n'
h+='''      <div id="endbg"></div>
      <div id="end"><div class="mark"></div><div class="n">DRON <span>CENIT</span></div><div class="s">FOTO Y VIDEO AÉREO</div><div class="l">Eventos · Turismo · Empresas<br/>Actos · Vuelos FPV</div><div class="pill">PEDÍ TU PRESUPUESTO POR DM</div></div>
      <div id="flash"></div>
'''
A=[('music','assets/musica.mp3',0,END,0.9)]
sfx=[(0.0,'impact-bass-1',0.5),(3.0,'whoosh',0.5),(LAST,'impact-bass-1',0.55)]
for a,_,_,_,_ in SEC: sfx.append((a-0.05,'whoosh-short',0.4))
dur={'impact-bass-1':1.5,'whoosh-short':0.6,'pop':0.4,'whoosh':0.57}
for i,(t,n,v) in enumerate(sfx): A.append((f'x{i}',f'assets/sfx/{n}.mp3',max(0,t),dur[n],v))
for i,(id_,src,s,d,v) in enumerate(A):
    h+=f'      <audio id="{id_}" src="{src}" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{10+i}" data-volume="{v}"></audio>\n'
h+='    </div>\n    <script>\n      window.__timelines = window.__timelines || {};\n      const tl = gsap.timeline({ paused: true });\n'
for k in range(len(cuts)):
    a=cuts[k]; b=cuts[k+1] if k+1<len(cuts) else END
    h+=f'      tl.fromTo("#v", {{ scale: 1.08 }}, {{ scale: 1.0, duration: {min(0.6,b-a):.2f}, ease: "power3.out", immediateRender: false }}, {a:.2f});\n'
    if k>0: h+=f'      tl.to("#flash", {{ opacity: 0.18, duration: 0.03 }}, {a:.2f}); tl.to("#flash", {{ opacity: 0, duration: 0.18 }}, {a+0.03:.2f});\n'
h+='''      tl.from("#hook .a", { y: 50, opacity: 0, duration: 0.4, ease: "power3.out" }, 0.15);
      tl.from("#hook .b", { y: 70, opacity: 0, scale: 0.9, transformOrigin: "left center", duration: 0.45, ease: "back.out(2)" }, 0.45);
      tl.to("#hook", { opacity: 0, y: -30, duration: 0.25, ease: "power2.in" }, 2.7);
      tl.to("#logo", { opacity: 1, duration: 0.01 }, 3.05);
      tl.from("#logo .mark", { scale: 0, rotation: -180, duration: 0.5, ease: "back.out(2)" }, 3.05);
      tl.from("#logo .k", { opacity: 0, y: 20, duration: 0.45, ease: "power3.out" }, 3.2);
      tl.from("#logo .n", { y: 60, opacity: 0, duration: 0.5, ease: "power3.out" }, 3.35);
      tl.from("#logo .s", { y: 20, opacity: 0, duration: 0.4, ease: "power3.out" }, 3.7);
      tl.to("#logo", { opacity: 0, y: -40, duration: 0.3, ease: "power2.in" }, 5.65);
'''
for i,(a,b,k,big,sz) in enumerate(SEC):
    h+=f'''      tl.to("#sec{i}", {{ opacity: 1, duration: 0.01 }}, {a:.2f});
      tl.from("#sec{i} .k", {{ x: -60, opacity: 0, duration: 0.35, ease: "power3.out" }}, {a:.2f});
      tl.from("#sec{i} .b", {{ y: 70, opacity: 0, duration: 0.4, ease: "power3.out" }}, {a+0.1:.2f});
      tl.from("#sec{i} .bar", {{ scaleX: 0, transformOrigin: "left center", duration: 0.35, ease: "power3.out" }}, {a+0.3:.2f});
      tl.to("#sec{i}", {{ opacity: 0, x: -50, duration: 0.25, ease: "power2.in" }}, {b-0.25:.2f});
'''
L=cuts[-1]
h+=f'''      tl.to("#endbg", {{ opacity: 1, duration: 0.5 }}, {L+0.2:.2f});
      tl.to("#end", {{ opacity: 1, duration: 0.01 }}, {L+0.35:.2f});
      tl.from("#end .mark", {{ scale: 0, rotation: -180, duration: 0.5, ease: "back.out(2)" }}, {L+0.35:.2f});
      tl.from("#end .n", {{ y: 60, opacity: 0, duration: 0.5, ease: "power3.out" }}, {L+0.5:.2f});
      tl.from("#end .s", {{ y: 30, opacity: 0, duration: 0.4, ease: "power3.out" }}, {L+0.8:.2f});
      tl.from("#end .l", {{ y: 30, opacity: 0, duration: 0.4, ease: "power3.out" }}, {L+1.0:.2f});
      tl.from("#end .pill", {{ scale: 0.6, opacity: 0, duration: 0.45, ease: "back.out(2.5)" }}, {L+1.3:.2f});
      tl.to("#end .pill", {{ scale: 1.05, duration: 0.35, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {L+1.9:.2f});
      tl.to("#root", {{ opacity: 1, duration: 0.01 }}, {END-0.05:.2f});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open('index.html','w').write(h)
