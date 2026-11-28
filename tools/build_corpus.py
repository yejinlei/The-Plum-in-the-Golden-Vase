#!/usr/bin/env python3
"""
從 texts/ 已抓取的所有公版《金瓶梅》多版本文本生成：
1. 規範化 texts/金瓶梅詞話_萬曆本.txt 的章節標記
2. 生成 text.js（供 index.html 雙版本閱讀器使用：詞話本 + 崇禎本，含 100 回完整正文）
3. 自動掃描並生成 data/corpus-manifest.js 與 texts/manifest.json（供 corpus.html 與 gaps.html 使用，含 10 種多版本語料與批語輯錄）
4. 提取雙版本 100 回回目列表至 tools/_extracted_meta.json
"""
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXTS_DIR = ROOT / "texts"
DATA_DIR = ROOT / "data"


def normalize_cihua(path: Path):
    raw = path.read_text(encoding="utf-8")
    lines = raw.splitlines()
    out = []
    chap_count = 0
    for line in lines:
        s = line.strip()
        if re.match(r"^===\s*(第\d+回|\|.*)\s*===$", s):
            continue
        if re.match(r"^=[^=].*[^=]=$", s):
            continue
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


def load_zzp_commentaries():
    num_map = {'一':1, '二':2, '三':3, '四':4, '五':5, '六':6, '七':7, '八':8, '九':9, '十':10}
    def cn_to_int(s):
        if s == '一百' or s.startswith('一百'): return 100
        if '十' in s:
            parts = s.split('十')
            tens = num_map.get(parts[0], 1) if parts[0] else 1
            units = num_map.get(parts[1], 0) if len(parts) > 1 and parts[1] else 0
            return tens * 10 + units
        return num_map.get(s, 0)

    ocr_dir = ROOT / "texts" / "ocr" / "皐鶴堂第一奇書"
    cmts = {}
    for p in ocr_dir.glob("*.md"):
        m = re.search(r'第([一二三四五六七八九十百]+)回', p.name)
        if m:
            ch = cn_to_int(m.group(1))
            content = p.read_text(encoding="utf-8")
            idx = content.find("## ")
            if idx != -1:
                body = content[idx:].split("\n", 1)[1].strip()
                cmts[ch] = body
            else:
                lines = [l for l in content.splitlines() if not l.startswith("#") and not l.startswith(">") and not l.startswith("---")]
                cmts[ch] = "\n".join(lines).strip()
    return cmts


def build_text_js(cihua_units, cz_units, zzp_cmts=None):
    if zzp_cmts is None:
        zzp_cmts = load_zzp_commentaries()
    lines = [
        "// 金瓶梅百回完整正文數據（據中文維基文庫公版萬曆詞話本、崇禎繡像本與清康熙皋鶴堂張竹坡評本整理）",
        "// 自動生成，勿手工改段落",
        "const CHAPTER_TEXT = {",
    ]
    for i in range(1, min(len(cihua_units), 100) + 1):
        cu = cihua_units[i - 1]
        title = strip_chapter_prefix(cu["title"])
        html_body = js_escape_template(paras_to_html(cu["lines"]))
        lines.append(f"  {i}: {{")
        lines.append(f"    title: {json.dumps(title, ensure_ascii=False)},")
        lines.append(f"    text: `\n{html_body}\n    `")
        lines.append("  },")
    lines.append("};")
    lines.append("")
    lines.append("const CHAPTER_TEXT_CZ = {")
    for i in range(1, min(len(cz_units), 100) + 1):
        zu = cz_units[i - 1]
        title = strip_chapter_prefix(zu["title"])
        html_body = js_escape_template(paras_to_html(zu["lines"]))
        lines.append(f"  {i}: {{")
        lines.append(f"    title: {json.dumps(title, ensure_ascii=False)},")
        lines.append(f"    text: `\n{html_body}\n    `")
        lines.append("  },")
    lines.append("};")
    lines.append("")
    lines.append("const CHAPTER_TEXT_ZZP = {")
    for i in range(1, min(len(cz_units), 100) + 1):
        zu = cz_units[i - 1]
        title = strip_chapter_prefix(zu["title"])
        cmt_text = zzp_cmts.get(i, "")
        cmt_html = ""
        if cmt_text:
            cmt_paras = [f"<p>{p.strip()}</p>" for p in cmt_text.split("\n\n") if p.strip()]
            cmt_inner = "".join(cmt_paras)
            cmt_html = (
                f'<div class="mb-6 p-4 bg-[#fbf7ee] border-2 border-[#8b0000] rounded text-[#3d2714]">'
                f'<div class="flex items-center gap-2 mb-3 pb-2 border-b border-[#c9b896]">'
                f'<span class="px-2 py-0.5 bg-[#8b0000] text-white text-xs rounded font-bold">康熙乙亥皋鶴堂古本 VLM</span>'
                f'<h3 class="text-base font-bold text-[#8b0000] m-0">【張竹坡第{i}回回前總評】</h3>'
                f'</div>'
                f'<div class="text-sm leading-relaxed ancient-text space-y-2">{cmt_inner}</div>'
                f'</div>\\n'
            )
        body_html = js_escape_template(cmt_html + paras_to_html(zu["lines"]))
        lines.append(f"  {i}: {{")
        lines.append(f"    title: {json.dumps(title, ensure_ascii=False)},")
        lines.append(f"    text: `\n{body_html}\n    `")
        lines.append("  },")
    lines.append("};")
    (ROOT / "text.js").write_text("\n".join(lines) + "\n", encoding="utf-8")


CORPUS_SPECS = [
    {
        "id": "cihua",
        "category": "body",
        "file": "金瓶梅詞話_萬曆本.txt",
        "title": "金瓶梅詞話（萬曆本）",
        "note": "明萬曆丁巳（1617）刊《新刻金瓶梅詞話》百回全本，保留說唱詞話與明代俗曲原貌",
        "source": "中文維基文庫 金瓶梅詞話（萬曆本）",
        "unitLabel": "回",
        "kind": "marker",
        "ocr": False,
    },
    {
        "id": "chongzhen-cmt",
        "category": "body",
        "file": "金瓶梅_崇禎批評本.txt",
        "title": "崇禎繡像批評本（含眉批旁批）",
        "note": "明崇禎原刻《新刻繡像批評金瓶梅》百回全本，內嵌 2,608 條原刻眉批與旁批（可開關隱藏）",
        "source": "GitHub aeo000000/JPM_Congzhen（據明崇禎原刻繡像批評本整理）",
        "unitLabel": "回",
        "kind": "marker",
        "ocr": False,
    },
    {
        "id": "chongzhen",
        "category": "body",
        "file": "金瓶梅_崇禎本.txt",
        "title": "崇禎繡像本（白文本）",
        "note": "明崇禎年間改定百回繡像本純正文，整飭回目、刪削詞曲，便於與詞話本純文對讀",
        "source": "中文維基文庫 金瓶梅 (崇禎本)",
        "unitLabel": "回",
        "kind": "marker",
        "ocr": False,
    },
    {
        "id": "kanseki",
        "category": "body",
        "file": "金瓶梅_漢籍KR4k0216.txt",
        "title": "漢籍庫本（KR4k0216 無標點古籍）",
        "note": "Kanseki Repository 漢籍リポジトリ（KR4k0216）明刊古籍原貌無標點對勘本（序＋100回）",
        "source": "Kanseki Repository / GitHub bkkbooks/KR4k0216（CC BY-SA 4.0）",
        "unitLabel": "卷回",
        "kind": "marker",
        "ocr": False,
    },
    {
        "id": "zhangzhupo-vlm",
        "category": "body",
        "file": "張竹坡第一奇書_VLM.txt",
        "title": "張竹坡第一奇書（康熙乙亥古本 VLM）",
        "note": "日本早稻田大學藏康熙乙亥（1695）刊《皐鶴堂批評第一奇書金瓶梅》全 20 冊古籍 PDF 多模態 VLM 視覺識讀本（已入庫謝頤序、張竹坡百回簡目批語、第二回回前總評及正文眉批夾批，持續逐冊轉錄中）",
        "source": "早稻田大學圖書館 WUL-he21 03765 / Wikimedia Commons（全 20 冊 614MB 全部下載入庫）",
        "unitLabel": "篇回",
        "kind": "marker",
        "ocr": True,
    },
    {
        "id": "wanli-vlm",
        "category": "body",
        "file": "萬曆詞話古本_VLM.txt",
        "title": "萬曆詞話古本（明刻國圖本 VLM）",
        "note": "臺灣國家圖書館藏明萬曆丁巳（1617）刻本《新刻金瓶梅詞話》（全 20 冊 34 PDF 卷 · 1.60GB 全部下載完畢）多模態 VLM 視覺識讀本（已入庫欣欣子序、廿公跋、東吳弄珠客序及原刊開卷詞曲，持續識讀比勘中）",
        "source": "臺灣國家圖書館藏本 NCL-08629 / Wikimedia Commons（全 34 卷 1.60GB 已全卷下載入庫）",
        "unitLabel": "篇回",
        "kind": "marker",
        "ocr": True,
    },
    {
        "id": "xujpm",
        "category": "extra",
        "file": "續金瓶梅.txt",
        "title": "續金瓶梅（清・丁耀亢）",
        "note": "清順治間諸城丁耀亢撰，六十四回，寫靖康亂後西門家因果報應",
        "source": "中文維基文庫 續金瓶梅",
        "unitLabel": "回",
        "kind": "marker",
        "ocr": False,
    },
    {
        "id": "gelian",
        "category": "extra",
        "file": "隔簾花影.txt",
        "title": "隔簾花影（清・四橋居士序）",
        "note": "清康熙間續書，四十八回＋序，改寫《續金瓶梅》之重要衍生本",
        "source": "中文維基文庫 隔簾花影",
        "unitLabel": "篇回",
        "kind": "marker",
        "ocr": False,
    },
    {
        "id": "shuihu",
        "category": "extra",
        "file": "水滸傳_武松源頭五回.txt",
        "title": "水滸傳・武松源頭回",
        "note": "《金瓶梅》情節源頭：《水滸傳》武松景陽岡打虎與潘金蓮西門慶本事對照",
        "source": "中文維基文庫 水滸傳",
        "unitLabel": "回",
        "kind": "marker",
        "ocr": False,
    },
    {
        "id": "cmt-chongzhen",
        "category": "cmt",
        "file": "崇禎本評語輯錄.txt",
        "title": "崇禎本眉批旁批輯錄",
        "note": "自明崇禎原刻批評本百回正文輯出 2,608 條眉批與旁批，支援與正文逐回對讀",
        "source": "自金瓶梅_崇禎批評本.txt 自動輯錄",
        "unitLabel": "回批語",
        "kind": "marker",
        "ocr": False,
    },
    {
        "id": "front",
        "category": "front",
        "file": "金瓶梅序跋.txt",
        "title": "金瓶梅序跋全輯",
        "note": "欣欣子《詞話序》、廿公《跋》、卷首《四貪詞》、東吳弄珠客《金瓶梅序》",
        "source": "中文維基文庫",
        "unitLabel": "篇",
        "kind": "marker",
        "ocr": False,
    },
    {
        "id": "hist-docs",
        "category": "front",
        "file": "明清及民國金學史料.txt",
        "title": "明清及民國金學史料",
        "note": "明沈德符《萬曆野獲編・卷25》（最早抄本著錄）＋魯迅《中國小說史略・明之人情小說》",
        "source": "中文維基文庫（PD-old）",
        "unitLabel": "篇",
        "kind": "marker",
        "ocr": False,
    },
]


def build_corpus_manifest():
    items = []
    for sp in CORPUS_SPECS:
        p = TEXTS_DIR / sp["file"]
        if not p.exists():
            continue
        txt = p.read_text(encoding="utf-8")
        units = parse_marker_units(txt)
        if not units:
            continue
        item = dict(sp)
        item["units"] = len(units)
        item["chars"] = len(txt)
        items.append(item)

    commentaries = []
    if (TEXTS_DIR / "崇禎本評語輯錄.txt").exists():
        commentaries.append({
            "id": "cmt-chongzhen",
            "name": "崇禎原刻眉批旁批",
            "file": "崇禎本評語輯錄.txt",
        })

    gaps = [
        {
            "edition": "萬曆丁巳刊《新刻金瓶梅詞話》（臺灣國家圖書館藏本 NCL-08629，全34卷PDF）",
            "system": "詞話本系統",
            "tier": "已全卷下載並識讀",
            "status": "34卷全卷下載完畢・多模態VLM深度識讀中",
            "holder": "臺灣國家圖書館藏原北平圖書館舊藏本（NCL-08629）",
            "volumes": "二十冊三十四卷全，附欣欣子序、廿公跋、弄珠客序",
            "url": "https://commons.wikimedia.org/wiki/File:NCL-08629_01_%E6%96%B0%E5%88%BB%E9%87%91%E7%93%B6%E6%A2%85%E8%A9%9E%E8%A9%B1.pdf",
            "download": "全34卷1.60GB已完全下載至本地古籍庫",
            "resolution": "國家圖書館古籍掃描原版",
            "missing": "全帙完整，正由原生多模態VLM逐卷識讀存真",
            "detail": "《金瓶梅》現存最重要、最完整之萬曆原刊祖本。站內已下載全部34卷高清PDF（1.60GB），並由原生多模態VLM視覺識讀欣欣子序、廿公跋、東吳弄珠客序及第一回原刊正文，持續擴展校勘。",
            "path": "本地存放於 D:\\src\\books\\金瓶梅詞話_明萬曆國圖本\\，VLM識讀成果已匯入 texts/ocr/萬曆詞話本/ 與 texts/萬曆詞話古本_VLM.txt。"
        },
        {
            "edition": "清康熙乙亥《皋鶴堂批評第一奇書金瓶梅》（早稻田大學藏本 WUL-he21 03765，全20冊PDF）",
            "system": "張竹坡評本系統",
            "tier": "已下載並識讀",
            "status": "20冊全卷下載完畢・多模態VLM深度識讀中",
            "holder": "日本早稻田大學圖書館（WUL-he21 03765）",
            "volumes": "全20冊一百回，含謝頤序、張竹坡讀法、回前總評、雙行夾批與眉批",
            "url": "https://commons.wikimedia.org/wiki/File:WUL-he21_03765_01.pdf",
            "download": "全20冊614MB已全部下載至本地古籍庫",
            "resolution": "日本早稻田大學圖書館原版高精彩色掃描",
            "missing": "全卷齊全，已深度識讀序言、百回目批語、第二回總評與眉批夾批",
            "detail": "清代金學集大成之作。張竹坡以精密之小說美學細剖金瓶章法。本項目已完整下載20冊PDF古籍，由多模態VLM直接對版心、行格、眉批與雙行夾批進行視覺比勘轉錄。",
            "path": "本地存放於 D:\\src\\books\\金瓶梅_皐鶴堂第一奇書\\，VLM識讀成果已匯入 texts/ocr/皐鶴堂第一奇書/ 與 texts/張竹坡第一奇書_VLM.txt。"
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
            "edition": "明崇禎刊《新刻繡像批評金瓶梅》原刻二百幅繡像版畫",
            "system": "崇禎繡像本系統",
            "tier": "可獲影印",
            "status": "已入庫眉批旁批全文・缺原刻二百幅插圖",
            "holder": "北京大學圖書館、首都圖書館、日本內閣文庫等分藏",
            "volumes": "二十卷一百回，附精刻插圖二百幅及崇禎眉批、旁批",
            "url": "https://archive.org/details/20210209_20210209_0327/",
            "download": "可獲取古籍影印件",
            "resolution": "明刊木刻精印",
            "missing": "正文與 2,608 條眉批旁批已入庫；尚缺原刻二百幅繡像版畫圖錄",
            "detail": "站內已接入崇禎原刻批評本百回全文與《崇禎本眉批旁批輯錄》，後續可再補充崇禎原刻二百幅繡像插圖關聯至百回回目。",
            "path": "後續導入原刻繡像掃描圖，建立「繡像版畫圖譜」與回目掛接。"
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
            "missing": "待導入全本正文與張竹坡夾批、回評、讀法108則",
            "detail": "張竹坡評本為清代最通行之《金瓶梅》定本，其評點體系媲美金聖歎評《水滸》、毛宗崗評《三國》，為後續最優先導入的古本評點。",
            "path": "後續導入康熙乙亥皋鶴堂原刻或在茲堂本影印件，分離正文與張評夾批，生成《張竹坡評本.txt》與《張竹坡評語輯錄.txt》。"
        },
        {
            "edition": "明萬曆寫本／早期抄本殘存文獻",
            "system": "早期抄本與史料",
            "tier": "存世稀見",
            "status": "已入庫沈德符《萬曆野獲編》著錄",
            "holder": "散見於袁宏道尺牘、沈德符《萬曆野獲編》、董其昌與李日華日記",
            "volumes": "明代早期傳抄本已佚，存早期書目與筆記史料",
            "url": "",
            "download": "無全本影像",
            "resolution": "—",
            "missing": "原抄本不存",
            "detail": "站內已收錄沈德符《萬曆野獲編・卷25》及魯迅《中國小說史略・明之人情小說》，後續可繼續增補袁宏道尺牘、謝肇淛跋文等明清筆記彙編。",
            "path": "持續增補至 texts/明清及民國金學史料.txt。"
        }
    ]

    total_chars = sum(x["chars"] for x in items)
    manifest = {
        "updated": str(date.today()),
        "note": "《金瓶梅》公版多版本語料庫。收錄萬曆詞話本、崇禎原刻眉批旁批本、崇禎白文本、漢籍庫KR4k0216對勘本、續金瓶梅、隔簾花影、水滸源頭回、崇禎評語輯錄、序跋全輯與明清金學史料。",
        "totalChars": total_chars,
        "items": items,
        "commentaries": commentaries,
        "gaps": gaps,
    }
    js = "// 金瓶梅公版語料庫清單（自動生成）\nconst JPM_CORPUS = " + json.dumps(manifest, ensure_ascii=False, indent=2) + ";\n"
    (DATA_DIR / "corpus-manifest.js").write_text(js, encoding="utf-8")
    (TEXTS_DIR / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return manifest


def main():
    cihua_path = TEXTS_DIR / "金瓶梅詞話_萬曆本.txt"
    cz_path = TEXTS_DIR / "金瓶梅_崇禎本.txt"

    cihua_text, _ = normalize_cihua(cihua_path)
    cihua_units = parse_marker_units(cihua_text)
    cz_text = cz_path.read_text(encoding="utf-8") if cz_path.exists() else ""
    cz_units = parse_marker_units(cz_text)

    build_text_js(cihua_units, cz_units)
    manifest = build_corpus_manifest()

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
    for it in manifest["items"]:
        print(f"  {it['id']:14s} | {it['units']:3d} {it['unitLabel']:4s} | {it['chars']:9,d} chars | {it['title']}")
    print(f"TOTAL: {len(manifest['items'])} corpus items, {manifest['totalChars']:,d} chars")


if __name__ == "__main__":
    main()
