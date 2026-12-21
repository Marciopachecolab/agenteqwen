"""Entrada do processo Pixi para a variante controlada."""

from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from fireworks.controlado import run_folder
    sys.exit(run_folder(Path(sys.argv[2]).resolve()))
