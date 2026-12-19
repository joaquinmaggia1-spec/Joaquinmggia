import json, random
R = '/home/user/Joaquinmggia/fernando-navidad'
S = json.load(open(f'{R}/segmentos.json'))
C = json.load(open(f'{R}/assets/cuts.json'))
END = round(C[-1] + 3.5, 3)

def T(i, src):  # source time in segment i -> timeline time
    return C[i] + (src - S[i][1])

# captions: (segment, src start, src end, text, words to highlight)
CAP = [
    (0, 2.05, 3.45, 'CHE CHAT…', []),
    (0, 3.45, 5.90, 'ESTAS 20 RECETAS HIPERPROTEICAS', ['HIPERPROTEICAS']),
    (0, 5.90, 7.15, 'PARA LA NOCHE NAVIDEÑA', ['NAVIDEÑA']),
    (1, 8.70, 10.20, 'SON LAS MISMAS', ['MISMAS']),
    (1, 10.20, 12.75, 'QUE ESTÁN SIEMPRE EN INSTAGRAM', ['INSTAGRAM']),
    (1, 13.70, 14.25, '¿NO TE PARECE, JOAQUÍN?', ['JOAQUÍN?']),
    (2, 14.25, 15.15, '¿NO TE PARECE, JOAQUÍN?', ['JOAQUÍN?']),
    (2, 15.20, 16.10, 'SÍ, SÍ.', []),
    (2, 16.15, 18.20, 'HAY QUE HACER 3 IDEAS', ['3', 'IDEAS']),
    (2, 18.20, 19.95, 'SENCILLAS, FÁCILES Y RÁPIDAS', ['RÁPIDAS']),
    (2, 19.95, 21.30, 'PARA CAMBIAR EL MENÚ NAVIDEÑO', ['MENÚ', 'NAVIDEÑO']),
    (2, 21.35, 21.85, '¡VAMOS!', ['¡VAMOS!']),
    (17, 4.30, 5.80, '¡TODO UN ÉXITO!', ['ÉXITO!']),
    (18, 6.55, 8.00, 'A ESTO LE PODÉS AGREGAR', []),
    (18, 8.00, 9.45, 'LA CARNE QUE QUIERAS', ['CARNE']),
    (18, 9.50, 11.20, 'POLLO, CERDO,', []),
    (18, 11.20, 12.65, 'LENGUA O PECETO', ['PECETO']),
    (34, 5.95, 6.40, 'DISCULPEN.', []),
    (34, 6.40, 7.80, 'GENTE, BUENO,', []),
    (34, 7.80, 8.90, 'GRACIAS POR ACOMPAÑARNOS', ['GRACIAS']),
    (34, 8.90, 9.65, 'TODOS ESTOS MESES', ['MESES']),
    (34, 9.65, 11.60, 'QUE ESTUVIMOS HACIENDO CONTENIDO', ['CONTENIDO']),
    (34, 11.66, 13.97, 'QUE HICIMOS LAS ENTREVISTAS', ['ENTREVISTAS']),
    (34, 13.97, 16.56, 'QUE TAMBIÉN COCINAMOS UN MONTÓN', ['MONTÓN']),
    (34, 16.56, 18.00, 'ASÍ QUE FELIZ NAVIDAD,', ['NAVIDAD,']),
    (34, 18.00, 19.20, 'FELIZ AÑO NUEVO', ['AÑO', 'NUEVO']),
    (34, 19.20, 20.50, 'PÁSENLA TODOS', []),
    (34, 20.50, 23.15, 'QUE ARRANQUEN UN 2027 CON TODO', ['2027']),
    (34, 23.15, 24.00, 'NOS VEMOS, GENTE', []),
    (34, 24.00, 25.00, '¡CHAU, CHAU!', ['¡CHAU,', 'CHAU!']),
]
# recipe title cards: (segment, n, line1, line2, hold seconds)
IDEAS = [(3, 'IDEA 1', 'PIONONO', 'HIPERPROTEICO', 3.4),
         (11, 'IDEA 2', 'SALSA VITEL TONÉ', 'SALUDABLE', 3.4),
         (19, 'IDEA 3', 'RELLENO', 'PARA TODO', 3.7)]
# step chips over the B-roll: (segment, text)
STEPS = [(4, 'BATÍ LAS CLARAS'), (5, 'SUMÁ LAS YEMAS'), (6, 'MEZCLÁ'), (7, 'UNÍ CON ENVOLVENTES'),
         (8, 'A LA PLACA'), (10, 'AL HORNO'),
         (12, 'TODO AL VASO'), (14, 'UN TOQUE DE MOSTAZA'), (15, 'Y A MIXEAR'), (16, '¡SALSA LISTA!'),
         (20, 'ARMÁ LA BASE'), (22, 'SUMÁ PALTA'), (23, '+ SALSA'), (24, 'VACIÁ EL TOMATE'),
         (25, 'RELLENÁ'), (26, '¡TOMATE RELLENO LISTO!'),
         (28, 'UNTÁ'), (29, 'JAMÓN Y QUESO'), (30, 'QUESO RALLADO'), (31, 'ZANAHORIA Y MORRÓN'),
         (32, 'ENROLLÁ'), (33, '¡PIONONO LISTO!'), (0, None)]
STEPS = [s for s in STEPS if s[1]]
BIG = [(10, 'MIENTRAS SE HORNEA…'), (27, 'VOLVEMOS AL PIONONO')]  # shown at start of segment (before index shown? see below)

caps = []
for i, a, b, txt, hi in CAP:
    s, e = T(i, a), T(i, b)
    words = ''.join(f'<span class="w{" on" if w in hi else ""}">{w}</span>' for w in txt.split())
    caps.append((s, e, words))
# merge the split "¿no te parece?" across the cut
m = []
for c in caps:
    if m and m[-1][2] == c[2] and abs(m[-1][1] - c[0]) < 0.05:
        m[-1] = (m[-1][0], c[1], c[2])
    else:
        m.append(c)
caps = m

css = '''
:root { --lima: #c8f53c; --tinta: #0f1210; --rojo: #d7263d; --oro: #f6c453; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: var(--tinta); }
#root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--tinta); font-family: "Montserrat", sans-serif; }
#vw { position: absolute; inset: 0; overflow: hidden; z-index: 1; }
#vw video { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
#grad { position: absolute; inset: 0; z-index: 2; pointer-events: none;
  background: linear-gradient(180deg, rgba(0,0,0,.30) 0%, rgba(0,0,0,0) 14%, rgba(0,0,0,0) 55%, rgba(0,0,0,.55) 100%); }
#flash { position: absolute; inset: 0; background: #fff; opacity: 0; z-index: 40; }
.cap { position: absolute; left: 70px; width: 940px; top: 1080px; z-index: 30; text-align: center; opacity: 0;
  font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 66px; line-height: 1.12; color: #fff;
  letter-spacing: -.01em; text-shadow: 0 4px 0 rgba(0,0,0,.55), 0 10px 30px rgba(0,0,0,.55); }
.cap .w { display: inline-block; margin: 0 .13em; }
.cap .w.on { font-family: "Poppins", sans-serif; font-weight: 900; color: var(--lima); }
#hook { position: absolute; left: 70px; width: 940px; top: 100px; z-index: 31; text-align: center; opacity: 0; }
#hook .k { display: inline-block; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 34px; letter-spacing: .12em; color: #fff; background: var(--rojo); padding: 12px 28px 10px; border-radius: 999px; }
#hook .t { font-family: "Poppins", sans-serif; font-weight: 900; font-size: 88px; line-height: .98; color: #fff; margin-top: 22px; text-shadow: 0 8px 34px rgba(0,0,0,.6); }
#hook .t b { color: var(--lima); }
#name { position: absolute; left: 575px; top: 560px; width: 470px; z-index: 31; opacity: 0; transform-origin: 45% 100%; }
#name .bub { position: relative; background: #fff; border-radius: 34px; padding: 30px 34px 28px; box-shadow: 0 14px 40px rgba(0,0,0,.35); }
#name .bub:after { content: ""; position: absolute; left: 190px; bottom: -46px; border-left: 26px solid transparent; border-right: 26px solid transparent; border-top: 50px solid #fff; transform: skewX(-14deg); }
#name .dots { position: absolute; left: 34px; top: 40px; display: flex; gap: 12px; }
#name .dots i { width: 18px; height: 18px; border-radius: 50%; background: #9aa09c; display: block; }
#name .n { font-family: "Poppins", sans-serif; font-weight: 800; font-size: 46px; color: var(--tinta); line-height: 1.05; }
#name .bar { width: 90px; height: 8px; background: var(--rojo); border-radius: 6px; margin: 14px 0 12px; }
#name .d { font-family: "Montserrat", sans-serif; font-weight: 700; font-size: 34px; color: #2a2f2b; line-height: 1.15; }
.idea { position: absolute; left: 70px; width: 940px; top: 1000px; z-index: 31; text-align: center; opacity: 0; }
.idea .k { display: inline-block; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 40px; letter-spacing: .14em; color: #fff; background: var(--rojo); padding: 12px 34px 10px; border-radius: 999px; box-shadow: 0 8px 26px rgba(0,0,0,.35); }
.idea .l1 { font-family: "Poppins", sans-serif; font-weight: 900; font-size: 80px; line-height: 1; color: #fff; margin-top: 22px; text-shadow: 0 8px 30px rgba(0,0,0,.65); }
.idea .l2 { font-family: "Poppins", sans-serif; font-weight: 900; font-size: 80px; line-height: 1; color: var(--lima); text-shadow: 0 8px 30px rgba(0,0,0,.65); }
.step { position: absolute; left: 0; width: 1080px; top: 1250px; z-index: 31; text-align: center; opacity: 0; }
.step span { display: inline-block; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 50px; letter-spacing: .03em; color: var(--tinta); background: var(--lima); padding: 16px 40px 13px; border-radius: 999px; box-shadow: 0 8px 26px rgba(0,0,0,.35); }
.big { position: absolute; left: 70px; width: 940px; top: 1060px; z-index: 32; text-align: center; opacity: 0;
  font-family: "Poppins", sans-serif; font-weight: 900; font-size: 80px; line-height: 1.02; color: #fff; text-shadow: 0 8px 30px rgba(0,0,0,.7); }
.big i { font-style: normal; color: var(--oro); }
#snow { position: absolute; inset: 0; z-index: 20; pointer-events: none; opacity: 0; }
.fl { position: absolute; top: -40px; border-radius: 50%; background: #fff; }
#endbg { position: absolute; inset: 0; z-index: 35; background: rgba(10,12,10,.80); opacity: 0; }
#end { position: absolute; left: 70px; width: 940px; top: 700px; z-index: 36; text-align: center; opacity: 0; }
#end .k { font-family: "Poppins", sans-serif; font-weight: 700; font-size: 36px; letter-spacing: .16em; color: var(--lima); }
#end .t1 { font-family: "Poppins", sans-serif; font-weight: 900; font-size: 104px; line-height: 1; color: #fff; margin-top: 34px; }
#end .t2 { font-family: "Poppins", sans-serif; font-weight: 900; font-size: 104px; line-height: 1.05; color: var(--oro); }
#end .bar { width: 130px; height: 10px; background: var(--lima); border-radius: 6px; margin: 34px auto 30px; }
#end .t3 { font-family: "Montserrat", sans-serif; font-weight: 700; font-size: 52px; color: #fff; letter-spacing: .01em; }
'''

h = f'''<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>{css}    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END:.3f}" data-width="1080" data-height="1920">
      <div id="vw"><video id="v" class="clip" src="assets/edit_full.mp4" data-start="0" data-duration="{END:.3f}" data-track-index="0" muted playsinline></video></div>
      <div id="grad"></div>
      <div id="snow">
'''
random.seed(7)
FL = []
for k in range(46):
    x = random.uniform(0, 1080); sz = random.uniform(6, 16); FL.append((x, sz, random.uniform(0, 4), random.uniform(3.5, 6.5), random.uniform(-60, 60)))
    h += f'        <div class="fl" id="f{k}" style="left:{x:.0f}px;width:{sz:.0f}px;height:{sz:.0f}px;opacity:{random.uniform(.5,.95):.2f}"></div>\n'
h += '      </div>\n'
h += '      <div id="hook"><div class="k">ESPECIAL NAVIDAD</div><div class="t">3 RECETAS<br><b>PROTEICAS</b></div></div>\n'
h += '      <div id="name"><div class="bub"><div class="dots"><i></i><i></i><i></i></div><div class="txt"><div class="n">Lic. Fernando Cardozo</div><div class="bar"></div><div class="d">Tu nutricionista de confianza</div></div></div></div>\n'
for k, (i, n, l1, l2, hold) in enumerate(IDEAS):
    h += f'      <div class="idea" id="idea{k}"><div class="k">{n}</div><div class="l1">{l1}</div><div class="l2">{l2}</div></div>\n'
for k, (i, txt) in enumerate(STEPS):
    h += f'      <div class="step" id="st{k}"><span>{txt}</span></div>\n'
for k, (i, txt) in enumerate(BIG):
    h += f'      <div class="big" id="big{k}">{txt.replace("…", "<i>…</i>")}</div>\n'
for k, (s, e, w) in enumerate(caps):
    h += f'      <div class="cap" id="c{k}">{w}</div>\n'
h += '''      <div id="endbg"></div>
      <div id="end"><div class="k">FELIZ NAVIDAD Y FELIZ 2027</div><div class="t1">Lic. Fernando</div><div class="t2">Cardozo</div><div class="bar"></div><div class="t3">Tu nutricionista de confianza</div></div>
      <div id="flash"></div>
'''
ts = 0.6
# --- audio
A = [('voz', 'assets/voz.mp3', 0, C[-1], 1), ('music', 'assets/music/musica.mp3', 0, END, 0.26)]
sfx = [(0.0, 'campanas', 0.35)]
for i, *_ in IDEAS: sfx.append((C[i] + 0.05, 'whoosh', 0.45)); sfx.append((C[i] + 0.35, 'pop', 0.4))
for i, txt in STEPS: sfx.append((C[i] + 0.05, 'sparkle' if '¡' in txt else 'pop', 0.4 if '¡' in txt else 0.22))
for i, _ in BIG: sfx.append((C[i] + 0.05, 'whoosh-short', 0.45))
sfx.append((ts, 'pop', 0.45)); sfx.append((ts + 1.0, 'click-soft', 0.5))       # name
sfx.append((T(34, 17.0), 'sparkle', 0.45))          # feliz navidad
sfx.append((END - 2.6, 'campanas', 0.4))
dur = {'impact-bass-1': 1.5, 'whoosh-short': 0.6, 'pop': 0.4, 'whoosh': 0.57, 'sparkle': 1.2, 'campanas': 2.5, 'click-soft': 0.36}
for k, (t, n, v) in enumerate(sfx):
    A.append((f'x{k}', f'assets/sfx/{n}.mp3', max(t, 0), min(dur[n], END - max(t, 0)), v))
for k, (id_, src, s, d, v) in enumerate(A):
    h += f'      <audio id="{id_}" src="{src}" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{10+k}" data-volume="{v}"></audio>\n'

j = ['const tl = gsap.timeline({ paused: true });']
# gentle push on each shot
for k in range(len(C) - 1):
    a, b = C[k], C[k + 1]
    z0, z1 = (1.0, 1.05) if k % 2 == 0 else (1.05, 1.0)
    j.append(f'tl.fromTo("#v", {{ scale: {z0} }}, {{ scale: {z1}, duration: {b-a:.3f}, ease: "none", immediateRender: false }}, {a:.3f});')
# hook over the desk shot (bottom, below the head)
j.append('tl.set("#hook", { opacity: 1 }, 0.1);')
j.append('tl.from("#hook .k", { y: 30, opacity: 0, duration: 0.3, ease: "power3.out" }, 0.1);')
j.append('tl.from("#hook .t", { y: 60, opacity: 0, scale: 0.9, duration: 0.4, ease: "back.out(2)" }, 0.25);')
j.append(f'tl.to("#hook", {{ opacity: 0, y: -20, duration: 0.25 }}, 3.40);')
# chat bubble from the laptop, answering Fer
ts = 0.6
j.append(f'tl.fromTo("#name", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.2)", immediateRender: false }}, {ts:.2f});')
j.append(f'tl.set("#name .txt", {{ opacity: 0 }}, 0);')
for d in range(3):
    j.append(f'tl.fromTo("#name .dots i:nth-child({d+1})", {{ y: 0 }}, {{ y: -10, duration: 0.15, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }}, {ts+0.3+d*0.08:.2f});')
j.append(f'tl.set("#name .dots", {{ opacity: 0 }}, {ts+1.0:.2f});')
j.append(f'tl.fromTo("#name .txt", {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power2.out", immediateRender: false }}, {ts+1.0:.2f});')
j.append(f'tl.from("#name .bar", {{ scaleX: 0, transformOrigin: "left center", duration: 0.3, ease: "power3.out" }}, {ts+1.15:.2f});')
j.append(f'tl.to("#name", {{ opacity: 0, scale: 0.6, duration: 0.25, ease: "power2.in" }}, {C[1]-0.3:.2f});')
# idea cards
for k, (i, n, l1, l2, hold) in enumerate(IDEAS):
    t = C[i] + 0.05
    j.append(f'tl.set("#flash", {{ opacity: 0.5 }}, {t:.2f}); tl.to("#flash", {{ opacity: 0, duration: 0.25 }}, {t+0.02:.2f});')
    j.append(f'tl.to("#idea{k}", {{ opacity: 1, duration: 0.01 }}, {t:.2f});')
    j.append(f'tl.fromTo("#idea{k} .k", {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(2.5)", immediateRender: false }}, {t:.2f});')
    j.append(f'tl.from("#idea{k} .l1", {{ y: 50, opacity: 0, duration: 0.35, ease: "power3.out" }}, {t+0.18:.2f});')
    j.append(f'tl.from("#idea{k} .l2", {{ y: 50, opacity: 0, duration: 0.35, ease: "power3.out" }}, {t+0.32:.2f});')
    j.append(f'tl.to("#idea{k}", {{ opacity: 0, y: -24, duration: 0.25 }}, {t+hold:.2f});')
# step chips (hold for the shot, max 1.6s)
for k, (i, txt) in enumerate(STEPS):
    a, b = C[i], C[i + 1]
    j.append(f'tl.fromTo("#st{k}", {{ opacity: 0, y: 26, scale: 0.85 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.22, ease: "back.out(2.2)", immediateRender: false }}, {a+0.03:.2f});')
    j.append(f'tl.set("#st{k}", {{ opacity: 0 }}, {min(b, a+(3.0 if '¡' in txt else 1.8))-0.04:.2f});')
# bridge lines, shown over their own segment
for k, (i, txt) in enumerate(BIG):
    a = C[i] + 0.05
    j.append(f'tl.fromTo("#big{k}", {{ opacity: 0, scale: 0.8 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }}, {a:.2f});')
    j.append(f'tl.set("#big{k}", {{ opacity: 0 }}, {C[i+1]-0.05:.2f});')
# captions
for k, (s, e, w) in enumerate(caps):
    j.append(f'tl.fromTo("#c{k}", {{ opacity: 0, y: 18, scale: 0.95 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.12, ease: "power2.out", immediateRender: false }}, {s:.2f});')
    j.append(f'tl.set("#c{k}", {{ opacity: 0 }}, {e:.2f});')
# snow in the outro
s0 = C[34]
j.append(f'tl.to("#snow", {{ opacity: 1, duration: 0.8 }}, {s0:.2f});')
for k, (x, sz, d0, sp, dx) in enumerate(FL):
    t = s0 + d0
    while t < END:
        j.append(f'tl.fromTo("#f{k}", {{ y: 0, x: 0 }}, {{ y: 2000, x: {dx:.0f}, duration: {sp:.2f}, ease: "none", immediateRender: false }}, {t-4:.2f});')
        t += sp + 0.03
# end card over "chau chau"
L = C[-1] - 0.5
j.append(f'tl.to("#endbg", {{ opacity: 1, duration: 0.35 }}, {L:.2f});')
j.append(f'tl.to("#end", {{ opacity: 1, duration: 0.01 }}, {L+0.1:.2f});')
j.append(f'tl.from("#end .k", {{ y: 24, opacity: 0, duration: 0.3, ease: "power3.out" }}, {L+0.1:.2f});')
j.append(f'tl.from("#end .t1", {{ y: 40, opacity: 0, duration: 0.35, ease: "power3.out" }}, {L+0.2:.2f});')
j.append(f'tl.from("#end .t2", {{ scale: 0.6, opacity: 0, duration: 0.4, ease: "back.out(2.5)" }}, {L+0.35:.2f});')
j.append(f'tl.from("#end .t3", {{ y: 20, opacity: 0, duration: 0.3, ease: "power3.out" }}, {L+0.75:.2f});')
j.append(f'tl.from("#end .bar", {{ scaleX: 0, duration: 0.35, ease: "power3.out" }}, {L+0.6:.2f});')
j.append('window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl;')
h += '    </div>\n    <script>\n      ' + '\n      '.join(j) + '\n    </script>\n  </body>\n</html>\n'
open(f'{R}/index.html', 'w').write(h)
print(len(caps), 'captions; end', END, 'endcard at', round(L, 2))
