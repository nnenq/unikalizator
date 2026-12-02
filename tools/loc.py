"""python3 loc.py search out.json "q1" "q2" ...   (LOC photos JSON, saves thumbs to cand/locth/)
   python3 loc.py get name ITEM_URL ...           (largest jpg -> img/name.jpg, rights -> img/name.lic)"""
import sys, json, os, subprocess, time, urllib.parse, re
UA = 'DocResearch/1.0 (documentary licensing check)'
def jget(url):
    for a in range(4):
        r = subprocess.run(['curl', '-s', '-L', '-m', '60', '-A', UA, url], capture_output=True)
        try: return json.loads(r.stdout)
        except Exception: time.sleep(10 * (a + 1))
    return {}
c = sys.argv[1]
if c == 'search':
    out = sys.argv[2]; res = json.load(open(out)) if os.path.exists(out) else {}
    os.makedirs('cand/locth', exist_ok=True)
    for q in sys.argv[3:]:
        d = jget('https://www.loc.gov/photos/?q=' + urllib.parse.quote(q) + '&fo=json&c=60')
        items = []
        for r in d.get('results', []):
            th = [u for u in (r.get('image_url') or []) if 'jpg' in u]
            if not th: continue
            iid = r['id'].rstrip('/').split('/')[-1]
            items.append(dict(id=iid, url=r['id'], title=str(r.get('title'))[:120], date=r.get('date')))
            tf = f'cand/locth/{iid}.jpg'
            if not os.path.exists(tf): subprocess.call(['curl', '-s', '-m', '30', '-A', UA, '-o', tf, th[0].split('#')[0]])
        res[q] = items; json.dump(res, open(out, 'w'), indent=1); print(q, len(items), flush=True); time.sleep(3)
elif c == 'get':
    os.makedirs('img', exist_ok=True)
    a = sys.argv[2:]
    for name, url in zip(a[::2], a[1::2]):
        d = jget(url.rstrip('/') + '/?fo=json')
        it = d.get('item', {}); rights = ' '.join(it.get('rights_advisory', []) or [])[:200] or str(it.get('rights', ''))[:200]
        imgs = [u for r in d.get('resources', []) for u in ([r.get('image')] if r.get('image') else [])]
        cands = [u for u in (d.get('item', {}).get('image_url') or []) if '.jpg' in u]
        best = None
        for u in cands[::-1]:
            best = u.split('#')[0]; break
        # prefer the full 'v.jpg' or 'r.jpg' file over thumbnails
        files = [f for r in d.get('resources', []) for grp in r.get('files', []) for f in grp]
        jp = [f for f in files if f.get('mimetype') == 'image/jpeg' and f.get('width')]
        if jp:
            jp.sort(key=lambda f: -min(f['width'], 2600) if f['width'] <= 3000 else -1)
            best = jp[0]['url']
        if not best: print(name, 'noimg'); continue
        subprocess.call(['curl', '-s', '-L', '-m', '120', '-A', UA, '-o', f'img/{name}.tmp', best])
        os.system(f'ffmpeg -v error -y -i img/{name}.tmp -vf "scale=\'min(2200,iw)\':-2" -q:v 3 img/{name}.jpg && rm -f img/{name}.tmp')
        open(f'img/{name}.lic', 'w').write(json.dumps(dict(src=url, title=it.get('title', ''), lic=rights or 'LOC', author='Library of Congress')))
        print(name, os.path.getsize(f'img/{name}.jpg') if os.path.exists(f'img/{name}.jpg') else 'FAIL', '|', rights[:80], flush=True); time.sleep(2)
