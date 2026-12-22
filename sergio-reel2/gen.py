import json
R = '/home/user/Joaquinmggia/sergio-reel2'
C = json.load(open(f'{R}/assets/cuts.json'))
LAST = C[-1]
END = round(LAST + 3.0, 3)
w = json.load(open(f'{R}/assets/voz.json'))
w = w if isinstance(w, list) else w['words']

FIX = {'dejar': 'dejarte', 'tu@2.48': 'un', 'kaiser.': 'C.A.I.C.E.N.', 'instagram': 'Instagram', 'instagram,': 'Instagram,',
       'varillas.': 'Varillas.', 'las@61.38': 'Las', 'reels,': 'reels,'}
HI = {'agradecimiento,', 'Instagram', 'vender,', 'ebook', 'profesionalizar', 'reels,', 'comentario,', 'charla',
      'ebook.', 'contenido', '208', 'páginas', 'desafío', 'C.A.I.C.E.N.', 'orgulloso', 'logrado,', 'navidad', '2027', 'progreso', 'Varillas.'}
W = []
for x in w:
    t = x['text']; k = f"{t}@{x['start']:.2f}"
    t = FIX.get(k, FIX.get(t, t))
    W.append([t, x['start'], x['end']])
# group into short lines
G, cur = [], []
for x in W:
    if cur and (len(cur) >= 4 or sum(len(y[0]) + 1 for y in cur) + len(x[0]) > 20 or x[1] - cur[-1][2] > 0.45
                or cur[-1][0][-1] in '.,?!' or any(abs(x[1] - c) < 0.02 for c in C)):
        G.append(cur); cur = []
    cur.append(x)
G.append(cur)
caps = []
for k, g in enumerate(G):
    s = g[0][1] - 0.05
    e = G[k + 1][0][1] - 0.05 if k + 1 < len(G) else g[-1][2] + 0.5
    e = min(e, g[-1][2] + 0.8, LAST - 0.05)
    caps.append((s, e, g))

# top chips: (start, end, kicker, text)
CHIPS = [(C[1] + 0.1, C[2] - 0.2, 'OCTUBRE', 'Empecé este Instagram'),
         (C[2] + 0.05, C[4] - 0.2, 'DICIEMBRE', 'Mi primer ebook'),
         (C[4] + 0.05, C[6] - 0.2, 'GRACIAS', 'A vos, que estuviste'),
         (C[6] + 0.05, C[7] - 0.2, '2027', 'Seguimos con todo')]
BOOK = (C[7] + 0.1, C[8] - 0.2)

css = '''
:root { --nar: #f07a2b; --crema: #f6ecdc; --azul: #14213d; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: var(--azul); }
#root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--azul); font-family: "Montserrat", sans-serif; }
#vw { position: absolute; inset: 0; overflow: hidden; z-index: 1; }
#vw video { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
#grad { position: absolute; inset: 0; z-index: 2; background: linear-gradient(180deg, rgba(20,33,61,.35) 0%, rgba(0,0,0,0) 16%, rgba(0,0,0,0) 55%, rgba(0,0,0,.45) 100%); }
#warm { position: absolute; inset: 0; z-index: 3; background: rgba(240,122,43,.06); mix-blend-mode: soft-light; }
.cap { position: absolute; left: 70px; width: 940px; top: 1180px; z-index: 30; text-align: center; opacity: 0;
  font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 64px; line-height: 1.12; color: #fff;
  text-shadow: 0 4px 0 rgba(0,0,0,.5), 0 10px 30px rgba(0,0,0,.55); }
.cap .w { display: inline-block; margin: 0 .13em; }
.cap .w.on { font-family: "Poppins", sans-serif; font-weight: 800; color: #ffb27a; }
#name { position: absolute; left: 70px; top: 170px; z-index: 31; opacity: 0; }
#name .k { display: inline-block; font-family: "Poppins", sans-serif; font-weight: 700; font-size: 30px; letter-spacing: .16em; color: #fff; background: var(--nar); padding: 10px 24px 8px; border-radius: 999px; }
#name .n { font-family: "Poppins", sans-serif; font-weight: 800; font-size: 66px; color: #fff; margin-top: 16px; text-shadow: 0 6px 26px rgba(0,0,0,.55); }
.chip { position: absolute; left: 70px; top: 170px; z-index: 31; opacity: 0; background: var(--crema); border-left: 12px solid var(--nar); border-radius: 18px; padding: 18px 30px 16px; box-shadow: 0 12px 34px rgba(0,0,0,.28); }
.chip .k { font-family: "Poppins", sans-serif; font-weight: 800; font-size: 30px; letter-spacing: .14em; color: var(--nar); }
.chip .t { font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 44px; color: var(--azul); margin-top: 4px; }
#book { position: absolute; left: 70px; top: 150px; z-index: 31; opacity: 0; display: flex; gap: 26px; align-items: center; background: var(--crema); border-radius: 22px; padding: 22px 30px 22px 22px; box-shadow: 0 14px 40px rgba(0,0,0,.3); }
#book .cov { width: 110px; height: 150px; border-radius: 6px 12px 12px 6px; background: linear-gradient(135deg, var(--azul), #26375f); border-left: 10px solid var(--nar); display: flex; align-items: center; justify-content: center; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 18px; color: #fff; text-align: center; line-height: 1.15; letter-spacing: .04em; }
#book .k { font-family: "Poppins", sans-serif; font-weight: 800; font-size: 28px; letter-spacing: .14em; color: var(--nar); }
#book .t { font-family: "Poppins", sans-serif; font-weight: 800; font-size: 50px; color: var(--azul); line-height: 1.05; margin-top: 4px; }
#book .d { font-family: "Montserrat", sans-serif; font-weight: 700; font-size: 30px; color: #3a4560; margin-top: 8px; }
#endbg { position: absolute; inset: 0; z-index: 35; background: rgba(20,33,61,.86); opacity: 0; }
#end { position: absolute; left: 70px; width: 940px; top: 720px; z-index: 36; text-align: center; opacity: 0; }
#end .t1 { font-family: "Poppins", sans-serif; font-weight: 800; font-size: 100px; line-height: 1.02; color: #fff; }
#end .t1 b { color: var(--nar); font-weight: 800; }
#end .bar { width: 130px; height: 10px; background: var(--nar); border-radius: 6px; margin: 36px auto 30px; }
#end .t2 { font-family: "Montserrat", sans-serif; font-weight: 700; font-size: 44px; color: var(--crema); }
#end .t3 { font-family: "Poppins", sans-serif; font-weight: 700; font-size: 38px; letter-spacing: .08em; color: #fff; margin-top: 44px; opacity: .9; }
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
      <div id="grad"></div><div id="warm"></div>
      <div id="name"><div class="k">CIERRE DE AÑO</div><div class="n">Sergio D. Villalba</div></div>
'''
for k, (a, b, kk, t) in enumerate(CHIPS):
    h += f'      <div class="chip" id="ch{k}"><div class="k">{kk}</div><div class="t">{t}</div></div>\n'
h += '      <div id="book"><div class="cov">MÉTODO<br>C.A.I.C.E.N.</div><div><div class="k">EBOOK</div><div class="t">208 páginas</div><div class="d">Ejercicios prácticos<br>+ desafío final</div></div></div>\n'
for k, (s, e, g) in enumerate(caps):
    sp = ''.join(f'<span class="w{" on" if x[0] in HI else ""}">{x[0].upper()}</span>' for x in g)
    h += f'      <div class="cap" id="c{k}">{sp}</div>\n'
h += '''      <div id="endbg"></div>
      <div id="end"><div class="t1">Gracias por<br><b>este año</b></div><div class="bar"></div><div class="t2">Feliz Navidad y feliz 2027</div><div class="t3">SERGIO D. VILLALBA</div></div>
'''
A = [('voz', 'assets/voz.mp3', 0, LAST, 1), ('music', 'assets/music/musica.mp3', 0, END, 0.30)]
sfx = [(0.25, 'whoosh-short', 0.3)]
for a, b, *_ in CHIPS: sfx.append((a, 'pop', 0.25))
sfx.append((BOOK[0], 'whoosh-short', 0.35))
sfx.append((LAST - 0.1, 'sparkle', 0.4))
dur = {'whoosh-short': 0.57, 'pop': 0.7, 'sparkle': 1.8}
for k, (t, n, v) in enumerate(sfx): A.append((f'x{k}', f'assets/sfx/{n}.mp3', t, dur[n], v))
for k, (i, src, s, d, v) in enumerate(A):
    h += f'      <audio id="{i}" src="{src}" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{10+k}" data-volume="{v}"></audio>\n'

j = ['const tl = gsap.timeline({ paused: true });']
for k in range(len(C) - 1):
    a, b = C[k], C[k + 1]
    z0, z1 = (1.0, 1.04) if k % 2 == 0 else (1.04, 1.0)
    j.append(f'tl.fromTo("#v", {{ scale: {z0} }}, {{ scale: {z1}, duration: {b-a:.3f}, ease: "none", immediateRender: false }}, {a:.3f});')
j.append(f'tl.fromTo("#v", {{ scale: 1.0 }}, {{ scale: 1.05, duration: 3.0, ease: "none", immediateRender: false }}, {LAST:.3f});')
j.append('tl.set("#name", { opacity: 1 }, 0.25);')
j.append('tl.from("#name .k", { y: 20, opacity: 0, duration: 0.35, ease: "power3.out" }, 0.25);')
j.append('tl.from("#name .n", { x: -50, opacity: 0, duration: 0.45, ease: "power3.out" }, 0.4);')
j.append(f'tl.to("#name", {{ opacity: 0, y: -16, duration: 0.3 }}, {C[1]-0.35:.2f});')
for k, (a, b, *_) in enumerate(CHIPS):
    j.append(f'tl.fromTo("#ch{k}", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "power3.out", immediateRender: false }}, {a:.2f});')
    j.append(f'tl.to("#ch{k}", {{ opacity: 0, x: -20, duration: 0.3, ease: "power2.in" }}, {b:.2f});')
a, b = BOOK
j.append(f'tl.fromTo("#book", {{ opacity: 0, y: -30, scale: 0.92 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.8)", immediateRender: false }}, {a:.2f});')
j.append(f'tl.from("#book .cov", {{ rotationY: -70, transformOrigin: "left center", duration: 0.5, ease: "power3.out" }}, {a+0.1:.2f});')
j.append(f'tl.to("#book", {{ opacity: 0, y: -20, duration: 0.3 }}, {b:.2f});')
for k, (s, e, g) in enumerate(caps):
    j.append(f'tl.fromTo("#c{k}", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.14, ease: "power2.out", immediateRender: false }}, {s:.2f});')
    j.append(f'tl.set("#c{k}", {{ opacity: 0 }}, {e:.2f});')
L = LAST - 0.1
j.append(f'tl.to("#endbg", {{ opacity: 1, duration: 0.5 }}, {L:.2f});')
j.append(f'tl.set("#end", {{ opacity: 1 }}, {L+0.15:.2f});')
j.append(f'tl.from("#end .t1", {{ y: 50, opacity: 0, duration: 0.5, ease: "power3.out" }}, {L+0.15:.2f});')
j.append(f'tl.from("#end .bar", {{ scaleX: 0, duration: 0.4, ease: "power3.out" }}, {L+0.5:.2f});')
j.append(f'tl.from("#end .t2", {{ y: 24, opacity: 0, duration: 0.4, ease: "power3.out" }}, {L+0.65:.2f});')
j.append(f'tl.from("#end .t3", {{ y: 20, opacity: 0, duration: 0.4, ease: "power3.out" }}, {L+0.9:.2f});')
j.append('window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl;')
h += '    </div>\n    <script>\n      ' + '\n      '.join(j) + '\n    </script>\n  </body>\n</html>\n'
open(f'{R}/index.html', 'w').write(h)
print(len(caps), 'captions; end', END)
