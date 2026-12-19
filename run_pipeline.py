"""Ejecuta los 4 notebooks en orden. Uso: python run_pipeline.py"""
import pathlib, nbformat
from nbclient import NotebookClient

carpeta = pathlib.Path(__file__).parent / "notebooks"
for nombre in ["01_extraccion", "02_limpieza_normalizacion", "03_modelado_almacenamiento", "04_kpis_exportacion_web"]:
    ruta = carpeta / f"{nombre}.ipynb"
    nb = nbformat.read(ruta, 4)
    NotebookClient(nb, timeout=600, kernel_name="python3", resources={"metadata": {"path": str(carpeta)}}).execute()
    nbformat.write(nb, ruta)
    print("OK", nombre)
print("Pipeline completo. Dashboard: python -m http.server 8000 -d docs")
