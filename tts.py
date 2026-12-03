"""Narration: python3 tts.py  (in project dir; uses script.S, PRON and optional VOICE_CFG from plan).
VOICE_CFG = 'ray' -> kokoro-onnx settings from /root/docengine/voices/ray.json; otherwise Piper (ryan)."""
import os, sys, json, subprocess, wave, importlib.util
from concurrent.futures import ThreadPoolExecutor
P = os.getcwd()
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(P, n + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
S = load('script').S
PL = load('plan')
PRON = getattr(PL, 'PRON', [])
VC = getattr(PL, 'VOICE_CFG', None)
os.makedirs('vo', exist_ok=True)
if VC:
    C = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'voices', VC + '.json')))
    from kokoro_onnx import Kokoro
    import numpy as np, soundfile as sf
    K = Kokoro(C['model_file'], C['voices_file'])
def norm(raw, out, C):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', f"loudnorm=I={C['target_lufs']}:TP={C['true_peak_db']}:LRA=11", '-ar', str(C['sample_rate']), '-ac', '1', out], check=True)
def gen(i):
    k, v, t = S[i]
    for a, b in PRON: t = t.replace(a, b)
    out = f'vo/{i:03d}.wav'
    if not os.path.exists(out):
        if VC:
            a, sr = K.create(t, voice=C['voice'], speed=C['speed'], lang=C['lang'], sentence_pause=C['sentence_pause'], clause_pause=C['clause_pause'])
            sf.write(out + '.raw.wav', a, sr, subtype='PCM_16'); norm(out + '.raw.wav', out, C); os.remove(out + '.raw.wav')
        else:
            subprocess.run(['piper', '-m', os.environ.get('VOICE', '/root/vk/ryan.onnx'), '--length_scale', '1.28', '--sentence_silence', '0.75', '-f', out], input=t.encode(), check=True, capture_output=True)
    w = wave.open(out); return w.getnframes() / w.getframerate()
if VC: d = [gen(i) for i in range(len(S))]
else:
    with ThreadPoolExecutor(4) as ex: d = list(ex.map(gen, range(len(S))))
json.dump({'durs': d, 'lines': [list(x) for x in S]}, open('vo/vo.json', 'w'))
print(len(d), round(sum(d) / 60, 2), 'min')
