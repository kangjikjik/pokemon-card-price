# KR/JP 확장팩+프로모+박스 시세 크롤 (마지막 크롤 다음날 ~ 어제)
# 이 PC의 Windows 예약 작업이 4일마다 실행한다 (TRADE_CRAWL_CRITERIA.md §15).
# 등록: register_price_schedule.ps1
# 번개장터가 접속을 거절하면 바로 멈춘다. 마지막 크롤일이 그대로라 다음 실행이 빠진 날을 채운다.

$ErrorActionPreference = "Stop"
$env:PYTHONIOENCODING = "utf-8"
$env:PYTHONUTF8 = "1"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
# 번개장터에 부담을 줄이려고 동시 요청을 기본값(16)보다 낮춘다.
$env:CRAWL_WORKERS = "6"

$Root = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
$Seeds = Join-Path $Root "crawler\seeds"
$Python = Join-Path $Root "crawler\.venv\Scripts\python.exe"
$LogDir = Join-Path $Seeds "_batch_logs"
New-Item -ItemType Directory -Force -Path $LogDir | Out-Null
$LogFile = Join-Path $LogDir ("daily_{0}.log" -f (Get-Date -Format "yyyy-MM-dd_HHmm"))

function Write-Log([string]$Text) {
    "[{0}] {1}" -f (Get-Date -Format "HH:mm:ss"), $Text | Out-File -FilePath $LogFile -Append -Encoding utf8
}

function Invoke-Step {
    param([string]$Title, [string[]]$Arguments)
    Write-Log "===== $Title ====="
    $previous = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    try {
        & $Python $Arguments 2>&1 | ForEach-Object { $_.ToString() } |
            Out-File -FilePath $LogFile -Append -Encoding utf8
        $code = $LASTEXITCODE
    } finally {
        $ErrorActionPreference = $previous
    }
    if ($code -ne 0) { throw "$Title 실패 (exit $code)" }
}

# 도는 동안 PC가 자동으로 절전에 들어가지 않게 한다. 스크립트가 끝나면 풀린다.
Add-Type -Namespace Cardory -Name Power -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint flags);'
[void][Cardory.Power]::SetThreadExecutionState([uint32]2147483649)

$exitCode = 0
Push-Location $Seeds
try {
    if (-not (Test-Path $Python)) { throw "Python을 찾을 수 없음: $Python" }

    $ErrorActionPreference = "Continue"
    $range = (& $Python (Join-Path $PSScriptRoot "catch_up_range.py") 2>> $LogFile | Select-Object -Last 1)
    $rangeCode = $LASTEXITCODE
    $ErrorActionPreference = "Stop"
    if ($rangeCode -ne 0) { throw "수집할 날짜 확인 실패 (exit $rangeCode)" }

    if ([string]::IsNullOrWhiteSpace($range)) {
        Write-Log "어제까지 이미 모았습니다. 할 일이 없습니다."
    } else {
        $from, $to = $range.Trim() -split " "
        $days = @("--catch-up-from", $from, "--catch-up-to", $to)
        Write-Log "수집 구간 $from ~ $to"

        Invoke-Step "180일 지난 거래 정리" @("purge_stale_trade_details.py", "--apply")
        Invoke-Step "호가를 거래완료로 전환" @("reconcile_listing_to_sold.py", "--apply")
        Invoke-Step "한국판 카드" (@("crawl_prices_batch.py", "--apply", "--daily", "--all") + $days)
        Invoke-Step "일본판 카드" (@("crawl_prices_batch_jp.py", "--apply", "--all") + $days)
        Invoke-Step "한국판 박스" (@("crawl_box_prices_batch.py", "--apply", "--all") + $days)
        Invoke-Step "일본판 박스" (@("crawl_box_prices_batch.py", "--apply", "--all", "--region", "JP") + $days)
        Invoke-Step "홈 순서와 마지막 크롤일" @("update_home_highlights.py", "--apply", "--crawl-day", $to)
        Write-Log "완료"
    }
} catch {
    $exitCode = 1
    Write-Log "실패: $_"
    # 화면에 알리고 10분 뒤 저절로 닫힌다.
    [void](New-Object -ComObject WScript.Shell).Popup("카도리 시세 크롤이 멈췄습니다.`n$_`n`n로그: $LogFile", 600, "카도리 자동크롤", 48)
} finally {
    Pop-Location
    [void][Cardory.Power]::SetThreadExecutionState([uint32]2147483648)
}
exit $exitCode
