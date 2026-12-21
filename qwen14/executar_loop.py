"""Executa o projeto original com dados e saidas externos a sua arvore."""

import json
from pathlib import Path
import sys

project = Path(sys.argv[1]).resolve()
folder = Path(sys.argv[2]).resolve()
sys.path.insert(0, str(project))
from src import run

run.ROOT = folder
run.RUNS = folder / "runs"
sys.argv = ["src.run", str(folder / "config.json"), "--split", "dev", "--repeats", "1", "--retry-errors"]
run.main()
from src import rule_choice
sys.argv = ["src.rule_choice", json.loads((folder / "config.json").read_text(encoding="utf-8"))["name"]]
rule_choice.main()
