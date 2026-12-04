$ErrorActionPreference = "Stop"
$connections = Get-NetTCPConnection -LocalPort 8765 -State Listen -ErrorAction SilentlyContinue
if (-not $connections) { Write-Host "No process is listening on ETERNAL's local port 8765."; exit 0 }
$stopped = $false
foreach ($connection in $connections) {
    $proc = Get-CimInstance Win32_Process -Filter "ProcessId = $($connection.OwningProcess)" -ErrorAction SilentlyContinue
    if ($proc -and $proc.CommandLine -match "ETERNAL\\eternal\.py") {
        Stop-Process -Id $proc.ProcessId -Force
        Write-Host "Stopped Project ETERNAL process $($proc.ProcessId)."
        $stopped = $true
    } else {
        Write-Warning "Port 8765 is occupied by a process that does not match ETERNAL. It was not stopped."
    }
}
if (-not $stopped) { Write-Host "ETERNAL process was not identified; no process was stopped." }