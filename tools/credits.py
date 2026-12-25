"""python3 credits.py  (in project dir) -> photo_credits.txt from images used in plan.PLAN"""
import runpy, json, os, collections
g = runpy.run_path('plan.py'); used = set()
for seq in g['PLAN'].values():
    for v in seq:
        if isinstance(v, tuple) and isinstance(v[2], dict):
            for f in ('img', 'bgimg'):
                n = v[2].get(f)
                if n and n != 'dark': used.add(n)
by = collections.defaultdict(list)
for n in sorted(used):
    p = f'img/{n}.lic'
    if not os.path.exists(p): print('NO LIC', n); continue
    d = json.load(open(p)); by[d['lic']].append(d['author'].strip())
with open('photo_credits.txt', 'w') as f:
    for lic in sorted(by):
        f.write(f'{lic}: ' + ', '.join(sorted(set(by[lic]), key=str.lower)) + '\n')
print(len(used), {k: len(v) for k, v in by.items()})
