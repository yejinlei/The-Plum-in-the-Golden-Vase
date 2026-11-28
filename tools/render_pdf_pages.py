#!/usr/bin/env python3
"""將古籍 PDF 按指定 DPI 預渲染為 PNG 供多模態 VLM 直接視覺識讀。"""
import argparse
from pathlib import Path
import pymupdf


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--dpi", type=int, default=130)
    ap.add_argument("--start", type=int, default=1)
    ap.add_argument("--end", type=int, default=0)
    args = ap.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(args.pdf)
    total = len(doc)
    lo = max(1, args.start)
    hi = min(total, args.end) if args.end > 0 else total
    for p in range(lo, hi + 1):
        fp = out_dir / f"p{p:03d}.png"
        if fp.exists():
            continue
        pix = doc[p - 1].get_pixmap(dpi=args.dpi)
        pix.save(str(fp))
    print(f"Rendered {args.pdf}: total={total} pages, exported p{lo:03d}..p{hi:03d} -> {out_dir}")


if __name__ == "__main__":
    main()
