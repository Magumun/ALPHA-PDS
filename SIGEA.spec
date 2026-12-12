from pathlib import Path


raiz = Path(SPECPATH)
recursos_gui = raiz / "adaptadores" / "gui"

analisis = Analysis(
    [str(raiz / "main.py")],
    pathex=[str(raiz)],
    datas=[(str(recursos_gui / "estilos.qss"), "adaptadores/gui")],
)

paquete_python = PYZ(analisis.pure)

ejecutable = EXE(
    paquete_python,
    analisis.scripts,
    analisis.binaries,
    analisis.datas,
    name="SIGEA",
    console=False,
    icon=str(recursos_gui / "sigea.ico"),
    upx=False,
)
