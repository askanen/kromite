$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

$api = 'https://api.github.com/repos/askanen/kromite/releases/latest'
$app = Join-Path $PSScriptRoot 'chrome-win'
$old = Join-Path $PSScriptRoot 'chrome-win.old'
$work = Join-Path $PSScriptRoot 'update'
$versionFile = Join-Path $PSScriptRoot 'version.txt'

function Remove-Folder($path) {
    if (Test-Path -LiteralPath $path) { Remove-Item -LiteralPath $path -Recurse -Force }
}

try {
    if ((Test-Path -LiteralPath $old) -and -not (Test-Path -LiteralPath $app)) {
        Move-Item -LiteralPath $old -Destination $app
    }

    Write-Host 'Checking for a new version of Kromite...'
    $release = Invoke-RestMethod -UseBasicParsing -Uri $api
    $asset = $release.assets | Where-Object { $_.name -eq 'chrome-win.zip' }
    if (-not $asset) { throw 'The latest release has no Windows build yet. Try again later.' }
    if ($asset.digest -notmatch '^sha256:([0-9a-f]{64})$') { throw 'GitHub gives no SHA-256 for this build.' }
    $expected = $Matches[1]

    $installed = ''
    if ((Test-Path -LiteralPath $versionFile) -and (Test-Path -LiteralPath (Join-Path $app 'chrome.exe'))) {
        $installed = (Get-Content -LiteralPath $versionFile -Raw).Trim()
    }
    if ($installed -eq "$($release.tag_name) $expected") {
        Write-Host "Kromite is up to date ($($release.tag_name))."
        exit 0
    }

    $prefix = $app + '\'
    $running = Get-Process -Name chrome -ErrorAction SilentlyContinue |
        Where-Object { $_.Path -and $_.Path.StartsWith($prefix, [StringComparison]::OrdinalIgnoreCase) }
    if ($running) { throw 'Close Kromite, then run Update.bat again.' }

    Remove-Folder $work
    New-Item -ItemType Directory -Path $work | Out-Null
    $zip = Join-Path $work 'chrome-win.zip'
    Write-Host "Downloading $($release.tag_name) ($([math]::Round($asset.size / 1MB)) MB)..."
    (New-Object Net.WebClient).DownloadFile($asset.browser_download_url, $zip)

    Write-Host 'Checking the SHA-256...'
    if ((Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash -ne $expected) {
        throw 'The SHA-256 does not match. Nothing was installed.'
    }

    Write-Host 'Installing...'
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    [IO.Compression.ZipFile]::ExtractToDirectory($zip, $work)
    $new = Join-Path $work 'chrome-win'
    if (-not (Test-Path -LiteralPath (Join-Path $new 'chrome.exe'))) { throw 'chrome.exe is missing from the archive.' }

    Remove-Folder $old
    if (Test-Path -LiteralPath $app) { Move-Item -LiteralPath $app -Destination $old }
    try {
        Move-Item -LiteralPath $new -Destination $app
    } catch {
        if (Test-Path -LiteralPath $old) { Move-Item -LiteralPath $old -Destination $app }
        throw
    }
    Set-Content -LiteralPath $versionFile -Value "$($release.tag_name) $expected" -Encoding ascii
    Write-Host "Kromite $($release.tag_name) is installed."
} catch {
    Write-Host "Update failed: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
} finally {
    try { Remove-Folder $work; if (Test-Path -LiteralPath $app) { Remove-Folder $old } } catch { }
}
