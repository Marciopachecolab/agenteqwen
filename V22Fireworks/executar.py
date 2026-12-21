"""Executa somente o motor e o controlador locais da V2.2Fireworks."""

from pathlib import Path
import sys

if __name__ == "__main__":
    project = Path(__file__).resolve().parent
    sys.path.insert(0, str(project))
    sys.path.insert(1, str(project.parent))
    from V22Fireworks.controlado import run_folder
    sys.exit(run_folder(Path(sys.argv[1]).resolve()))
