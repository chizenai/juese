$WshShell = New-Object -ComObject WScript.Shell
$Desktop = [System.Environment]::GetFolderPath("Desktop")
$ScriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
$TargetPath = Join-Path $ScriptPath "启动MBTI测试.bat"
$ShortcutPath = Join-Path $Desktop "MBTI性格测试.lnk"

$Shortcut = $WshShell.CreateShortcut($ShortcutPath)
$Shortcut.TargetPath = $TargetPath
$Shortcut.WorkingDirectory = $ScriptPath
$Shortcut.Description = "MBTI性格测试 - 探索你的16种人格类型"
$Shortcut.Save()

Write-Host "✅ 桌面快捷方式已创建：$ShortcutPath"
Write-Host ""
Write-Host "现在你可以在桌面上找到 'MBTI性格测试' 快捷方式"
Write-Host "双击即可启动程序"
Write-Host ""
Read-Host "按回车键退出"
