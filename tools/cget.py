"""python3 cget.py name "File name.jpg" ... -> img/name.jpg via direct upload.wikimedia.org thumb (no API)"""
import sys, os, hashlib, urllib.parse, subprocess, time
UA = 'DocResearch/1.0 (documentary licensing check)'
a = sys.argv[1:]
for name, fn in zip(a[::2], a[1::2]):
    fn = fn.replace('File:', '').replace(' ', '_'); h = hashlib.md5(fn.encode()).hexdigest(); q = urllib.parse.quote(fn)
    out = f'img/{name}.jpg'
    urls = [f'https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/1920px-{q}' + ('.jpg' if fn.lower().endswith('.png') else ''),
            f'https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}']
    ok = False
    for u in urls:
        for t in range(3):
            rc = subprocess.call(['curl', '-s', '-L', '-f', '-m', '120', '-A', UA, '-o', out + '.tmp', u])
            if rc == 0 and os.path.getsize(out + '.tmp') > 5000: ok = True; break
            if rc == 22: break
            time.sleep(15)
        if ok: break
    if not ok: print(name, 'FAILED'); continue
    os.system(f'ffmpeg -v error -y -i "{out}.tmp" -vf "scale=\'min(2200,iw)\':-2" -q:v 3 "{out}" && rm -f "{out}.tmp"'); print(name, 'ok', flush=True); time.sleep(3)
