"""Uso: python3 build.py episodios/ep01.json <dir_modelos_kokoro>   -> index.html y voz"""
import sys, os, json, html
from kokoro_onnx import Kokoro
import soundfile as sf
H = os.path.dirname(os.path.abspath(__file__))
ep = json.load(open(sys.argv[1])); m = sys.argv[2]
k = Kokoro(f"{m}/kokoro-v1.0.onnx", f"{m}/voices-v1.0.bin")
os.makedirs(f"{H}/assets/voz", exist_ok=True)
e = html.escape
body, js, t = [], [], 0.0
for i, s in enumerate(ep["escenas"]):
    a, r = k.create(s["voz"], voice="em_alex", lang="es", speed=1.0)
    sf.write(f"{H}/assets/voz/e{i}.wav", a, r)
    d = len(a) / r; last = i == len(ep["escenas"]) - 1; dur = d + (1.6 if last else .4)
    inner = f'<p class="up">{e(s["arriba"])}</p>'
    if s["tipo"] == "lista":
        inner += "".join(f'<div class="it">{e(x)}</div>' for x in s["items"])
    else:
        size = 340 if len(s["grande"]) <= 4 else 140
        inner += f'<h1 style="font-size:{size}px">{e(s["grande"])}</h1>'
        if s.get("abajo"): inner += f'<p class="down">{e(s["abajo"])}</p>'
    body.append(f'<div id="s{i}" class="clip sc" data-start="{t:.3f}" data-duration="{dur-.001:.3f}" data-track-index="1"><div class="in">{inner}</div></div>')
    body.append(f'<audio id="v{i}" class="clip" src="assets/voz/e{i}.wav" data-start="{t:.3f}" data-duration="{d:.3f}" data-track-index="5"></audio>')
    js.append(f'tl.from("#s{i} .up",{{opacity:0,y:40,duration:.4,ease:"power3.out"}},{t:.3f});')
    if s["tipo"] == "lista":
        js.append(f'tl.from("#s{i} .it",{{opacity:0,x:-160,duration:.45,ease:"power3.out",stagger:{d*.25:.3f}}},{t+d*.22:.3f});')
    else:
        js.append(f'tl.from("#s{i} h1",{{opacity:0,scale:1.6,duration:.6,ease:"power4.out"}},{t+.25:.3f});')
        js.append(f'tl.to("#s{i} h1",{{scale:1.06,duration:{d-1:.3f},ease:"none"}},{t+.9:.3f});')
        if s.get("abajo"): js.append(f'tl.from("#s{i} .down",{{opacity:0,y:40,duration:.4}},{t+d*.45:.3f});')
    t += dur
total = round(t, 2)
font = lambda n, f, w: f"@font-face{{font-family:{n};font-weight:{w};src:url(assets/fonts/{f}.woff2)}}"
page = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><style>
{font("Fig","figtree-latin-400-normal",400)}{font("Fig","figtree-latin-700-normal",700)}{font("Arch","archivo-black-latin-400-normal",400)}
*{{margin:0;padding:0;box-sizing:border-box}}
body,#root{{width:1080px;height:1920px;overflow:hidden;background:#11131a;color:#f4efe6;font-family:Fig,sans-serif}}
#root{{position:relative}}
.sc{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
.in{{position:absolute;left:100px;right:100px;top:420px;bottom:420px;display:flex;flex-direction:column;justify-content:center;gap:44px;text-align:center}}
.up,.down{{font-size:66px;line-height:1.2}}
.up{{font-weight:700;color:#8ec5f4}}
h1{{font-family:Arch;font-weight:400;line-height:1.05}}
.it{{font-size:62px;font-weight:700;background:#1f2433;border-left:14px solid #8ec5f4;border-radius:18px;padding:44px 36px;text-align:left}}
#tag{{position:absolute;left:100px;right:100px;top:240px;text-align:center;font-size:40px;font-weight:700;letter-spacing:4px;color:#c9c4ba}}
#bar{{position:absolute;left:100px;top:320px;width:880px;height:10px;background:#f4efe6;transform-origin:left}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{total}">
<div id="tag">PERONISMO EN 30 DÍAS · EP. {ep["num"]}</div><div id="bar"></div>
{chr(10).join(body)}
</div>
<script src="assets/gsap.min.js"></script><script>
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#bar",{{scaleX:0}},{{scaleX:1,duration:{total},ease:"none"}},0);
{chr(10).join(js)}
window.__timelines=window.__timelines||{{}};window.__timelines.main=tl;
</script></body></html>'''
open(f"{H}/index.html", "w").write(page)
print("total", total)
