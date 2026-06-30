$ReportFolder = "reports"
$ArchiveFolder = "reports\archive"
$DateStamp = Get-Date -Format "yyyyMMdd_HHmmss"
$ZipFile = "$ArchiveFolder\reports_backup_$DateStamp.zip"

if (!(Test-Path $ArchiveFolder)) {
    New-Item -ItemType Directory -Path $ArchiveFolder
}

Compress-Archive -Path "$ReportFolder\*.csv", "$ReportFolder\*.json" -DestinationPath $ZipFile -Force

Write-Output "Reports archived successfully."
Write-Output "Archive created: $ZipFile"