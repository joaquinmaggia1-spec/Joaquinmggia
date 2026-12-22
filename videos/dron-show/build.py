"""Genera la voz y el index.html. Uso:
  python3 build.py kokoro <dir_modelos>      (voz provisoria, local)
  python3 build.py eleven "Joaquin mejorada" (requiere acceso a la API de ElevenLabs)
"""
import sys, os, json, wave, subprocess, urllib.request, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
# [locución, subtítulos (*palabra* = recuadrada)]
LINES = [
 ("Eso que ves en el cielo no son fuegos artificiales. Son cientos de drones.", ["Eso que ves en el cielo", "no son fuegos *artificiales*.", "Son cientos de *drones*."]),
 ("Cada uno lleva una luz, y funciona como un píxel de una pantalla gigante.", ["Cada uno lleva una *luz*,", "y funciona como un *píxel* de una pantalla gigante."]),
 ("Primero se diseña todo en una computadora. Cada figura, cada color y cada movimiento.", ["Primero se diseña todo en una *computadora*.", "Cada figura, cada *color* y cada movimiento."]),
 ("Después, el programa le da a cada dron su propio recorrido, segundo por segundo, sin que se choquen.", ["Después, el programa le da a cada dron", "su propio *recorrido*, segundo por segundo,", "sin que se *choquen*."]),
 ("Antes de despegar se acomodan en el piso, en filas, como un ejército de juguete.", ["Antes de despegar se acomodan en el *piso*,", "en filas, como un *ejército* de juguete."]),
 ("Usan un GPS de precisión, que los ubica con un margen de pocos centímetros.", ["Usan un GPS de *precisión*,", "que los ubica con un margen de pocos *centímetros*."]),
 ("No se miran entre ellos. Cada uno sigue su recorrido con el mismo reloj, y así aparece la figura.", ["No se miran entre ellos.", "Cada uno sigue su recorrido con el mismo *reloj*,", "y así aparece la *figura*."]),
 ("¿Qué figura pondrías vos en el cielo? Contame en los comentarios.", ["¿Qué *figura* pondrías vos en el cielo?", "Contame en los *comentarios*."]),
]
def tts(mode, arg):
    out = f"{HERE}/assets/voz"; os.makedirs(out, exist_ok=True)
    if mode == "kokoro":
        from kokoro_onnx import Kokoro
        import soundfile as sf
        k = Kokoro(f"{arg}/kokoro-v1.0.onnx", f"{arg}/voices-v1.0.bin")
    else:
        key = os.environ.get("ELEVENLABS_API_KEY", "proxy-injected")
        def call(url, body=None):
            req = urllib.request.Request("https://api.elevenlabs.io" + url,
                data=json.dumps(body).encode() if body else None,
                headers={"xi-api-key": key, "Content-Type": "application/json"})
            return urllib.request.urlopen(req).read()
        found = json.loads(call("/v2/voices?search=" + urllib.parse.quote(arg)))["voices"]
        vid = next(v["voice_id"] for v in found if v["name"].lower() == arg.lower())
    durs = []
    for i, (text, _) in enumerate(LINES):
        path = f"{out}/l{i}.wav"
        if mode == "kokoro":
            a, r = k.create(text, voice="em_alex", lang="es", speed=1.05); sf.write(path, a, r)
        else:
            mp3 = f"{out}/l{i}.mp3"
            open(mp3, "wb").write(call(f"/v1/text-to-speech/{vid}", {"text": text, "model_id": "eleven_multilingual_v2"}))
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mp3, path], check=True)
        with wave.open(path) as w: durs.append(w.getnframes() / w.getframerate())
    return durs
durs = tts(sys.argv[1], sys.argv[2])
scenes, t = [], 0.0
for d in durs:
    scenes.append({"s": round(t, 3), "a": round(d, 3), "d": round(d + .35, 3)}); t += round(d + .35, 3)
total = round(t + 1.6, 2)
caps, audio = [], []
for i, ((_, parts), sc) in enumerate(zip(LINES, scenes)):
    audio.append(f'<audio id="v{i}" class="clip" src="assets/voz/l{i}.wav" data-start="{sc["s"]}" data-duration="{sc["a"]}" data-track-index="5"></audio>')
    n = sum(len(p) for p in parts); c = sc["s"]
    for j, p in enumerate(parts):
        d = sc["a"] * len(p) / n
        if j == len(parts) - 1: d = (total if i == len(LINES) - 1 else sc["s"] + sc["d"]) - c - .01
        h = p.split("*"); html = "".join(f"<b>{x}</b>" if k % 2 else x for k, x in enumerate(h))
        caps.append(f'<div id="c{i}_{j}" class="clip cap" data-start="{c:.3f}" data-duration="{d - .001:.3f}" data-track-index="3"><span>{html}</span></div>')
        c += d
tpl = open(f"{HERE}/template.tpl").read()
for k, v in {"__TOTAL__": str(total), "__CAPS__": "\n".join(caps), "__AUDIO__": "\n".join(audio), "__SCENES__": json.dumps(scenes)}.items():
    tpl = tpl.replace(k, v)
open(f"{HERE}/index.html", "w").write(tpl)
print("total", total, [s["d"] for s in scenes])
