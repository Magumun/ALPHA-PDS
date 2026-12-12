# Cómo contribuir a ALPHA-PDS

`main` contiene el trabajo integrado. Utiliza una rama temporal por tarea y una Pull Request hacia `main`. Los colaboradores con escritura pueden subir sus cambios e integrar sus propias Pull Requests sin aprobación obligatoria. Conviene pedir una segunda lectura si afecta a reglas, contratos o archivos que otra persona esté editando.

Antes de empezar, busca la Issue y coordina el alcance. Indica en ella qué archivos vas a tocar si coinciden con otro cambio; acordad quién modifica primero el archivo compartido o repartid la tarea por capas. No asignes a otras personas sin acordarlo.

## Ramas y commits

| Tipo | Rama de ejemplo | Commit de ejemplo |
| --- | --- | --- |
| Funcionalidad | `feature/rf-01-registrar-aeronave` | `feat: añadir registro de aeronaves` |
| Funcionalidad | `feature/rf-03-registrar-piloto` | `feat: añadir registro de pilotos` |
| Funcionalidad | `feature/rf-05-crear-mision` | `feat: preparar el alta de misiones` |
| Corrección | `fix/nombre-del-error` | `fix: corregir validación de disponibilidad` |
| Documentación | `docs/nombre-del-documento` | `docs: actualizar requisitos funcionales` |
| Pruebas | `test/nombre-de-la-prueba` | `test: añadir pruebas de dominio` |
| Infraestructura | `chore/configuracion-entorno` | `chore: configurar entorno de desarrollo` |
| Refactorización | Rama de la tarea correspondiente | `refactor: simplificar servicio de pilotos` |

Son ejemplos de nomenclatura, no trabajo iniciado. Utiliza un propósito por commit y un mensaje concreto en español.

## Por terminal

Ejemplo inicial: mejorar la guía sin modificar requisitos ni programar una funcionalidad.

1. Revisa que estás en la carpeta correcta y no tienes cambios sin guardar. Actualiza la base y crea una rama:

   ```text
   git status --short --branch
   git switch main
   git pull --ff-only
   git switch -c docs/aclarar-guia
   ```

2. Edita el archivo en VS Code, ejecuta las [comprobaciones](README.md#comprobaciones) y revisa qué ha cambiado:

   ```text
   git status --short
   git diff
   git add docs/repositorio/02_manual_github_principiantes.md
   git diff --cached
   git commit -m "docs: aclarar la guía de inicio"
   git push -u origin docs/aclarar-guia
   ```

   Usa `git add` con los archivos de tu tarea. `git diff` no muestra el contenido de archivos nuevos hasta que se preparan; revisa también `git diff --cached`.

3. En GitHub, abre **Pull requests → New pull request** (o **Compare & pull request**). Elige base `main` y la rama de tu tarea como comparación. Completa la plantilla y revisa **Files changed** y **Checks**. Añade el número de la Issue al cuerpo; escribe `Closes #<número>` solo si cierras todo su alcance.
4. Si el diff y las comprobaciones están bien y no hay conflictos, pulsa **Merge pull request → Confirm merge**. Después recupera el trabajo integrado:

   ```text
   git switch main
   git pull --ff-only
   ```

## Con GitHub Desktop

```mermaid
flowchart LR
    M["Current branch: main"] --> F["Fetch origin y Pull origin si aparece"]
    F --> B["Branch: New branch"]
    B --> C["Changes: revisar y hacer commit"]
    C --> P["Publish branch o Push origin"]
    P --> PR["Create Pull Request"]
    PR --> G["En GitHub: revisar, comprobar y fusionar"]
    G --> M
```

1. Abre ALPHA-PDS y elige `main` en **Current branch**. Pulsa **Fetch origin** y, si hay cambios, **Pull origin**.
2. Ve a **Branch → New branch**, crea `docs/aclarar-guia` a partir de `main` y abre el repositorio en VS Code.
3. En **Changes**, revisa el contenido de cada archivo y selecciona solo los cambios de la tarea. Escribe el resumen y pulsa **Commit to docs/aclarar-guia**.
4. Pulsa **Publish branch** la primera vez o **Push origin** si la rama ya está publicada. Abre **Create Pull Request** y termina la revisión y fusión en GitHub. Después vuelve a `main` y actualiza.

## Si aparece un conflicto

1. Conserva tus cambios en su rama. Si tienes modificaciones sin commit, revísalas y guarda un commit en esa misma rama antes de fusionar. Nunca descartes cambios para desbloquearte.
2. En la rama de tu tarea, incorpora la base remota:

   ```text
   git fetch origin
   git merge origin/main
   git status
   ```

   En GitHub Desktop, actualiza primero `main`, vuelve a tu rama y usa **Branch → Merge into current branch… → main**.
3. Abre los archivos marcados en el editor de combinación de VS Code. Entiende ambas versiones; si no está claro qué conservar, contacta con quien hizo el otro cambio. No aceptes toda una versión sin leerla. Comprueba que desaparecen los marcadores de conflicto.
4. Ejecuta las comprobaciones, prepara los archivos resueltos con `git add <ruta>` y finaliza el commit de fusión si Git lo solicita (o **Continue merge** en Desktop). Sube tu rama y comprueba la Pull Request. No uses `push --force` como procedimiento habitual.

Para una primera contribución paso a paso, consulta el [manual de GitHub](docs/repositorio/02_manual_github_principiantes.md).
