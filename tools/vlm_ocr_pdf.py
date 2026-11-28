#!/usr/bin/env python3
"""
《金瓶梅》古籍影印 PDF → VLM 視覺識讀轉文本管線
用法：
  python tools/vlm_ocr_pdf.py --pdf docs/pdf/張竹坡評本/01.pdf --edition 張竹坡評本 --model gemini-2.5-flash

環境變量：
  VLM_API_BASE  OpenAI 相容接口地址（例如 https://generativelanguage.googleapis.com/v1beta/openai 或自建 vLLM/Ollama）
  VLM_API_KEY   API Key

特性：
  - 使用 PyMuPDF (fitz) 將古籍木刻 PDF 按 250 DPI 渲染為 PNG
  - 針對古籍豎排從右向左排版優化提示詞，區分正文、雙行小字夾批【夾批：…】與天頭眉批【眉批：…】
  - 支援斷點續傳（逐頁寫入 texts/ocr/<edition>/page_XXXX.json），全部完成後自動合併為 texts/<edition>_OCR.txt
  - 合併後可直接運行 python tools/build_corpus.py 與 build_ontology_and_data.py 接入全站語料庫與本體論
"""
import argparse
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SYSTEM_PROMPT = """你是精通明清古籍版本學的 OCR 校勘專家。請逐字識讀這頁《金瓶梅》木刻古籍影印頁：
1. 嚴格依照古籍豎排「從右至左、從上至下」的閱讀順序轉錄。
2. 保留繁體原貌與原句結構，不擅自改寫為現代白話。
3. 天頭眉批請標記為【眉批：…】，正文內雙行小字夾批或旁批請標記為【夾批：…】，回目標題單獨成行。
4. 無法辨認的漫漶缺字以「□」標記，勿臆造文字。
5. 只輸出轉錄文本本身，不要添加解釋或 Markdown 代碼塊。"""


def call_vlm(api_base: str, api_key: str, model: str, img_b64: str) -> str:
    url = api_base.rstrip("/") + "/chat/completions"
    payload = {
        "model": model,
        "temperature": 0.1,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "請轉錄此頁古籍文字："},
                    {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{img_b64}"}},
                ],
            },
        ],
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        return data["choices"][0]["message"]["content"].strip()


def process_pdf(pdf_path: Path, edition: str, model: str, dpi: int, start_page: int, end_page: int):
    try:
        import fitz  # PyMuPDF
    except ImportError:
        print("請先安裝 PyMuPDF：pip install pymupdf", file=sys.stderr)
        sys.exit(1)

    api_base = os.environ.get("VLM_API_BASE", "").strip()
    api_key = os.environ.get("VLM_API_KEY", "").strip()
    if not api_base or not api_key:
        print("請先設置環境變量 VLM_API_BASE 與 VLM_API_KEY", file=sys.stderr)
        sys.exit(1)

    ocr_dir = ROOT / "texts" / "ocr" / edition
    ocr_dir.mkdir(parents=True, exist_ok=True)

    doc = fitz.open(str(pdf_path))
    total = len(doc)
    lo = max(1, start_page)
    hi = min(total, end_page) if end_page > 0 else total
    print(f"PDF: {pdf_path.name} ({total} pages), processing pages {lo}..{hi} via {model}")

    for pno in range(lo, hi + 1):
        out_json = ocr_dir / f"{pdf_path.stem}_p{pno:04d}.json"
        if out_json.exists():
            print(f"  [skip] page {pno}/{hi} already cached")
            continue
        page = doc[pno - 1]
        pix = page.get_pixmap(dpi=dpi)
        img_b64 = base64.b64encode(pix.tobytes("png")).decode("ascii")
        t0 = time.time()
        text = call_vlm(api_base, api_key, model, img_b64)
        elapsed = round(time.time() - t0, 2)
        out_json.write_text(
            json.dumps({"pdf": pdf_path.name, "page": pno, "model": model, "sec": elapsed, "text": text}, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        print(f"  [ok] page {pno}/{hi} ({len(text)} chars, {elapsed}s)")

    # 合併為 texts/<edition>_OCR.txt
    merged = [
        f"# 《{edition}》（古籍影印 VLM 識讀文本）",
        f"# 識讀模型：{model} · DPI：{dpi}",
        "# 說明：由 tools/vlm_ocr_pdf.py 自動識讀合併，保留【眉批】【夾批】標記。",
        "",
    ]
    for jf in sorted(ocr_dir.glob("*.json")):
        rec = json.loads(jf.read_text(encoding="utf-8"))
        merged.append(f"=== {rec['pdf']} 第{rec['page']}頁 ===")
        merged.append(rec["text"])
        merged.append("")
    out_txt = ROOT / "texts" / f"{edition}_OCR.txt"
    out_txt.write_text("\n".join(merged), encoding="utf-8")
    print(f"Merged -> {out_txt} ({out_txt.stat().st_size:,} bytes)")


def main():
    ap = argparse.ArgumentParser(description="古籍影印 PDF → VLM 視覺識讀管線")
    ap.add_argument("--pdf", required=True, help="PDF 檔案路徑")
    ap.add_argument("--edition", required=True, help="版本名稱（如 張竹坡評本）")
    ap.add_argument("--model", default="gemini-2.5-flash", help="VLM 模型名稱")
    ap.add_argument("--dpi", type=int, default=250, help="渲染解析度")
    ap.add_argument("--start", type=int, default=1, help="起始頁碼（1-based）")
    ap.add_argument("--end", type=int, default=0, help="結束頁碼（0 表示到末頁）")
    args = ap.parse_args()
    process_pdf(Path(args.pdf), args.edition, args.model, args.dpi, args.start, args.end)


if __name__ == "__main__":
    main()
