#!/usr/bin/env python3
"""Genera index.html del reel 'Páginas web para empresas' (Vértice) a partir de transcript.json."""
import json, html, os

D = os.path.dirname(os.path.abspath(__file__))
END = 60.0
W = json.load(open(os.path.join(D, "assets/transcript.json")))
W = W if isinstance(W, list) else W["words"]
# tiempos reales de la primera frase (la voz arranca en 1.58 s; se recorta la pausa al exportar)
for _w, (_s, _e) in zip(W[:9], [(1.58,1.66),(1.66,1.97),(1.97,2.26),(2.26,2.37),(2.37,2.78),(2.78,2.89),(2.89,3.24),(3.24,4.05),(4.05,5.25)]):
    _w["start"], _w["end"] = _s, _e

# ---------- palabras: separar tokens pegados y corregir ----------
FIX = {"Vertisa": "Vértice", "Yalgo": "Y algo", "vendes,": "vendés,", "apareces": "aparecés",
       "escríbenos": "escribinos", "24": "24"}
words = []
for x in W:
    t, s, e = x["text"].strip(), x["start"], x["end"]
    if "¿" in t and not t.startswith("¿"):
        a, b = t.split("¿", 1)
        m = s + (e - s) * len(a) / len(t)
        words += [[a, s, m], ["¿" + b, m, e]]
        continue
    t = FIX.get(t, t)
    if " " in t:
        a, b = t.split(" ", 1)
        m = s + (e - s) * 0.35
        words += [[a, s, m], [b, m, e]]
        continue
    words.append([t, s, e])

# ---------- frases de subtítulo ----------
groups, cur = [], []
for w in words:
    cur.append(w)
    if w[0][-1] in ".,?!" or len(cur) >= 4:
        groups.append(cur); cur = []
if cur: groups.append(cur)

cap_html, cap_js = [], []
for gi, g in enumerate(groups):
    gs = g[0][1] - 0.05
    nxt = groups[gi + 1][0][1] - 0.05 if gi + 1 < len(groups) else min(g[-1][2] + 1.2, END)
    dur = max(nxt - gs, 0.3)
    spans = []
    for wi, w in enumerate(g):
        wid = f"w{gi}_{wi}"
        spans.append(f'<span class="cw" id="{wid}">{html.escape(w[0].upper())}</span>')
        off = g[wi + 1][1] if wi + 1 < len(g) else gs + dur - 0.02
        cap_js.append(f'tl.set("#{wid}",{{color:"#CBD186"}},{max(w[1],gs+0.01):.3f});')
        cap_js.append(f'tl.set("#{wid}",{{color:"#F5F0E8"}},{max(off, w[1]+0.09):.3f});')
    cap_html.append(f'<div id="c{gi}" class="clip cap" data-start="{gs:.3f}" data-duration="{dur:.3f}" data-track-index="9"><div class="plate" id="cp{gi}">{" ".join(spans)}</div></div>')
    cap_js.append(f'tl.fromTo("#cp{gi}",{{opacity:0,y:18}},{{opacity:1,y:0,duration:0.18,ease:"power2.out"}},{gs:.3f});')

# ---------- tipeo en buscador ----------
def typing(pid, text, t0, t1):
    chars = "".join(f'<span class="ch" id="{pid}{i}">{html.escape(c) if c != " " else "&nbsp;"}</span>' for i, c in enumerate(text))
    step = (t1 - t0) / len(text)
    js = [f'tl.set("#{pid}{i}",{{display:"inline"}},{t0 + i*step:.3f});' for i in range(len(text))]
    return chars, js, [t0 + i*step for i in range(0, len(text), 3)]

ty1, ty1js, keys1 = typing("ta", "vertice studio", 1.65, 3.1)
ty2, ty2js, keys2 = typing("tb", "vertice studio", 34.45, 35.55)

LOGO = '<svg width="210" height="165" viewBox="120 210 840 660"><g fill="currentColor" fill-rule="evenodd"><path d="M411 228 H530 Q541 228 546 238 L556 264 Q561 290 539 290 H421 Q409 290 404 279 L395 255 Q389 228 411 228 Z"/><path d="M139 494 L914 241 Q945 234 942 268 L733 826 Q722 852 695 852 L649 852 Q622 852 611 826 L483 486 Q470 456 439 461 L143 505 Q133 505 139 494 Z M633 421 L813 383 Q834 382 830 402 L734 666 Q719 683 704 666 L621 441 Q617 424 633 421 Z"/></g></svg>'
LUPA = '<svg width="54" height="54" viewBox="0 0 24 24" fill="none" stroke="#141414" stroke-width="2.6" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 L21 21"/></svg>'

def row(rid, title, url, extra=""):
    return f'<div class="res" id="{rid}" {extra}><div class="rurl">{url}</div><div class="rtit">{title}</div><div class="rln"></div><div class="rln s"></div></div>'


def glogo(size):
    cols = ["#4285F4","#EA4335","#FBBC05","#4285F4","#34A853","#EA4335"]
    return "".join(f'<span style="color:{c}">{ch}</span>' for ch, c in zip("Google", cols)).join([f'<span class="glogo" style="font-size:{size}px">', '</span>'])

SFX = []
def sfx(sid, f, t, d, v):
    SFX.append(f'<audio id="{sid}" src="assets/sfx/{f}" data-start="{t:.2f}" data-duration="{d}" data-track-index="{3 + len(SFX) % 3}" data-volume="{v}"></audio>')

for i, t in enumerate(keys1): sfx(f"k1_{i}", "key-press.mp3", t, 0.2, 0.45)
for i, t in enumerate(keys2): sfx(f"k2_{i}", "key-press.mp3", t, 0.2, 0.45)
sfx("p-q", "pop.mp3", 3.65, 0.5, 0.6)
sfx("wh1", "whoosh.mp3", 5.15, 0.57, 0.5)
sfx("wh2", "whoosh-short.mp3", 7.85, 0.57, 0.45)
for i, t in enumerate([8.0, 8.55, 10.1]): sfx(f"p-r{i}", "pop.mp3", t, 0.5, 0.5)
sfx("im-no", "impact-bass-1.mp3", 11.15, 1.4, 0.5)
sfx("p-comp", "pop.mp3", 12.1, 0.5, 0.6)
sfx("wh3", "whoosh.mp3", 13.68, 0.57, 0.5)
sfx("im-marca", "impact-bass-1.mp3", 13.9, 2, 0.6)
sfx("wh4", "whoosh-short.mp3", 17.28, 0.57, 0.45)
for i, t in enumerate([19.0, 19.5, 21.95, 23.35, 24.7]): sfx(f"p-t{i}", "pop.mp3", t, 0.5, 0.55)
sfx("cl-pres", "click-soft.mp3", 28.3, 0.36, 0.9)
sfx("wh5", "whoosh.mp3", 29.15, 0.57, 0.5)
sfx("im-goo", "impact-bass-1.mp3", 32.45, 1.6, 0.55)
sfx("wh6", "whoosh-short.mp3", 34.35, 0.57, 0.45)
sfx("ding", "sparkle.mp3", 36.3, 1.2, 0.6)
for i, t in enumerate([37.45, 39.45, 42.5]): sfx(f"p-c{i}", "pop.mp3", t, 0.5, 0.55)
sfx("wh7", "whoosh.mp3", 43.62, 0.57, 0.5)
sfx("im-24", "impact-bass-1.mp3", 48.95, 1.6, 0.6)
sfx("wh8", "whoosh-short.mp3", 49.95, 0.57, 0.45)
sfx("cl-dm", "click-soft.mp3", 55.4, 0.36, 0.9)

HTML = f'''<!doctype html>
<html lang="es" data-composition-variables='[
  {{"id":"color-bordo","type":"color","label":"Bordó","default":"#65023D"}},
  {{"id":"color-crema","type":"color","label":"Crema","default":"#F5F0E8"}},
  {{"id":"color-oliva","type":"color","label":"Oliva","default":"#CBD186"}},
  {{"id":"color-tinta","type":"color","label":"Tinta","default":"#141414"}}]'>
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face {{ font-family:"MontserratV"; src:url("assets/fonts/montserrat-var.woff2") format("woff2"); font-weight:100 900; font-style:normal; }}
:root {{ --bordo:#65023d; --crema:#f5f0e8; --oliva:#cbd186; --oliva-d:#8a9b4a; --tinta:#141414; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:1080px; height:1920px; overflow:hidden; background:var(--crema); }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:var(--crema); font-family:"MontserratV","Montserrat",sans-serif; color:var(--tinta); }}
.bg {{ position:absolute; inset:0; }}
.blk {{ position:absolute; left:110px; width:860px; text-align:center; }}
.heavy {{ font-weight:900; letter-spacing:-0.03em; line-height:.95; }}
#s7 .blk {{ text-shadow:0 6px 30px rgba(0,0,0,.6); }}
.serif {{ font-family:"Playfair Display",serif; font-style:italic; font-weight:500; }}
.serif-b {{ font-family:"Playfair Display",serif; font-weight:800; letter-spacing:.02em; }}
.stk {{ display:inline-block; padding:16px 32px 18px; border-radius:14px; font-family:"Poppins",sans-serif; font-weight:800; letter-spacing:-0.01em; box-shadow:0 10px 26px rgba(0,0,0,.22); }}
/* buscador */
.search {{ position:absolute; left:110px; width:860px; height:132px; background:#fff; border-radius:66px; box-shadow:0 14px 40px rgba(20,20,20,.18); display:flex; align-items:center; padding:0 44px; gap:26px; }}
.search .q {{ font-size:46px; font-weight:600; color:var(--tinta); white-space:nowrap; }}
.ch {{ display:none; }}
.caret {{ display:inline-block; width:4px; height:52px; background:var(--bordo); vertical-align:middle; margin-left:4px; }}
/* resultados */
.res {{ position:absolute; left:110px; width:860px; height:190px; background:#fff; border-radius:26px; padding:28px 40px; box-shadow:0 8px 24px rgba(20,20,20,.12); }}
.rurl {{ font-size:28px; font-weight:700; color:#6a7832; }}
.rtit {{ font-size:42px; font-weight:800; color:var(--tinta); margin-top:6px; }}
.rln {{ height:14px; width:88%; background:#e4ded4; border-radius:7px; margin-top:16px; }}
.rln.s {{ width:60%; margin-top:10px; }}
/* teléfono */
.phone {{ position:absolute; left:290px; width:500px; height:900px; border-radius:64px; background:var(--tinta); padding:22px; box-shadow:0 24px 60px rgba(20,20,20,.3); }}
.scr {{ position:relative; width:100%; height:100%; border-radius:46px; background:#fff; overflow:hidden; }}
/* subtítulos */
.cap {{ position:absolute; left:80px; width:920px; top:1190px; text-align:center; }}
.plate {{ display:inline-block; background:rgba(20,20,20,.92); border-radius:22px; padding:18px 34px 20px; font-weight:800; font-size:56px; line-height:1.15; letter-spacing:-0.01em; color:var(--crema); }}
.cw {{ color:var(--crema); }}
.glogo {{ font-family:"Poppins",sans-serif; font-weight:600; letter-spacing:-0.04em; line-height:1; }}
.gsearch {{ position:absolute; left:90px; width:900px; height:120px; background:#fff; border:2px solid #dfe1e5; border-radius:60px; box-shadow:0 6px 22px rgba(32,33,36,.16); display:flex; align-items:center; padding:0 40px; gap:24px; }}
.gsearch .q {{ font-family:"Roboto","MontserratV",sans-serif; font-size:44px; font-weight:500; color:#202124; white-space:nowrap; }}
.gres {{ position:absolute; left:70px; width:940px; padding:10px 0; background:#fff; }}
.gsite {{ display:flex; align-items:center; gap:18px; }}
.gfav {{ width:58px; height:58px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-weight:900; font-size:30px; }}
.gname {{ font-size:30px; font-weight:600; color:#202124; line-height:1.1; }}
.gurl {{ font-size:26px; color:#4d5156; }}
.gtit {{ font-family:"Roboto","MontserratV",sans-serif; font-size:42px; font-weight:500; color:#1a0dab; margin-top:12px; }}
.gsn {{ font-size:28px; color:#4d5156; margin-top:8px; line-height:1.35; }}
.gtabs {{ position:absolute; left:70px; top:430px; width:940px; display:flex; gap:44px; font-size:30px; font-weight:600; color:#5f6368; border-bottom:2px solid #ebebeb; padding-bottom:16px; }}
.gtabs .on {{ color:#1a73e8; border-bottom:5px solid #1a73e8; padding-bottom:12px; margin-bottom:-18px; }}
#paper {{ position:absolute; inset:0; width:1080px; height:1920px; mix-blend-mode:multiply; opacity:.3; pointer-events:none; }}
.node {{ display:inline-flex; flex-direction:column; align-items:center; justify-content:center; width:190px; height:190px; border-radius:50%; font-weight:900; font-size:27px; letter-spacing:.02em; }}
.arrow {{ display:inline-block; font-size:70px; font-weight:900; color:var(--bordo); margin:0 6px; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">

<!-- 1 · BUSCADOR 0–4.8 -->
<div id="s1" class="clip bg" data-start="0" data-duration="5.2" data-track-index="1" data-track-kind="graphics" style="background:#fff">
  <div class="blk" id="s1-t" style="top:440px">{glogo(190)}</div>
  <div class="gsearch" id="s1-s" style="top:700px">{LUPA}<div class="q">{ty1}<span class="caret" id="cr1"></span></div></div>
  <div class="blk" style="top:960px"><span class="stk" id="s1-k" style="font-size:84px;background:var(--bordo);color:var(--crema)">¿QUÉ ENCUENTRA?</span></div>
</div>

<!-- 2a · VIDEO CELU 4.8–7.9 -->
<div id="s2a-w" style="position:absolute;inset:0;z-index:0"><video id="v-celu" class="clip" src="assets/video/hook-celu.mp4" data-start="5.2" data-duration="2.7" data-track-index="0" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover"></video></div>
<div id="s2a" class="clip bg" data-start="5.2" data-duration="2.7" data-track-index="1" data-track-kind="graphics">
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,20,20,.6) 0%,rgba(20,20,20,.1) 45%,rgba(20,20,20,0) 100%)"></div>
  <div class="blk heavy" id="s2a-t" style="top:300px;font-size:104px;color:var(--crema)">BUSCAN<br><span class="serif" style="font-weight:500;font-size:86px">antes de comprar</span></div>
</div>

<!-- 2b · RESULTADOS 7.9–13.7 -->
<div id="s2b" class="clip bg" data-start="7.9" data-duration="5.8" data-track-index="1" data-track-kind="graphics" style="background:var(--crema)">
  <div class="blk heavy" style="top:300px;font-size:70px;color:var(--bordo)" id="s2b-t">Lo que miran:</div>
  <div style="position:absolute;left:0;top:395px;width:1080px;text-align:center" id="s2b-ch">
    <span class="stk" id="ch1" style="font-size:52px;background:var(--oliva);color:var(--bordo);margin:0 8px">WEB</span>
    <span class="stk" id="ch2" style="font-size:52px;background:var(--oliva);color:var(--bordo);margin:0 8px">SERVICIOS</span>
    <span class="stk" id="ch3" style="font-size:52px;background:var(--oliva);color:var(--bordo);margin:0 8px">CONTACTO</span>
  </div>
  {row("r1", "Empresa competidora", "competencia.com.ar", 'style="top:540px"')}
  {row("r2", "Otra empresa del rubro", "otraempresa.com", 'style="top:745px"')}
  {row("r3", "Guía de empresas", "guia-empresas.com", 'style="top:950px"')}
  <div class="blk" style="top:800px;z-index:5" data-layout-allow-overlap><span class="stk" id="s2b-no" style="font-size:66px;background:var(--tinta);color:var(--crema)">¿Y VOS? NO APARECÉS</span></div>
</div>

<!-- 3 · VÉRTICE 13.7–17.3 -->
<div id="s3" class="clip bg" data-start="13.7" data-duration="3.6" data-track-index="1" data-track-kind="graphics" style="background:#0d1117">
  <img id="s3-ig" src="assets/img/ig-vertice.jpg" alt="" style="position:absolute;left:0;top:0;width:1080px;height:2205px" />
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(13,17,23,0) 0%,rgba(13,17,23,0) 24%,rgba(13,17,23,.55) 32%,rgba(13,17,23,.7) 100%)"></div>
  <div id="s3-card" style="position:absolute;left:90px;top:600px;width:900px;height:560px;border-radius:36px;background:var(--bordo);box-shadow:0 24px 60px rgba(0,0,0,.45)"></div>
  <svg id="s3-fr" width="860" height="520" viewBox="0 0 860 520" style="position:absolute;left:110px;top:620px"><rect id="s3-rect" x="4" y="4" width="852" height="512" rx="26" fill="none" stroke="#f5f0e8" stroke-width="4" stroke-dasharray="2740" stroke-dashoffset="2740"/></svg>
  <div class="blk" style="top:690px" id="s3-w"><span class="serif-b" style="font-size:124px;color:var(--crema)">VÉRTICE</span> <span class="serif" style="font-size:80px;color:var(--oliva)">studio</span></div>
  <div class="blk heavy" style="top:900px;font-size:78px;color:var(--oliva)" id="s3-l">PÁGINAS WEB<br><span style="color:var(--crema)">PARA EMPRESAS</span></div>
</div>

<!-- 4 · WEB CENIT EN EL CELU 17.3–29.2 -->
<div id="s4" class="clip bg" data-start="17.3" data-duration="11.9" data-track-index="1" data-track-kind="graphics" style="background:var(--crema)">
  <div class="phone" id="ph" style="top:200px"><div class="scr">
    <img id="wb-img" src="assets/img/cenit-web.jpg" alt="" style="position:absolute;left:0;top:0;width:456px;height:4092px" />
    <div id="wb-tap" style="position:absolute;left:178px;top:650px;width:100px;height:100px;border-radius:50%;background:rgba(255,255,255,.55);border:4px solid #fff;opacity:0"></div>
  </div></div>
  <div style="position:absolute;left:80px;top:300px" id="tg1"><span class="stk" style="font-size:44px;background:var(--bordo);color:var(--crema)">A MEDIDA</span></div>
  <div style="position:absolute;left:660px;top:420px" id="tg2"><span class="stk" style="font-size:44px;background:var(--oliva);color:var(--bordo)">TU MARCA</span></div>
  <div style="position:absolute;left:80px;top:640px" id="tg3"><span class="stk" style="font-size:44px;background:var(--tinta);color:var(--crema)">MOBILE</span></div>
  <div style="position:absolute;left:660px;top:800px" id="tg4"><span class="stk" style="font-size:44px;background:var(--bordo);color:var(--crema)">RÁPIDA ⚡</span></div>
  <div class="blk" style="top:1010px" id="tg5"><span class="stk" style="font-size:54px;background:var(--oliva);color:var(--bordo)">OBJETIVO: QUE TE ESCRIBAN</span></div>
</div>

<!-- 5 · POSICIONARTE (Google de fondo) 29.2–34.35 -->
<div id="s5" class="clip bg" data-start="29.2" data-duration="5.15" data-track-index="1" data-track-kind="graphics" style="background:#fff">
  <div class="blk" id="s5-g" style="top:250px">{glogo(150)}</div>
  <div class="gsearch" id="s5-s" style="top:470px">{LUPA}<div class="q"><span class="caret"></span></div></div>
  <div id="s5-card" style="position:absolute;left:70px;top:680px;width:940px;height:470px;border-radius:40px;background:var(--oliva);box-shadow:0 20px 50px rgba(20,20,20,.25)"></div>
  <div class="blk serif" style="top:710px;font-size:84px;color:var(--bordo)" id="s5-a">Y algo clave…</div>
  <div class="blk heavy" style="top:840px;font-size:108px;color:var(--bordo)" id="s5-b">POSICIONARTE</div>
  <div class="blk heavy" style="top:960px;font-size:108px;color:var(--tinta)" id="s5-c">EN GOOGLE</div>
  <svg id="s5-u" width="640" height="40" viewBox="0 0 640 40" style="position:absolute;left:220px;top:1080px"><path id="s5-up" d="M6 28 Q320 4 634 22" fill="none" stroke="#65023d" stroke-width="12" stroke-linecap="round" stroke-dasharray="660" stroke-dashoffset="660"/></svg>
</div>

<!-- 6 · GOOGLE: CENIT #1 34.35–43.65 -->
<div id="s6" class="clip bg" data-start="34.35" data-duration="9.3" data-track-index="1" data-track-kind="graphics" style="background:#fff">
  <div style="position:absolute;left:70px;top:200px" id="s6-g">{glogo(76)}</div>
  <div class="gsearch" id="s6-s" style="top:290px;left:70px;width:940px;height:110px">{LUPA}<div class="q">{ty2}<span class="caret"></span></div></div>
  <div class="gtabs" id="s6-tabs"><span class="on">Todo</span><span>Imágenes</span><span>Videos</span><span>Maps</span><span>Noticias</span></div>
  <div class="gres" id="r4" style="top:640px"><div class="gsite"><div class="gfav" style="background:#e8eaed;color:#5f6368">A</div><div><div class="gname">Agencias de marketing</div><div class="gurl">agenciasmarketing.com.ar</div></div></div><div class="gtit">Agencias de marketing en Córdoba</div><div class="gsn">Directorio de agencias de diseño, redes y desarrollo web…</div></div>
  <div class="gres" id="r5" style="top:860px"><div class="gsite"><div class="gfav" style="background:#65023d;color:#f5f0e8">V</div><div><div class="gname">Vértice Studio</div><div class="gurl">instagram.com/somos.verticestudio</div></div></div><div class="gtit">Vértice Studio · Agencia de marketing</div><div class="gsn">Estrategia, contenido, branding, pauta y páginas web para empresas.</div></div>
  <div style="position:absolute;left:820px;top:610px" id="s6-n1"><span class="stk" style="font-size:56px;background:var(--bordo);color:var(--crema)">#1</span></div>
  <div style="position:absolute;left:0;top:960px;width:1080px;text-align:center;white-space:nowrap" id="s6-ch">
    <span class="node" id="nd1" style="background:var(--tinta);color:var(--crema)">PERSONA</span><span class="arrow" id="ar1">→</span><span class="node" id="nd2" style="background:var(--oliva);color:var(--bordo)">CONSULTA</span><span class="arrow" id="ar2">→</span><span class="node" id="nd3" style="background:var(--bordo);color:var(--crema)">VENTA $</span>
  </div>
</div>

<!-- 7 · VENDEDOR 24 HS 43.65–50.0 -->
<div id="s7" class="clip bg" data-start="43.65" data-duration="6.35" data-track-index="1" data-track-kind="graphics" style="background:var(--tinta)">
  <img id="s7-web" src="assets/img/diagnostico-web.jpg" alt="" style="position:absolute;left:0;top:0;width:1080px;height:5815px" />
  <div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(8,12,10,.55) 0%,rgba(8,12,10,.4) 60%,rgba(8,12,10,.3) 100%)"></div>
  <div class="blk" style="top:230px" id="s7-a"><span class="serif" style="display:inline-block;font-size:66px;color:var(--crema);background:rgba(10,14,12,.88);border-radius:26px;padding:14px 34px 20px">No es solo estar<br>en internet…</span></div>
  <svg id="s7-clk" width="300" height="300" viewBox="0 0 300 300" style="position:absolute;left:390px;top:470px"><circle cx="150" cy="150" r="138" fill="rgba(10,14,12,.9)" stroke="#cbd186" stroke-width="12"/><g id="s7-h"><line x1="150" y1="150" x2="150" y2="40" stroke="#f5f0e8" stroke-width="12" stroke-linecap="round"/></g><g id="s7-m"><line x1="150" y1="150" x2="150" y2="80" stroke="#cbd186" stroke-width="14" stroke-linecap="round"/></g><circle cx="150" cy="150" r="14" fill="#f5f0e8"/></svg>
  <div id="s7-card" style="position:absolute;left:120px;top:785px;width:840px;height:370px;border-radius:36px;background:rgba(10,14,12,.96)"></div>
  <div class="blk heavy" style="top:810px;font-size:96px;color:var(--oliva)" id="s7-b">TU VENDEDOR</div>
  <div class="blk heavy" style="top:920px;font-size:190px;color:var(--crema)" id="s7-c">24 HS</div>
</div>

<!-- 8 · CIERRE 50.0–60 -->
<div id="s8" class="clip bg" data-start="50" data-duration="10" data-track-index="1" data-track-kind="graphics" style="background:var(--crema)">
  <div class="blk" style="top:240px;color:var(--bordo)" id="s8-lg">{LOGO}</div>
  <div class="blk" style="top:440px" id="s8-w"><span class="serif-b" style="font-size:120px;color:var(--tinta)">VÉRTICE</span> <span class="serif" style="font-size:76px;color:var(--bordo)">studio</span></div>
  <div class="blk heavy" style="top:640px;font-size:64px;color:var(--bordo)" id="s8-a">¿Tu empresa todavía<br>no tiene web?</div>
  <div class="blk" style="top:860px" id="s8-c"><span id="s8-cta" style="display:inline-block;padding:28px 52px;border-radius:60px;background:var(--bordo);color:var(--crema);font-weight:800;font-size:54px">Escribinos por DM</span></div>
  <div class="blk" style="top:1030px;font-weight:700;font-size:40px;color:var(--bordo)" id="s8-h">@somos.verticestudio</div>
</div>

<!-- SUBTÍTULOS -->
<div id="caps" data-track-kind="captions" style="position:absolute;inset:0;z-index:30">
{chr(10).join(cap_html)}
</div>

<img id="paper" class="clip" src="assets/img/papel.jpg" alt="" data-start="0" data-duration="{END}" data-track-index="2" data-layout-ignore style="z-index:40" />

<audio id="mezcla" src="assets/mezcla.mp3" data-start="0" data-duration="59.9" data-track-index="6" data-volume="1"></audio>
{chr(10).join(SFX)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
const IN = (sel, t, from) => tl.fromTo(sel, Object.assign({{opacity:0, y:40}}, from||{{}}), {{opacity:1, y:0, x:0, scale:1, duration:0.4, ease:"expo.out"}}, t);
const STK = (sel, t, r) => tl.fromTo(sel, {{opacity:0, scale:1.5, rotation:r*2.5}}, {{opacity:1, scale:1, rotation:r, duration:0.4, ease:"back.out(1.7)"}}, t);

// 1
tl.fromTo("#s1-t", {{opacity:0, scale:0.85}}, {{opacity:1, scale:1, duration:0.4, ease:"expo.out"}}, 1.0); IN("#s1-s", 1.05, {{y:0, scale:0.9}});

{"".join(ty1js)}
tl.fromTo("#cr1", {{opacity:1}}, {{opacity:0, duration:0.25, repeat:8, yoyo:true, ease:"none"}}, 3.1);
STK("#s1-k", 3.65, -5);
// 2a
tl.fromTo("#s2a-w", {{scale:1.12}}, {{scale:1, duration:2.7, ease:"power1.out"}}, 5.2);
IN("#s2a-t", 5.75);
// 2b
IN("#s2b-t", 7.95);
STK("#ch1", 8.0, -4); STK("#ch2", 8.55, 3); STK("#ch3", 10.1, -3);
[["#r1",8.1],["#r2",8.25],["#r3",8.4]].forEach(([s,t],i)=>{{ tl.fromTo(s,{{opacity:0,y:120}},{{opacity:1,y:0,duration:0.45,ease:"expo.out"}},t); }});
STK("#s2b-no", 11.15, -3);
tl.to("#r1", {{backgroundColor:"#65023d", duration:0.25}}, 12.1);
tl.to("#r1 .rtit, #r1 .rurl", {{color:"#f5f0e8", duration:0.25}}, 12.1);
tl.to("#r1", {{scale:1.05, duration:0.25, ease:"back.out(2)"}}, 12.1);
// 3
tl.fromTo("#s3-ig", {{y:0, scale:1.06, transformOrigin:"50% 0%"}}, {{y:-60, scale:1, duration:3.6, ease:"power1.out"}}, 13.7);
tl.fromTo("#s3-card", {{opacity:0, y:80}}, {{opacity:1, y:0, duration:0.45, ease:"expo.out"}}, 13.95);
tl.to("#s3-rect", {{strokeDashoffset:0, duration:0.7, ease:"power2.inOut"}}, 14.2);
IN("#s3-w", 14.15); IN("#s3-l", 15.2);
// 4
IN("#ph", 17.35, {{y:200}});
tl.fromTo("#wb-img", {{y:0}}, {{y:-1180, duration:3.2, ease:"power2.inOut"}}, 19.2);
tl.to("#wb-img", {{y:-2300, duration:2.4, ease:"power2.inOut"}}, 22.6);
tl.to("#wb-img", {{y:-3263, duration:2.4, ease:"power2.inOut"}}, 25.3);
STK("#tg1", 19.0, -6); STK("#tg2", 19.5, 5); STK("#tg3", 21.95, -4); STK("#tg4", 23.35, 6); STK("#tg5", 24.7, -3);
tl.fromTo("#wb-tap", {{opacity:0, scale:1.6}}, {{opacity:1, scale:1, duration:0.15, ease:"power2.out"}}, 28.2);
tl.to("#wb-tap", {{opacity:0, scale:1.4, duration:0.35, ease:"power2.out"}}, 28.4);
// 5
tl.fromTo("#s5-card", {{opacity:0, y:60}}, {{opacity:1, y:0, duration:0.45, ease:"expo.out"}}, 29.25); IN("#s5-a", 29.4); IN("#s5-b", 32.45, {{scale:1.3, y:0}}); IN("#s5-c", 33.45, {{scale:1.3, y:0}});
tl.to("#s5-up", {{strokeDashoffset:0, duration:0.5, ease:"power2.inOut"}}, 33.8);
// 6
IN("#s6-s", 34.4, {{y:0, scale:0.9}});
{"".join(ty2js)}
tl.fromTo("#s6-tabs", {{opacity:0}}, {{opacity:1, duration:0.3}}, 35.55); IN("#r4", 35.6, {{y:120}}); IN("#r5", 35.7, {{y:120}});
tl.to("#r4", {{y:220, opacity:0.45, duration:0.5, ease:"power3.inOut"}}, 36.25);
tl.to("#r5", {{y:-220, duration:0.5, ease:"power3.inOut"}}, 36.25);
STK("#s6-n1", 36.6, 6); tl.to("#r4", {{opacity:0, duration:0.3}}, 37.2);
STK("#nd1", 37.45, -3); tl.fromTo("#ar1", {{opacity:0, x:-30}}, {{opacity:1, x:0, duration:0.3}}, 39.2);
STK("#nd2", 39.45, 3); tl.fromTo("#ar2", {{opacity:0, x:-30}}, {{opacity:1, x:0, duration:0.3}}, 42.2);
STK("#nd3", 42.5, -3);
// 7
tl.fromTo("#s7-web", {{y:0}}, {{y:-3600, duration:6.35, ease:"none"}}, 43.65);
IN("#s7-a", 43.75);
tl.fromTo("#s7-clk", {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.45, ease:"back.out(1.6)"}}, 45.9);
tl.fromTo("#s7-m", {{rotation:0, svgOrigin:"150 150"}}, {{rotation:1440, svgOrigin:"150 150", duration:4, ease:"power1.inOut"}}, 45.95);
tl.fromTo("#s7-h", {{rotation:0, svgOrigin:"150 150"}}, {{rotation:120, svgOrigin:"150 150", duration:4, ease:"power1.inOut"}}, 45.95);
tl.fromTo("#s7-card", {{opacity:0, scaleY:0.6}}, {{opacity:1, scaleY:1, duration:0.4, ease:"expo.out"}}, 46.7); IN("#s7-b", 46.8); IN("#s7-c", 48.95, {{scale:1.4, y:0}});
// 8
tl.fromTo("#s8-lg", {{opacity:0, scale:0.5, rotation:-25}}, {{opacity:1, scale:1, rotation:0, duration:0.5, ease:"back.out(1.5)"}}, 50.05);
IN("#s8-w", 50.25); IN("#s8-a", 50.9);
tl.fromTo("#s8-cta", {{opacity:0, scale:0.8, y:30}}, {{opacity:1, scale:1, y:0, duration:0.4, ease:"back.out(1.6)"}}, 54.5);
IN("#s8-h", 54.7);
tl.to("#s8-cta", {{scale:0.94, duration:0.08, ease:"power2.in"}}, 55.4);
tl.to("#s8-cta", {{scale:1, duration:0.2, ease:"back.out(2)"}}, 55.48);

// subtítulos
{chr(10).join(cap_js)}
window.__timelines["main"] = tl;
</script>
</body>
</html>
'''
open(os.path.join(D, "index.html"), "w").write(HTML)
print(len(groups), "frases")
