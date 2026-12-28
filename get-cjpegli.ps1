# Downloads cjpegli.exe from the official libjxl 0.11.2 release (about 52 MB) into tools\. Later libjxl releases do not include it.
$ErrorActionPreference = 'Stop'; $ProgressPreference = 'SilentlyContinue'
[Net.ServicePointManager]::SecurityProtocol = 'Tls12'
$zip = Join-Path $env:TEMP 'jxl-x64-windows-static-0.11.2.zip'
Invoke-WebRequest -UseBasicParsing 'https://github.com/libjxl/libjxl/releases/download/v0.11.2/jxl-x64-windows-static.zip' -OutFile $zip
if ((Get-FileHash $zip -Algorithm SHA256).Hash -ne '97dc815bdd99ba243d8502050357342cf649251a5df069f8c3daee6828cbe0ce') { Remove-Item $zip; throw 'The download is damaged. Try again.' }
$tools = Join-Path $PSScriptRoot 'tools'
New-Item -ItemType Directory -Force $tools | Out-Null
Add-Type -AssemblyName System.IO.Compression.FileSystem
$z = [IO.Compression.ZipFile]::OpenRead($zip)
try { $z.Entries | Where-Object { $_.Name -eq 'cjpegli.exe' -or $_.Name -like 'LICENSE.*' } | ForEach-Object { [IO.Compression.ZipFileExtensions]::ExtractToFile($_, (Join-Path $tools $_.Name), $true) } } finally { $z.Dispose() }
Remove-Item $zip
Get-ChildItem $tools | Select-Object Name, Length
