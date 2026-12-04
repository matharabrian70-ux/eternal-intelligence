# READ-ONLY INVENTORY. This script does not stop, disable, modify or delete anything.
$ErrorActionPreference = "Continue"
Write-Output "=== POSSIBLE AI / AUTOMATION PROCESSES ==="
Get-CimInstance Win32_Process | Where-Object {
    $_.Name -match "python|node|ollama|lmstudio|docker|wsl|powershell|cmd|java" -or
    $_.CommandLine -match "agent|autonomous|ollama|llama|kaggle|claude|copilot|ETERNAL"
} | Select-Object ProcessId, ParentProcessId, Name, ExecutablePath, CommandLine | Format-List

Write-Output "=== SCHEDULED TASKS WITH POSSIBLE AGENT / PYTHON / AUTOMATION ACTIONS ==="
Get-ScheduledTask | ForEach-Object {
    $task = $_
    $actions = ($task.Actions | ForEach-Object { "$($_.Execute) $($_.Arguments)" }) -join " | "
    if ($task.TaskName -match "agent|autonomous|ai|python|ollama|kaggle|claude|copilot|ETERNAL" -or
        $actions -match "agent|autonomous|python|ollama|kaggle|claude|copilot|ETERNAL") {
        [pscustomobject]@{ TaskPath=$task.TaskPath; TaskName=$task.TaskName; State=$task.State; Actions=$actions }
    }
} | Format-List

Write-Output "=== STARTUP FOLDER ITEMS ==="
$startupPaths = @([Environment]::GetFolderPath("Startup"), "$env:ProgramData\Microsoft\Windows\Start Menu\Programs\StartUp")
foreach ($path in $startupPaths) {
    Write-Output "-- $path"
    if (Test-Path $path) { Get-ChildItem -Force $path | Select-Object FullName, Length, LastWriteTime | Format-Table -AutoSize }
}

Write-Output "=== RUN KEYS (NAMES AND COMMANDS ONLY) ==="
$runKeys = @("HKCU:\Software\Microsoft\Windows\CurrentVersion\Run",
             "HKLM:\Software\Microsoft\Windows\CurrentVersion\Run",
             "HKLM:\Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Run")
foreach ($key in $runKeys) {
    if (Test-Path $key) {
        Write-Output "-- $key"
        Get-ItemProperty $key | Select-Object * -ExcludeProperty PSPath, PSParentPath, PSChildName, PSDrive, PSProvider | Format-List
    }
}
Write-Output "=== END OF READ-ONLY INVENTORY ==="