#!/usr/bin/env python3
"""
批量下載並整理《金瓶梅》擴充公版多版本語料：
1. 明崇禎原刻《新刻繡像批評金瓶梅》（含眉批、旁批）+ 獨立輯出《崇禎本眉批旁批輯錄》
   來源：GitHub aeo000000/JPM_Congzhen（html_ori/）
2. 漢籍リポジトリ（Kanseki Repository KR4k0216）明刊《金瓶梅》古籍無標點對勘本
   來源：GitHub bkkbooks/KR4k0216
3. 《隔簾花影》（清康熙間續書，48回＋序）
4. 《金瓶梅詞話》完整序跋（欣欣子序、廿公跋、四貪詞、東吳弄珠客序）
5. 《水滸傳》武松打虎殺嫂源頭五回（第23–27回）
6. 明清及民國金學史料（沈德符《萬曆野獲編·卷25》＋魯迅《中國小說史略·第十九篇》）
"""
import html
import json
import re
import shutil
import subprocess
import tempfile
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXTS_DIR = ROOT / "texts"
TEXTS_DIR.mkdir(parents=True, exist_ok=True)


def run_git_clone(url: str, dest: Path):
    subprocess.run(
        ["git", "clone", "--depth", "1", "--quiet", url, str(dest)],
        check=True,
    )


def build_chongzhen_commentary(tmp: Path):
    print("=== 1. Cloning aeo000000/JPM_Congzhen ===")
    repo = tmp / "JPM_Congzhen"
    run_git_clone("https://github.com/aeo000000/JPM_Congzhen.git", repo)
    html_dir = repo / "html_ori"
    files = sorted(html_dir.glob("part*.html"))
    print(f"  found {len(files)} html files")

    full_lines = [
        "# 《新刻繡像批評金瓶梅》（明崇禎原刻眉批旁批本）",
        "# 來源：GitHub aeo000000/JPM_Congzhen（原始底本據明崇禎繡像批評本整理）",
        "# 說明：保留明崇禎原刻眉批、旁批（以【眉批：…】【旁批：…】標記），共一百回。",
        "",
    ]
    cmt_lines = [
        "# 《新刻繡像批評金瓶梅》崇禎本眉批旁批輯錄",
        "# 來源：自明崇禎原刻批評本百回正文自動輯出（aeo000000/JPM_Congzhen）",
        "# 說明：逐回彙集明崇禎原刻本之眉批、旁批，供與萬曆詞話本、崇禎正文對讀檢索。",
        "",
    ]

    chap_no = 0
    total_cmts = 0

    for f in files:
        raw = f.read_text(encoding="utf-8", errors="ignore")
        m_title = re.search(r"<title>(.*?)</title>", raw, re.S | re.I)
        title = html.unescape(m_title.group(1)).strip() if m_title else f.stem
        # 僅收錄正文回（第...回 / 第...囘）
        if not re.match(r"^第[一二三四五六七八九十百零〇0-9]+[回囘]", title):
            continue
        chap_no += 1
        norm_title = title.replace("囘", "回")

        # 提取 body 中各段落
        m_body = re.search(r"<body[^>]*>(.*)</body>", raw, re.S | re.I)
        body = m_body.group(1) if m_body else raw
        paras = re.findall(r"<p[^>]*>(.*?)</p>", body, re.S | re.I)

        chap_cmts = []
        full_lines.append(f"=== {norm_title} ===")

        for p in paras:
            # 轉換 <span class="pz"><span class="ord">眉<span class="ords">批</span></span>...</span>
            def repl_pz(m):
                inner = m.group(1)
                kind = "批"
                mk = re.search(r'<span class="ord">(.*?)</span>', inner, re.S)
                if mk:
                    kind = re.sub(r"<[^>]+>", "", mk.group(1)).strip()
                    inner = inner[mk.end():]
                txt = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
                txt = re.sub(r"\s+", "", txt)
                if not txt:
                    return ""
                chap_cmts.append(f"【{kind}】{txt}")
                return f"【{kind}：{txt}】"

            p_conv = re.sub(r'<span class="pz">(.*?)</span>(?:\s*</span>)?', repl_pz, p, flags=re.S)
            p_conv = re.sub(r"<br\s*/?>", "\n", p_conv, flags=re.I)
            p_conv = html.unescape(re.sub(r"<[^>]+>", "", p_conv))
            for subline in p_conv.splitlines():
                s = subline.strip()
                if s:
                    full_lines.append(s)
        full_lines.append("")

        cmt_lines.append(f"=== {norm_title} ===")
        if chap_cmts:
            total_cmts += len(chap_cmts)
            for idx, c in enumerate(chap_cmts, 1):
                cmt_lines.append(f"{idx}. {c}")
        else:
            cmt_lines.append("（本回未輯得眉批或旁批。）")
        cmt_lines.append("")

    full_path = TEXTS_DIR / "金瓶梅_崇禎批評本.txt"
    cmt_path = TEXTS_DIR / "崇禎本評語輯錄.txt"
    full_path.write_text("\n".join(full_lines), encoding="utf-8")
    cmt_path.write_text("\n".join(cmt_lines), encoding="utf-8")
    print(f"  saved {full_path.name}: {chap_no} chaps, {full_path.stat().st_size:,} bytes")
    print(f"  saved {cmt_path.name}: {total_cmts} commentaries, {cmt_path.stat().st_size:,} bytes")


def build_kanseki_kr4k0216(tmp: Path):
    print("=== 2. Cloning bkkbooks/KR4k0216 (Kanseki Repository) ===")
    repo = tmp / "KR4k0216"
    run_git_clone("https://github.com/bkkbooks/KR4k0216.git", repo)
    yamls = sorted(repo.glob("KR4k0216_*.yaml"))
    print(f"  found {len(yamls)} yaml files")

    out = [
        "# 《金瓶梅》（漢籍リポジトリ Kanseki Repository KR4k0216 古籍原貌對勘本）",
        "# 來源：Kanseki Repository / GitHub bkkbooks/KR4k0216（CC BY-SA 4.0）",
        "# 說明：保留明刻無現代標點古籍原貌，便於與詞話本、崇禎本做字形與用字對勘。",
        "",
    ]
    count = 0
    for yf in yamls:
        raw = yf.read_text(encoding="utf-8", errors="ignore")
        # 提取 body: 下的 text: 內容
        m = re.search(r"(?m)^body:\s*\n\s+text:\s*(.+)$", raw)
        if not m:
            continue
        text = m.group(1).strip().strip("'\"")
        if not text:
            continue
        count += 1
        if count == 1:
            heading = "卷首・東吳弄珠客序"
        else:
            heading = f"第{count - 1}回（KR4k0216_{count:03d}）"
        out.append(f"=== {heading} ===")
        # 每 200 字分段以便瀏覽器閱讀
        for i in range(0, len(text), 240):
            out.append(text[i:i + 240])
        out.append("")

    kr_path = TEXTS_DIR / "金瓶梅_漢籍KR4k0216.txt"
    kr_path.write_text("\n".join(out), encoding="utf-8")
    print(f"  saved {kr_path.name}: {count} units, {kr_path.stat().st_size:,} bytes")


def fetch_wikisource_batch(titles):
    """透過 PowerShell Invoke-RestMethod 批量抓取中文維基文庫（沿用穩定 TLS 鏈路）"""
    ps_code = r"""
$ErrorActionPreference = "Stop"
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$api = "https://zh.wikisource.org/w/api.php"
$headers = @{ "User-Agent" = "JinPingMei-Ontology-Research/1.0 (https://yejinlei.github.io/The-Plum-in-the-Golden-Vase/)" }
$titles = Get-Content -Raw -Encoding UTF8 $args[0] | ConvertFrom-Json
$outMap = @{}
for ($i = 0; $i -lt $titles.Count; $i += 20) {
    $last = [Math]::Min($i + 19, $titles.Count - 1)
    $chunk = @($titles[$i..$last])
    $body = @{
        action = "query"; prop = "revisions"; rvprop = "content"; rvslots = "main"
        format = "json"; formatversion = "2"; redirects = "1"; titles = ($chunk -join "|")
    }
    $ok = $false
    for ($try = 1; $try -le 5; $try++) {
        try {
            $r = Invoke-RestMethod -Uri $api -Method Post -Body $body -Headers $headers -TimeoutSec 90
            $ok = $true; break
        } catch {
            Start-Sleep -Seconds (3 * $try)
        }
    }
    if (-not $ok) { continue }
    $redir = @{}
    if ($r.query.redirects) { foreach ($rd in $r.query.redirects) { $redir[$rd.to] = $rd.from } }
    foreach ($p in $r.query.pages) {
        if ($p.revisions) {
            $c = $p.revisions[0].slots.main.content
            $outMap[$p.title] = $c
            if ($redir.ContainsKey($p.title)) { $outMap[$redir[$p.title]] = $c }
        }
    }
    Start-Sleep -Milliseconds 900
}
$outMap | ConvertTo-Json -Depth 4 | Set-Content -Encoding UTF8 $args[1]
"""
    with tempfile.TemporaryDirectory() as td:
        td_p = Path(td)
        in_f = td_p / "titles.json"
        out_f = td_p / "out.json"
        ps_f = td_p / "fetch.ps1"
        in_f.write_text(json.dumps(titles, ensure_ascii=False), encoding="utf-8")
        ps_f.write_text(ps_code, encoding="utf-8")
        subprocess.run(
            ["pwsh", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ps_f), str(in_f), str(out_f)],
            check=True,
        )
        return json.loads(out_f.read_text(encoding="utf-8-sig"))


def clean_wiki(c: str):
    sec = ""
    m = re.search(r"(?m)^\|\s*section\s*=\s*(.+?)\s*$", c)
    if m:
        sec = m.group(1).strip()
    c = re.sub(r"(?s)\{\{header\b.*?\n\}\}\s*", "", c)
    c = re.sub(r"(?s)\{\{Novel\|[^\r\n]*?\}\}\s*", "", c)
    c = re.sub(r"\{\{別\|[^|{}]*\|([^{}]*)\}\}", r"\1", c)
    c = re.sub(r"\{\{\*\|([^{}]*)\}\}", r"（\1）", c)
    for _ in range(6):
        nc = re.sub(r"\{\{[^{}]*\}\}", "", c)
        if nc == c:
            break
        c = nc
    c = re.sub(r"(?s)<!--.*?-->", "", c)
    c = re.sub(r"(?is)<ref[^>]*>.*?</ref>", "", c)
    c = re.sub(r"(?i)<br\s*/?>|</br>", "\n", c)
    c = re.sub(r"(?i)</?(?:onlyinclude|noinclude|includeonly|poem|center|div|span|p|small|big|b|i|font)[^>]*>", "", c)
    c = re.sub(r"\[\[(?:Category|File):[^\]]*\]\]", "", c, flags=re.I)
    c = re.sub(r"\[\[[^\|\]]*\|([^\]]*)\]\]", r"\1", c)
    c = re.sub(r"\[\[([^\]]*)\]\]", r"\1", c)
    c = html.unescape(c).replace("\r", "")
    c = re.sub(r"\n{3,}", "\n\n", c).strip()
    return sec, c


def build_wikisource_extras():
    print("=== 3. Fetching Wikisource extras (隔簾花影, 序跋全輯, 水滸源頭五回, 明清金學史料) ===")
    titles = []
    # 隔簾花影 序 + 1..48
    titles.append("隔簾花影/序")
    for i in range(1, 49):
        titles.append(f"隔簾花影/第{i:02d}回")
    # 序跋全輯
    front_titles = [
        ("金瓶梅詞話/序", "欣欣子《金瓶梅詞話序》"),
        ("金瓶梅詞話/跋", "廿公《金瓶梅詞話跋》"),
        ("金瓶梅詞話/四貪詞", "萬曆詞話本卷首《四貪詞》"),
        ("金瓶梅 (崇禎本)/序", "東吳弄珠客《金瓶梅序》"),
    ]
    for t, _ in front_titles:
        titles.append(t)
    # 水滸傳 武松源頭五回
    shuihu_titles = [f"水滸傳/第{i:03d}回" for i in range(23, 28)]
    titles.extend(shuihu_titles)
    # 明清及民國金學史料
    hist_titles = [
        ("萬曆野獲編/卷25", "明・沈德符《萬曆野獲編・卷二十五》（著錄金瓶梅條）"),
        ("中國小說史略/第十九篇", "民國・魯迅《中國小說史略・第十九篇 明之人情小說》"),
    ]
    for t, _ in hist_titles:
        titles.append(t)

    raw_map = fetch_wikisource_batch(titles)
    print(f"  fetched {len(raw_map)} Wikisource pages")

    # (a) 隔簾花影
    gl = [
        "# 《隔簾花影》（清康熙間《金瓶梅》續書，四十八回）",
        "# 來源：中文維基文庫「隔簾花影」（https://zh.wikisource.org/wiki/隔簾花影）",
        "# 說明：清初四橋居士序，改寫丁耀亢《續金瓶梅》，演西門家後世因果。公版文本。",
        "",
    ]
    gl_units = 0
    for t in ["隔簾花影/序"] + [f"隔簾花影/第{i:02d}回" for i in range(1, 49)]:
        if t not in raw_map:
            continue
        sec, txt = clean_wiki(raw_map[t])
        heading = sec if sec else t.split("/")[-1]
        gl.append(f"=== {heading} ===")
        gl.append(txt)
        gl.append("")
        gl_units += 1
    gl_path = TEXTS_DIR / "隔簾花影.txt"
    gl_path.write_text("\n".join(gl), encoding="utf-8")
    print(f"  saved {gl_path.name}: {gl_units} units, {gl_path.stat().st_size:,} bytes")

    # (b) 序跋全輯
    fr = [
        "# 《金瓶梅》卷首序跋全輯（欣欣子序・廿公跋・四貪詞・東吳弄珠客序）",
        "# 來源：中文維基文庫",
        "",
    ]
    fr_units = 0
    for t, label in front_titles:
        if t not in raw_map:
            continue
        _, txt = clean_wiki(raw_map[t])
        if txt:
            fr.append(f"=== {label} ===")
            fr.append(txt)
            fr.append("")
            fr_units += 1
    fr_path = TEXTS_DIR / "金瓶梅序跋.txt"
    fr_path.write_text("\n".join(fr), encoding="utf-8")
    print(f"  saved {fr_path.name}: {fr_units} units, {fr_path.stat().st_size:,} bytes")

    # (c) 水滸傳武松源頭五回
    sh = [
        "# 《水滸傳》武松打虎殺嫂源頭五回（第23–27回）",
        "# 來源：中文維基文庫「水滸傳」（https://zh.wikisource.org/wiki/水滸傳）",
        "# 說明：《金瓶梅》直接脫胎於《水滸傳》武松、武大、潘金蓮、西門慶故事，特收錄源頭五回供源流對勘。",
        "",
    ]
    sh_units = 0
    for t in shuihu_titles:
        if t not in raw_map:
            continue
        sec, txt = clean_wiki(raw_map[t])
        heading = sec if sec else t.split("/")[-1]
        sh.append(f"=== {heading} ===")
        sh.append(txt)
        sh.append("")
        sh_units += 1
    sh_path = TEXTS_DIR / "水滸傳_武松源頭五回.txt"
    sh_path.write_text("\n".join(sh), encoding="utf-8")
    print(f"  saved {sh_path.name}: {sh_units} units, {sh_path.stat().st_size:,} bytes")

    # (d) 明清及民國金學史料
    hs = [
        "# 《金瓶梅》明清及民國原始文獻史料輯錄",
        "# 來源：中文維基文庫（PD-old 公版古籍與魯迅公版著作）",
        "",
    ]
    hs_units = 0
    for t, label in hist_titles:
        if t not in raw_map:
            continue
        _, txt = clean_wiki(raw_map[t])
        if txt:
            hs.append(f"=== {label} ===")
            hs.append(txt)
            hs.append("")
            hs_units += 1
    hs_path = TEXTS_DIR / "明清及民國金學史料.txt"
    hs_path.write_text("\n".join(hs), encoding="utf-8")
    print(f"  saved {hs_path.name}: {hs_units} units, {hs_path.stat().st_size:,} bytes")


def main():
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        build_chongzhen_commentary(tmp)
        build_kanseki_kr4k0216(tmp)
    build_wikisource_extras()
    print("ALL EXTRA EDITIONS DONE")


if __name__ == "__main__":
    main()
