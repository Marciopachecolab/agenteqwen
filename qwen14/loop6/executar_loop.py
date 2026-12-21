"""Executa o Loop 6 com dados e resultados de uma pasta isolada."""

from pathlib import Path
import sys

from src import run


def main():
    folder = Path(sys.argv[1]).resolve()
    run.ROOT = folder
    run.RUNS = folder / "runs"
    sys.argv = ["src.run", str(folder / "config.json"), "--split", "dev", "--repeats", "1", "--retry-errors"]
    run.main()
    from src import rule_choice
    sys.argv = ["src.rule_choice", __import__("json").loads((folder / "config.json").read_text(encoding="utf-8"))["name"]]
    rule_choice.main()


if __name__ == "__main__":
    main()
