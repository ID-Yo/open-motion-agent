$ErrorActionPreference = 'Stop'
Set-Location (Split-Path -Parent $PSScriptRoot)
& python scripts/install.py install @args
exit $LASTEXITCODE
