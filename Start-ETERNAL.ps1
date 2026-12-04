$ErrorActionPreference = "Stop"
$AppRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$LogDir = Join-Path $AppRoot "logs"
New-Item -ItemType Directory -Path $LogDir -Force | Out-Null
try {
    $health = Invoke-RestMethod -Uri "http://127.0.0.1:8765/api/health" -TimeoutSec 2
    if ($health.ok) { Write-Host "Project ETERNAL is already running."; exit 0 }
} catch {}
$python = Get-Command py -ErrorAction SilentlyContinue
$pythonArgs = @("-3", "-u", (Join-Path $AppRoot "eternal.py"))
if (-not $python) {
    $python = Get-Command python -ErrorAction SilentlyContinue
    $pythonArgs = @("-u", (Join-Path $AppRoot "eternal.py"))
}
if (-not $python) { throw "Python 3 was not found. Install Python 3.10+ and reopen PowerShell." }
$stdout = Join-Path $LogDir "engine.out.log"
$stderr = Join-Path $LogDir "engine.err.log"
Start-Process -FilePath $python.Source -ArgumentList $pythonArgs -WorkingDirectory $AppRoot -WindowStyle Hidden -RedirectStandardOutput $stdout -RedirectStandardError $stderr
Start-Sleep -Seconds 2
try {
    $health = Invoke-RestMethod -Uri "http://127.0.0.1:8765/api/health" -TimeoutSec 4
    if ($health.ok) { Write-Host "Project ETERNAL started: http://127.0.0.1:8765"; exit 0 }
} catch {
    Write-Host "The process launched but its health check did not pass. Inspect logs:"
    Write-Host $stdout
    Write-Host $stderr
    throw
}