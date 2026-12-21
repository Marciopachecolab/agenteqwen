"""Adaptador Fireworks: registra o provedor em memoria e isola dados e resultados."""

import json
from pathlib import Path
import sys


def main():
    project = Path(sys.argv[1]).resolve()
    folder = Path(sys.argv[2]).resolve()
    sys.path.insert(0, str(project))
    from src import run

    run.PROVIDERS["fireworks"] = {
        "name": "qwen-fireworks",
        "api_key_env": "FIREWORKS_API_KEY",
        "base_url": "https://api.fireworks.ai/inference/v1",
        "model": "accounts/marciopacheco-rz5eb4/deployments/qwen3-8b-h200",
        "stream": True,
        "sleep": 0,
        "extra": {},
    }
    run.ROOT = folder
    run.RUNS = folder / "runs"
    sys.argv = ["src.run", str(folder / "config.json"), "--split", "dev",
                "--repeats", "1", "--retry-errors"]
    run.main()
    from src import rule_choice

    config = json.loads((folder / "config.json").read_text(encoding="utf-8"))
    sys.argv = ["src.rule_choice", config["name"]]
    rule_choice.main()


if __name__ == "__main__":
    main()
