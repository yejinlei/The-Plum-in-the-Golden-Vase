# 批量下載中文維基文庫《金瓶梅》公版文本
# 1) 金瓶梅詞話（萬曆本，100回）
# 2) 金瓶梅（崇禎本，100回 + 序）
# 3) 續金瓶梅（清丁耀亢撰，64回）
$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue"
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

$root = Split-Path -Parent $PSScriptRoot
$outDir = Join-Path $root "texts"
if (-not (Test-Path $outDir)) { New-Item -ItemType Directory -Force $outDir | Out-Null }

$apiZh = "https://zh.wikisource.org/w/api.php"
$headers = @{ "User-Agent" = "JinPingMei-Ontology-Fetcher/1.0 (https://github.com/)" }

function Invoke-ApiRetry([string]$uri, [hashtable]$body = $null, [int]$maxRetry = 4) {
    for ($attempt = 1; $attempt -le $maxRetry; $attempt++) {
        try {
            if ($body) {
                return Invoke-RestMethod -Uri $uri -Method Post -Body $body -Headers $headers -TimeoutSec 90
            } else {
                return Invoke-RestMethod -Uri $uri -Headers $headers -TimeoutSec 60
            }
        } catch {
            Write-Host ("  retry {0}/{1}: {2}" -f $attempt, $maxRetry, $_.Exception.Message)
            if ($attempt -eq $maxRetry) { throw }
            Start-Sleep -Seconds (2 * $attempt)
        }
    }
}

function Get-WikiRaw([string[]]$titles) {
    $map = @{}
    $batchSize = 25
    for ($i = 0; $i -lt $titles.Count; $i += $batchSize) {
        $last = [Math]::Min($i + $batchSize - 1, $titles.Count - 1)
        $chunk = @($titles[$i..$last])
        $body = @{
            action        = "query"
            prop          = "revisions"
            rvprop        = "content"
            rvslots       = "main"
            format        = "json"
            formatversion = "2"
            redirects     = "1"
            titles        = ($chunk -join "|")
        }
        $r = Invoke-ApiRetry $apiZh $body
        $redirMap = @{}
        if ($r.query.redirects) {
            foreach ($rd in $r.query.redirects) { $redirMap[$rd.to] = $rd.from }
        }
        foreach ($p in $r.query.pages) {
            if ($p.revisions) {
                $content = $p.revisions[0].slots.main.content
                $map[$p.title] = $content
                if ($redirMap.ContainsKey($p.title)) {
                    $map[$redirMap[$p.title]] = $content
                }
            }
        }
        Write-Host ("  batch {0}-{1} ok, got {2}" -f ($i + 1), ($last + 1), $map.Count)
        Start-Sleep -Milliseconds 500
    }
    return $map
}

function Clean-WikiText([string]$c) {
    # 提取 header 中的 section 作為標題
    $sec = ""
    $m = [regex]::Match($c, '(?m)^\|\s*section\s*=\s*(.+?)\s*$')
    if ($m.Success) { $sec = $m.Groups[1].Value.Trim() }
    if (-not $sec) {
        $m2 = [regex]::Match($c, '\{\{Novel\|[^|]*\|([^|\r\n]*)\|')
        if ($m2.Success) { $sec = $m2.Groups[1].Value.Trim() }
    }

    # 去掉 header / Novel 模板
    $c = [regex]::Replace($c, '(?s)\{\{header\b.*?\n\}\}\s*', '')
    $c = [regex]::Replace($c, '(?s)\{\{Novel\|[^\r\n]*?\}\}\s*', '')

    # 處理常見標記：{{別|誤|正}} -> 正，{{*|注}} -> （注），{{小字|...}} -> 【...】
    $c = [regex]::Replace($c, '\{\{別\|[^|{}]*\|([^{}]*)\}\}', '$1')
    $c = [regex]::Replace($c, '\{\{\*\|([^{}]*)\}\}', '（$1）')
    $c = [regex]::Replace($c, '\{\{小字\|([^{}]*)\}\}', '【$1】')
    $c = [regex]::Replace($c, '\{\{雙行夾注\|([^{}]*)\}\}', '【$1】')
    $c = [regex]::Replace($c, '\{\{眉批\|([^{}]*)\}\}', '【眉批：$1】')
    $c = [regex]::Replace($c, '\{\{夾批\|([^{}]*)\}\}', '【夾批：$1】')

    # 去除其餘模板
    for ($k = 0; $k -lt 6; $k++) {
        $nc = [regex]::Replace($c, '\{\{[^{}]*\}\}', '')
        if ($nc -eq $c) { break }
        $c = $nc
    }

    # 去掉 HTML 標籤與註釋
    $c = [regex]::Replace($c, '(?s)<!--.*?-->', '')
    $c = [regex]::Replace($c, '(?is)<ref[^>]*>.*?</ref>', '')
    $c = [regex]::Replace($c, '(?i)<br\s*/?>|</br>', "`n")
    $c = [regex]::Replace($c, '(?i)</?onlyinclude>|</?noinclude>|</?includeonly>|</?poem>|</?center>|</?div[^>]*>|</?span[^>]*>|</?p[^>]*>|</?small>|</?big>|</?b>|</?i>', '')
    $c = [regex]::Replace($c, '\[\[Category:[^\]]*\]\]', '', 'IgnoreCase')
    $c = [regex]::Replace($c, '\[\[category:[^\]]*\]\]', '', 'IgnoreCase')
    $c = [regex]::Replace($c, '\[\[File:[^\]]*\]\]', '', 'IgnoreCase')
    $c = [regex]::Replace($c, '\[\[[^\|\]]*\|([^\]]*)\]\]', '$1')
    $c = [regex]::Replace($c, '\[\[([^\]]*)\]\]', '$1')
    $c = [System.Net.WebUtility]::HtmlDecode($c)
    $c = [regex]::Replace($c, "`r", "")
    $c = [regex]::Replace($c, "`n{3,}", "`n`n")
    return @{ section = $sec; text = $c.Trim() }
}

$utf8NoBom = New-Object System.Text.UTF8Encoding($false)

# ---------- 1. 金瓶梅詞話（萬曆本） ----------
Write-Host "=== 1. 金瓶梅詞話（萬曆本） ==="
$cihuaListUrl = "${apiZh}?action=query&list=allpages&apprefix=$([uri]::EscapeDataString('金瓶梅詞話（萬曆本）/'))&aplimit=200&format=json&formatversion=2"
$cihuaAll = (Invoke-ApiRetry $cihuaListUrl).query.allpages | ForEach-Object { $_.title }
Write-Host ("  discovered {0} subpages" -f $cihuaAll.Count)

$cihuaTitles = New-Object System.Collections.Generic.List[string]
for ($n = 1; $n -le 100; $n++) {
    $cihuaTitles.Add(("金瓶梅詞話（萬曆本）/{0:00}" -f $n))
}
$cihuaSpecial = @($cihuaAll | Where-Object { $_ -notmatch '/\d{2,3}$' })
$cihuaFetch = New-Object System.Collections.Generic.List[string]
foreach ($s in $cihuaSpecial) { $cihuaFetch.Add($s) }
foreach ($t in $cihuaTitles) { $cihuaFetch.Add($t) }

$rawCihua = Get-WikiRaw $cihuaFetch.ToArray()
$sbCihua = New-Object System.Text.StringBuilder
[void]$sbCihua.AppendLine("# 《新刻金瓶梅詞話》（明萬曆丁巳刊本）")
[void]$sbCihua.AppendLine("# 來源：中文維基文庫「金瓶梅詞話（萬曆本）」（https://zh.wikisource.org/wiki/金瓶梅詞話（萬曆本））")
[void]$sbCihua.AppendLine("# 說明：蘭陵笑笑生原著，現存最早百回刊本。公版文本（PD-old / CC BY-SA 4.0 轉錄）。")
[void]$sbCihua.AppendLine("")

$missCihua = 0
for ($n = 1; $n -le 100; $n++) {
    $t = "金瓶梅詞話（萬曆本）/{0:00}" -f $n
    if (-not $rawCihua.ContainsKey($t)) { $missCihua++; continue }
    $res = Clean-WikiText $rawCihua[$t]
    $heading = if ($res.section) { $res.section } else { "第${n}回" }
    [void]$sbCihua.AppendLine("=== $heading ===")
    [void]$sbCihua.AppendLine($res.text)
    [void]$sbCihua.AppendLine("")
}
$cihuaPath = Join-Path $outDir "金瓶梅詞話_萬曆本.txt"
[System.IO.File]::WriteAllText($cihuaPath, $sbCihua.ToString(), $utf8NoBom)
Write-Host ("  saved {0} (missing={1}, chars={2})" -f $cihuaPath, $missCihua, $sbCihua.Length)

# ---------- 2. 金瓶梅（崇禎本） ----------
Write-Host "=== 2. 金瓶梅（崇禎本） ==="
$czTitles = New-Object System.Collections.Generic.List[string]
$czTitles.Add("金瓶梅 (崇禎本)/序")
for ($n = 1; $n -le 100; $n++) {
    $czTitles.Add(("金瓶梅 (崇禎本)/第{0:00}回" -f $n))
}
$rawCz = Get-WikiRaw $czTitles.ToArray()

$sbCz = New-Object System.Text.StringBuilder
[void]$sbCz.AppendLine("# 《新刻繡像批評金瓶梅》（明崇禎刊本）")
[void]$sbCz.AppendLine("# 來源：中文維基文庫「金瓶梅 (崇禎本)」（https://zh.wikisource.org/wiki/金瓶梅_(崇禎本)）")
[void]$sbCz.AppendLine("# 說明：明末崇禎年間改定繡像評本系統，一百回，刪改詞話本開篇及部分詞曲。公版文本。")
[void]$sbCz.AppendLine("")

$missCz = 0
for ($n = 1; $n -le 100; $n++) {
    $t = "金瓶梅 (崇禎本)/第{0:00}回" -f $n
    if (-not $rawCz.ContainsKey($t)) { $missCz++; continue }
    $res = Clean-WikiText $rawCz[$t]
    $heading = if ($res.section) { $res.section } else { "第${n}回" }
    [void]$sbCz.AppendLine("=== $heading ===")
    [void]$sbCz.AppendLine($res.text)
    [void]$sbCz.AppendLine("")
}
$czPath = Join-Path $outDir "金瓶梅_崇禎本.txt"
[System.IO.File]::WriteAllText($czPath, $sbCz.ToString(), $utf8NoBom)
Write-Host ("  saved {0} (missing={1}, chars={2})" -f $czPath, $missCz, $sbCz.Length)

# ---------- 3. 序跋合輯 ----------
Write-Host "=== 3. 序跋合輯 ==="
$sbFront = New-Object System.Text.StringBuilder
[void]$sbFront.AppendLine("# 《金瓶梅》序跋輯錄")
[void]$sbFront.AppendLine("# 來源：中文維基文庫")
[void]$sbFront.AppendLine("")
foreach ($s in $cihuaSpecial) {
    if ($rawCihua.ContainsKey($s)) {
        $res = Clean-WikiText $rawCihua[$s]
        $h = if ($res.section) { $res.section } else { ($s -split '/')[-1] }
        [void]$sbFront.AppendLine("=== $h ===")
        [void]$sbFront.AppendLine($res.text)
        [void]$sbFront.AppendLine("")
    }
}
if ($rawCz.ContainsKey("金瓶梅 (崇禎本)/序")) {
    $res = Clean-WikiText $rawCz["金瓶梅 (崇禎本)/序"]
    [void]$sbFront.AppendLine("=== 東吳弄珠客《金瓶梅序》 ===")
    [void]$sbFront.AppendLine($res.text)
    [void]$sbFront.AppendLine("")
}
$frontPath = Join-Path $outDir "金瓶梅序跋.txt"
[System.IO.File]::WriteAllText($frontPath, $sbFront.ToString(), $utf8NoBom)
Write-Host ("  saved {0} (chars={1})" -f $frontPath, $sbFront.Length)

# ---------- 4. 續金瓶梅（清丁耀亢，64回） ----------
Write-Host "=== 4. 續金瓶梅（64回） ==="
$xuTitles = New-Object System.Collections.Generic.List[string]
for ($n = 1; $n -le 64; $n++) {
    $xuTitles.Add(("續金瓶梅/第{0:00}回" -f $n))
}
$rawXu = Get-WikiRaw $xuTitles.ToArray()
$sbXu = New-Object System.Text.StringBuilder
[void]$sbXu.AppendLine("# 《續金瓶梅》（清順治間丁耀亢撰，六十四回）")
[void]$sbXu.AppendLine("# 來源：中文維基文庫「續金瓶梅」（https://zh.wikisource.org/wiki/續金瓶梅）")
[void]$sbXu.AppendLine("# 說明：清初《金瓶梅》最早續書，演靖康之變後西門家因果報應。公版文本。")
[void]$sbXu.AppendLine("")
$missXu = 0
for ($n = 1; $n -le 64; $n++) {
    $t = "續金瓶梅/第{0:00}回" -f $n
    if (-not $rawXu.ContainsKey($t)) { $missXu++; continue }
    $res = Clean-WikiText $rawXu[$t]
    $heading = if ($res.section) { $res.section } else { "第${n}回" }
    [void]$sbXu.AppendLine("=== $heading ===")
    [void]$sbXu.AppendLine($res.text)
    [void]$sbXu.AppendLine("")
}
$xuPath = Join-Path $outDir "續金瓶梅.txt"
[System.IO.File]::WriteAllText($xuPath, $sbXu.ToString(), $utf8NoBom)
Write-Host ("  saved {0} (missing={1}, chars={2})" -f $xuPath, $missXu, $sbXu.Length)

Write-Host "ALL DONE"
