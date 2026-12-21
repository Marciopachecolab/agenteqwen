"""Configuracao V2.2 independente; so o ambiente Pixi existente e compartilhado."""

from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
LOOP = ROOT / "V22Fireworks"
MANIFEST = ROOT / "qwen14/projeto_093a6d8/pixi.toml"
SOURCE_COMMIT = "093a6d832b1987acbd00f806c55bae75bdee62e1"
BASE_URL = "https://api.fireworks.ai/inference/v1"
MODELS = {
    "qwen3:8b": "accounts/marciopacheco-rz5eb4/deployments/qwen3-8b-h200",
    "qwen3:14b": "accounts/marciopacheco-rz5eb4/deployments/qwen3-14b",
}


def validate_environment():
    pixi = shutil.which("pixi")
    if not pixi:
        raise RuntimeError("Pixi nao encontrado no PATH.")
    paths = [MANIFEST, MANIFEST.with_name("pixi.lock"), LOOP / "executar.py",
             LOOP / "src/rule_engine.py", LOOP / "src/tools/rules.csv",
             LOOP / "data/dataset/phonetics/dev.json"]
    missing = [str(p) for p in paths if not p.is_file()]
    if missing:
        raise RuntimeError("Arquivos ausentes: " + ", ".join(missing))
    return pixi


def choose(prompt, values):
    while True:
        value = input(prompt).strip()
        if value in values:
            return values[value]
        print("Opcao invalida.")
