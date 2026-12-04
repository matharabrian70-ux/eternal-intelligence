$TaskName = "Project ETERNAL Personal Intelligence"
$task = Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue
if ($task) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
    Write-Host "Removed only the ETERNAL startup task."
} else {
    Write-Host "The ETERNAL startup task is not registered."
}