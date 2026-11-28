# 下載維基共享資源《皐鶴堂批評第一奇書金瓶梅》（早稻田大學藏張竹坡評本 20 冊）至 D:\src\books\金瓶梅_皐鶴堂第一奇書\
param(
    [int]$StartVol = 1,
    [int]$EndVol = 20
)
$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue"
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

$outDir = "D:\src\books\金瓶梅_皐鶴堂第一奇書"
New-Item -ItemType Directory -Force $outDir | Out-Null

$api = "https://commons.wikimedia.org/w/api.php"
$headers = @{ "User-Agent" = "JinPingMei-Ontology-Downloader/1.0 (https://yejinlei.github.io/The-Plum-in-the-Golden-Vase/)" }

function Invoke-ApiRetry([string]$uri, [int]$maxRetry = 5) {
    for ($a = 1; $a -le $maxRetry; $a++) {
        try {
            return Invoke-RestMethod -Uri $uri -Headers $headers -TimeoutSec 60
        } catch {
            Write-Host ("  API retry {0}/{1}: {2}" -f $a, $maxRetry, $_.Exception.Message)
            if ($a -eq $maxRetry) { throw }
            Start-Sleep -Seconds (2 * $a)
        }
    }
}

# 1. 查詢全部 WUL-he21 03765 檔案列表
$listUrl = "${api}?action=query&list=allpages&apnamespace=6&apprefix=$([uri]::EscapeDataString('WUL-he21 03765'))&aplimit=50&format=json&formatversion=2"
$allPages = (Invoke-ApiRetry $listUrl).query.allpages | ForEach-Object { $_.title }
Write-Host ("Discovered {0} files for WUL-he21 03765" -f $allPages.Count)

# 2. 獲取下載直鏈與檔案大小
$infoUrl = "${api}?action=query&prop=imageinfo&iiprop=url|size&titles=$([uri]::EscapeDataString(($allPages -join '|')))&format=json&formatversion=2"
$pages = (Invoke-ApiRetry $infoUrl).query.pages

$manifest = @()
foreach ($p in ($pages | Sort-Object title)) {
    if (-not $p.imageinfo) { continue }
    $ii = $p.imageinfo[0]
    $m = [regex]::Match($p.title, '(\d+)\.pdf$')
    $vol = if ($m.Success) { [int]$m.Groups[1].Value } else { 0 }
    $manifest += [PSCustomObject]@{
        vol   = $vol
        title = $p.title
        url   = $ii.url
        bytes = $ii.size
        mb    = [Math]::Round($ii.size / 1MB, 2)
        file  = ("{0:00}.pdf" -f $vol)
    }
}
$manifest = $manifest | Sort-Object vol
$manifestPath = Join-Path $outDir "manifest.json"
$manifest | ConvertTo-Json -Depth 4 | Set-Content -Encoding UTF8 $manifestPath
Write-Host ("Saved manifest: {0} volumes, total {1:N1} MB" -f $manifest.Count, (($manifest | Measure-Object -Property mb -Sum).Sum))

# 3. 逐冊下載（支援斷點跳過）
foreach ($item in $manifest) {
    if ($item.vol -lt $StartVol -or $item.vol -gt $EndVol) { continue }
    $dest = Join-Path $outDir $item.file
    if ((Test-Path $dest) -and ((Get-Item $dest).Length -eq $item.bytes)) {
        Write-Host ("  [skip] {0} ({1} MB)" -f $item.file, $item.mb)
        continue
    }
    Write-Host ("  [downloading] {0} ({1} MB) <- {2}" -f $item.file, $item.mb, $item.title)
    for ($a = 1; $a -le 4; $a++) {
        try {
            Invoke-WebRequest -Uri $item.url -OutFile $dest -Headers $headers -TimeoutSec 300
            if ((Get-Item $dest).Length -ge [Math]::Floor($item.bytes * 0.99)) {
                Write-Host ("  [ok] {0}" -f $item.file)
                break
            }
        } catch {
            Write-Host ("  [retry {0}/4] {1}: {2}" -f $a, $item.file, $_.Exception.Message)
            Start-Sleep -Seconds (3 * $a)
        }
    }
    Start-Sleep -Milliseconds 800
}
Write-Host "DOWNLOAD COMPLETE"
