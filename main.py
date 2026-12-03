"""Run both notebooks from top to bottom and save them with their outputs."""
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).parent
NOTEBOOKS = ["Q1_neural_spikes.ipynb", "Q2_laptop_analysis.ipynb"]


def run(path):
    notebook = nbformat.read(path, as_version=4)
    NotebookClient(notebook, timeout=600, resources={"metadata": {"path": ROOT}}).execute()
    nbformat.write(notebook, path)


def main():
    for name in NOTEBOOKS:
        print(f"running {name} ...")
        run(ROOT / name)
    print("done, figures are in figures/")


if __name__ == "__main__":
    main()
