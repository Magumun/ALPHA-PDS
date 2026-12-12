#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."

error() {
    printf 'Error: %s\n' "$1" >&2
    exit 1
}

interprete=.venv/bin/python
case "$OSTYPE" in
    msys*|cygwin*) interprete=.venv/Scripts/python.exe ;;
esac
comprobar_python='import sys; sys.exit(sys.version_info.major != 3 or sys.version_info.minor < 12)'

if [[ ! -e .venv ]]; then
    if [[ -n "${ALPHA_PDS_PYTHON:-}" ]]; then
        python_base=("$ALPHA_PDS_PYTHON")
    elif command -v python3.12 >/dev/null 2>&1; then
        python_base=(python3.12)
    elif command -v py >/dev/null 2>&1 && py -3.12 -c "$comprobar_python" >/dev/null 2>&1; then
        python_base=(py -3.12)
    elif python3 -c "$comprobar_python" >/dev/null 2>&1; then
        python_base=(python3)
    elif python -c "$comprobar_python" >/dev/null 2>&1; then
        python_base=(python)
    elif py -3 -c "$comprobar_python" >/dev/null 2>&1; then
        python_base=(py -3)
    else
        error 'No se encuentra Python 3.12 o posterior. Instala Python 3.12 o indica su ruta en ALPHA_PDS_PYTHON.'
    fi
    "${python_base[@]}" -c "$comprobar_python" ||
        error 'El Python seleccionado no es utilizable o es anterior a 3.12.'
    "${python_base[@]}" -m venv .venv ||
        error 'No se ha podido crear .venv. Revisa el error anterior; en algunas distribuciones hace falta python3-venv.'
fi

[[ -x "$interprete" ]] ||
    error 'La carpeta .venv no tiene un ejecutable de Python. Renómbrala y ejecuta de nuevo el script.'
"$interprete" -c "$comprobar_python" ||
    error 'El Python de .venv no es utilizable. Renombra la carpeta y ejecuta de nuevo el script.'

version=$("$interprete" -c 'import sys; print(sys.version.split()[0])')
if [[ "$version" != 3.12.* ]]; then
    printf 'Se recomienda Python 3.12. Este entorno usa Python %s.\n' "$version" >&2
fi
"$interprete" -m pip install --disable-pip-version-check -r requirements-dev.txt ||
    error 'No se han podido instalar las dependencias. Revisa la red y el error anterior.'
printf 'Entorno listo. Selecciona %s en VS Code.\n' "$interprete"
