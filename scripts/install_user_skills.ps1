$Root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$Dest = Join-Path $HOME ".agents\skills"
New-Item -ItemType Directory -Force $Dest | Out-Null
Copy-Item -Recurse -Force (Join-Path $Root "plugins\academic-paper-one-stop-plugin\skills\*") $Dest
Write-Host "已安装到 $Dest。请重启 Codex。"
