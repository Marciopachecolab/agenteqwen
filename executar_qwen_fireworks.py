#!/usr/bin/env python3
"""Executa o Loop6 na Fireworks, com resultados exclusivos em fireworks/execucoes."""

import argparse
import datetime
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
LOOP = ROOT / "qwen14" / "projeto_093a6d8"
OUT = ROOT / "fireworks" / "execucoes"
RUNNER = ROOT / "fireworks" / "executar_loop.py"
BASE_URL = "https://api.fireworks.ai/inference/v1"
MODELS = {
    "qwen3:8b": "accounts/marciopacheco-rz5eb4/deployments/qwen3-8b-h200",
    "qwen3:14b": "accounts/marciopacheco-rz5eb4/deployments/qwen3-14b",
}
SOURCE_COMMIT = "093a6d832b1987acbd00f806c55bae75bdee62e1"


def validate_environment():
    pixi = shutil.which("pixi")
    if not pixi:
        raise RuntimeError("Pixi nao encontrado no PATH.")
    required = [RUNNER, LOOP / "src/run.py", LOOP / "src/providers.py",
                LOOP / "src/tools/derivation.py", LOOP / "pixi.toml", LOOP / "pixi.lock",
                LOOP / "configs/qwen8b_agent-period-apply-rebuilt.json",
                LOOP / "data/dataset/phonetics/dev.json"]
    missing = [str(path) for path in required if not path.is_file()]
    if missing:
        raise RuntimeError("Arquivos necessarios ausentes: " + ", ".join(missing))
    return pixi


def choose(prompt, values):
    while True:
        value = input(prompt).strip()
        if value in values:
            return values[value]
        print("Opcao invalida. Tente novamente.")


def new_run(model, count, thinking):
    entries = json.loads((LOOP / "data/dataset/phonetics/dev.json").read_text(encoding="utf-8"))
    if not 1 <= count <= min(8, len(entries)):
        raise RuntimeError(f"Escolha entre 1 e {min(8, len(entries))} palavras.")
    config = json.loads((LOOP / "configs/qwen8b_agent-period-apply-rebuilt.json").read_text(encoding="utf-8"))
    enabled = thinking == "ligado"
    label = model.replace(":", "_") + "_fireworks_thinking_" + thinking
    config.update(name=label + "_loop6", provider="fireworks", model=MODELS[model],
                  sleep=0, turn_sleep=0,
                  extra={"chat_template_kwargs": {"enable_thinking": enabled}})
    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    folder = OUT / f"{stamp}_{label}_{count}palavras"
    data_dir = folder / "data" / "dataset" / "phonetics"
    data_dir.mkdir(parents=True)
    metadata = {"provider": "fireworks", "model": model, "deployment": MODELS[model],
                "base_url": BASE_URL, "thinking": enabled, "word_count": count,
                "word_ids": [entry["id"] for entry in entries[:count]],
                "loop6_source_commit": SOURCE_COMMIT,
                "context_tokens": None,
                "context_note": "Janela gerenciada pelo deployment; nao configurada pelo lancador."}
    for path, value in [(data_dir / "dev.json", entries[:count]),
                        (folder / "config.json", config), (folder / "execucao.json", metadata)]:
        path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Palavras selecionadas:", ", ".join(entry["etymon"] for entry in entries[:count]))
    return folder


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--modelo", choices=tuple(MODELS))
    parser.add_argument("--palavras", type=int, choices=range(1, 9))
    parser.add_argument("--thinking", choices=("ligado", "desligado"), default="desligado")
    parser.add_argument("--preparar", action="store_true",
                        help="instala o ambiente Pixi fixado, sem chamar a API")
    args = parser.parse_args(argv)
    pixi = validate_environment()
    manifest = str(LOOP / "pixi.toml")
    if args.preparar:
        subprocess.run([pixi, "install", "--locked", "--manifest-path", manifest],
                       cwd=LOOP, check=True)
        print("Ambiente preparado. Nenhuma chamada a Fireworks foi realizada.")
        return
    api_key = os.environ.get("FIREWORKS_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("Defina FIREWORKS_API_KEY no ambiente antes de executar.")
    model = args.modelo
    if model is None:
        print("\nModelo Fireworks:\n  1 - Qwen3 8B (H200)\n  2 - Qwen3 14B")
        model = choose("Escolha 1 ou 2: ", {"1": "qwen3:8b", "2": "qwen3:14b"})
    count = args.palavras
    if count is None:
        count = choose("Quantas palavras analisar (1 a 8)? ", {str(i): i for i in range(1, 9)})
    folder = new_run(model, count, args.thinking)
    print(f"Deployment: {MODELS[model]}\nThinking: {args.thinking}\nResultados: {folder}", flush=True)
    env = os.environ.copy()
    env.update(FIREWORKS_API_KEY=api_key, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    subprocess.run([pixi, "run", "--as-is", "--manifest-path", manifest,
                    "python", "-u", str(RUNNER), str(LOOP), str(folder)],
                   cwd=LOOP, env=env, check=True)
    print(f"\nExecucao concluida. Resultados: {folder}", flush=True)


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"\nErro: {exc}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nExecucao interrompida. Os arquivos ja gravados foram preservados.", file=sys.stderr)
        sys.exit(130)
