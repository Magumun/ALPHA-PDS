# Plan y resultados de pruebas

## Infraestructura

Las 12 pruebas de infraestructura con pytest comprueban paquetes, archivos fundamentales, configuración, YAML y secuencia RF-01 a RF-16. No acreditan comportamiento funcional.

## SIGEA: pruebas automatizadas

| Nivel | Archivos | Cobertura |
| --- | --- | --- |
| Dominio | `tests/test_aeronave.py`, `test_piloto.py`, `test_mision.py`, `test_incidencia.py` | Estados, especializaciones, invariantes y rechazo sin mutación parcial. |
| Persistencia | `tests/test_persistencia_memoria.py` | Altas, bajas, búsquedas, referencias y filtrado. |
| Aplicación | `tests/test_servicios_registros.py`, `test_servicio_misiones.py`, `test_servicio_incidencias.py` | Coordinación, permisos, asignaciones y disponibilidad. |
| Selectores | `tests/test_selectores_aplicacion.py` | Permisos, privacidad del ID y referencias. |

La [matriz de trazabilidad](../requisitos/matriz_trazabilidad.md) vincula los RF, casos de aceptación y pruebas existentes. Usar exclusivamente datos ficticios.

## Resultados comunicados por Codex

| Fase | Ejecutadas | Superadas | Fallidas |
| --- | --- | --- | --- |
| Dominio | 24 | 24 | 0 |
| Puertos | 28 | 28 | 0 |
| Persistencia | 34 | 34 | 0 |
| Servicios | 60 | 60 | 0 |
| GUI | 63 | 63 | 0 |
| Empaquetado | 63 | 63 | 0 |
| Integración fcd516d: SIGEA + infraestructura | 75 | 75 | 0 |

Los recuentos de fases son acumulados; en la fase de puertos se incluyen cuatro comprobaciones puntuales, no sumables como tests permanentes. Verificación manual de Codex: tres perfiles, teclado, conservación de registros; ejecutable abierto con doble clic, alta de aeronave, consulta como Piloto y bloqueo por incidencia. No se ha comprobado en Windows sin Python instalado.

## Repetición desde la raíz

```powershell
.\.venv\Scripts\python.exe -B -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe -m ruff format --check .
```

En integración se comunicaron 4 avisos de Ruff de orden de imports y 15 archivos susceptibles de reformateo. No declarar CI satisfactoria hasta observar la ejecución. Registrar cada comprobación con RF, commit, entorno, resultado y evidencia; no marcar Verificado por una mera implementación.
