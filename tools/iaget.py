"""python3 iaget.py ID [ID...] -> clips/src_ID.mp4 (best mp4 <= 720p) + prints license"""
import sys, json, urllib.request, os, subprocess
os.makedirs('clips', exist_ok=True)
for ident in sys.argv[1:]:
    m = json.load(urllib.request.urlopen(f'https://archive.org/metadata/{ident}', timeout=60))
    md = m.get('metadata', {}); files = m.get('files', [])
    lic = md.get('licenseurl', '') or md.get('rights', '')
    vids = [f for f in files if f['name'].lower().endswith(('.mp4', '.ogv', '.mpeg', '.avi', '.mov')) and int(f.get('size', 0) or 0) > 0]
    vids.sort(key=lambda f: (0 if f['name'].endswith('.mp4') else 1, abs(int(f.get('size', 0)) - 150e6)))
    out = f'clips/src_{ident}.mp4'
    print(ident, '|', str(md.get('title'))[:60], '|', md.get('year') or md.get('date'), '|', lic, '|', md.get('collection'), flush=True)
    if os.path.exists(out) or not vids: continue
    f = vids[0]; url = f'https://archive.org/download/{ident}/{urllib.request.quote(f["name"])}'
    subprocess.call(['curl', '-s', '-L', '-f', '-m', '1500', '-o', out + '.tmp', url])
    subprocess.call(['ffmpeg', '-v', 'error', '-y', '-i', out + '.tmp', '-an', '-vf', 'scale=-2:540,fps=30', '-c:v', 'libx264', '-crf', '22', '-preset', 'veryfast', out])
    os.remove(out + '.tmp'); print('  got', f['name'], round(int(f.get('size', 0)) / 1e6), 'MB', flush=True)
