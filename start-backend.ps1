$ErrorActionPreference = 'Stop'

$backendPath = Join-Path $PSScriptRoot 'backend'
$requirementsPath = Join-Path $backendPath 'requirements.txt'
$venvPython = Join-Path $backendPath '.venv\Scripts\python.exe'

$python = Get-Command python -ErrorAction SilentlyContinue
if (-not $python) {
    throw 'Python was not found. Install Python 3.12 or later and add it to PATH.'
}

if (-not (Test-Path $venvPython)) {
    & $python.Source -m venv (Join-Path $backendPath '.venv')
    if ($LASTEXITCODE -ne 0) {
        throw 'Failed to create the backend virtual environment.'
    }
}

& $venvPython -m pip install -r $requirementsPath
if ($LASTEXITCODE -ne 0) {
    throw 'Failed to install backend dependencies.'
}

Set-Location $backendPath
& $venvPython -m uvicorn src.main:app --host 0.0.0.0 --port 8090 --reload --log-level info
exit $LASTEXITCODE
