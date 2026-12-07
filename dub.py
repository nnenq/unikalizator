"""Lip-match narrator voice to a talking-head clip.
python3 dub.py KEY [KEY...]   (in project dir; clips/KEY.mp4 must exist, vo/NNN.wav = Kokoro line for KEY)
Aligns Kokoro words to the clip's spoken words (faster-whisper word timestamps + difflib anchors),
stretches each piece with ffmpeg rubberband (tempo within [0.88, 1.30]), pads/trims to clip length,
loudnorms to -16 LUFS and overwrites vo/NNN.wav (original kept as dub/KEY_kk.wav)."""
import os, sys, json, re, subprocess, difflib, importlib.util, shutil
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel
P = os.getcwd(); SR = 24000
spec = importlib.util.spec_from_file_location('script', os.path.join(P, 'script.py')); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
IDX = {k: i for i, (k, _, _) in enumerate(S.S)}
os.makedirs('dub', exist_ok=True)
M = WhisperModel('small.en', compute_type='int8')
def norm(w): return re.sub(r'[^a-z0-9]', '', w.lower())
def words(a):
    segs, _ = M.transcribe(a.astype(np.float32), word_timestamps=True, language='en')
    out = []
    for s in segs:
        for w in s.words:
            n = norm(w.word)
            if n: out.append((n, w.start, w.end))
    return out
def load16(path):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32)
def stretch(x, tempo):
    if abs(tempo - 1) < 0.01 or len(x) < 400: return x
    sf.write('/tmp/_d_in.wav', x, SR)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/_d_in.wav', '-af', f'rubberband=tempo={tempo:.4f}:transients=smooth:formant=preserved', '/tmp/_d_out.wav'], check=True)
    y, _ = sf.read('/tmp/_d_out.wav', dtype='float32'); return y
for key in sys.argv[1:]:
    i = IDX[key]; vo = f'vo/{i:03d}.wav'; kk = f'dub/{key}_kk.wav'
    if not os.path.exists(kk): shutil.copy(vo, kk)
    k24, sr = sf.read(kk, dtype='float32'); assert sr == SR
    clip = f'clips/{key}.mp4'
    L = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', clip], capture_output=True, text=True).stdout)
    cw = words(load16(clip)); kw = words(load16(kk))
    sm = difflib.SequenceMatcher(a=[w[0] for w in kw], b=[w[0] for w in cw], autojunk=False)
    anchors = [(0.0, 0.0)]
    for blk in sm.get_matching_blocks():
        for j in range(blk.size):
            a, b = kw[blk.a + j], cw[blk.b + j]
            if a[1] - anchors[-1][0] >= 0.4 and b[1] - anchors[-1][1] >= 0.4: anchors.append((a[1], b[1]))
    kend = len(k24) / SR
    last_c = cw[-1][2] if cw else L
    anchors.append((kend, max(anchors[-1][1] + 0.3, min(L, last_c + 0.25))))
    out = []; t_out = 0.0; info = []
    for (a0, b0), (a1, b1) in zip(anchors, anchors[1:]):
        if a1 - a0 <= 0.02: continue
        if b0 > t_out + 0.01: out.append(np.zeros(int((b0 - t_out) * SR), np.float32)); t_out = b0
        piece = k24[int(a0 * SR):int(a1 * SR)]
        want = max(0.05, b1 - t_out); tempo = (a1 - a0) / want
        tempo = min(1.30, max(0.88, tempo))
        y = stretch(piece, tempo); out.append(y); t_out += len(y) / SR; info.append(round(tempo, 2))
    y = np.concatenate(out) if out else k24
    n = int(L * SR)
    y = y[:n] if len(y) > n else np.concatenate([y, np.zeros(n - len(y), np.float32)])
    fade = int(0.03 * SR); y[-fade:] *= np.linspace(1, 0, fade)
    sf.write(f'dub/{key}_v.wav', y, SR, subtype='PCM_16')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'dub/{key}_v.wav', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', str(SR), '-ac', '1', vo], check=True)
    print(key, 'clip', round(L, 2), 'kokoro', round(kend, 2), 'anchors', len(anchors) - 2, 'tempos', info, flush=True)
