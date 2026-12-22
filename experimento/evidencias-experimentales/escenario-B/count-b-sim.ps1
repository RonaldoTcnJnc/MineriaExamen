$root = (Resolve-Path (Join-Path $PSScriptRoot '..\..\..')).Path
$scenario = $PSScriptRoot
$executable = Join-Path $root 'Fissal.exe'
Set-Location $root
$sw = [Diagnostics.Stopwatch]::StartNew()
$countOutput = Join-Path $scenario 'nodo4-sim.cnt'
$logOutput = Join-Path $scenario 'nodo4-count-sim.log'
& $executable contar $countOutput (Join-Path $scenario 'a1.csv.p3') (Join-Path $scenario 'a2.csv.p3') (Join-Path $scenario 'a3.csv.p3') (Join-Path $scenario 'a4.csv.p3') +RTS -s *> $logOutput
$rc = $LASTEXITCODE
$sw.Stop()
[double]$sw.Elapsed.TotalSeconds | Set-Content (Join-Path $scenario 'nodo4-count-sim.elapsed.txt')
exit $rc
