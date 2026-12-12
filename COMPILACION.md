# Compilar SIGEA para Windows

Ejecuta estos pasos desde la raíz de la copia local del repositorio compartido, en Windows x64 con Python 3.12 de 64 bits. La compilación de referencia utiliza Python 3.12.7.

## Preparar el entorno

Si todavía no tienes `.venv`, créalo con `py -3.12 -m venv .venv`. Instala las dependencias con el intérprete de ese entorno:

```powershell
& './.venv/Scripts/python.exe' -m pip install -r requirements-build.txt
& './.venv/Scripts/python.exe' -m pip check
```

`requirements.txt` fija PySide6 6.12.1 para ejecutar la aplicación desde el código fuente. `requirements-build.txt` lo incluye y fija PyInstaller 6.22.3, sus dependencias de compilación y las versiones de los componentes de PySide6 que admiten varias revisiones.

## Probar y generar el ejecutable

```powershell
& './.venv/Scripts/python.exe' -B -m unittest discover -s tests -v
$env:PYINSTALLER_CONFIG_DIR = Join-Path (Get-Location).Path '.venv/pyinstaller-cache'
& './.venv/Scripts/python.exe' -B -m PyInstaller --noconfirm --distpath dist --workpath .venv/pyinstaller-build SIGEA.spec
```

`SIGEA.spec` configura la compilación como archivo único para Windows, sin consola, con el icono multirresolución `adaptadores/gui/sigea.ico`. Empaqueta el QSS en la ubicación que usa `main.py` y los hooks de PyInstaller recogen las bibliotecas y los plugins de Qt que necesita la aplicación.

El archivo de entrega es `dist/SIGEA.exe`. Para comprobarlo, copia solo ese archivo a otra carpeta y ábrelo con doble clic. Verifica que aparezca la bienvenida con sus tres perfiles, que se apliquen los estilos y que los datos se conserven al cambiar de perfil. Repite la comprobación en un Windows x64 sin Python instalado antes de validar ese entorno de distribución.
