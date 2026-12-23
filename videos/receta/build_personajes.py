"""Uso: python3 build_personajes.py episodios/ep01.json <dir_modelos_kokoro>  -> index.html y voz"""
import sys, os, json, html
import numpy as np
from kokoro_onnx import Kokoro
import soundfile as sf
H = os.path.dirname(os.path.abspath(__file__))
ep = json.load(open(sys.argv[1])); m = sys.argv[2]
k = Kokoro(f"{m}/kokoro-v1.0.onnx", f"{m}/voices-v1.0.bin")
os.makedirs(f"{H}/assets/voz", exist_ok=True)
def trozos(txt, maxc=32):
    out, cur = [], ""
    for w in txt.split():
        if cur and len(cur) + len(w) + 1 > maxc: out.append(cur); cur = ""
        cur = (cur + " " + w).strip()
        if cur[-1] in ".?!:" or (cur[-1] == "," and len(cur) > 20): out.append(cur); cur = ""
    if cur: out.append(cur)
    return out
def apretar(a, r, maxp=0.12):
    # recorta silencios del principio y el final, y acorta las pausas internas
    w = r // 100; on = [np.abs(a[j:j+w]).max() > 0.015 for j in range(0, len(a), w)]
    first = on.index(True); last = len(on) - on[::-1].index(True)
    out, quiet = [], 0
    for j in range(first, min(last + 3, len(on))):
        quiet = 0 if on[j] else quiet + 1
        if quiet <= maxp * 100: out.append(a[j*w:(j+1)*w])
    return np.concatenate(out), r
sc, audio, subs, t = [], [], [], 0.0
voces = [k.create(x["voz"], voice="em_alex", lang="es", speed=1.14) for x in ep["escenas"]]
voces = [apretar(*v) for v in voces]
extra = max(0, (ep.get("total", 0) - 1.6 - sum(len(a) / r + .4 for a, r in voces) + .4) / len(voces)) if ep.get("total") else 0
for i, s in enumerate(ep["escenas"]):
    a, r = voces[i]
    sf.write(f"{H}/assets/voz/e{i}.wav", a, r)
    d = len(a) / r
    step = r // 12
    rms = [float(np.sqrt(np.mean(a[j:j+step] ** 2))) for j in range(0, len(a), step)]
    top = max(rms) or 1
    dur = d + (0.7 if i == len(ep["escenas"]) - 1 else 0.08)
    sc.append({"s": round(t, 3), "a": round(d, 3), "d": round(dur, 3), "m": [round(min(1, x / top * 1.6), 2) for x in rms]})
    audio.append(f'<audio id="v{i}" class="clip" src="assets/voz/e{i}.wav" data-start="{t:.3f}" data-duration="{d:.3f}" data-track-index="5"></audio>')
    partes = trozos(s["voz"]); n = sum(len(x) for x in partes); c = t
    for j, x in enumerate(partes):
        cd = d * len(x) / n if j < len(partes) - 1 else t + dur - c - .01
        subs.append(f'<div id="c{i}_{j}" class="clip cap" data-start="{c:.3f}" data-duration="{cd - .001:.3f}" data-track-index="3"><span>{html.escape(x)}</span></div>')
        c += cd
    t += dur
total = round(t, 2)
if ep.get("total"): assert total <= ep["total"], f"locución demasiado larga: {total}"
page = open(f"{H}/personajes.tpl").read()
dib, anima = open(f"{H}/episodios/{ep.get('dibujo', 'ep%02d.js' % ep['num'])}").read().split("//---TIEMPOS---")
page = page.replace("__DIBUJO__", dib).replace("__ANIMA__", anima)
for key, val in {"__TOTAL__": str(total), "__AUDIO__": "\n".join(audio), "__SCENES__": json.dumps(sc), "__NUM__": str(ep["num"]), "__SUBS__": "\n".join(subs)}.items():
    page = page.replace(key, val)
open(f"{H}/index.html", "w").write(page)
print("total", total)
