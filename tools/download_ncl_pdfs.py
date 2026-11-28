import urllib.request
import urllib.parse
import json
import os
import re
import sys

API = 'https://commons.wikimedia.org/w/api.php'
HEADERS = {'User-Agent': 'JinPingMei-Ontology-Bot/1.0 (https://yejinlei.github.io/The-Plum-in-the-Golden-Vase/)'}
OUT_DIR = r'D:\src\books\金瓶梅詞話_明萬曆國圖本'
os.makedirs(OUT_DIR, exist_ok=True)

# Remove any accidental 01_File
bad_file = os.path.join(OUT_DIR, "01_File")
if os.path.exists(bad_file):
    try:
        os.remove(bad_file)
    except Exception:
        pass

manifest_path = os.path.join(OUT_DIR, 'manifest.json')
if os.path.exists(manifest_path):
    with open(manifest_path, 'r', encoding='utf-8') as f:
        manifest = json.load(f)
else:
    print("Searching Wikimedia Commons for NCL-08629 (Ming Wanli Cihua)...", flush=True)
    url = f"{API}?action=query&list=allpages&apnamespace=6&apprefix=NCL-08629&aplimit=100&format=json&formatversion=2"
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode('utf-8'))
    pages = data.get('query', {}).get('allpages', [])
    titles = [p['title'] for p in pages if p['title'].lower().endswith('.pdf')]
    print(f"Found {len(titles)} PDF volumes.", flush=True)

    manifest = []
    for i in range(0, len(titles), 20):
        batch = titles[i:i+20]
        titles_param = "|".join(batch)
        iurl = f"{API}?action=query&prop=imageinfo&iiprop=url|size&titles={urllib.parse.quote(titles_param)}&format=json&formatversion=2"
        req = urllib.request.Request(iurl, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=30) as resp:
            idata = json.loads(resp.read().decode('utf-8'))
        for page in idata.get('query', {}).get('pages', []):
            if 'imageinfo' in page and page['imageinfo']:
                info = page['imageinfo'][0]
                manifest.append({
                    'title': page['title'],
                    'url': info['url'],
                    'size': info['size'],
                    'mb': round(info['size'] / (1024 * 1024), 2)
                })

# Assign clean filenames 01.pdf .. 34.pdf based on number in title
clean_manifest = []
for item in manifest:
    m = re.search(r'NCL-08629\s*(\d+)', item['title'])
    vol_num = int(m.group(1)) if m else len(clean_manifest) + 1
    item['vol'] = vol_num
    item['filename'] = f"{vol_num:02d}.pdf"
    clean_manifest.append(item)

clean_manifest.sort(key=lambda x: x['vol'])
with open(manifest_path, 'w', encoding='utf-8') as f:
    json.dump(clean_manifest, f, ensure_ascii=False, indent=2)

total_mb = sum(m['mb'] for m in clean_manifest)
print(f"Ready: {len(clean_manifest)} volumes, total {total_mb:.1f} MB -> {OUT_DIR}", flush=True)

for item in clean_manifest:
    filename = item['filename']
    dest = os.path.join(OUT_DIR, filename)
    if os.path.exists(dest) and os.path.getsize(dest) >= item['size'] * 0.99:
        print(f"  [skip] {filename} ({item['mb']} MB) exists.", flush=True)
        continue
    print(f"  [downloading] {filename} ({item['mb']} MB) <- {item['title']}...", flush=True)
    for attempt in range(1, 5):
        try:
            req = urllib.request.Request(item['url'], headers=HEADERS)
            with urllib.request.urlopen(req, timeout=180) as resp, open(dest, 'wb') as out_f:
                while True:
                    chunk = resp.read(65536)
                    if not chunk:
                        break
                    out_f.write(chunk)
            if os.path.exists(dest) and os.path.getsize(dest) >= item['size'] * 0.99:
                print(f"  [ok] {filename} finished.", flush=True)
                break
        except Exception as e:
            print(f"  [retry {attempt}/4] {filename}: {e}", flush=True)

print("ALL DOWNLOADS COMPLETE.", flush=True)
