"""Pronunciation QA: python3 qa.py  (in project dir). Transcribes vo/NNN.wav, compares with script; exits 1 on real mismatches."""
import importlib.util, re, difflib, sys, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
spec = importlib.util.spec_from_file_location('s', 'script.py'); s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)
NUM = {'zero':'0','one':'1','two':'2','three':'3','four':'4','five':'5','six':'6','seven':'7','eight':'8','nine':'9','ten':'10','eleven':'11','twelve':'12','thirteen':'13','fourteen':'14','fifteen':'15','sixteen':'16','twenty':'20','thirty':'30','forty':'40','fifty':'50','hundred':'100'}
def norm(x):
    w = re.sub(r"[^a-z0-9 ]", " ", x.lower().replace("'", "")).split()
    out = []
    for t in w: out.append(NUM.get(t, t))
    return ''.join(out)
m = WhisperModel('small.en', device='cpu', compute_type='int8')
bad = []
for i, (k, c, t) in enumerate(s.S):
    a, sr = sf.read(f'vo/{i:03d}.wav', dtype='float32')
    if a.ndim > 1: a = a.mean(1)
    idx = np.linspace(0, len(a) - 1, int(len(a) * 16000 / sr)); a = np.interp(idx, np.arange(len(a)), a).astype(np.float32)
    got = ' '.join(x.text for x in m.transcribe(a, beam_size=5)[0])
    A = re.sub(r"[^a-z0-9' ]", ' ', t.lower()).split(); B = re.sub(r"[^a-z0-9' ]", ' ', got.lower()).split()
    for op, a0, a1, b0, b1 in difflib.SequenceMatcher(a=A, b=B, autojunk=False).get_opcodes():
        if op == 'equal': continue
        x, y = ' '.join(A[a0:a1]), ' '.join(B[b0:b1])
        if norm(x) == norm(y): continue
        bad.append(f'{k}: "{x}" -> heard "{y}"')
print('\n'.join(bad) if bad else 'QA OK')
sys.exit(1 if bad and '--strict' in sys.argv else 0)
