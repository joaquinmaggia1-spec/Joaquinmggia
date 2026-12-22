"""Genera la voz y el index.html. Uso:
  python3 build.py kokoro <dir_modelos>      (voz provisoria, local)
  python3 build.py eleven "Joaquin mejorada" (requiere acceso a la API de ElevenLabs)
"""
import sys, os, json, wave, subprocess, urllib.request, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
# [locución, subtítulos (*palabra* = recuadrada)]
LINES = [
 ("Así ve tu local la gente que pasa por la vereda. Y así se ve desde arriba.", ["Así ve tu local la gente que pasa por la *vereda*.", "Y así se ve desde *arriba*."]),
 ("Con un dron, en una sola toma se entiende el tamaño, la ubicación y todo lo que hay alrededor.", ["Con un *dron*, en una sola toma se entiende", "el *tamaño*, la *ubicación* y todo lo que hay alrededor."]),
 ("Si tenés una inmobiliaria, el comprador ve el terreno completo, el patio, la pileta y a cuántas cuadras está la plaza, antes de ir a visitar.", ["Si tenés una *inmobiliaria*,", "el comprador ve el terreno completo,", "el patio, la *pileta* y dónde está la plaza,", "antes de ir a visitar."]),
 ("Si estás en obra, filmás siempre desde el mismo punto y tu cliente ve cómo avanza, sin subirse a un andamio.", ["Si estás en *obra*, filmás siempre desde el mismo punto", "y tu cliente ve cómo *avanza*, sin subirse a un andamio."]),
 ("Si organizás eventos, mostrás el predio armado, el escenario y la convocatoria. Ese video te sirve para vender el próximo.", ["Si organizás *eventos*, mostrás el predio armado,", "el escenario y la *convocatoria*.", "Ese video te sirve para vender el próximo."]),
 ("Y si tenés un campo, recorrés lotes, aguadas y caminos en pocos minutos, y ves lo que desde la camioneta no se ve.", ["Y si tenés un *campo*, recorrés lotes, aguadas y caminos", "en pocos minutos,", "y ves lo que desde la *camioneta* no se ve."]),
 ("Es simple. Coordinamos el día, volamos y te entrego fotos y videos listos para publicar.", ["Es simple. *Coordinamos* el día,", "*volamos*", "y te entrego fotos y videos listos para *publicar*."]),
 ("¿Querés ver tu local desde arriba? Mandame un mensaje y lo coordinamos.", ["¿Querés ver tu local desde *arriba*?", "Mandame un *mensaje* y lo coordinamos."]),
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
            a, r = k.create(text, voice="em_alex", lang="es", speed=1.0); sf.write(path, a, r)
        else:
            mp3 = f"{out}/l{i}.mp3"
            open(mp3, "wb").write(call(f"/v1/text-to-speech/{vid}", {"text": text, "model_id": "eleven_multilingual_v2"}))
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mp3, path], check=True)
        with wave.open(path) as w: durs.append(w.getnframes() / w.getframerate())
    return durs
durs = tts(sys.argv[1], sys.argv[2])
total = 60.0
gap = (total - 1.6 - sum(durs)) / len(durs)
assert gap > 0.1, f"locución demasiado larga: {sum(durs):.1f}s"
scenes, t = [], 0.0
for d in durs:
    scenes.append({"s": round(t, 3), "a": round(d, 3), "d": round(d + gap, 3)}); t += round(d + gap, 3)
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
