# Cai MCP CapCut cho COM Design tren Windows:
#   VectCutAPI (ban da kiem tra) + com_ext (boc loi, chuan hoa video, kiem tra ban nhap)
#   + faster-whisper + capcut-cli. Sau do keo mcpb\capcut-vectcut.mcpb vao Claude Desktop.
# Chay: nhap dup CAI-DAT.cmd (cung thu muc), hoac
#   powershell -ExecutionPolicy Bypass -File .\install-capcut-mcp.ps1

$ErrorActionPreference = "Stop"
$Commit  = "32f5c801538cd92336254606385fb5ea3f5c1c97"
$Root    = Join-Path $env:USERPROFILE "Documents\ClaudeTools"
$AppDir  = Join-Path $Root "VectCutAPI"
$Here    = $PSScriptRoot
New-Item -ItemType Directory -Force -Path $Root, (Join-Path $Root "media") | Out-Null
Start-Transcript -Path (Join-Path $Root "install-log.txt") -Force | Out-Null
trap { Write-Host "LOI: $_" -ForegroundColor Red; Stop-Transcript | Out-Null; Read-Host "Nhan Enter de dong"; exit 1 }

function Step($m) { Write-Host "`n==> $m" -ForegroundColor Cyan }
function Has($c)  { [bool](Get-Command $c -ErrorAction SilentlyContinue) }
function Need($cmd, $id, $name) {
    if (Has $cmd) { return }
    Write-Host "Chua co $name. Dang cai bang winget..." -ForegroundColor Yellow
    winget install -e --id $id --source winget --accept-source-agreements --accept-package-agreements
    Write-Host "Da cai $name. Dong cua so nay va chay lai CAI-DAT.cmd." -ForegroundColor Yellow
    Stop-Transcript | Out-Null; Read-Host "Nhan Enter de dong"; exit 1
}

Step "Kiem tra Python, Node.js, FFmpeg"
$py = $null
if (Has "py") { try { & py -3 --version | Out-Null; $py = @("py", "-3") } catch {} }
if (-not $py -and (Has "python")) { $py = @("python") }
if (-not $py) { Need "python" "Python.Python.3.12" "Python 3.12" }
Need "npm" "OpenJS.NodeJS.LTS" "Node.js"
Need "ffmpeg" "Gyan.FFmpeg" "FFmpeg"

Step "Tai VectCutAPI (commit da kiem tra)"
if (Test-Path $AppDir) { Rename-Item $AppDir ("VectCutAPI.old-" + (Get-Date -Format yyyyMMddHHmmss)) }
$zip = Join-Path $env:TEMP "vectcut.zip"
Invoke-WebRequest "https://codeload.github.com/sun-guannan/VectCutAPI/zip/$Commit" -OutFile $zip
$tmp = Join-Path $env:TEMP "vectcut-unzip"
if (Test-Path $tmp) { Remove-Item $tmp -Recurse -Force }
Expand-Archive $zip -DestinationPath $tmp
Move-Item (Get-ChildItem $tmp -Directory | Select-Object -First 1).FullName $AppDir
Remove-Item $zip, $tmp -Recurse -Force
Copy-Item (Join-Path $AppDir "config.json.example") (Join-Path $AppDir "config.json") -Force

Step "Cai thu vien Python (venv rieng) + faster-whisper"
$pyArgs = @(); if ($py.Count -gt 1) { $pyArgs = $py[1..($py.Count - 1)] }
& $py[0] @pyArgs -m venv (Join-Path $AppDir ".venv")
$venvPy = Join-Path $AppDir ".venv\Scripts\python.exe"
& $venvPy -m pip install --upgrade pip
& $venvPy -m pip install -r (Join-Path $AppDir "requirements.txt") -r (Join-Path $AppDir "requirements-mcp.txt") faster-whisper

Step "Gan com_ext vao MCP server"
Copy-Item (Join-Path $Here "com_ext.py") $AppDir -Force
$srv = Join-Path $AppDir "mcp_server.py"
$code = [IO.File]::ReadAllText($srv)
if ($code -notmatch "import com_ext") {
    $hook = "# --- COM Design: tool bo sung (com_ext.py) ---`ntry:`n    import com_ext`n    com_ext.install(globals())`nexcept Exception as _e:`n    print(f`"[WARN] com_ext not loaded: {_e}`", file=sys.stderr)`n`nif __name__ == `"__main__`":"
    $code = $code.Replace("if __name__ == `"__main__`":", $hook)
    [IO.File]::WriteAllText($srv, $code, (New-Object Text.UTF8Encoding($false)))
}
Copy-Item (Join-Path $Here "transcribe_vi.py"), (Join-Path $Here "build_draft.py") $Root -Force

Step "Cai capcut-cli"
npm install -g capcut-cli@0.38.0

Step "Kiem tra MCP server"
$ErrorActionPreference = "Continue"
Push-Location $AppDir
$req = '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
$out = $req | & $venvPy mcp_server.py 2>$null | Select-Object -First 1
Pop-Location
try { $n = ($out | ConvertFrom-Json).result.tools.Count; Write-Host "MCP co $n tool (can 14)." -ForegroundColor Green }
catch { Write-Host "Khong doc duoc danh sach tool: $out" -ForegroundColor Red }

$mcpb = Join-Path (Split-Path $Here -Parent) "mcpb\capcut-vectcut.mcpb"
Copy-Item $mcpb $Root -Force
Write-Host "`nXONG. Buoc cuoi: mo Claude Desktop > Settings > Desktop app > Extensions," -ForegroundColor Green
Write-Host "keo file $Root\capcut-vectcut.mcpb vao dong 'Drag .MCPB or .DXT files here' roi bam Install." -ForegroundColor Green
Stop-Transcript | Out-Null
Read-Host "Nhan Enter de dong"
