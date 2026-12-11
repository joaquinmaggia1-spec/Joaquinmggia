import json,re
w=json.load(open('transcript.json')); w=w if isinstance(w,list) else w['words']
W=[]
for x in w:
    t=x['text'].strip(); s=x['start']; e=x['end']
    t=t.replace('Yjusto','Y justo')
    parts=[p for p in re.split(r'(?<=[.!?,])(?=[¿¡])|(?<=Y) (?=justo)',t) if p]
    parts=[q for p in parts for q in p.split(' ') if q]
    tot=sum(len(p) for p in parts); c=s
    for p in parts:
        d=(e-s)*len(p)/tot; W.append([p,c,c+d]); c+=d
fix={'basket,':'básquet,'}
W=[[fix.get(t,t),s,e] for t,s,e in W]
G=[];cur=[]
for x in W:
    if cur and (len(cur)>=4 or sum(len(y[0])+1 for y in cur)+len(x[0])>19 or x[1]-cur[-1][2]>0.45 or cur[-1][0][-1] in '.,?!'):
        G.append(cur);cur=[]
    cur.append(x)
G.append(cur)
END=50.6
caps=[]
for k,g in enumerate(G):
    s=max(g[0][1]-0.06,0); e=G[k+1][0][1]-0.06 if k+1<len(G) else g[-1][2]+0.5
    e=min(e,g[-1][2]+0.9,END-0.05)
    caps.append((s,e,g))
H='''<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      :root { --lima: #c8f53c; --tinta: #0f1210; --blanco: #ffffff; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: var(--tinta); }
      #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--tinta); font-family: "Montserrat", sans-serif; }
      #v { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 1; }
      .cap { position: absolute; left: 90px; width: 900px; top: 1420px; z-index: 30; text-align: center; opacity: 0;
        font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 64px; line-height: 1.12; color: #fff; text-transform: uppercase;
        letter-spacing: -.01em; text-shadow: 0 4px 0 rgba(0,0,0,.55), 0 10px 30px rgba(0,0,0,.55); }
      .cap .w { display: inline-block; margin: 0 .14em; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="%s" data-width="1080" data-height="1920">
      <video id="v" class="clip" src="assets/video.mp4" data-start="0" data-duration="%s" data-track-index="0" muted playsinline></video>
''' % (END,END)
for i,(s,e,g) in enumerate(caps):
    H+=f'      <div class="cap" id="c{i}">'+''.join(f'<span class="w">{x[0]}</span>' for x in g)+'</div>\n'
H+=f'      <audio id="voz" src="assets/voz.mp3" data-start="0" data-duration="50.41" data-track-index="10" data-volume="1"></audio>\n'
H+='    </div>\n    <script>\n      window.__timelines = window.__timelines || {};\n      const tl = gsap.timeline({ paused: true });\n'
for i,(s,e,g) in enumerate(caps):
    H+=f'      tl.fromTo("#c{i}", {{ opacity: 0, y: 18, scale: 0.96 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.12, ease: "power2.out", immediateRender: false }}, {s:.2f});\n'
    H+=f'      tl.set("#c{i}", {{ opacity: 0 }}, {e:.2f});\n'
    for j,x in enumerate(g):
        H+=f'      tl.fromTo("#c{i} .w:nth-child({j+1})", {{ color: "#ffffff" }}, {{ color: "#c8f53c", duration: 0.08, ease: "power1.out", immediateRender: false }}, {x[1]:.2f});\n'
        if j+1<len(g): H+=f'      tl.to("#c{i} .w:nth-child({j+1})", {{ color: "#ffffff", duration: 0.08 }}, {max(g[j+1][1],x[1]+0.09):.2f});\n'
H+='      window.__timelines["main"] = tl;\n    </script>\n  </body>\n</html>\n'
open('index.html','w').write(H)
for s,e,g in caps: print(f'{s:5.2f}-{e:5.2f}',' '.join(x[0] for x in g))
