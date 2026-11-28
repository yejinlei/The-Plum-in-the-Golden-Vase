#!/usr/bin/env python3
"""
《金瓶梅》深度本體挖掘引擎（基於已入庫 372.5 萬字公版語料全文自動抽取）
產出 data/jpm-deep.js，包含五大核心定量本體數據：
1. 白銀帳簿本體（silverLedger）：百回銀兩流通曲線、8類消費分類、精選典型銀兩交易原文摘錄
2. 飲食酒饌與曲牌戲目本體（culinary, tunes）：晚明酒饌菜品與明代曲牌詞調全文實測頻次及出現回次
3. 百回「冷熱結構」曲線（chapterProfiles）：每回字數、詞話vs崇禎字數差、崇禎原刻批語數、銀兩提及數、宴飲酒饌密度、核心人物活躍數
4. 人物共現網絡（coOccurrence）：前 30 位核心人物的百回登場生命線與最強共現關係對
5. 崇禎原刻眉批旁批精選與分佈統計（commentaryStats）
"""
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXTS_DIR = ROOT / "texts"
DATA_DIR = ROOT / "data"


def parse_units(path: Path):
    text = path.read_text(encoding="utf-8")
    units = []
    cur = None
    for line in text.replace("\r", "").splitlines():
        m = re.match(r"^===\s*(.+?)\s*===$", line.strip())
        if m:
            cur = {"title": m.group(1).strip(), "lines": []}
            units.append(cur)
        elif cur is not None:
            s = line.strip()
            if s and not s.startswith("#"):
                cur["lines"].append(s)
    return units


CN_DIGITS = {"零": 0, "〇": 0, "一": 1, "二": 2, "兩": 2, "两": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}
CN_UNITS = {"十": 10, "百": 100, "千": 1000, "萬": 10000, "万": 10000}


def parse_cn_num(s: str):
    if not s:
        return None
    if s.isdigit():
        return float(s)
    if s == "半":
        return 0.5
    total = 0
    section = 0
    num = 0
    has_val = False
    for ch in s:
        if ch in CN_DIGITS:
            num = CN_DIGITS[ch]
            has_val = True
        elif ch in CN_UNITS:
            u = CN_UNITS[ch]
            has_val = True
            if u == 10000:
                section = (section + (num if num else (1 if section == 0 else 0))) * u
                total += section
                section = 0
                num = 0
            else:
                if num == 0:
                    num = 1
                section += num * u
                num = 0
        elif ch in ("餘", "余", "多", "來", "来", "幾", "几"):
            continue
        else:
            return None
    if not has_val:
        return None
    val = total + section + num
    return float(val) if val > 0 else None


SILVER_RE = re.compile(
    r"([一二兩两三四五六七八九十百千萬万半]{1,8})\s*(兩|两|錢|钱)\s*(?:紋銀|纹银|白銀|白银|雪花銀|雪花银|銀子|银子|銀|银)"
)

LEDGER_RULES = [
    ("官場賄賂／捐官", ["蔡太師", "蔡京", "翟管家", "翟謙", "生辰", "千戶", "知縣", "提刑", "御史", "打點", "送禮", "孝敬", "人情", "官府", "衙門", "告狀", "刑"]),
    ("商貿貨殖／鹽引", ["緞子", "絨線", "生藥", "鹽引", "本錢", "本銀", "合夥", "夥計", "碼頭", "南貨", "湖州", "揚州", "臨清", "鋪", "貨物", "買賣", "抽分"]),
    ("放債典當／借貸", ["當鋪", "解當", "利錢", "利息", "借", "欠", "還銀", "揭債", "典當", "抵押", "文契", "本利"]),
    ("房產營建／置地", ["房子", "宅子", "花園", "莊子", "地基", "蓋造", "工錢", "木料", "磚瓦", "翡翠軒", "獅子街", "賃房"]),
    ("婚嫁喪葬／佛事", ["聘禮", "嫁妝", "棺材", "發引", "喪事", "念經", "超度", "和尚", "道士", "佈施", "做道場", "齋僧", "壽木"]),
    ("衣飾珠寶／器用", ["簪", "首飾", "金鐲", "珍珠", "玉帶", "蟒衣", "緞", "綾", "羅", "綢", "襖", "裙", "床", "屏風", "玉杯", "金壺"]),
    ("宴飲勾欄／賞賜", ["酒席", "吃酒", "唱曲", "麗春院", "桂姐", "銀兒", "愛月", "梳攏", "賞", "小優", "戲文", "花酒", "擺酒"]),
    ("買僕月錢／日用", ["丫鬟", "小廝", "買", "媒人", "謝媒", "盤纏", "月錢", "工食", "米", "柴", "菜", "藥錢", "醫"]),
]


def classify_silver(ctx: str) -> str:
    for cat, kws in LEDGER_RULES:
        if any(k in ctx for k in kws):
            return cat
    return "其他日用往來"


CULINARY_SPEC = [
    # 酒類
    ("金華酒", "名酒"), ("竹葉青", "名酒"), ("南酒", "名酒"), ("麻姑酒", "名酒"),
    ("荷花酒", "名酒"), ("葡萄酒", "名酒"), ("木樨酒", "名酒"), ("茉莉酒", "名酒"),
    ("菊花酒", "名酒"), ("雄黃酒", "名酒"), ("屠蘇酒", "名酒"), ("老酒", "名酒"),
    ("燒酒", "名酒"), ("醇酒", "名酒"), ("村酒", "名酒"),
    # 茶飲
    ("木樨茶", "茶飲"), ("果仁茶", "茶飲"), ("蜜餞茶", "茶飲"), ("六安茶", "茶飲"),
    ("天池茶", "茶飲"), ("松蘿茶", "茶飲"), ("梅桂茶", "茶飲"), ("薑茶", "茶飲"),
    # 葷菜珍饈
    ("燒鴨", "葷饌"), ("燒豬", "葷饌"), ("豬頭", "葷饌"), ("螃蟹", "葷饌"),
    ("鰣魚", "葷饌"), ("鯽魚", "葷饌"), ("鯉魚", "葷饌"), ("鮑魚", "葷饌"),
    ("魚翅", "葷饌"), ("海參", "葷饌"), ("燕窩", "葷饌"), ("燒鵝", "葷饌"),
    ("燻雞", "葷饌"), ("羊肉", "葷饌"), ("牛肉", "葷饌"), ("蹄子", "葷饌"),
    ("火腿", "葷饌"), ("臘肉", "葷饌"), ("銀魚", "葷饌"), ("蛤蜊", "葷饌"),
    # 點心果品
    ("元宵", "點心果品"), ("粽子", "點心果品"), ("月餅", "點心果品"), ("玫瑰餅", "點心果品"),
    ("壽桃", "點心果品"), ("饅頭", "點心果品"), ("包子", "點心果品"), ("餛飩", "點心果品"),
    ("麵條", "點心果品"), ("炊餅", "點心果品"), ("核桃", "點心果品"), ("松子", "點心果品"),
    ("荔枝", "點心果品"), ("龍眼", "點心果品"), ("石榴", "點心果品"), ("西瓜", "點心果品"),
]

TUNES_SPEC = [
    ("山坡羊", "明代時調小令"), ("鎖南枝", "明代時調小令"), ("駐雲飛", "明代時調小令"),
    ("桂枝香", "南曲／小令"), ("羅江怨", "明代時調小令"), ("寄生草", "北曲小令"),
    ("落梅風", "北曲小令"), ("折桂令", "北曲小令"), ("江兒水", "南曲"),
    ("紅衲襖", "南曲"), ("黃鶯兒", "南曲"), ("步步嬌", "南曲"),
    ("玉交枝", "南曲"), ("孝順歌", "南曲"), ("清江引", "北曲小令"),
    ("耍孩兒", "北曲"), ("一江風", "南曲"), ("皂羅袍", "南曲"),
    ("懶畫眉", "南曲"), ("綿搭絮", "南曲"), ("梁州序", "南曲大套"),
    ("畫眉序", "南曲"), ("集賢賓", "南曲"), ("朝天子", "北曲小令"),
    ("水仙子", "北曲小令"), ("普天樂", "北曲"), ("新水令", "北曲套首"),
    ("玉芙蓉", "南曲"), ("錦堂月", "南曲"), ("傍妝臺", "南曲"),
    ("駐馬聽", "北曲"), ("沉醉東風", "北曲小令"), ("滿庭芳", "詞牌"),
    ("西江月", "詞牌"), ("臨江仙", "詞牌"), ("沁園春", "詞牌"),
    ("行香子", "詞牌"), ("鷓鴣天", "詞牌"), ("水調歌頭", "詞牌"),
    ("寶卷", "宗教宣卷"), ("海鹽", "戲曲聲腔"), ("弋陽", "戲曲聲腔"),
]

TOP_CAST = [
    ("西門慶", ["西門慶", "大官人"]),
    ("吳月娘", ["月娘", "吳月娘"]),
    ("潘金蓮", ["金蓮", "潘金蓮", "五娘"]),
    ("應伯爵", ["伯爵", "應伯爵"]),
    ("李瓶兒", ["瓶兒", "李瓶兒", "六娘"]),
    ("陳經濟", ["經濟", "敬濟", "陳經濟", "陳敬濟"]),
    ("玳安", ["玳安", "西門安"]),
    ("龐春梅", ["春梅", "龐春梅"]),
    ("孟玉樓", ["玉樓", "孟玉樓"]),
    ("李嬌兒", ["李嬌兒", "嬌兒"]),
    ("孫雪娥", ["雪娥", "孫雪娥"]),
    ("韓道國", ["韓道國", "韓夥計"]),
    ("王六兒", ["王六兒"]),
    ("李桂姐", ["桂姐", "李桂姐"]),
    ("來保", ["來保"]),
    ("來旺", ["來旺"]),
    ("宋惠蓮", ["惠蓮", "宋惠蓮"]),
    ("謝希大", ["希大", "謝希大"]),
    ("官哥", ["官哥"]),
    ("孝哥", ["孝哥"]),
    ("王婆", ["王婆"]),
    ("薛嫂", ["薛嫂"]),
    ("薛姑子", ["薛姑子"]),
    ("周秀", ["周守備", "周秀"]),
    ("蔡京", ["蔡京", "蔡太師"]),
    ("翟謙", ["翟謙", "翟管家"]),
    ("武松", ["武松", "武二"]),
    ("花子虛", ["子虛", "花子虛"]),
    ("鄭愛月", ["愛月", "鄭愛月"]),
    ("張二官", ["張二官"]),
]


def main():
    cihua_units = parse_units(TEXTS_DIR / "金瓶梅詞話_萬曆本.txt")[:100]
    cz_units = parse_units(TEXTS_DIR / "金瓶梅_崇禎本.txt")[:100]
    cmt_units = parse_units(TEXTS_DIR / "崇禎本評語輯錄.txt")[:100]

    # 1. 白銀帳簿挖掘
    silver_cat_counts = Counter()
    silver_cat_taels = defaultdict(float)
    silver_samples = []
    chapter_profiles = []

    # 2. 食貨與曲牌挖掘
    culinary_counts = Counter()
    culinary_chaps = defaultdict(list)
    tune_counts = Counter()
    tune_chaps = defaultdict(list)

    # 3. 人物每回登場矩陣與共現
    cast_patterns = {
        name: re.compile("|".join(sorted((re.escape(a) for a in aliases), key=len, reverse=True)))
        for name, aliases in TOP_CAST
    }
    cast_chaps = defaultdict(list)
    co_occ = Counter()

    banquet_re = re.compile(r"吃酒|飲酒|擺酒|酒席|置酒|設宴|唱曲|做戲|賞雪|看燈")

    for idx in range(100):
        ch = idx + 1
        c_text = "\n".join(cihua_units[idx]["lines"]) if idx < len(cihua_units) else ""
        z_text = "\n".join(cz_units[idx]["lines"]) if idx < len(cz_units) else ""
        cmt_lines = cmt_units[idx]["lines"] if idx < len(cmt_units) else []
        cmt_cnt = sum(1 for l in cmt_lines if re.match(r"^\d+\.\s*【", l))

        # 銀兩抽取
        ch_silver_cnt = 0
        ch_silver_taels = 0.0
        for m in SILVER_RE.finditer(c_text):
            val = parse_cn_num(m.group(1))
            if val is None:
                continue
            unit = m.group(2)
            taels = val if unit in ("兩", "两") else round(val * 0.1, 2)
            # 過濾極端異常誇張（如十萬兩以上偶爾為修辭）但保留合理萬兩級鹽引交易
            if taels > 100000:
                continue
            ch_silver_cnt += 1
            ch_silver_taels += taels
            start = max(0, m.start() - 36)
            end = min(len(c_text), m.end() + 36)
            ctx = c_text[start:end].replace("\n", " ")
            cat = classify_silver(ctx)
            silver_cat_counts[cat] += 1
            silver_cat_taels[cat] += taels
            if taels >= 10 or (ch <= 15 and taels >= 1):
                silver_samples.append({
                    "chapter": ch,
                    "taels": round(taels, 2),
                    "raw": m.group(0),
                    "category": cat,
                    "excerpt": ctx.strip(),
                })

        # 食貨與曲牌
        for item, _ in CULINARY_SPEC:
            n = c_text.count(item)
            if n > 0:
                culinary_counts[item] += n
                culinary_chaps[item].append(ch)
        for tune, _ in TUNES_SPEC:
            n = c_text.count(tune)
            if n > 0:
                tune_counts[tune] += n
                tune_chaps[tune].append(ch)

        # 人物本回活躍度與共現
        present = []
        for name, pat in cast_patterns.items():
            hits = len(pat.findall(c_text))
            if hits >= 2:
                present.append((name, hits))
                cast_chaps[name].append(ch)
        present_names = [x[0] for x in present]
        for i in range(len(present_names)):
            for j in range(i + 1, len(present_names)):
                a, b = sorted((present_names[i], present_names[j]))
                co_occ[(a, b)] += 1

        banquet_hits = len(banquet_re.findall(c_text))
        c_len = len(c_text)
        z_len = len(z_text)
        # 冷熱指數：綜合宴飲熱度、銀兩流動與核心人物活躍數（歸一化直觀分數）
        heat_score = round(banquet_hits * 1.8 + ch_silver_cnt * 1.2 + len(present_names) * 1.5, 1)

        chapter_profiles.append({
            "chapter": ch,
            "cihuaChars": c_len,
            "czChars": z_len,
            "deltaChars": c_len - z_len,
            "czComments": cmt_cnt,
            "silverMentions": ch_silver_cnt,
            "silverTaels": round(ch_silver_taels, 1),
            "banquetMentions": banquet_hits,
            "activeCast": len(present_names),
            "heatScore": heat_score,
        })

    # 精選代表性銀兩帳目（按類別覆蓋＋大額優先，取前 60 條）
    silver_samples.sort(key=lambda x: (-x["taels"], x["chapter"]))
    selected_samples = []
    per_cat = Counter()
    for s in silver_samples:
        if per_cat[s["category"]] < 10 and len(selected_samples) < 64:
            selected_samples.append(s)
            per_cat[s["category"]] += 1
    selected_samples.sort(key=lambda x: (x["chapter"], -x["taels"]))

    culinary_list = [
        {
            "name": name,
            "category": cat,
            "count": culinary_counts[name],
            "chapters": culinary_chaps[name][:15],
            "chapterCount": len(culinary_chaps[name]),
        }
        for name, cat in CULINARY_SPEC
        if culinary_counts[name] > 0
    ]
    culinary_list.sort(key=lambda x: -x["count"])

    tunes_list = [
        {
            "name": name,
            "category": cat,
            "count": tune_counts[name],
            "chapters": tune_chaps[name][:15],
            "chapterCount": len(tune_chaps[name]),
        }
        for name, cat in TUNES_SPEC
        if tune_counts[name] > 0
    ]
    tunes_list.sort(key=lambda x: -x["count"])

    cast_lifelines = [
        {
            "name": name,
            "firstChapter": min(cast_chaps[name]) if cast_chaps[name] else 0,
            "lastChapter": max(cast_chaps[name]) if cast_chaps[name] else 0,
            "activeChapters": len(cast_chaps[name]),
            "before80": sum(1 for c in cast_chaps[name] if c < 80),
            "after80": sum(1 for c in cast_chaps[name] if c >= 80),
        }
        for name, _ in TOP_CAST
        if cast_chaps[name]
    ]

    top_co_occ = [
        {"source": a, "target": b, "sharedChapters": w}
        for (a, b), w in co_occ.most_common(60)
    ]

    deep = {
        "summary": {
            "totalSilverMentions": sum(silver_cat_counts.values()),
            "totalSilverTaels": round(sum(silver_cat_taels.values()), 1),
            "totalCulinaryTypes": len(culinary_list),
            "totalCulinaryMentions": sum(x["count"] for x in culinary_list),
            "totalTuneTypes": len(tunes_list),
            "totalTuneMentions": sum(x["count"] for x in tunes_list),
            "totalChongzhenComments": sum(x["czComments"] for x in chapter_profiles),
            "avgHeatBefore80": round(sum(x["heatScore"] for x in chapter_profiles[:79]) / 79, 1),
            "avgHeatAfter80": round(sum(x["heatScore"] for x in chapter_profiles[79:]) / 21, 1),
        },
        "silverCategories": [
            {"category": k, "mentions": silver_cat_counts[k], "taels": round(silver_cat_taels[k], 1)}
            for k, _ in silver_cat_counts.most_common()
        ],
        "silverSamples": selected_samples,
        "culinary": culinary_list,
        "tunes": tunes_list,
        "chapterProfiles": chapter_profiles,
        "castLifelines": cast_lifelines,
        "coOccurrence": top_co_occ,
    }

    js = (
        "// 金瓶梅深度本體定量挖掘數據（由 tools/mine_deep_ontology.py 自動生成）\n"
        "// 數據源：萬曆詞話本 100回、崇禎繡像本 100回、崇禎原刻眉批旁批 2,608條\n"
        "const JPM_DEEP = " + json.dumps(deep, ensure_ascii=False, indent=2) + ";\n"
    )
    (DATA_DIR / "jpm-deep.js").write_text(js, encoding="utf-8")
    (ROOT / "tools" / "_deep_data.json").write_text(json.dumps(deep, ensure_ascii=False, indent=2), encoding="utf-8")

    s = deep["summary"]
    print(f"Silver ledger: {s['totalSilverMentions']} mentions, {s['totalSilverTaels']:,.1f} taels across 100 chaps")
    print(f"Culinary: {s['totalCulinaryTypes']} items ({s['totalCulinaryMentions']} mentions); Tunes: {s['totalTuneTypes']} items ({s['totalTuneMentions']} mentions)")
    print(f"Heat curve: Ch 1-79 avg={s['avgHeatBefore80']} vs Ch 80-100 avg={s['avgHeatAfter80']}")
    print(f"Chongzhen comments: {s['totalChongzhenComments']}; Co-occurrence pairs: {len(top_co_occ)}")


if __name__ == "__main__":
    main()
