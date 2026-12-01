"""Ejecuta los cinco notebooks, valida los resultados y actualiza las figuras."""

from pathlib import Path
import sys

from jupyter_client import KernelManager
from nbclient import NotebookClient
import nbformat
import pandas as pd

from figuras import generar_figuras


ROOT = Path(__file__).resolve().parents[1]


def ejecutar_notebook(path):
    print(f"Ejecutando {path.name}", flush=True)
    manager = KernelManager(kernel_name="python3")
    manager.kernel_spec.argv[0] = sys.executable
    notebook = nbformat.read(path, as_version=4)
    NotebookClient(
        notebook,
        km=manager,
        timeout=180,
        resources={"metadata": {"path": str(path.parent)}},
    ).execute(cleanup_kc=True)


def main():
    notebooks = sorted((ROOT / "notebooks").glob("0[1-5]_*.ipynb"))
    if [path.name[:2] for path in notebooks] != ["01", "02", "03", "04", "05"]:
        raise SystemExit("Se necesita un notebook por etapa, del 01 al 05.")
    for path in notebooks:
        ejecutar_notebook(path)

    original = pd.read_json(ROOT / "data/raw/streaming_users_dirty.json")
    limpio = pd.read_csv(ROOT / "data/processed/streaming_users_processed.csv")
    if (
        len(original) != 8160
        or len(limpio) != 8000
        or list(limpio.columns) != list(original.columns)
        or limpio.isna().any().any()
        or limpio.duplicated().any()
        or limpio["user_id"].duplicated().any()
    ):
        raise SystemExit("El resultado no coincide con los controles de la base de referencia.")
    generar_figuras(ROOT, limpio)
    print("Validado: 8.000 usuarios, sin nulos, filas duplicadas ni IDs repetidos.")


if __name__ == "__main__":
    main()
