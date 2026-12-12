[CmdletBinding()]
param([string]$Python)

$ErrorActionPreference = 'Stop'
Push-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
try {
    $interprete = Join-Path (Get-Location) '.venv/Scripts/python.exe'
    if (-not (Test-Path -LiteralPath '.venv')) {
        $argumentos = @()
        if (-not $Python) {
            $lanzador = Get-Command py -ErrorAction SilentlyContinue
            if ($lanzador) {
                $versiones = & $lanzador.Source -0p
                if ($versiones -match '(?:^|\s)-(?:V:)?3\.12(?:-64)?(?=\s|$)') {
                    $Python = $lanzador.Source
                    $argumentos = @('-3.12')
                }
            }
            if (-not $Python) {
                $directo = Get-Command python -ErrorAction SilentlyContinue
                if ($directo) {
                    $Python = $directo.Source
                } elseif ($lanzador -and $versiones -match '(?:^|\s)-(?:V:)?3\.\d+') {
                    $Python = $lanzador.Source
                    $argumentos = @('-3')
                } else {
                    throw 'No se encuentra Python. Instala Python 3.12 o indica su ruta con -Python.'
                }
            }
        }
        & $Python @argumentos -c 'import sys; sys.exit(sys.version_info.major != 3 or sys.version_info.minor < 12)'
        if ($LASTEXITCODE -ne 0) { throw 'Hace falta Python 3.12 o posterior para crear .venv.' }
        & $Python @argumentos -m venv .venv
        if ($LASTEXITCODE -ne 0) { throw 'No se ha podido crear .venv. Revisa el error anterior.' }
    }

    if (-not (Test-Path -LiteralPath $interprete -PathType Leaf)) {
        throw 'La carpeta .venv no tiene un Python utilizable. Renombra la carpeta y vuelve a ejecutar el script.'
    }
    $version = & $interprete -c 'import sys; print(sys.version.split()[0]); sys.exit(sys.version_info.major != 3 or sys.version_info.minor < 12)'
    if ($LASTEXITCODE -ne 0) { throw 'El Python de .venv no sirve. Renombra la carpeta y vuelve a ejecutar el script.' }
    if ($version -notlike '3.12.*') { Write-Warning "Se recomienda Python 3.12. Este entorno usa Python $version." }

    & $interprete -m pip install --disable-pip-version-check -r requirements-dev.txt
    if ($LASTEXITCODE -ne 0) { throw 'No se han podido instalar las dependencias. Revisa la red y el error anterior.' }
    Write-Output 'Entorno listo. Selecciona .venv/Scripts/python.exe en VS Code.'
} finally {
    Pop-Location
}
