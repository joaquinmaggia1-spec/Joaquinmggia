import json
R = '/home/user/Joaquinmggia/cavagnero-2027'
C = json.load(open(f'{R}/assets/cuts.json'))
LAST = C[-1]
END = round(LAST + 3.2, 3)
w = json.load(open(f'{R}/assets/voz.json'))
w = w if isinstance(w, list) else w['words']

FIX = {'Mira': 'Mirá', 'Purquía': 'Turquía', 'Dubai.¿Y': 'Dubái. ¿Y', 'Escribidnos': 'Escribinos', 'viajes?': 'viajes?', 'Ydespués,¿qué': '¿Y después qué', 'Safari': 'safari', 'Pedimos': 'Pedí', 'escribidnos': 'escribinos',
       'whatsapp': 'WhatsApp', 'organizad': 'organizá'}
HI = {'completo.', 'Turquía', '2027', 'viajes?', 'destinos', 'acompañados.', 'Disney', 'familia,', 'Corea', 'Japón', 'tres', 'increíbles.', 'Costa', 'Rica,', 'Colombia', 'grupal', 'Turquía',
      'Dubái.', 'sigue?', 'safari', 'Sudáfrica,', 'Europa', 'sudeste', 'asiático', 'India.', 'calendario', 'completo,',
      'WhatsApp', '2027', 'acompañados.'}
W = []
for x in w:
    t = FIX.get(x['text'], x['text'])
    for k, part in enumerate(t.split(' ')):
        W.append([part, x['start'] + k * 0.25, x['end']])
G, cur = [], []
for x in W:
    if cur and (len(cur) >= 3 or sum(len(y[0]) + 1 for y in cur) + len(x[0]) > 18 or x[1] - cur[-1][2] > 0.45
                or cur[-1][0][-1] in '.,?!' or any(abs(x[1] - c) < 0.15 for c in C[1:-1])):
        G.append(cur); cur = []
    cur.append(x)
G.append(cur)
caps = []
for k, g in enumerate(G):
    s = g[0][1] - 0.06
    e = G[k + 1][0][1] - 0.06 if k + 1 < len(G) else g[-1][2] + 0.4
    e = min(e, g[-1][2] + 0.7, LAST - 0.05)
    caps.append((s, e, g))

# postcards: id, start, end, month, name, flag
O = C[1]
P0 = [('disney', 1.70, 4.28, 'ENERO', 'Disney en familia', '🏰'),
     ('corea', 4.28, 6.45, 'MARZO', 'Corea', '🇰🇷'),
     ('japon', 6.45, 7.65, 'MARZO', 'Japón', '🇯🇵'),
     ('costarica', 10.80, 11.80, 'MAYO', 'Costa Rica', '🇨🇷'),
     ('colombia', 11.80, 12.62, 'MAYO', 'Colombia', '🇨🇴'),
     ('turquia', 12.62, 14.95, 'MAYO', 'Turquía', '🇹🇷'),
     ('dubai', 14.95, 16.12, 'MAYO', 'Dubái', '🇦🇪'),
     ('sudafrica', 17.55, 21.72, 'JULIO', 'Safari en Sudáfrica', '🇿🇦'),
     ('europa', 21.72, 23.95, 'TODO EL AÑO', 'Europa', '🇪🇺'),
     ('sudeste', 24.55, 27.30, 'SALIDAS', 'Sudeste Asiático', '🌏'),
     ('india', 27.30, 28.55, 'SALIDAS', 'India', '🇮🇳')]
P = [(i, a + O, b + O, m, n, f) for (i, a, b, m, n, f) in P0]
GRUPAL = (12.75 + O, 16.12 + O)
MAYO = (7.70 + O, 10.75 + O)
SECT = [(C[1], C[2] - 0.15, 'PRIMERA MITAD DEL AÑO'), (C[2] + 0.9, C[3] - 0.15, '¿Y DESPUÉS QUÉ SIGUE?')]
HOOK = (0.0, 3.7)
Q = (C[2] - 0.05, C[2] + 1.0)
CTA = C[3] + 0.35

css = '''
:root { --navy: #0b1026; --cel: #5ccbf5; --azul: #1b2fd6; --rosa: #ff4fa3; }
@font-face { font-family: "Cookie"; src: url("assets/fonts/cookie-latin-400-normal.woff2") format("woff2"); }
@font-face { font-family: "Noto Color Emoji"; src: url("assets/fonts/NotoColorEmoji.ttf") format("truetype"); }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: var(--navy); }
#root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--navy); font-family: "Montserrat", sans-serif; }
#vw { position: absolute; inset: 0; overflow: hidden; z-index: 1; }
#vw video { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
#grad { position: absolute; inset: 0; z-index: 2; background: linear-gradient(180deg, rgba(11,16,38,.45) 0%, rgba(11,16,38,0) 18%, rgba(11,16,38,0) 52%, rgba(11,16,38,.35) 100%); }
.cap { position: absolute; left: 60px; width: 960px; top: 975px; z-index: 30; text-align: center; opacity: 0;
  font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 58px; line-height: 1.1; color: #fff;
  text-shadow: 0 4px 0 rgba(11,16,38,.55), 0 10px 28px rgba(11,16,38,.6); }
.cap .w { display: inline-block; margin: 0 .12em; }
.cap .w.on { font-family: "Poppins", sans-serif; font-weight: 800; color: #fff; background: var(--azul); border-radius: 12px; padding: 2px 14px 0; text-shadow: none; box-shadow: 0 8px 22px rgba(11,16,38,.35); }
.sect { position: absolute; left: 0; width: 1080px; top: 150px; z-index: 31; text-align: center; opacity: 0; }
.sect span { display: inline-block; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 36px; letter-spacing: .1em; color: #fff; background: var(--azul); padding: 14px 34px 12px; border-radius: 999px; box-shadow: 0 10px 30px rgba(0,0,0,.25); }
#hook { position: absolute; left: 60px; width: 960px; top: 110px; z-index: 32; text-align: center; opacity: 0; }
#hook .a { font-family: "Poppins", sans-serif; font-weight: 800; font-size: 84px; line-height: 1.0; color: #fff; text-shadow: 0 8px 30px rgba(11,16,38,.6); }
#hook .a b, #q b, #cta .k b { color: #fff; background: var(--azul); border-radius: 16px; padding: 0 18px; text-shadow: none; box-decoration-break: clone; -webkit-box-decoration-break: clone; }
#hook .e { font-size: 70px; margin-top: 10px; }
#q { position: absolute; left: 60px; width: 960px; top: 120px; z-index: 32; text-align: center; opacity: 0; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 92px; line-height: 1.0; color: #fff; text-shadow: 0 8px 30px rgba(11,16,38,.6); }

.pc { position: absolute; left: 70px; top: 1090px; width: 940px; z-index: 20; opacity: 0; background: #fff; padding: 16px 16px 0; border-radius: 14px; box-shadow: 0 24px 60px rgba(0,0,0,.4); }
.pc video { display: block; width: 908px; height: 500px; object-fit: cover; border-radius: 6px; }
.pc .lb { display: flex; align-items: center; gap: 18px; height: 96px; padding: 0 10px; }
.pc .m { font-family: "Poppins", sans-serif; font-weight: 800; font-size: 26px; letter-spacing: .1em; color: #fff; background: var(--azul); padding: 9px 18px 7px; border-radius: 999px; }
.pc .n { font-family: "Poppins", sans-serif; font-weight: 800; font-size: 50px; color: var(--navy); }
.pc .f { margin-left: auto; font-size: 50px; font-family: "Noto Color Emoji", sans-serif; }
#grupal { position: absolute; right: 60px; top: 1060px; z-index: 25; opacity: 0; background: var(--azul); color: #fff; border: 4px solid #fff; border-radius: 18px; padding: 16px 26px 14px; transform: rotate(4deg); text-align: center; box-shadow: 0 14px 34px rgba(0,0,0,.3); }
#grupal .k { font-family: "Poppins", sans-serif; font-weight: 800; font-size: 40px; line-height: 1; }
#grupal .t { font-family: "Montserrat", sans-serif; font-weight: 700; font-size: 26px; margin-top: 6px; }
#mayo { position: absolute; left: 70px; top: 1180px; width: 940px; z-index: 20; opacity: 0; text-align: center; background: var(--azul); border: 6px solid #fff; border-radius: 26px; padding: 34px 20px 30px; }
#mayo .k { font-family: "Poppins", sans-serif; font-weight: 800; font-size: 34px; letter-spacing: .14em; color: #fff; opacity: .85; }
#mayo .t { font-family: "Poppins", sans-serif; font-weight: 800; font-size: 96px; color: #fff; line-height: 1.05; }
#mayo .d { font-size: 56px; font-family: "Noto Color Emoji", sans-serif; margin-top: 10px; letter-spacing: .2em; }
#cta { position: absolute; left: 70px; top: 1200px; width: 940px; z-index: 22; opacity: 0; text-align: center; }
#cta .k { font-family: "Poppins", sans-serif; font-weight: 800; font-size: 70px; line-height: 1.02; color: #fff; text-shadow: 0 8px 30px rgba(11,16,38,.7); }

#cta .wa { display: inline-flex; align-items: center; gap: 18px; margin-top: 30px; background: var(--azul); color: #fff; border: 4px solid #fff; border-radius: 999px; padding: 20px 44px 18px; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 44px; box-shadow: 0 14px 36px rgba(0,0,0,.3); }
#cta .wa svg { width: 52px; height: 52px; }
#endbg { position: absolute; inset: 0; z-index: 35; background: linear-gradient(180deg, rgba(27,47,214,.94), rgba(18,32,160,.94)); opacity: 0; }
#end { position: absolute; left: 60px; width: 960px; top: 640px; z-index: 36; text-align: center; opacity: 0; }
#end .pl { font-size: 110px; font-family: "Noto Color Emoji", sans-serif; }
#end .br { font-family: "Cookie", cursive; font-size: 150px; color: #fff; line-height: 1; margin-top: 10px; }
#end .t2 { font-family: "Poppins", sans-serif; font-weight: 800; font-size: 50px; color: #fff; margin-top: 26px; }
#end .t3 { font-family: "Montserrat", sans-serif; font-weight: 700; font-size: 38px; color: #fff; margin-top: 16px; }
#end .wa { display: inline-block; margin-top: 44px; background: #fff; color: var(--azul); border-radius: 999px; padding: 18px 40px 16px; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 38px; }
'''
WA = '<svg viewBox="0 0 32 32"><path fill="#fff" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6c-2 0-4-.5-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8.9 3.8.8a3.2 3.2 0 0 0 2.1-1.5 2.6 2.6 0 0 0 .2-1.5c-.1-.2-.3-.3-.6-.4z"/></svg>'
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
      <div id="hook"><div class="a">¿Querés un <b>2027</b><br>lleno de viajes?</div></div>
      <div id="q">¿Y después<br><b>qué sigue?</b></div>
'''
for k, (a, b, t) in enumerate(SECT):
    h += f'      <div class="sect" id="s{k}"><span>{t}</span></div>\n'
h += '      <div id="mayo"><div class="k">MAYO</div><div class="t">3 viajazos</div><div class="d">🇨🇷🇨🇴🇹🇷</div></div>\n'
for k, (i, a, b, m, n, f) in enumerate(P):
    vs = a - 0.35
    h += (f'      <div class="pc" id="p{k}"><video id="iv{k}" class="clip" src="assets/ins/{i}.mp4" data-start="{vs:.3f}" '
          f'data-duration="{b - vs + 0.4:.3f}" data-track-index="{2+k%2}" muted playsinline></video>'
          f'<div class="lb"><span class="m">{m}</span><span class="n">{n}</span><span class="f">{f}</span></div></div>\n')
h += '      <div id="grupal"><div class="k">1er GRUPAL</div><div class="t">coordinado por nosotras</div></div>\n'
h += f'      <div id="cta"><div class="k">Pedí el<br><b>calendario completo</b></div><div class="wa">{WA}Escribinos por WhatsApp</div></div>\n'
for k, (s, e, g) in enumerate(caps):
    sp = ''.join(f'<span class="w{" on" if x[0] in HI else ""}">{x[0].upper()}</span>' for x in g)
    h += f'      <div class="cap" id="c{k}">{sp}</div>\n'
h += '''      <div id="endbg"></div>
      <div id="end"><div class="pl">✈️</div><div class="br">Cavagnero travel</div><div class="t2">Todo tu 2027 resuelto</div><div class="t3">Salidas grupales acompañadas</div><div class="wa">Pedí el calendario por WhatsApp</div></div>
'''
A = [('voz', 'assets/voz.mp3', 0, LAST, 1), ('music', 'assets/music/musica.mp3', 0, END, 0.32)]
sfx = [(0.05, 'whoosh-short', 0.35)]
for i, a, *_ in P: sfx.append((a - 0.05, 'whoosh-short', 0.22))
sfx += [(MAYO[0], 'pop', 0.3), (GRUPAL[0], 'pop', 0.3), (Q[0], 'impact-bass-1', 0.35), (CTA, 'mensaje', 0.4), (LAST - 0.05, 'correcto', 0.35)]
dur = {'whoosh-short': 0.57, 'pop': 0.7, 'impact-bass-1': 1.5, 'mensaje': 1.0, 'correcto': 1.0}
for k, (t, n, v) in enumerate(sfx): A.append((f'x{k}', f'assets/sfx/{n}.mp3', t, dur[n], v))
for k, (i, src, s, d, v) in enumerate(A):
    h += f'      <audio id="{i}" src="{src}" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{10+k}" data-volume="{v}"></audio>\n'

j = ['const tl = gsap.timeline({ paused: true });']
for k in range(len(C) - 1):
    a, b = C[k], C[k + 1]
    z0, z1 = (1.0, 1.05) if k % 2 == 0 else (1.05, 1.0)
    j.append(f'tl.fromTo("#v", {{ scale: {z0} }}, {{ scale: {z1}, duration: {b-a:.3f}, ease: "none", immediateRender: false }}, {a:.3f});')
a, b = HOOK
j.append(f'tl.fromTo("#hook", {{ opacity: 0, y: 30, scale: 0.9 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.8)", immediateRender: false }}, 0.05);')
j.append(f'tl.to("#hook", {{ opacity: 0, y: -20, duration: 0.25 }}, {b:.2f});')
a, b = Q
j.append(f'tl.fromTo("#q", {{ opacity: 0, scale: 1.25 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "power3.out", immediateRender: false }}, {a:.2f});')
j.append(f'tl.to("#q", {{ opacity: 0, y: -20, duration: 0.25 }}, {b:.2f});')
for k, (a, b, t) in enumerate(SECT):
    s0 = a + 0.05
    j.append(f'tl.fromTo("#s{k}", {{ opacity: 0, y: -24 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out", immediateRender: false }}, {s0:.2f});')
    j.append(f'tl.to("#s{k}", {{ opacity: 0, y: -16, duration: 0.25 }}, {b:.2f});')
for k, (i, a, b, *_) in enumerate(P):
    r0 = -3 if k % 2 == 0 else 3
    j.append(f'tl.fromTo("#p{k}", {{ opacity: 0, x: 700, rotation: {r0*4} }}, {{ opacity: 1, x: 0, rotation: {r0}, duration: 0.32, ease: "power3.out", immediateRender: false }}, {a-0.12:.2f});')
    j.append(f'tl.to("#p{k}", {{ opacity: 0, x: -700, rotation: {-r0*3}, duration: 0.28, ease: "power2.in" }}, {b-0.12:.2f});')
a, b = MAYO
j.append(f'tl.fromTo("#mayo", {{ opacity: 0, scale: 0.7 }}, {{ opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }}, {a:.2f});')
j.append(f'tl.to("#mayo", {{ opacity: 0, scale: 0.9, duration: 0.25 }}, {b-0.1:.2f});')
a, b = GRUPAL
j.append(f'tl.fromTo("#grupal", {{ opacity: 0, scale: 0.4, rotation: -20 }}, {{ opacity: 1, scale: 1, rotation: 4, duration: 0.45, ease: "back.out(2.2)", immediateRender: false }}, {a:.2f});')
j.append(f'tl.to("#grupal", {{ opacity: 0, duration: 0.25 }}, {b-0.12:.2f});')
j.append(f'tl.fromTo("#cta", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out", immediateRender: false }}, {CTA:.2f});')
j.append(f'tl.from("#cta .wa", {{ scale: 0.5, opacity: 0, duration: 0.45, ease: "back.out(2)" }}, {CTA+1.6:.2f});')
j.append(f'tl.to("#cta .wa", {{ scale: 1.06, duration: 0.35, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {CTA+2.2:.2f});')
j.append(f'tl.to("#cta", {{ opacity: 0, duration: 0.3 }}, {LAST-0.3:.2f});')
for k, (s, e, g) in enumerate(caps):
    j.append(f'tl.fromTo("#c{k}", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.12, ease: "power2.out", immediateRender: false }}, {s:.2f});')
    j.append(f'tl.set("#c{k}", {{ opacity: 0 }}, {e:.2f});')
L = LAST - 0.15
j.append(f'tl.to("#endbg", {{ opacity: 1, duration: 0.45 }}, {L:.2f});')
j.append(f'tl.set("#end", {{ opacity: 1 }}, {L+0.1:.2f});')
j.append(f'tl.from("#end .pl", {{ x: -500, y: 120, rotation: -20, opacity: 0, duration: 0.7, ease: "power3.out" }}, {L+0.1:.2f});')
j.append(f'tl.from("#end .br", {{ y: 40, opacity: 0, duration: 0.5, ease: "power3.out" }}, {L+0.3:.2f});')
j.append(f'tl.from("#end .t2", {{ y: 24, opacity: 0, duration: 0.4, ease: "power3.out" }}, {L+0.6:.2f});')
j.append(f'tl.from("#end .t3", {{ y: 24, opacity: 0, duration: 0.4, ease: "power3.out" }}, {L+0.8:.2f});')
j.append(f'tl.from("#end .wa", {{ scale: 0.5, opacity: 0, duration: 0.45, ease: "back.out(2)" }}, {L+1.05:.2f});')
j.append('window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl;')
h += '    </div>\n    <script>\n      ' + '\n      '.join(j) + '\n    </script>\n  </body>\n</html>\n'
open(f'{R}/index.html', 'w').write(h)
print(len(caps), 'captions; end', END)
