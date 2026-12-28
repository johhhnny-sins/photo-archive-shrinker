# Builds the ZIP for people without Python. Needs Python 3.11 or newer.
# Run: powershell -ExecutionPolicy Bypass -File build.ps1
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
if (-not (Test-Path tools\cjpegli.exe)) { & .\get-cjpegli.ps1 }
$py = '.venv\Scripts\python.exe'
if (-not (Test-Path $py)) { py -3 -m venv .venv }
& $py -m pip install -q --disable-pip-version-check pyinstaller==6.22.3 pillow
if ($LASTEXITCODE) { throw 'pip failed' }
& $py -B -W ignore tests\test_shrink.py
if ($LASTEXITCODE) { throw 'tests failed' }
& $py -m PyInstaller --noconfirm --clean --log-level WARN --onedir --console --name shrink --distpath build\dist --workpath build\work --specpath build --add-binary ..\tools\cjpegli.exe:. --exclude-module PIL shrink.py
if ($LASTEXITCODE) { throw 'PyInstaller failed' }
Copy-Item LICENSE, README.md, README.ro.md build\dist\shrink
New-Item -ItemType Directory -Force build\dist\shrink\licenses | Out-Null
Copy-Item tools\LICENSE.* build\dist\shrink\licenses
& $py -c "import shutil; shutil.make_archive('build/PhotoArchiveShrinker', 'zip', 'build/dist')"
Get-Item build\PhotoArchiveShrinker.zip | Select-Object Name, Length
