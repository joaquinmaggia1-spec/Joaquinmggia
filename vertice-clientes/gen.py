#!/usr/bin/env python3
"""Genera index.html: anuncio Vértice "Tu próximo cliente está acá" (127 BPM, todo sobre el compás)."""
T = 60 / 127
b = lambda n: round(n * T * 30) / 30          # pulso -> segundos, al cuadro
END = b(52)
LOGO = '<g fill="currentColor" fill-rule="evenodd"><path d="M411 228 H530 Q541 228 546 238 L556 264 Q561 290 539 290 H421 Q409 290 404 279 L395 255 Q389 228 411 228 Z"/><path d="M139 494 L914 241 Q945 234 942 268 L733 826 Q722 852 695 852 L649 852 Q622 852 611 826 L483 486 Q470 456 439 461 L143 505 Q133 505 139 494 Z M633 421 L813 383 Q834 382 830 402 L734 666 Q719 683 704 666 L621 441 Q617 424 633 421 Z"/></g>'
def logo(id, w, col): return f'<svg id="{id}" width="{w}" height="{round(w*660/840)}" viewBox="120 210 840 660" style="color:{col};display:block">{LOGO}</svg>'

H, J = [], []
def clip(id, s, e, z, inner, style=""):
    H.append(f'<div id="{id}" class="clip" data-start="{s:.3f}" data-duration="{e-s:.3f}" style="z-index:{z};{style}">{inner}</div>')
def js(s): J.append(s)
def ws(t, c=""): return " ".join(f'<span class="w {c}">{x}</span>' for x in t.split())
def ft(sel, a, z, t): js(f'tl.fromTo("{sel}",{a},{z},{t:.3f});')
def to(sel, z, t): js(f'tl.to("{sel}",{z},{t:.3f});')

# ---------- 1 gancho (0-4) ----------
H.append(f'<div class="foot" id="w1" style="z-index:1;top:800px;height:1120px"><div id="w1i" class="fi"><video id="v1" class="clip" src="assets/video/h1-scroll.mp4" data-start="0" data-duration="{b(4)+.4:.3f}" data-track-index="0" muted playsinline style="top:-250px"></video></div></div>')
clip("s1", 0, b(4)+.4, 2, '''<div class="pan oliva" style="top:0;height:800px"></div>
<div class="blk" style="top:318px"><div class="heavy bordo" style="font-size:124px">Tu próximo<br>cliente</div>
<div class="serif tinta" style="font-size:128px;margin-top:2px"><span id="aca">está acá.</span></div></div>
<svg class="abs" style="left:748px;top:590px" width="136" height="192" viewBox="0 0 170 240" fill="none" stroke="#65023d" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"><path id="fl1" pathLength="100" stroke-dasharray="100" d="M30 12 C120 30 140 110 92 212"/><path id="fl2" pathLength="100" stroke-dasharray="100" d="M46 176 L90 216 L132 172"/></svg>''')
ft("#w1i", "{scale:1.1}", "{scale:1,duration:.85,ease:'power3.out'}", 0)
ft("#fl1,#fl2", "{opacity:0}", "{opacity:1,duration:.03,stagger:.38}", .3)
ft("#fl1", "{strokeDashoffset:100}", "{strokeDashoffset:0,duration:.4,ease:'power2.inOut'}", .3)
ft("#fl2", "{strokeDashoffset:100}", "{strokeDashoffset:0,duration:.18,ease:'power2.out'}", .68)
to("#w1i", "{scale:1.16,duration:.3,ease:'power3.out'}", b(2))

# ---------- 2 competencia (4-8) ----------
H.append(f'<div class="foot" id="w2" style="z-index:3;top:0;height:890px"><div class="fi"><video id="v2" class="clip" src="assets/video/h2-celu.mp4" data-start="{b(4)-.1:.3f}" data-duration="{b(8)+.4-b(4)+.1:.3f}" data-track-index="0" muted playsinline style="top:-150px"></video></div></div>')
clip("s2", b(4)-.1, b(8)+.4, 4, '''<div id="p2" class="pan bordo-bg" style="top:890px;height:1030px"></div>
<div class="blk izq" style="top:928px" data-layout-allow-occlusion><div class="serif crema" style="font-size:92px" id="t2a" data-layout-allow-occlusion>¿Te ve a vos</div>
<div id="t2b" style="margin-top:14px"><span class="stk heavy" id="k2" data-layout-allow-occlusion style="font-size:78px;background:#cbd186;color:#65023d;line-height:1.02">o a tu<br>competencia?</span></div></div>''')
ft("#w2", "{y:-890}", "{y:0,duration:.34,ease:'expo.out'}", b(4)-.1)
ft("#p2", "{y:1120}", "{y:0,duration:.34,ease:'expo.out'}", b(4)-.1)
ft("#t2a", "{opacity:0,filter:'blur(8px)'}", "{opacity:1,filter:'blur(0px)',duration:.16}", b(4)+.12)
ft("#k2", "{opacity:0,scale:1.5,rotation:-12}", "{opacity:1,scale:1,rotation:-4,duration:.36,ease:'back.out(1.7)'}", b(5.5))

# ---------- 3 perfil desordenado (8-13) ----------
clip("s3", b(8)-.1, b(13)+.3, 6, '''<div id="g3" class="full"><div class="pan oliva" style="top:0;height:1920px"></div>
<div id="ph3" class="ph"><img src="assets/img/ig-antes.jpg" alt=""></div>
<div class="pan crema-bg" style="top:0;height:590px"></div></div>
<div class="blk" style="top:290px"><div class="heavy bordo" style="font-size:90px" id="t3a">Si entra a<br>tu perfil</div><div class="serif tinta" style="font-size:82px;margin-top:4px" id="t3b">y ve esto…</div></div>''')
ft("#g3", "{y:1920}", "{y:0,duration:.4,ease:'expo.out'}", b(8)-.1)
ft("#t3a", "{opacity:0}", "{opacity:1,duration:.12}", b(8)+.16)
ft("#t3b", "{opacity:0,filter:'blur(8px)'}", "{opacity:1,filter:'blur(0px)',duration:.16}", b(9.5))
ft("#ph3", "{y:620}", "{y:-187,duration:.6,ease:'power3.inOut'}", b(9.4))
to("#g3", "{y:-1920,duration:.3,ease:'power3.in'}", b(13)-.2)
to("#t3a,#t3b", "{y:-900,duration:.26,ease:'power3.in'}", b(13)-.2)

# ---------- 4 sigue de largo (13-16) ----------
tiles = "".join(f'<img src="assets/img/f{(k*5)%12+1}.jpg" alt="" style="left:{(k%3)*362}px;top:{(k//3)*362}px">' for k in range(42))
clip("s4", b(13)-.2, b(16)+.5, 5, f'''<div class="pan crema-bg" style="top:0;height:1920px"></div><div id="feed" class="abs" style="left:0;top:0;width:1086px;height:5068px" data-layout-allow-overflow>{tiles}</div>
<div class="blk" style="top:640px"><div id="k4" style="display:inline-block;background:#65023d;padding:44px 56px 52px"><div class="serif oliva-t" style="font-size:92px">…sigue</div><div class="heavy crema" style="font-size:124px">de largo.</div></div></div>''')
ft("#feed", "{y:0}", "{y:-3100,duration:"+f"{b(16)-b(13)+.2:.3f}"+",ease:'power2.out'}", b(13)-.2)
ft("#k4", "{opacity:0,scale:.7,rotation:3}", "{opacity:1,scale:1,rotation:-3,duration:.3,ease:'back.out(1.5)'}", b(13)+.08)

# ---------- 5 Vértice (16-20) ----------
clip("s5", b(16)-.04, b(20)+.4, 8, f'''<div id="g5" class="full"><div class="pan oliva" style="top:0;height:1920px"></div>
<svg class="abs" style="left:0;top:560px" width="1080" height="900" viewBox="0 0 1080 900" fill="none" stroke="#65023d" stroke-width="4"><circle id="c5a" cx="369" cy="352" r="215" pathLength="100" stroke-dasharray="100"/><circle id="c5b" cx="639" cy="352" r="215" pathLength="100" stroke-dasharray="100"/></svg></div>
<div class="blk" style="top:330px"><div class="heavy bordo" style="font-size:116px"><span data-layout-allow-occlusion class="w t5">Ahí</span> <span data-layout-allow-occlusion class="w t5">entramos</span></div><div class="serif tinta" style="font-size:112px;margin-top:2px"><span data-layout-allow-occlusion class="w t5">nosotros.</span></div></div>
<div class="abs" style="left:362px;top:800px">{logo("l5", 284, "#65023d")}</div>
<div class="abs cen" style="top:1136px" id="n5"><span data-layout-allow-occlusion class="serif-b tinta" style="font-size:84px">VÉRTICE</span> <span data-layout-allow-occlusion class="serif bordo" style="font-size:58px">studio</span></div>''')
ft("#g5", "{clipPath:'circle(0px at 540px 960px)'}", "{clipPath:'circle(1200px at 540px 960px)',duration:.34,ease:'power3.out'}", b(16)-.04)
for i, n in enumerate((16, 16.5, 17)):
    js(f'tl.fromTo(document.querySelectorAll(".t5")[{i}],{{opacity:0,scale:1.25,filter:"blur(8px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:.16,ease:"power3.out"}},{b(n):.3f});')
ft("#c5a", "{strokeDashoffset:100}", "{strokeDashoffset:0,duration:.9,ease:'power2.inOut'}", b(16.5))
ft("#c5b", "{strokeDashoffset:-100}", "{strokeDashoffset:0,duration:.9,ease:'power2.inOut'}", b(16.5))
ft("#l5", "{opacity:0,scale:.4,rotation:-25}", "{opacity:1,scale:1,rotation:0,duration:.45,ease:'back.out(1.5)'}", b(18)-.08)
ft("#n5", "{opacity:0,filter:'blur(8px)'}", "{opacity:1,filter:'blur(0px)',duration:.18}", b(18.5))

# ---------- 6 Instagram (20-26) ----------
clip("s6", b(20)-.1, b(26)+.25, 10, '''<div id="g6" class="full"><div class="pan bordo-bg" style="top:0;height:1920px"></div>
<div id="ph6" class="ph"><img src="assets/img/ig-antes.jpg" alt=""><img id="des6" src="assets/img/ig-despues.jpg" alt=""><div id="lin6"></div></div>
<div class="pan bordo-bg" style="top:0;height:590px"></div>
<div class="blk" style="top:290px"><div class="heavy oliva-t" style="font-size:102px">Un Instagram</div><div class="serif crema" style="font-size:70px;margin-top:8px;line-height:1.08">que da ganas<br>de escribirte.</div></div>
<div class="abs" style="left:120px;top:812px"><span class="stk heavy" id="k6a" style="font-size:52px;background:#cbd186;color:#65023d">Contenido</span></div>
<div class="abs" style="left:634px;top:704px"><span class="stk heavy" id="k6b" style="font-size:52px;background:#f5f0e8;color:#65023d">Diseño</span></div>
<div class="abs" style="left:352px;top:950px"><span class="stk heavy" id="k6c" style="font-size:46px;background:#cbd186;color:#65023d">Estrategia</span></div></div>''')
ft("#g6", "{y:1920}", "{y:0,duration:.4,ease:'expo.out'}", b(20)-.1)
js('tl.set("#ph6",{y:-187},0);')
ft("#des6", "{clipPath:'inset(0% 100% 0% 0%)'}", "{clipPath:'inset(0% 0% 0% 0%)',duration:.6,ease:'power2.inOut'}", b(21))
ft("#lin6", "{x:-14}", "{x:760,duration:.6,ease:'power2.inOut'}", b(21))
for k, n, r in (("a", 23, -6), ("b", 23.5, 5), ("c", 24, -4)):
    ft("#k6"+k, "{opacity:0,scale:1.6,rotation:"+str(-r*2)+"}", "{opacity:1,scale:1,rotation:"+str(r)+",duration:.32,ease:'back.out(1.7)'}", b(n)-.05)
to("#g6", "{x:-1080,duration:.3,ease:'power3.inOut'}", b(26)-.15)

# ---------- 7 web (26-32) ----------
WB = b(32)
clip("s7", b(26)-.15, WB+.45, 9, '''<div id="g7" class="full"><div class="pan oliva" style="top:0;height:1920px"></div></div>
<div class="blk" style="top:330px" id="t7"><div class="heavy bordo" style="font-size:132px">Una web</div><div class="serif tinta" style="font-size:82px;margin-top:6px">abierta las 24 horas.</div></div>''')
clip("s7b", b(26)-.15, b(38)+.4, 14, f'''<div id="nav" class="abs"><div class="bar"><i></i><i></i><i></i><b>cenitdron.vercel.app</b></div><div class="vp"><img id="pg" src="assets/img/web-cenit.jpg" alt=""></div>
<div id="ad"><div class="adh"><span class="tu">TU</span><div><b>Tu marca</b><small>Publicidad</small></div></div><div class="adb">Pedí tu<br>presupuesto</div></div></div>''')
ft("#nav", "{x:1080}", "{x:0,duration:.36,ease:'expo.out'}", b(26)-.1)
ft("#t7", "{opacity:0,filter:'blur(8px)'}", "{opacity:1,filter:'blur(0px)',duration:.18}", b(26)+.1)
ft("#pg", "{y:0}", "{y:-1130,duration:.75,ease:'power3.inOut'}", b(28)-.2)
to("#pg", "{y:-1900,duration:.75,ease:'power3.inOut'}", b(30)-.2)
to("#t7", "{opacity:0,duration:.14}", WB-.12)
# la web se achica y pasa a ser el aviso
to("#nav", "{scale:.33,y:14,duration:.42,ease:'power3.inOut'}", WB-.15)
ft("#ad", "{opacity:0}", "{opacity:1,duration:.16}", WB+.1)

# ---------- 8 pauta (32-38) ----------
CX, CY, G = 504, 1040, 104
ring = {}
people = []
for r in range(9):
    for c in range(9):
        if 3 <= r <= 5 and 3 <= c <= 5: continue
        x, y = CX+(c-4)*G, CY+(r-4)*G
        d = max(abs(r-4), abs(c-4))
        hit = (r*7+c*5) % 4 == 0 or (r, c) == (7, 2)
        icon = '<circle cx="0" cy="-10" r="11"/><path d="M-21 20 Q-21 5 0 5 Q21 5 21 20 Z"/>'
        people.append(f'<g transform="translate({x} {y})"><g class="pe r{d}"><circle r="38" fill="none" stroke="#141414" stroke-width="3" opacity=".38"/><g fill="#141414" opacity=".38">{icon}</g></g>' + (f'<g class="ho h{d}"{" id=\"elg\"" if (r,c)==(7,2) else ""}><circle r="42" fill="#65023d"/><g fill="#cbd186">{icon}</g></g>' if hit else '') + '</g>')
clip("s8", WB-.12, b(38)+.4, 12, f'''<div id="g8" class="full"><div class="pan crema-bg" style="top:0;height:1920px"></div>
<svg class="abs" style="left:0;top:0" width="1080" height="1920" viewBox="0 0 1080 1920">{"".join(people)}<circle id="on1" cx="{CX}" cy="{CY}" r="100" fill="none" stroke="#8a9b4a" stroke-width="6"/></svg></div>
<div class="blk" style="top:288px"><div class="heavy bordo" style="font-size:116px" id="t8a">Y pauta</div><div class="serif tinta" style="font-size:66px;margin-top:4px;line-height:1.1" id="t8b">para llegar a quien<br>todavía no te conoce.</div></div>''')
ft("#g8", "{clipPath:'circle(0px at 504px 1040px)'}", "{clipPath:'circle(1300px at 504px 1040px)',duration:.4,ease:'power2.inOut'}", WB-.12)
ft("#t8a", "{opacity:0,scale:1.2}", "{opacity:1,scale:1,duration:.2,ease:'power3.out'}", WB+.16)
ft("#t8b", "{opacity:0,filter:'blur(8px)'}", "{opacity:1,filter:'blur(0px)',duration:.18}", b(33))
for d, n in ((2, 34), (3, 35), (4, 36)):
    ft(f".h{d}", "{scale:0,transformOrigin:'50% 50%'}", "{scale:1,duration:.34,ease:'back.out(1.8)',stagger:.02}", b(n)-.05)
ft("#on1", "{attr:{r:150},opacity:0}", "{attr:{r:480},opacity:0,duration:.01}", 0)
js(f'tl.fromTo("#on1",{{attr:{{r:150}},opacity:.9}},{{attr:{{r:560}},opacity:0,duration:{b(36.5)-b(33.7):.3f},ease:"power1.out",immediateRender:false}},{b(33.7):.3f});')

# ---------- 9 mensajes (38-44) ----------
ex, ey = CX+(2-4)*G, CY+(7-4)*G
ava = lambda c1, c2: f'<svg class="ava" viewBox="-40 -40 80 80" width="84" height="84"><circle r="40" fill="{c1}"/><g fill="{c2}"><circle cx="0" cy="-10" r="11"/><path d="M-21 20 Q-21 5 0 5 Q21 5 21 20 Z"/></g></svg>'
msgs = [("¡Hola! Vi tu anuncio", 39, "#cbd186"), ("¿Tienen turno esta semana?", 40, "#f5f0e8"), ("¿Me pasás un presupuesto?", 41, "#cbd186"), ("Quiero más info", 42, "#f5f0e8")]
rows = "".join(f'<div class="row" id="m{i}" style="top:{640+i*146}px">{ava(c, "#65023d")}<span class="bub">{t}</span></div>' for i, (t, n, c) in enumerate(msgs))
clip("s9", b(38)-.12, b(44)+.4, 16, f'''<div id="g9" class="full"><div class="pan bordo-bg" style="top:0;height:1920px"></div></div>
<div class="blk" style="top:330px" id="t9"><div class="serif crema" style="font-size:88px">Para que</div><div class="heavy oliva-t" style="font-size:128px">te escriban.</div></div>{rows}''')
ft("#g9", f"{{clipPath:'circle(42px at {ex}px {ey}px)'}}", f"{{clipPath:'circle(1700px at {ex}px {ey}px)',duration:.42,ease:'power3.in'}}", b(38)-.3+.18)
ft("#t9", "{opacity:0,filter:'blur(8px)'}", "{opacity:1,filter:'blur(0px)',duration:.18}", b(38)+.3)
for i, (t, n, c) in enumerate(msgs):
    ft(f"#m{i}", "{opacity:0,scale:.6,x:-60,transformOrigin:'0% 50%'}", "{opacity:1,scale:1,x:0,duration:.34,ease:'back.out(1.4)'}", b(n)-.05)

# ---------- 10 cierre (44-52) ----------
clip("s10", b(44)-.1, END, 20, f'''<div id="g10" class="full"><div class="pan crema-bg" style="top:0;height:1920px"></div></div>
<div class="abs" style="left:354px;top:318px">{logo("l10", 300, "#65023d")}</div>
<div class="blk" style="top:580px" id="n10"><span class="serif-b tinta" style="font-size:116px">VÉRTICE</span> <span class="serif bordo" style="font-size:74px">studio</span></div>
<div class="blk" style="top:752px;font-weight:700;font-size:33px;color:#141414" id="sv10">Redes · Branding · Web · Pauta</div>
<div class="blk izq" style="top:900px;text-align:center" ><span class="cta" id="cta">Escribinos por DM</span><div id="h10" style="font-weight:700;font-size:40px;color:#65023d;margin-top:32px">@somos.verticestudio</div></div>''')
ft("#g10", "{clipPath:'inset(100% 0% 0% 0%)'}", "{clipPath:'inset(0% 0% 0% 0%)',duration:.36,ease:'power3.inOut'}", b(44)-.1)
ft("#l10", "{opacity:0,scale:.5,rotation:-25}", "{opacity:1,scale:1,rotation:0,duration:.45,ease:'back.out(1.5)'}", b(44)+.18)
ft("#n10", "{opacity:0,filter:'blur(8px)'}", "{opacity:1,filter:'blur(0px)',duration:.2}", b(45))
ft("#sv10", "{opacity:0}", "{opacity:1,duration:.2}", b(45.5))
ft("#cta", "{opacity:0,scale:.8}", "{opacity:1,scale:1,duration:.36,ease:'back.out(1.6)'}", b(46)-.05)
ft("#h10", "{opacity:0}", "{opacity:1,duration:.2}", b(46.5))
to("#cta", "{scale:.94,duration:.08,ease:'power2.in'}", b(48)-.08)
to("#cta", "{scale:1,duration:.2,ease:'back.out(2)'}", b(48))

# ---------- sonido ----------
S = [("whoosh", b(4)-.16, .5), ("pop", b(5.5), .55), ("whoosh-short", b(8)-.12, .5), ("whoosh", b(13)-.26, .55), ("impact-bass-1", b(16)-.04, .7), ("whoosh-short", b(20)-.16, .45),
     ("sparkle", b(21)+.1, .4), ("pop", b(23), .5), ("pop", b(23.5), .42), ("pop", b(24), .5), ("whoosh", b(26)-.2, .5), ("whoosh-short", WB-.18, .5),
     ("pop", b(34), .4), ("pop", b(35), .45), ("pop", b(36), .5), ("whoosh-short", b(38)-.1, .45)] + [("notification", b(n)-.03, .5) for _, n, _ in msgs] + [("whoosh", b(44)-.14, .5), ("click-soft", b(48)-.06, .8)]
D = {"whoosh": .57, "whoosh-short": .57, "pop": .7, "impact-bass-1": 2.1, "sparkle": 1.5, "notification": .46, "click-soft": .36}
A = [f'<audio id="musica" src="assets/music/musica.mp3" data-start="0" data-duration="{END:.3f}" data-track-index="30" data-volume="0.62"></audio>']
A += [f'<audio id="fx{i}" src="assets/sfx/{n}.mp3" data-start="{max(0,t):.3f}" data-duration="{D[n]}" data-track-index="{31+i%4}" data-volume="{v}"></audio>' for i, (n, t, v) in enumerate(S)]

CSS = '''*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#cbd186}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#cbd186;font-family:"Montserrat",sans-serif}
.clip{position:absolute}#root>.clip{inset:0;width:1080px;height:1920px;overflow:hidden}
.full{position:absolute;left:0;top:0;width:1080px;height:1920px}.abs{position:absolute}.pan{position:absolute;left:0;width:1080px}
.foot{position:absolute;left:0;width:1080px;overflow:hidden}.fi{position:absolute;inset:0;transform-origin:50% 45%}.foot video{position:absolute;left:0;width:1080px;height:1920px;object-fit:cover}
.oliva{background:#cbd186}.bordo-bg{background:#65023d}.crema-bg{background:#f5f0e8}.bordo{color:#65023d}.crema{color:#f5f0e8}.oliva-t{color:#cbd186}.tinta{color:#141414}
.blk{position:absolute;left:120px;width:768px;text-align:center}.izq{width:660px}.cen{left:0;width:1008px;text-align:center}.w{display:inline-block}
.heavy{font-weight:900;letter-spacing:-.03em;line-height:.95}.serif{font-family:"Playfair Display",serif;font-style:italic;font-weight:500;line-height:1.12}.serif-b{font-family:"Playfair Display",serif;font-weight:800;letter-spacing:.02em}
.stk{display:inline-block;padding:14px 30px 18px;border-radius:14px;box-shadow:0 10px 26px rgba(0,0,0,.22)}
.ph{position:absolute;left:124px;top:0;width:760px;height:1572px;border-radius:128px;overflow:hidden;box-shadow:0 30px 70px rgba(20,20,20,.35)}.ph img{position:absolute;left:0;top:0;width:760px;height:1572px}
#lin6{position:absolute;left:0;top:0;width:14px;height:1572px;background:#cbd186}
#feed img{position:absolute;width:356px;height:356px}
#nav{left:64px;top:620px;width:880px;height:840px;border-radius:30px;overflow:hidden;background:#fff;box-shadow:0 30px 70px rgba(20,20,20,.35)}
.bar{height:84px;background:#141414;display:flex;align-items:center;gap:14px;padding:0 30px}.bar i{width:22px;height:22px;border-radius:50%;background:#cbd186;opacity:.85}.bar b{margin-left:24px;color:#f5f0e8;font-weight:600;font-size:32px}
.vp{position:relative;height:756px;overflow:hidden}.vp img{position:absolute;left:0;top:0;width:880px}
#ad{position:absolute;inset:0;background:#fff}.adh{display:flex;align-items:center;gap:40px;padding:60px 56px;height:330px}.adh svg{width:210px;height:165px;flex:none}.adh b{display:block;font-weight:800;font-size:104px;color:#141414;letter-spacing:-.03em;line-height:1.05}.adh small{display:block;font-size:88px;font-weight:600;color:#555}
.tu{flex:none;width:200px;height:200px;border-radius:50%;border:12px solid #8a9b4a;background:#141414;color:#cbd186;font-weight:800;font-size:78px;display:flex;align-items:center;justify-content:center}.adb{position:absolute;left:0;right:0;top:330px;bottom:0;background:#65023d;color:#cbd186;font-weight:900;font-size:116px;letter-spacing:-.03em;line-height:1;display:flex;align-items:center;justify-content:center;text-align:center}
.row{position:absolute;left:120px;display:flex;align-items:center;gap:14px}.bub{background:#f5f0e8;color:#141414;font-weight:700;font-size:35px;padding:26px 26px;border-radius:34px 34px 34px 8px;white-space:nowrap}
.cta{display:inline-block;padding:28px 46px;border-radius:60px;background:#65023d;color:#f5f0e8;font-weight:800;font-size:54px;white-space:nowrap}
#paper{mix-blend-mode:multiply;opacity:.3;pointer-events:none}'''
open("index.html", "w").write(f'''<!doctype html>
<html lang="es"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>{CSS}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{END:.3f}" data-width="1080" data-height="1920">
{chr(10).join(H)}
<img id="paper" class="clip" src="assets/img/papel.jpg" alt="" data-start="0" data-duration="{END:.3f}" data-layout-ignore style="z-index:40">
{chr(10).join(A)}
</div><script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});
{chr(10).join(J)}
window.__timelines["main"]=tl;</script></body></html>''')
print("fin", END, "pulsos", {n: b(n) for n in (4, 8, 13, 16, 20, 26, 32, 38, 44)})
