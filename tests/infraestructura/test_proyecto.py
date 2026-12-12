import re
import tomllib
from importlib import import_module
from pathlib import Path

import pytest
import yaml

RAIZ = Path(__file__).resolve().parents[2]
PAQUETES = (
    "dominio",
    "aplicacion",
    "puertos",
    "adaptadores",
    "adaptadores.gui",
    "adaptadores.persistencia",
)


@pytest.mark.parametrize("paquete", PAQUETES)
def test_importa_el_paquete_del_proyecto(paquete):
    modulo = import_module(paquete)
    esperado = RAIZ.joinpath(*paquete.split("."), "__init__.py")
    assert Path(modulo.__file__).resolve() == esperado


def test_estructura_basica_y_documentos():
    rutas = (
        "AGENTS.md",
        "README.md",
        "PLAN.md",
        "FEATURES.md",
        "CONTRIBUTING.md",
        "CHANGELOG.md",
        "requirements-dev.txt",
        ".vscode/settings.json",
        ".vscode/extensions.json",
        ".editorconfig",
        ".gitattributes",
        ".gitignore",
        ".github/pull_request_template.md",
        "docs/diagramas/README.md",
        "docs/arquitectura/arquitectura_hexagonal.md",
        "docs/metodologia/metodologia.md",
        "docs/pruebas/plan_pruebas.md",
        "docs/entregas/checklist_hito2.md",
        "scripts/preparar_entorno.ps1",
        "scripts/preparar_entorno.sh",
    )
    ausentes = [ruta for ruta in rutas if not (RAIZ / ruta).is_file()]
    assert not ausentes, f"Faltan archivos de infraestructura: {ausentes}"
    assert all(
        (RAIZ / "tests" / capa).is_dir()
        for capa in ("dominio", "aplicacion", "adaptadores", "integracion", "infraestructura")
    )


def test_configuracion_de_python_coherente_con_ci():
    configuracion = tomllib.loads((RAIZ / "pyproject.toml").read_text(encoding="utf-8"))
    herramientas = configuracion["tool"]
    assert herramientas["ruff"]["target-version"] == "py312"
    assert herramientas["pytest"]["ini_options"]["testpaths"] == ["tests"]
    assert herramientas["pytest"]["ini_options"]["pythonpath"] == ["."]

    flujo = yaml.safe_load((RAIZ / ".github/workflows/ci.yml").read_text(encoding="utf-8"))
    assert flujo["on"] == {
        "push": {"branches": ["main"]},
        "pull_request": {"branches": ["main"]},
    }
    assert flujo["permissions"] == {"contents": "read"}
    pasos = flujo["jobs"]["comprobaciones"]["steps"]
    paso_python = next(
        paso for paso in pasos if paso.get("uses", "").startswith("actions/setup-python@")
    )
    assert paso_python["with"]["python-version"] == "3.12"
    assert [paso["run"] for paso in pasos if "run" in paso] == [
        "python -m pip install -r requirements-dev.txt",
        "python -m ruff check .",
        "python -m ruff format --check .",
        "python -m pytest",
    ]


@pytest.mark.parametrize(
    ("nombre", "etiqueta"),
    (
        ("funcionalidad", "funcionalidad"),
        ("incidencia", "error"),
        ("documentacion", "documentacion"),
    ),
)
def test_plantillas_de_issues(nombre, etiqueta):
    ruta = RAIZ / ".github/ISSUE_TEMPLATE" / f"{nombre}.yml"
    plantilla = yaml.safe_load(ruta.read_text(encoding="utf-8"))
    assert plantilla["name"] and plantilla["description"] and plantilla["title"]
    assert plantilla["labels"] == [etiqueta]
    campos = plantilla["body"]
    assert len({campo["id"] for campo in campos}) == len(campos)
    assert any(campo.get("validations", {}).get("required") for campo in campos)


def test_los_16_requisitos_constan_en_el_registro_y_en_la_matriz():
    esperados = [f"RF-{indice:02}" for indice in range(1, 17)]
    registro = (RAIZ / "FEATURES.md").read_text(encoding="utf-8")
    matriz = (RAIZ / "docs/requisitos/matriz_trazabilidad.md").read_text(encoding="utf-8")
    assert re.findall(r"^## (RF-\d+)\s*$", registro, flags=re.MULTILINE) == esperados
    assert re.findall(r"^\| \[(RF-\d+)]\(", matriz, flags=re.MULTILINE) == esperados
    filas = [fila for fila in matriz.splitlines() if fila.startswith("| [RF-")]
    assert all(len(fila.split("|")) == 12 for fila in filas)
    assert [re.search(r"CP-\d+", fila).group() for fila in filas] == [
        f"CP-{indice:02}" for indice in range(1, 17)
    ]
