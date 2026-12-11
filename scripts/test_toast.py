"""Quick test — sends a Windows toast notification."""
import subprocess

ps = """
Add-Type -AssemblyName System.Windows.Forms
$n = New-Object System.Windows.Forms.NotifyIcon
$n.Icon = [System.Drawing.SystemIcons]::Information
$n.Visible = $true
$n.ShowBalloonTip(8000, 'MyAIAgent Test', 'Notifications are working.', [System.Windows.Forms.ToolTipIcon]::Info)
Start-Sleep -Seconds 10
$n.Dispose()
"""

subprocess.Popen(["powershell", "-WindowStyle", "Hidden", "-Command", ps])
print("Toast sent — check your system tray (bottom-right).")
