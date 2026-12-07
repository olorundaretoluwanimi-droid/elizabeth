#!/usr/bin/env python3
"""commons_get.py <titles file>: download each Commons file (≤ 3000 px wide, as JPEG/PNG) → raw/c_<k>.<ext>, and log licence/author/page to SOURCES.jsonl.
Only free licences are kept (public domain, CC0, CC BY, CC BY-SA); anything else is skipped and reported."""
import json, urllib.request, urllib.parse, sys, os, time, re
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D)
H = {'User-Agent': 'lemo-film-research/1.0 (documentary research)'}
T = [l.strip() for l in open(sys.argv[1], encoding='utf-8') if l.strip() and not l.startswith('#')]
idx = {}   # title → k from the thumbnail index, so names match the preview sheets
for ln in open('research/thumbs_commons/index.txt', encoding='utf-8'):
    p = ln.rstrip('\n').split('\t')
    if len(p) >= 4: idx[p[3]] = p[0]
done = {json.loads(l).get('page') for l in open('SOURCES.jsonl', encoding='utf-8')} if os.path.exists('SOURCES.jsonl') else set()
log = open('SOURCES.jsonl', 'a', encoding='utf-8')
def ok(lic): return bool(re.search(r'no restrictions|public domain|pd|cc0|cc by(-sa)? ?\d|cc-by', (lic or '').lower())) and 'nc' not in (lic or '').lower() and 'nd' not in (lic or '').lower().replace('and', '')
for i in range(0, len(T), 20):
    p = {'action': 'query', 'titles': '|'.join('File:' + t for t in T[i:i + 20]), 'prop': 'imageinfo', 'iiprop': 'url|extmetadata|size|mime', 'iiurlwidth': 1920, 'format': 'json'}
    for a in range(6):
        try: d = json.load(urllib.request.urlopen(urllib.request.Request('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(p), headers=H), timeout=60)); break
        except Exception: time.sleep(8)
    for pg in d['query']['pages'].values():
        t = pg['title'][5:]; ii = (pg.get('imageinfo') or [{}])[0]; m = ii.get('extmetadata', {})
        lic = m.get('LicenseShortName', {}).get('value', ''); art = re.sub('<[^>]+>', '', m.get('Artist', {}).get('value', '')).strip()
        page = ii.get('descriptionurl'); k = idx.get(t, 'x' + str(abs(hash(t)) % 10000))
        if page in done: continue
        if not ok(lic): print('SKIP licence', lic, '|', t); continue
        url = ii.get('thumburl') if ii.get('width', 0) > 1920 or ii.get('mime', '').endswith(('tiff', 'svg+xml')) else ii.get('url')
        ext = '.png' if url.lower().endswith('.png') or ii.get('mime', '').endswith('svg+xml') else '.jpg'
        out = f'raw/c_{k}{ext}'
        for a in range(5):
            try: open(out, 'wb').write(urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=120).read()); break
            except Exception as e: time.sleep(30); err = e
        else: print('FAIL', t, err); continue
        log.write(json.dumps(dict(name=f'c_{k}', file=out, page=page, license=lic, credit=f'{t.rsplit(".", 1)[0]} — {art or "unknown"}, Wikimedia Commons', title=t), ensure_ascii=False) + '\n'); log.flush()
        print(k, lic, '|', t[:70]); time.sleep(4)
