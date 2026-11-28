#!/usr/bin/env python3
"""
從 texts/ 已抓取的公版《金瓶梅》文本生成：
1. 規範化 texts/金瓶梅詞話_萬曆本.txt 的章節標記（=== 第一回 ... ===）
2. 生成 text.js（供 index.html 雙版本閱讀器使用：詞話本 + 崇禎本，含 100 回完整正文）
3. 生成 data/corpus-manifest.js 與 texts/manifest.json（供 corpus.html 與 gaps.html 使用）
4. 統計人物在詞話本與崇禎本中的實際出現次數，並提取雙版本 100 回回目列表至 tools/_extracted_meta.json
"""
import json
import os
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXTS_DIR = ROOT / "texts"
DATA_DIR = ROOT / "data"


def normalize_cihua(path: Path):
    """將維基文庫詞話本的 ==第一囬　...== 規範化為 === 第一回　... ==="""
    raw = path.read_text(encoding="utf-8")
    lines = raw.splitlines()
    out = []
    chap_count = 0
    for line in lines:
        s = line.strip()
        # 跳過抓取腳本產生的卷標記 === 第1回 === 或殘留 header 屬性 === | author ... ===
        if re.match(r"^===\s*(第\d+回|\|.*)\s*===$", s):
            continue
        # 跳過卷頭 =新刻金瓶梅詞話卷之一=
        if re.match(r"^=[^=].*[^=]=$", s):
            continue
        # 匹配 ==第一囬　...== 或 ==第一百回　...==
        m = re.match(r"^={2,3}\s*(第[一二三四五六七八九十百零〇0-9]+[回囬].*?)\s*={2,3}$", s)
        if m:
            chap_count += 1
            title = m.group(1).replace("囬", "回").strip()
            out.append(f"=== {title} ===")
        else:
            out.append(line)
    text = "\n".join(out).strip() + "\n"
    path.write_text(text, encoding="utf-8")
    return text, chap_count


def parse_marker_units(text: str):
    units = []
    cur = None
    for line in text.replace("\r", "").splitlines():
        m = re.match(r"^===\s*(.+?)\s*===$", line.strip())
        if m:
            cur = {"title": m.group(1).strip(), "lines": []}
            units.append(cur)
        elif cur is not None:
            t = line.strip()
            if t and not t.startswith("#"):
                cur["lines"].append(t)
    return units


def strip_chapter_prefix(title: str) -> str:
    return re.sub(r"^第[一二三四五六七八九十百零〇0-9]+[回囬][\s　]*", "", title).strip()


def paras_to_html(lines):
    parts = []
    for p in lines:
        esc = p.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        parts.append(f'<p class="mb-4 indent-8">{esc}</p>')
    return "\n".join(parts)


def js_escape_template(s: str) -> str:
    return s.replace("\\", "\\\\").replace("`", "\\`").replace("${", "\\${")


def build_text_js(cihua_units, cz_units):
    lines = [
        "// 金瓶梅百回完整正文數據（據中文維基文庫公版萬曆詞話本與崇禎繡像本整理）",
        "// 自動生成，勿手工改段落",
        "const CHAPTER_TEXT = {",
    ]
    n_max = max(len(cihua_units), len(cz_units), 100)
    for i in range(1, min(n_max, 100) + 1):
        cu = cihua_units[i - 1] if i - 1 < len(cihua_units) else {"title": f"第{i}回", "lines": []}
        title = strip_chapter_prefix(cu["title"])
        html = js_escape_template(paras_to_html(cu["lines"]))
        lines.append(f"  {i}: {{")
        lines.append(f"    title: {json.dumps(title, ensure_ascii=False)},")
        lines.append(f"    text: `\n{html}\n    `")
        lines.append("  },")
    lines.append("};")
    lines.append("")
    lines.append("const CHAPTER_TEXT_CZ = {")
    for i in range(1, min(len(cz_units), 100) + 1):
        zu = cz_units[i - 1]
        title = strip_chapter_prefix(zu["title"])
        html = js_escape_template(paras_to_html(zu["lines"]))
        lines.append(f"  {i}: {{")
        lines.append(f"    title: {json.dumps(title, ensure_ascii=False)},")
        lines.append(f"    text: `\n{html}\n    `")
        lines.append("  },")
    lines.append("};")
    (ROOT / "text.js").write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_corpus_manifest(cihua_text, cihua_units, cz_text, cz_units, front_text, front_units, xu_text, xu_units):
    items = [
        {
            "id": "cihua",
            "category": "body",
            "file": "金瓶梅詞話_萬曆本.txt",
            "title": "金瓶梅詞話（萬曆本）",
            "note": "明萬曆丁巳（1617）刊《新刻金瓶梅詞話》百回全本，保留說唱詞話與明代俗曲原貌",
            "source": "中文維基文庫 金瓶梅詞話（萬曆本）（https://zh.wikisource.org/wiki/金瓶梅詞話（萬曆本））",
            "units": len(cihua_units),
            "unitLabel": "回",
            "kind": "marker",
            "ocr": False,
            "chars": len(cihua_text),
        },
        {
            "id": "chongzhen",
            "category": "body",
            "file": "金瓶梅_崇禎本.txt",
            "title": "新刻繡像批評金瓶梅（崇禎本）",
            "note": "明崇禎年間改定百回繡像本，整飭回目、刪削詞曲，為張竹坡評本所本",
            "source": "中文維基文庫 金瓶梅 (崇禎本)（https://zh.wikisource.org/wiki/金瓶梅_(崇禎本)）",
            "units": len(cz_units),
            "unitLabel": "回",
            "kind": "marker",
            "ocr": False,
            "chars": len(cz_text),
        },
    ]
    if xu_units:
        items.append({
            "id": "xujpm",
            "category": "extra",
            "file": "續金瓶梅.txt",
            "title": "續金瓶梅（丁耀亢）",
            "note": "清順治間諸城丁耀亢撰，六十四回，寫靖康亂後西門家因果報應",
            "source": "中文維基文庫 續金瓶梅（https://zh.wikisource.org/wiki/續金瓶梅）",
            "units": len(xu_units),
            "unitLabel": "回",
            "kind": "marker",
            "ocr": False,
            "chars": len(xu_text),
        })
    if front_units:
        items.append({
            "id": "front",
            "category": "front",
            "file": "金瓶梅序跋.txt",
            "title": "金瓶梅序跋輯錄",
            "note": "收錄東吳弄珠客《金瓶梅序》等公版卷首序跋",
            "source": "中文維基文庫",
            "units": len(front_units),
            "unitLabel": "篇",
            "kind": "marker",
            "ocr": False,
            "chars": len(front_text),
        })

    gaps = [
        {
            "edition": "萬曆丁巳刊《新刻金瓶梅詞話》（日本日光山慈眼堂／大安影印本）",
            "system": "詞話本系統",
            "tier": "可獲影印",
            "status": "已有公版轉錄・待導入古本影印校勘",
            "holder": "日本日光山輪王寺慈眼堂藏全本；臺北故宮博物院藏原北平圖書館舊藏本（大安影印底本）",
            "volumes": "十卷一百回全，附欣欣子序、廿公跋",
            "url": "https://archive.org/details/20210217_20210217_0920",
            "download": "公版影印件可獲取",
            "resolution": "高清古籍掃描影印本",
            "missing": "臺北故宮本原缺個別葉，日本慈眼堂本全",
            "detail": "《金瓶梅》現存最早完整刊本。站內已先收錄中文維基文庫轉錄純文本，後續可直接導入古本原刻影印頁做逐字校勘與異體字存真。",
            "path": "後續導入用戶古本 PDF/影像至 docs/pdf/，並以 OCR 或逐葉校勘生成校注本入庫 texts/。"
        },
        {
            "edition": "日本德山毛利家棲息堂藏萬曆《金瓶梅詞話》",
            "system": "詞話本系統",
            "tier": "僅在線瀏覽",
            "status": "未獲文本",
            "holder": "日本山口縣德山毛利報公會棲息堂",
            "volumes": "十卷一百回（存全本，與慈眼堂本有局部剜改差異）",
            "url": "",
            "download": "館藏受限，另有日本影印出版物",
            "resolution": "影印本清晰",
            "missing": "無缺卷",
            "detail": "海內外存世三部半萬曆詞話本之一，與大安本、慈眼堂本存在字句剜改異文，極具版本校勘價值。",
            "path": "待後續取得古本影印資料後補充入庫並對勘異文。"
        },
        {
            "edition": "明崇禎刊《新刻繡像批評金瓶梅》（北大／首都圖書館／日本內閣文庫藏本）",
            "system": "崇禎繡像本系統",
            "tier": "可獲影印",
            "status": "已有公版轉錄・缺原刻眉批與二百幅繡像",
            "holder": "北京大學圖書館、首都圖書館、日本內閣文庫等分藏",
            "volumes": "二十卷一百回，附精刻插圖二百幅及崇禎眉批、總評",
            "url": "https://archive.org/details/20210209_20210209_0327/",
            "download": "可獲取古籍影印件",
            "resolution": "明刊木刻精印",
            "missing": "公版轉錄本不含原書眉批、夾批與二百幅版畫",
            "detail": "崇禎本是從詞話本向文人案頭小說轉型的關鍵版本，原刻眉批與二百幅崇禎版畫對研究明末小說批評史與物質文化極為重要。",
            "path": "後續導入崇禎本原刻影印件後，單獨輯錄《崇禎本眉批回評輯錄.txt》並關聯至 corpus.html 批語對照欄。"
        },
        {
            "edition": "清康熙乙亥《皋鶴堂批評第一奇書金瓶梅》（張竹坡評本初刻）",
            "system": "張竹坡評本系統",
            "tier": "可獲影印",
            "status": "未獲全本評點文本",
            "holder": "國家圖書館、復旦大學圖書館、海外公私藏本",
            "volumes": "一百回，卷首含《竹坡閑話》《金瓶梅讀法》108則、雜錄、冷熱金針及詳密回評夾批",
            "url": "",
            "download": "清刻公版，可由影印本 OCR 整理",
            "resolution": "木刻版心清晰，含大量雙行小字夾批",
            "missing": "待導入全本正文與夾批",
            "detail": "張竹坡評本為清代最通行之《金瓶梅》定本，其評點體系媲美金聖歎評《水滸》、毛宗崗評《三國》，為本體論「評點彙」與「讀金瓶梅法」的核心文獻來源。",
            "path": "後續導入康熙乙亥皋鶴堂原刻或在茲堂本影印件，分離正文與張評夾批，生成《張竹坡評本.txt》與《張竹坡評語輯錄.txt》。"
        },
        {
            "edition": "明萬曆寫本／沈德符《萬曆野獲編》所記抄本殘存文獻",
            "system": "早期抄本與史料",
            "tier": "存世稀見",
            "status": "僅存明清筆記著錄",
            "holder": "散見於袁宏道尺牘、沈德符《萬曆野獲編》、董其昌與李日華日記",
            "volumes": "明代早期傳抄本已佚，存早期書目與筆記史料",
            "url": "",
            "download": "無全本影像",
            "resolution": "—",
            "missing": "原抄本不存",
            "detail": "萬曆中葉《金瓶梅》最初以抄本流傳於袁宏道、董其昌、謝肇淛、沈德符等文人圈中，相關筆記是考證成書年代與作者（蘭陵笑笑生）的一手史料。",
            "path": "後續可輯錄《明清金瓶梅資料彙編》公版筆記條目入庫 texts/。"
        }
    ]

    total_chars = sum(x["chars"] for x in items)
    manifest = {
        "updated": str(date.today()),
        "note": "《金瓶梅》公版語料庫。首批收錄中文維基文庫公版萬曆詞話本、崇禎繡像本、續金瓶梅及序跋，後續可持續接入古本影印 OCR 與張竹坡評本。",
        "totalChars": total_chars,
        "items": items,
        "commentaries": [],
        "gaps": gaps,
    }
    js = "// 金瓶梅公版語料庫清單（自動生成）\nconst JPM_CORPUS = " + json.dumps(manifest, ensure_ascii=False, indent=2) + ";\n"
    (DATA_DIR / "corpus-manifest.js").write_text(js, encoding="utf-8")
    (TEXTS_DIR / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return manifest


def main():
    cihua_path = TEXTS_DIR / "金瓶梅詞話_萬曆本.txt"
    cz_path = TEXTS_DIR / "金瓶梅_崇禎本.txt"
    front_path = TEXTS_DIR / "金瓶梅序跋.txt"
    xu_path = TEXTS_DIR / "續金瓶梅.txt"

    cihua_text, n_cihua = normalize_cihua(cihua_path)
    cihua_units = parse_marker_units(cihua_text)
    cz_text = cz_path.read_text(encoding="utf-8") if cz_path.exists() else ""
    cz_units = parse_marker_units(cz_text)
    front_text = front_path.read_text(encoding="utf-8") if front_path.exists() else ""
    front_units = parse_marker_units(front_text)
    xu_text = xu_path.read_text(encoding="utf-8") if xu_path.exists() else ""
    xu_units = parse_marker_units(xu_text)

    build_text_js(cihua_units, cz_units)
    manifest = build_corpus_manifest(cihua_text, cihua_units, cz_text, cz_units, front_text, front_units, xu_text, xu_units)

    meta = {
        "cihua_chapters": [
            {"id": i + 1, "title": strip_chapter_prefix(u["title"])}
            for i, u in enumerate(cihua_units[:100])
        ],
        "cz_chapters": [
            {"id": i + 1, "title": strip_chapter_prefix(u["title"])}
            for i, u in enumerate(cz_units[:100])
        ],
    }
    (ROOT / "tools" / "_extracted_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"cihua={len(cihua_units)} chaps ({len(cihua_text)} chars)")
    print(f"cz={len(cz_units)} chaps ({len(cz_text)} chars)")
    print(f"xu={len(xu_units)} chaps ({len(xu_text)} chars)")
    print(f"front={len(front_units)} items ({len(front_text)} chars)")
    print(f"totalChars={manifest['totalChars']}")


if __name__ == "__main__":
    main()
