# Entorno de desarrollo reproducible

Python **3.12** es la versión de referencia de Ruff y GitHub Actions. Los scripts también permiten una versión posterior de Python 3 con aviso, pero esa ejecución no sustituye la comprobación en 3.12. La preparación es local a la copia: no configura Git o VS Code de forma global.

| Elemento | Decisión y motivo |
| --- | --- |
| `.venv` | Aísla las herramientas de cada copia y evita instalar paquetes globalmente. No se versiona ni se copia entre máquinas. |
| [requirements-dev.txt](../../requirements-dev.txt) | Fija las dependencias directas de desarrollo para obtener versiones coherentes en local y en CI. Pytest ejecuta las pruebas; Ruff analiza y formatea; PyYAML valida los YAML usados por GitHub. No hay dependencias de ejecución de la aplicación. |
| [pyproject.toml](../../pyproject.toml) | Centraliza las opciones de Pytest y Ruff. |
| [.editorconfig](../../.editorconfig) y [.gitattributes](../../.gitattributes) | Mantienen UTF-8, finales LF y convenciones coherentes entre Windows, macOS y Linux. |
| [.vscode](../../.vscode/) | Recomienda extensiones y configura las pruebas y el formato sin imponer instalaciones ni rutas personales. |

## Windows (PowerShell)

```powershell
py -0p
python --version
.\scripts\preparar_entorno.ps1
.\.venv\Scripts\python.exe --version
```

El script intenta usar Python 3.12 a través de `py` antes de recurrir al Python disponible. Si tienes un intérprete en otra ubicación, usa `.\scripts\preparar_entorno.ps1 -Python "ruta-al-python.exe"` en tu máquina. No guardes esa ruta en Git.

Si la política local bloquea scripts, usa **Git Bash** con el comando del siguiente apartado. Si tu equipo permite scripts locales y quieres limitar el cambio a esa ventana de PowerShell, usa `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned` y vuelve a ejecutar el script. Si existe una política administrada, no intentes saltártela: usa la alternativa permitida.

## Linux, macOS y Git Bash

```bash
python3.12 --version
bash scripts/preparar_entorno.sh
```

Si `python3.12` no está como comando, el script comprueba otros intérpretes disponibles. Puedes definir `ALPHA_PDS_PYTHON` para indicar una ruta local. En algunas distribuciones de Linux, la creación del entorno requiere que esté instalado `python3-venv`.

## Selección del intérprete y comprobaciones

1. Abre la raíz de ALPHA-PDS en VS Code. Instala las extensiones recomendadas si las necesitas: [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python), [Pylance](https://marketplace.visualstudio.com/items?itemName=ms-python.vscode-pylance), [Ruff](https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff) y [GitHub Pull Requests](https://marketplace.visualstudio.com/items?itemName=GitHub.vscode-pull-request-github).
2. Abre la paleta, ejecuta **Python: Select Interpreter** y elige `.venv`. Si ya tenías otro intérprete seleccionado, cámbialo manualmente; la opción compartida es solo el valor inicial.
3. Abre una terminal nueva. Comprueba `python --version` y ejecuta los [tres comandos de verificación](../../README.md#comprobaciones). Si la terminal no se activa sola, usa `.\.venv\Scripts\python.exe` en Windows o `./.venv/bin/python` en Unix.

El script se puede repetir: conserva el entorno existente y `pip` reutiliza las dependencias directas que ya cumplen los requisitos. Si `.venv` está incompleto o procede de otro ordenador o versión de Python, renómbralo localmente (fuera de la raíz del proyecto) y ejecuta de nuevo el script con el intérprete correcto. Si la instalación falla por red o permisos, revisa el mensaje de `pip`; no la completes instalando los paquetes globalmente.
