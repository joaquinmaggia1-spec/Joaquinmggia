"""Uso: python3 build_personajes.py episodios/ep01.json <dir_modelos_kokoro>  -> index.html y voz"""
import sys, os, json
import numpy as np
from kokoro_onnx import Kokoro
import soundfile as sf
H = os.path.dirname(os.path.abspath(__file__))
ep = json.load(open(sys.argv[1])); m = sys.argv[2]
k = Kokoro(f"{m}/kokoro-v1.0.onnx", f"{m}/voices-v1.0.bin")
os.makedirs(f"{H}/assets/voz", exist_ok=True)
sc, audio, t = [], [], 0.0
for i, s in enumerate(ep["escenas"]):
    a, r = k.create(s["voz"], voice="em_alex", lang="es", speed=1.0)
    sf.write(f"{H}/assets/voz/e{i}.wav", a, r)
    d = len(a) / r
    step = r // 12
    rms = [float(np.sqrt(np.mean(a[j:j+step] ** 2))) for j in range(0, len(a), step)]
    top = max(rms) or 1
    dur = d + (1.6 if i == len(ep["escenas"]) - 1 else .4)
    sc.append({"s": round(t, 3), "a": round(d, 3), "d": round(dur, 3), "m": [round(min(1, x / top * 1.6), 2) for x in rms]})
    audio.append(f'<audio id="v{i}" class="clip" src="assets/voz/e{i}.wav" data-start="{t:.3f}" data-duration="{d:.3f}" data-track-index="5"></audio>')
    t += dur
total = round(t, 2)
page = open(f"{H}/personajes.tpl").read()
for key, val in {"__TOTAL__": str(total), "__AUDIO__": "\n".join(audio), "__SCENES__": json.dumps(sc), "__NUM__": str(ep["num"])}.items():
    page = page.replace(key, val)
open(f"{H}/index.html", "w").write(page)
print("total", total)
