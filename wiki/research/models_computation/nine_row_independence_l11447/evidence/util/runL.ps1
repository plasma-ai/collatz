$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
[Environment]::CurrentDirectory = $PSScriptRoot
python -B tailsL.py | Tee-Object -FilePath tailsL.log
if($LASTEXITCODE -ne 0){ throw 'Tail checks failed' }
python -B clusterL.py | Tee-Object -FilePath clusterL.log
if($LASTEXITCODE -ne 0){ throw 'Cluster checks failed' }
Add-Type -CompilerOptions '/optimize' -TypeDefinition (Get-Content -Raw LiftCheck.cs)
Add-Type -CompilerOptions '/optimize' -TypeDefinition (Get-Content -Raw FiniteL.cs)
[LiftCheck]::Run()
[FiniteL]::Run($false)
python -B auditL.py | Tee-Object -FilePath auditL.log
if($LASTEXITCODE -ne 0){ throw 'Audit failed' }
