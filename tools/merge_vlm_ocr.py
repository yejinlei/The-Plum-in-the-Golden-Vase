#!/usr/bin/env python3
"""將 texts/ocr/ 下的各古本識讀全文合併為對應的 texts/*.txt（供語料庫與本體論接入）。"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def merge_gaohedang():
    src_dir = ROOT / "texts" / "ocr" / "皐鶴堂第一奇書"
    out_path = ROOT / "texts" / "張竹坡第一奇書_VLM.txt"
    files = sorted(src_dir.glob("*_VLM全文.md"))
    lines = [
        "# 《皐鶴堂批評第一奇書金瓶梅》（清康熙乙亥張竹坡評本 · 多模態 VLM 古籍識讀）",
        "# 底本：日本早稻田大學圖書館藏 WUL-he21 03765 康熙乙亥（1695）刊本（全 20 冊 PDF）",
        "# 說明：由 PyMuPDF 預渲染古籍頁圖後經多模態 VLM 直接視覺識讀轉錄（繁體加現代標點，含眉批、夾批、總評）。",
        "",
    ]
    seen_units = set()
    for f in files:
        cur_unit = None
        for raw in f.read_text(encoding="utf-8").splitlines():
            s = raw.rstrip()
            if s.startswith("## "):
                title = s[3:].strip()
                if title in seen_units:
                    cur_unit = None
                    continue
                seen_units.add(title)
                cur_unit = title
                lines.append(f"\n=== {title} ===\n")
            elif cur_unit is not None:
                if s.startswith("# "):
                    continue
                lines.append(s)
        lines.append("")
    out_path.write_text("\n".join(lines).strip() + "\n", encoding="utf-8")
    print(f"Merged {len(files)} Gaohedang VLM files -> {out_path.name} ({out_path.stat().st_size:,} bytes)")

def merge_wanli():
    src_dir = ROOT / "texts" / "ocr" / "萬曆詞話本"
    out_path = ROOT / "texts" / "萬曆詞話古本_VLM.txt"
    files = sorted(src_dir.glob("*_VLM全文.md"))
    lines = [
        "# 《新刻金瓶梅詞話》（明萬曆丁巳原刻本 · 多模態 VLM 古籍識讀）",
        "# 底本：臺灣國家圖書館藏 NCL-08629 萬曆丁巳（1617）原刊本（全 20 冊 34 PDF 卷）",
        "# 說明：由 PyMuPDF 預渲染古籍頁圖後經多模態 VLM 直接視覺識讀轉錄（含欣欣子序、廿公跋、弄珠客序及原刊開卷詞曲）。",
        "",
    ]
    seen_units = set()
    for f in files:
        cur_unit = None
        for raw in f.read_text(encoding="utf-8").splitlines():
            s = raw.rstrip()
            if s.startswith("## "):
                title = s[3:].strip()
                if title in seen_units:
                    cur_unit = None
                    continue
                seen_units.add(title)
                cur_unit = title
                lines.append(f"\n=== {title} ===\n")
            elif cur_unit is not None:
                if s.startswith("# "):
                    continue
                lines.append(s)
        lines.append("")
    out_path.write_text("\n".join(lines).strip() + "\n", encoding="utf-8")
    print(f"Merged {len(files)} Wanli Cihua VLM files -> {out_path.name} ({out_path.stat().st_size:,} bytes)")

def main():
    merge_gaohedang()
    merge_wanli()

if __name__ == "__main__":
    main()
