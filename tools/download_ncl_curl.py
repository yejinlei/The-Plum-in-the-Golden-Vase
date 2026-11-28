import json
import os
import subprocess
import sys

MANIFEST_PATH = r'D:\src\books\金瓶梅詞話_明萬曆國圖本\manifest.json'
OUT_DIR = r'D:\src\books\金瓶梅詞話_明萬曆國圖本'

with open(MANIFEST_PATH, 'r', encoding='utf-8') as f:
    manifest = json.load(f)

print(f"Loaded {len(manifest)} volumes from manifest.", flush=True)

for idx, item in enumerate(manifest, 1):
    filename = item.get('filename') or f"{item.get('vol', idx):02d}.pdf"
    dest = os.path.join(OUT_DIR, filename)
    target_size = item.get('size', 0)
    
    if os.path.exists(dest) and os.path.getsize(dest) >= target_size * 0.99:
        print(f"[{idx:02d}/{len(manifest)}] [skip] {filename} complete ({item.get('mb')} MB)", flush=True)
        continue

    print(f"[{idx:02d}/{len(manifest)}] [downloading] {filename} ({item.get('mb')} MB)...", flush=True)
    cmd = [
        'curl',
        '-C', '-',
        '-L',
        '--retry', '5',
        '--retry-delay', '2',
        '--connect-timeout', '25',
        '-A', 'JinPingMei-Research-Bot/1.0 (https://yejinlei.github.io/The-Plum-in-the-Golden-Vase/)',
        '-o', dest,
        item['url']
    ]
    ret = subprocess.run(cmd)
    if ret.returncode == 0:
        sz = os.path.getsize(dest)
        print(f"  [ok] {filename} saved ({sz} bytes)", flush=True)
    else:
        print(f"  [error] curl returned {ret.returncode} for {filename}", flush=True)

print("ALL FINISHED.", flush=True)
