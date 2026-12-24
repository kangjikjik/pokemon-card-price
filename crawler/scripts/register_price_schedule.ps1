# 이 PC에 시세 크롤 예약을 등록한다. 4일마다 저녁 8시 (TRADE_CRAWL_CRITERIA.md §15).
# 그 시각에 PC가 꺼져 있었으면 다음에 켜고 로그인했을 때 시작한다.
# GitHub Actions는 번개장터가 접속을 거절해서 쓰지 않는다.

param(
    [string]$At = "20:00",
    [string]$TaskName = "PokemonCardPrice-DailyBatch"
)

$ErrorActionPreference = "Stop"
$Script = Join-Path $PSScriptRoot "run_daily_price_batch.ps1"
$Argument = '-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File "{0}"' -f $Script
$Action = New-ScheduledTaskAction -Execute "powershell.exe" -Argument $Argument
$Trigger = New-ScheduledTaskTrigger -Daily -DaysInterval 4 -At $At
$Settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries `
    -StartWhenAvailable -RunOnlyIfNetworkAvailable -MultipleInstances IgnoreNew `
    -ExecutionTimeLimit (New-TimeSpan -Hours 8)

Register-ScheduledTask -TaskName $TaskName -Action $Action -Trigger $Trigger `
    -Settings $Settings -Description "카도리 시세 크롤 - 4일마다" -Force | Out-Null

Write-Host "등록됨: $TaskName, 4일마다 $At"
Write-Host "끄기: Disable-ScheduledTask -TaskName $TaskName"
