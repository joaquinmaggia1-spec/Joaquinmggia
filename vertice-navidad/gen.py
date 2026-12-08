import random, math
random.seed(8)
END = 32.0
LOGO = open('assets/img/logo-v.svg').read().split('>', 1)[1].rsplit('</svg>', 1)[0]

# árbol: ápice, base
AX, AY, BY, HW = 540, 600, 1400, 400
def half(y): return (y - AY) / (BY - AY) * HW

BALLS = [  # x, y, color, servicio
    (540, 800, 'dor', 'Branding'),
    (450, 960, 'cre', 'Community Management'),
    (640, 990, 'oli', 'Meta Ads'),
    (365, 1140, 'roj', 'Google Ads'),
    (550, 1160, 'dor', 'Diseño gráfico'),
    (725, 1130, 'cre', 'Video y reels'),
    (300, 1320, 'oli', 'Fotografía de producto'),
    (530, 1330, 'roj', 'Páginas web'),
    (770, 1310, 'dor', 'Estrategia'),
]
COL = {'dor': ('#f3d48a', '#b8862f'), 'cre': ('#ffffff', '#d9cfbf'), 'oli': ('#e3e8a6', '#8a9b4a'), 'roj': ('#ff6b7d', '#b0102e')}
T0, DT = 5.3, 1.75
LIGHTS_T = T0 + DT * len(BALLS) + 0.4   # ~19.65
STAR_T = LIGHTS_T + 3.0                 # ~22.65
ENDC_T = STAR_T + 3.0                   # ~25.65

h = f'''<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      :root {{ --bordo: #65023d; --bordo-d: #2a0019; --crema: #f5f0e8; --oliva: #cbd186; --dorado: #e8c36a; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: var(--bordo-d); }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: "Montserrat", sans-serif;
        background: radial-gradient(ellipse 900px 1100px at 50% 52%, #7a0a4b 0%, var(--bordo) 38%, var(--bordo-d) 100%); }}
      #glow {{ position: absolute; left: 90px; top: 520px; width: 900px; height: 900px; border-radius: 50%; z-index: 1; opacity: 0;
        background: radial-gradient(circle, rgba(232,195,106,.35) 0%, rgba(232,195,106,0) 65%); }}
      .snow {{ position: absolute; border-radius: 50%; background: #fff; z-index: 2; }}
      #tree {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 5; }}
      .ball {{ position: absolute; z-index: 10; width: 96px; height: 96px; margin: -48px 0 0 -48px; }}
      .ball .s {{ position: absolute; left: 47px; bottom: 96px; width: 2px; height: 46px; background: rgba(245,240,232,.7); }}
      .ball .cap {{ position: absolute; left: 36px; top: -12px; width: 24px; height: 16px; border-radius: 4px; background: linear-gradient(#f6e2a8, #a7792a); }}
      .ball .b {{ position: absolute; inset: 0; border-radius: 50%; box-shadow: 0 10px 26px rgba(0,0,0,.35); display: flex; align-items: center; justify-content: center;
        font-family: "Poppins", sans-serif; font-weight: 800; font-size: 30px; color: rgba(42,0,25,.85); }}
      .lbl {{ position: absolute; left: 110px; width: 860px; top: 310px; z-index: 20; text-align: center; opacity: 0; }}
      .lbl .k {{ font-family: "Montserrat", sans-serif; font-weight: 700; font-size: 30px; letter-spacing: .3em; color: var(--dorado); }}
      .lbl .n {{ font-family: "Poppins", sans-serif; font-weight: 800; font-size: 72px; line-height: 1.02; color: var(--crema); margin-top: 10px; text-shadow: 0 6px 30px rgba(0,0,0,.4); }}
      .head {{ position: absolute; left: 110px; width: 860px; top: 310px; z-index: 20; text-align: center; opacity: 0;
        font-family: "Poppins", sans-serif; font-weight: 800; color: var(--crema); line-height: 1.04; text-shadow: 0 6px 30px rgba(0,0,0,.4); }}
      .head .a {{ display: block; font-size: 46px; }}
      .head .b {{ display: block; font-size: 62px; color: var(--dorado); }}
      .light {{ position: absolute; width: 22px; height: 22px; margin: -11px 0 0 -11px; border-radius: 50%; z-index: 8; background: #fff3c4; opacity: .18;
        box-shadow: 0 0 18px 6px rgba(255,214,120,.0); }}
      #star {{ position: absolute; left: {AX - 85}px; top: {AY - 190}px; width: 170px; height: 170px; z-index: 12; color: var(--dorado); opacity: 0;
        filter: drop-shadow(0 0 26px rgba(255,214,120,.85)); }}
      #star svg {{ width: 100%; height: 100%; }}
      #ring {{ position: absolute; left: {AX - 130}px; top: {AY - 235}px; width: 260px; height: 260px; border-radius: 50%; z-index: 11; opacity: 0;
        border: 4px solid rgba(232,195,106,.8); }}
      #endbg {{ position: absolute; inset: 0; z-index: 30; background: rgba(42,0,25,.82); opacity: 0; }}
      #end {{ position: absolute; left: 140px; width: 800px; top: 560px; z-index: 31; text-align: center; opacity: 0; display: flex; flex-direction: column; align-items: center; }}
      #end .logo {{ width: 150px; height: 118px; color: var(--dorado); filter: drop-shadow(0 0 20px rgba(255,214,120,.6)); }}
      #end .logo svg {{ width: 100%; height: 100%; }}
      #end .f {{ font-family: "Playfair Display", serif; font-style: italic; font-weight: 700; font-size: 104px; line-height: 1; color: var(--crema); margin-top: 40px; }}
      #end .t {{ font-family: "Montserrat", sans-serif; font-weight: 600; font-size: 32px; color: var(--crema); margin-top: 26px; }}
      #end .t b {{ color: var(--dorado); font-weight: 800; }}
      #end .l {{ font-family: "Poppins", sans-serif; font-weight: 700; font-size: 44px; line-height: 1.15; color: var(--crema); margin-top: 60px; }}
      #end .l span {{ color: var(--dorado); }}
      #end .pill {{ margin-top: 50px; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 34px; letter-spacing: .04em; color: var(--bordo-d); background: var(--dorado); padding: 18px 42px 16px; border-radius: 999px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="glow"></div>
'''
# nieve
SNOW = []
for i in range(46):
    x = random.uniform(20, 1060); sz = random.choice([5, 6, 8, 10, 12]); op = random.uniform(.25, .7)
    dur = random.uniform(7, 12); off = random.uniform(0, dur)
    SNOW.append((x, sz, op, dur, off))
    h += f'      <div class="snow" id="sn{i}" style="left:{x:.0f}px;top:-20px;width:{sz}px;height:{sz}px;opacity:{op:.2f}"></div>\n'

# árbol svg: 3 niveles + tronco
pts = [(540,600),(770,900),(660,900),(870,1150),(750,1150),(960,1400),(120,1400),(330,1150),(210,1150),(420,900),(310,900)]
d = 'M ' + ' L '.join(f'{x} {y}' for x, y in pts) + ' Z'
h += '      <svg id="tree" viewBox="0 0 1080 1920">\n'
h += f'        <path id="tr0" d="{d}" fill="rgba(203,209,134,.10)" stroke="#e8c36a" stroke-width="7" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" />\n'
h += f'        <rect id="trunk" x="{AX - 40}" y="1422" width="80" height="90" rx="10" fill="#8a5a2b" />\n'
# guirnaldas (curvas)
gar = [(400, 1010, 700, 950), (330, 1230, 780, 1170), (260, 1420, 830, 1360)]
for i, (x1, y1, x2, y2) in enumerate(gar):
    h += f'        <path id="ga{i}" d="M {x1} {y1 - 40} Q {AX} {max(y1, y2) + 30} {x2} {y2 - 40}" fill="none" stroke="rgba(245,240,232,.55)" stroke-width="3" stroke-dasharray="8 10" opacity="0" />\n'
h += '      </svg>\n'
# luces sobre guirnaldas
LIGHTS = []
def qbez(p0, p1, p2, t): return ((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1])
for (x1, y1, x2, y2) in gar:
    p0, p1, p2 = (x1, y1 - 40), (AX, max(y1, y2) + 30), (x2, y2 - 40)
    n = 7
    for k in range(n):
        LIGHTS.append(qbez(p0, p1, p2, (k + .5) / n))
for i, (x, y) in enumerate(LIGHTS):
    h += f'      <div class="light" id="li{i}" style="left:{x:.0f}px;top:{y:.0f}px"></div>\n'
# bolitas
for i, (x, y, c, name) in enumerate(BALLS):
    a, b = COL[c]
    h += f'      <div class="ball" data-layout-ignore id="ba{i}" style="left:{x}px;top:{y}px"><div class="s"></div><div class="cap"></div><div class="b" style="background: radial-gradient(circle at 34% 30%, #fff 0%, {a} 22%, {b} 100%)">{i + 1:02d}</div></div>\n'
    h += f'      <div class="lbl" id="lb{i}"><div class="k">BOLITA {i + 1:02d}</div><div class="n">{name.upper()}</div></div>\n'
h += f'''      <div class="head" id="h1"><span class="a">EN VÉRTICE TAMBIÉN</span><span class="b">ARMAMOS EL ARBOLITO</span></div>
      <div class="head" id="h2"><span class="a">PERO CADA BOLITA ES ALGO</span><span class="b">QUE HACEMOS POR TU MARCA</span></div>
      <div class="head" id="h3"><span class="a">TODO CONECTADO.</span><span class="b">TODO BRILLANDO.</span></div>
      <div class="head" id="h4"><span class="a">Y LA ESTRELLA…</span><span class="b">SOS VOS</span></div>
      <div id="ring"></div>
      <div id="star"><svg viewBox="120 210 840 660">{LOGO}</svg></div>
      <div id="endbg"></div>
      <div id="end"><div class="logo"><svg viewBox="120 210 840 660">{LOGO}</svg></div><div class="f">Felices fiestas</div><div class="t">te desea <b>Vértice Studio Creativo</b></div><div class="l">Arrancá 2027 con<br/><span>tu marca encendida</span></div><div class="pill">ESCRIBINOS POR DM</div></div>
'''
# audio
A = [('music', 'assets/musica.mp3', 0, END, 0.8)]
sfx = [(0.1, 'whoosh', 0.45), (3.0, 'whoosh-short', 0.35)]
for i in range(len(BALLS)):
    t = T0 + i * DT
    sfx += [(t, 'whoosh-short', 0.3), (t + 0.42, 'pop', 0.55)]
sfx += [(LIGHTS_T, 'sparkle', 0.6), (STAR_T + 0.35, 'impact-bass-1', 0.6), (STAR_T + 0.4, 'sparkle', 0.55), (ENDC_T, 'whoosh', 0.4)]
dur = {'impact-bass-1': 2.1, 'whoosh-short': 0.57, 'pop': 0.72, 'whoosh': 0.57, 'sparkle': 1.8}
for i, (t, n, v) in enumerate(sfx): A.append((f'x{i}', f'assets/sfx/{n}.mp3', t, dur[n], v))
for i, (id_, src, s, d, v) in enumerate(A):
    h += f'      <audio id="{id_}" src="{src}" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{10 + i}" data-volume="{v}"></audio>\n'
h += '    </div>\n    <script>\n      window.__timelines = window.__timelines || {};\n      const tl = gsap.timeline({ paused: true });\n'
# nieve
for i, (x, sz, op, d, off) in enumerate(SNOW):
    rep = int(math.ceil((END + off) / d))
    h += f'      tl.fromTo("#sn{i}", {{ y: 0, x: 0 }}, {{ y: 1960, x: {random.uniform(-60, 60):.0f}, duration: {d:.2f}, ease: "none", repeat: {rep}, immediateRender: false }}, {-off:.2f});\n'
h += '      tl.set("#root", { opacity: 1 }, 0);\n'
# árbol se dibuja
h += '      tl.to("#tr0", { strokeDashoffset: 0, duration: 1.4, ease: "power2.inOut" }, 0.2);\n'
h += '      tl.from("#trunk", { scaleY: 0, transformOrigin: "50% 0%", duration: 0.4, ease: "power3.out" }, 1.5);\n'
h += '      tl.to("#glow", { opacity: 0.5, duration: 1.2 }, 0.5);\n'
for i in range(3):
    h += f'      tl.to("#ga{i}", {{ opacity: 1, duration: 0.4 }}, {1.6 + i * 0.15:.2f});\n'
for i in range(len(LIGHTS)):
    h += f'      tl.from("#li{i}", {{ scale: 0, duration: 0.25, ease: "back.out(3)" }}, {1.7 + i * 0.03:.2f});\n'
# títulos
def head(id_, a, b):
    return (f'      tl.to("#{id_}", {{ opacity: 1, duration: 0.01 }}, {a:.2f});\n'
            f'      tl.from("#{id_} .a", {{ y: 40, opacity: 0, duration: 0.35, ease: "power3.out" }}, {a:.2f});\n'
            f'      tl.from("#{id_} .b", {{ y: 50, opacity: 0, scale: 0.92, duration: 0.4, ease: "back.out(2)" }}, {a + 0.15:.2f});\n'
            f'      tl.to("#{id_}", {{ opacity: 0, y: -30, duration: 0.25, ease: "power2.in" }}, {b - 0.25:.2f});\n')
h += head('h1', 0.3, 2.95)
h += head('h2', 3.0, T0 - 0.05)
# bolitas
for i, (x, y, c, name) in enumerate(BALLS):
    t = T0 + i * DT
    h += f'      tl.from("#ba{i}", {{ y: -{y + 120}, duration: 0.5, ease: "power2.in" }}, {t:.2f});\n'
    h += f'      tl.fromTo("#ba{i}", {{ rotation: 14 }}, {{ rotation: 0, duration: 0.9, ease: "elastic.out(1.2, 0.35)", transformOrigin: "50% -50px", immediateRender: false }}, {t + 0.45:.2f});\n'
    h += f'      tl.fromTo("#ba{i} .b", {{ scaleX: 1.15, scaleY: 0.85 }}, {{ scaleX: 1, scaleY: 1, duration: 0.35, ease: "back.out(3)", immediateRender: false }}, {t + 0.45:.2f});\n'
    h += f'      tl.to("#lb{i}", {{ opacity: 1, duration: 0.01 }}, {t + 0.4:.2f});\n'
    h += f'      tl.from("#lb{i} .k", {{ y: 20, opacity: 0, duration: 0.3, ease: "power3.out" }}, {t + 0.4:.2f});\n'
    h += f'      tl.from("#lb{i} .n", {{ y: 40, opacity: 0, scale: 0.9, duration: 0.35, ease: "back.out(2)" }}, {t + 0.48:.2f});\n'
    h += f'      tl.to("#lb{i}", {{ opacity: 0, duration: 0.2 }}, {t + DT - 0.12:.2f});\n'
# luces encendidas
h += head('h3', LIGHTS_T, STAR_T)
for i in range(len(LIGHTS)):
    d0 = LIGHTS_T + 0.03 * i
    h += f'      tl.to("#li{i}", {{ opacity: 1, boxShadow: "0 0 22px 8px rgba(255,214,120,.75)", duration: 0.2 }}, {d0:.2f});\n'
    h += f'      tl.to("#li{i}", {{ opacity: 0.45, duration: 0.45, yoyo: true, repeat: {int((END - d0) / 0.45) - 1}, ease: "sine.inOut" }}, {d0 + 0.25 + (i % 3) * 0.15:.2f});\n'
h += f'      tl.to("#glow", {{ opacity: 1, scale: 1.08, duration: 0.8, ease: "power2.out" }}, {LIGHTS_T:.2f});\n'
for i in range(len(BALLS)):
    h += f'      tl.fromTo("#ba{i} .b", {{ scale: 1 }}, {{ scale: 1.12, duration: 0.18, yoyo: true, repeat: 1, ease: "sine.inOut", immediateRender: false }}, {LIGHTS_T + 0.08 * i:.2f});\n'
# estrella
h += head('h4', STAR_T, ENDC_T)
h += f'''      tl.to("#star", {{ opacity: 1, duration: 0.01 }}, {STAR_T:.2f});
      tl.from("#star", {{ y: -500, rotation: -200, scale: 0.4, duration: 0.6, ease: "power3.in" }}, {STAR_T - 0.25:.2f});
      tl.fromTo("#star", {{ scale: 1.25 }}, {{ scale: 1, duration: 0.6, ease: "elastic.out(1, 0.4)", immediateRender: false }}, {STAR_T + 0.35:.2f});
      tl.fromTo("#ring", {{ opacity: 0.9, scale: 0.5 }}, {{ opacity: 0, scale: 1.8, duration: 0.9, ease: "power2.out", immediateRender: false }}, {STAR_T + 0.35:.2f});
      tl.fromTo("#ring", {{ opacity: 0.6, scale: 0.6 }}, {{ opacity: 0, scale: 1.6, duration: 0.9, ease: "power2.out", immediateRender: false }}, {STAR_T + 1.3:.2f});
      tl.fromTo("#root", {{ x: 0 }}, {{ x: 10, duration: 0.05, yoyo: true, repeat: 3, ease: "none", immediateRender: false }}, {STAR_T + 0.35:.2f});
      tl.to("#star", {{ opacity: 0, duration: 0.4 }}, {ENDC_T:.2f});
      tl.to("#endbg", {{ opacity: 1, duration: 0.5 }}, {ENDC_T:.2f});
      tl.to("#end", {{ opacity: 1, duration: 0.01 }}, {ENDC_T + 0.15:.2f});
      tl.from("#end .logo", {{ scale: 0, rotation: -90, duration: 0.5, ease: "back.out(2)" }}, {ENDC_T + 0.15:.2f});
      tl.from("#end .f", {{ y: 50, opacity: 0, duration: 0.5, ease: "power3.out" }}, {ENDC_T + 0.35:.2f});
      tl.from("#end .t", {{ y: 30, opacity: 0, duration: 0.4, ease: "power3.out" }}, {ENDC_T + 0.6:.2f});
      tl.from("#end .l", {{ y: 30, opacity: 0, duration: 0.4, ease: "power3.out" }}, {ENDC_T + 0.85:.2f});
      tl.from("#end .pill", {{ scale: 0.6, opacity: 0, duration: 0.45, ease: "back.out(2.5)" }}, {ENDC_T + 1.15:.2f});
      tl.to("#end .pill", {{ scale: 1.05, duration: 0.35, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {ENDC_T + 1.7:.2f});
      tl.set("#root", {{ x: 0 }}, {END - 0.05:.2f});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open('index.html', 'w').write(h)
print('lights', LIGHTS_T, 'star', STAR_T, 'end', ENDC_T)
