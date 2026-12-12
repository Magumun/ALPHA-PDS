# Integración continua

El flujo [Comprobaciones de ALPHA-PDS](../../.github/workflows/ci.yml) se activa con un push a `main` y con una Pull Request dirigida a `main`. Usa un ejecutor Ubuntu mantenido por GitHub y **Python 3.12** para detectar diferencias con las máquinas locales.

1. Obtiene el contenido del repositorio mediante `actions/checkout` v6 sin persistir credenciales en Git.
2. Prepara Python mediante `actions/setup-python` v6. La caché de pip se calcula a partir de `requirements-dev.txt`.
3. Instala solo las dependencias de desarrollo indicadas.
4. Ejecuta `python -m ruff check .`, `python -m ruff format --check .` y `python -m pytest`.

Se han fijado las acciones al commit correspondiente a la referencia oficial v6 comprobada. El flujo solo requiere lectura de contenidos (`contents: read`), no usa secretos ni escribe en el repositorio. Antes de actualizar una acción, verifica su procedencia y compatibilidad.

## Cómo leer una ejecución

Abre la pestaña **Actions** de GitHub o **Checks** en la PR. Entra en la ejecución y localiza el paso que falla. Repite el mismo comando en `.venv`, corrige la causa y sube la rama. No omitas los fallos ni los conviertas artificialmente en éxitos. La comprobación de infraestructura no da por verificado ningún RF.

El [registro de evidencias](07_evidencias.md) enlaza las ejecuciones observadas y distingue el estado remoto de las verificaciones locales.

La [primera ejecución real](https://github.com/Magumun/ALPHA-PDS/actions/runs/48997640988) se completó correctamente tras la subida inicial a `main`. El disparador de Pull Request está configurado; no se ha creado una PR de prueba solo para simular una contribución.
