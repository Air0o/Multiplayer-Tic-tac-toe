$ErrorActionPreference = 'Stop'

$frontendPath = Join-Path $PSScriptRoot 'frontend'
$nodeModulesPath = Join-Path $frontendPath 'node_modules'

$npm = Get-Command npm -ErrorAction SilentlyContinue
if (-not $npm) {
    throw 'Node.js and npm were not found. Install Node.js 22 or later and add it to PATH.'
}

if (-not (Test-Path $nodeModulesPath)) {
    Set-Location $frontendPath
    & $npm.Source install
    if ($LASTEXITCODE -ne 0) {
        throw 'Failed to install frontend dependencies.'
    }
}

Set-Location $frontendPath
$env:VITE_API_PROXY_TARGET = 'http://localhost:8090'
& $npm.Source run dev
exit $LASTEXITCODE
