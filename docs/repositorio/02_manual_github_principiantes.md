# Manual de Git y GitHub desde cero

Al terminar podrás clonar ALPHA-PDS, preparar el entorno y proponer un cambio de documentación sin afectar a `main`. No necesitas conocer Python para seguir el primer ejemplo.

## Qué significa cada palabra

| Concepto | Explicación práctica |
| --- | --- |
| Git | Programa que guarda versiones y permite comparar cambios en tu ordenador. |
| GitHub | Servicio que aloja el repositorio compartido y permite trabajar en equipo. |
| Repositorio | Carpeta del proyecto junto con el historial que gestiona Git. |
| Clonar | Descargar una copia local con el historial y un enlace al repositorio remoto. Ese enlace se llama normalmente `origin`. |
| Rama | Línea de trabajo independiente. Sirve para preparar cambios sin modificar todavía la versión integrada de `main`. |
| Commit | Conjunto de cambios guardado en el historial local con un mensaje que lo describe. Un commit no se sube por sí solo. |
| Push | Envío al remoto de los commits de tu rama. |
| Pull | Descarga de cambios del remoto e integración en tu rama local. |
| Pull Request (PR) | Propuesta en GitHub para integrar una rama en otra; permite leer el diff y consultar las comprobaciones. |
| Merge | Fusión de cambios de dos ramas. Cuando integras una PR, sus cambios pasan a la rama base elegida. |
| Conflicto | Git no sabe combinar dos cambios de forma automática, normalmente porque ambos afectan a la misma parte de un archivo. Hay que decidir cómo conservar su intención. |

## 1. Instalar y entrar en el repositorio privado

1. Instala [Git](https://git-scm.com/downloads), [Python 3.12](https://www.python.org/downloads/) y [VS Code](https://code.visualstudio.com/). [GitHub Desktop](https://desktop.github.com/) es opcional, disponible oficialmente en Windows y macOS. En Windows, el instalador de Python permite incorporar Python a `PATH`; también puedes utilizar el lanzador `py`.
2. Entra en GitHub con la cuenta cuyo nombre de usuario facilitaste a Manuel. Abre la invitación cuando llegue y elige **Accept invitation**. Puedes buscarla en las notificaciones de GitHub o en el correo asociado a tu cuenta.
3. Abre el repositorio ALPHA-PDS. Si utilizas Desktop, elige **File → Clone repository…**, selecciona el repositorio o pega su URL en la pestaña **URL**, y elige una ubicación local. Alternativa por terminal: copia **Code → HTTPS**, ejecuta `git clone <URL-HTTPS>` sustituyendo el marcador por la URL real y entra con `cd ALPHA-PDS`. Si Git solicita iniciar sesión, usa el flujo de navegador de Git Credential Manager; no pegues contraseñas ni tokens en la URL o en el chat.
4. Abre la carpeta **ALPHA-PDS** en VS Code con **Archivo → Abrir carpeta** o con `code .` si la orden está disponible. Debes ver el README y los directorios del proyecto.

## 2. Preparar Python y Codex

Ejecuta `.\scripts\preparar_entorno.ps1` en PowerShell o `bash scripts/preparar_entorno.sh` en Bash. Estos scripts crean `.venv`, un entorno aislado que no se sube a GitHub. Sigue la [guía del entorno](03_entorno_desarrollo.md) para seleccionar en VS Code el intérprete de `.venv` y comprobar que detecta Pytest.

Si utilizas Codex, abre la sesión en esa misma carpeta y empieza con una petición concreta:

> Lee las instrucciones del proyecto, el plan y el registro de requisitos. Comprueba el estado de Git y ayúdame a redactar una aclaración del manual, sin programar funcionalidades ni modificar archivos de otras tareas.

Revisa el diff y los resultados tú mismo. No envíes credenciales ni datos de pilotos. Consulta la [guía de Codex](06_guia_codex.md) si tienes dudas sobre los límites de la fase.

## 3. Hacer la primera contribución

1. Acordad un cambio pequeño, por ejemplo aclarar en esta guía dónde está **Python: Select Interpreter**. No crees una Issue duplicada. Actualiza `main` y crea `docs/aclarar-guia`.
2. Edita la guía. Revisa el diff: solo debe aparecer tu aclaración. Ejecuta las [comprobaciones](../../README.md#comprobaciones) y guarda el commit `docs: aclarar la selección de intérprete`.
3. Sube la rama. Abre una PR con destino `main`, describe qué has aclarado y qué comprobaste, y enlaza su Issue si existe. El [procedimiento de contribución](../../CONTRIBUTING.md) incluye ambos recorridos: terminal y Desktop.
4. Revisa los archivos y el resultado de las comprobaciones en GitHub. Resuelve conflictos si los hay; integra la PR con **Merge pull request** cuando esté lista. No necesitas la aprobación obligatoria de Manuel. Tras integrar, cambia a `main` y actualízala para recuperar tu cambio y el del resto.

## Errores habituales

| Síntoma | Qué revisar |
| --- | --- |
| `Repository not found` o página 404 | Confirma el nombre y la URL de ALPHA-PDS, la cuenta con la que has iniciado sesión y que aceptaste la invitación. |
| Git pregunta quién eres | En la copia local, configura `git config --local user.name "Tu nombre"` y `git config --local user.email "Tu dirección noreply de GitHub"`. Copia esa dirección desde **Settings → Emails**; no la compartas en capturas. |
| `python` no se reconoce | En Windows prueba `py -0p`. Instala Python si no aparece y reabre la terminal. Sigue la [guía del entorno](03_entorno_desarrollo.md) para elegir el intérprete. |
| `No module named pytest` o VS Code no detecta pruebas | Selecciona `.venv`, abre otra terminal y repite el script de preparación. |
| PowerShell no permite ejecutar el script | Consulta la [alternativa de Git Bash y el permiso temporal de proceso](03_entorno_desarrollo.md#windows-powershell) sin modificar la política global. |
| El push se rechaza o Git avisa de un conflicto | No fuerces el push. Comprueba la rama, incorpora los cambios según la [guía de conflictos](../../CONTRIBUTING.md#si-aparece-un-conflicto) y pide ayuda si no puedes distinguir las dos versiones. |
| No aparecen cambios que ya están en GitHub | Comprueba que estás en `main` y usa **Fetch origin → Pull origin**, o `git pull --ff-only` desde `main`. |

## Chuleta de un minuto

| Si voy a… | Hago… |
| --- | --- |
| Empezar una tarea | `git status` → `git switch main` → `git pull --ff-only` → `git switch -c nombre-de-mi-rama` |
| Guardar cambios | `git diff` → `git add <ruta>` → `git diff --cached` → `git commit -m "tipo: descripción"` |
| Compartir | `git push -u origin nombre-de-mi-rama` (primera vez); después `git push` |
| Integrar | Abro la PR hacia `main`, reviso diff y CI, y fusiono |
| Volver a empezar | `git switch main` → `git pull --ff-only` |
