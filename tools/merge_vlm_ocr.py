#!/usr/bin/env python3
"""將 texts/ocr/皐鶴堂第一奇書/*.md 合併為 texts/張竹坡第一奇書_VLM.txt（供語料庫與本體論接入）。"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "texts" / "ocr" / "皐鶴堂第一奇書"
OUT_PATH = ROOT / "texts" / "張竹坡第一奇書_VLM.txt"


def main():
    files = sorted(SRC_DIR.glob("*_VLM全文.md"))
    lines = [
        "# 《皐鶴堂批評第一奇書金瓶梅》（清康熙乙亥張竹坡評本 · 多模態 VLM 古籍識讀）",
        "# 底本：日本早稻田大學圖書館藏 WUL-he21 03765 康熙乙亥（1695）刊本（全 20 冊 PDF）",
        "# 說明：由 PyMuPDF 預渲染古籍頁圖後經多模態 VLM 直接視覺識讀轉錄（繁體加現代標點）；持續逐冊補全中。",
        "",
    ]
    for f in files:
        for raw in f.read_text(encoding="utf-8").splitlines():
            s = raw.rstrip()
            if s.startswith("# ") or s.startswith("> "):
                continue
            lines.append(s)
        lines.append("")
    OUT_PATH.write_text("\n".join(lines).strip() + "\n", encoding="utf-8")
    print(f"Merged {len(files)} VLM files -> {OUT_PATH.name} ({OUT_PATH.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
