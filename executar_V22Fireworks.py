#!/usr/bin/env python3
"""V2.2Fireworks: intervalos historicos, adiamentos auditaveis e explicacoes factuais."""

import argparse
import datetime
import json
import os
from pathlib import Path
import subprocess
import sys
import hashlib

from V22Fireworks import settings as original
from V22Fireworks.controlado import PERIODS, VARIANT, write_json
from V22Fireworks.historical import POLICY_VERSION

ROOT = Path(__file__).resolve().parent
RUNNER = ROOT / "V22Fireworks" / "executar.py"
OUT = ROOT / "V22Fireworks" / "execucoes"


def turn_limit(value):
    number = int(value)
    if not 20 <= number <= 120:
        raise argparse.ArgumentTypeError("Escolha de 20 a 120 turnos.")
    return number


def new_run(model, count, thinking, etymons=None, max_turns=40, word_attempts=1):
    source = original.LOOP / "data/dataset/phonetics/dev.json"
    entries = json.loads(source.read_text(encoding="utf-8"))
    if etymons:
        requested = list(dict.fromkeys(etymons))
        selected = [e for name in requested for e in entries if e["etymon"] == name]
        if len(selected) != len(requested):
            raise ValueError("Um ou mais etimos nao foram encontrados no conjunto dev.")
    else:
        selected = entries[:count]
        if len(selected) != count:
            raise ValueError("Quantidade de palavras indisponivel.")
    label = f"{model.replace(':', '_')}_{VARIANT}_thinking_{thinking}"
    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    folder = OUT / f"{stamp}_{label}_{len(selected)}palavras"
    data = folder / "data/dataset/phonetics"
    data.mkdir(parents=True)
    extra = {"chat_template_kwargs": {"enable_thinking": thinking == "ligado"},
             "temperature": 0.6 if thinking == "ligado" else 0.7,
             "top_p": 0.95 if thinking == "ligado" else 0.8, "top_k": 20, "min_p": 0,
             "parallel_tool_calls": False, "max_tokens": 8192 if thinking == "ligado" else 2048,
             "context_length_exceeded_behavior": "error"}
    config = {"name": label, "variant": VARIANT, "provider": "fireworks", "model": original.MODELS[model],
              "base_url": original.BASE_URL, "max_turns": max_turns, "word_attempts": word_attempts,
              "http_retries": 6, "extra": extra, "periods_years": PERIODS, "convert_ipa": True}
    config["engine_provenance"] = {
        "engine": "V22Fireworks/src/rule_engine.py",
        "engine_sha256": hashlib.sha256((original.LOOP / "src/rule_engine.py").read_bytes()).hexdigest(),
        "rules_sha256": hashlib.sha256((original.LOOP / "src/tools/rules.csv").read_bytes()).hexdigest(),
        "controller_sha256": hashlib.sha256((original.LOOP / "controlado.py").read_bytes()).hexdigest(),
        "historical_policy_sha256": hashlib.sha256((original.LOOP / "historical.py").read_bytes()).hexdigest(),
    }
    config["historical_policy"] = POLICY_VERSION
    config["eligibility_policy"] = "copias integrais; intervalos e origem; adiamentos explicitos; sem consulta ao gabarito"
    config["comparison_note"] = "Motor, catalogo, amostragem e limite padrao preservados da V2.1; muda a politica temporal e a explicacao."
    write_json(folder / "config.json", config)
    write_json(data / "dev.json", selected)
    write_json(folder / "execucao.json", {"variant": VARIANT, "logical_model": model,
               "deployment": original.MODELS[model], "thinking_requested": thinking,
               "word_ids": [e["id"] for e in selected], "word_count": len(selected),
               "loop6_source_commit": original.SOURCE_COMMIT, "context_tokens": None})
    return folder


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--modelo", choices=tuple(original.MODELS))
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--palavras", type=int, choices=range(1, 9), default=8)
    selection.add_argument("--etimos", nargs="+")
    parser.add_argument("--thinking", choices=("ligado", "desligado"), default="ligado")
    parser.add_argument("--max-turnos", type=turn_limit, default=40, metavar="20..120")
    parser.add_argument("--tentativas-palavra", type=int, choices=(1, 2, 3), default=1)
    parser.add_argument("--preparar", action="store_true")
    args = parser.parse_args(argv)
    pixi = original.validate_environment()
    if not RUNNER.is_file():
        raise RuntimeError("Adaptador V2.2 ausente.")
    if args.preparar:
        subprocess.run([pixi, "install", "--locked", "--manifest-path", str(original.MANIFEST)],
                       cwd=original.LOOP, check=True)
        print("Ambiente preparado. Nenhuma chamada Fireworks realizada.")
        return
    if not os.environ.get("FIREWORKS_API_KEY", "").strip():
        raise RuntimeError("Defina FIREWORKS_API_KEY.")
    model = args.modelo or original.choose("Modelo: 1 - 8B / 2 - 14B: ", {"1": "qwen3:8b", "2": "qwen3:14b"})
    folder = new_run(model, args.palavras, args.thinking, args.etimos, args.max_turnos, args.tentativas_palavra)
    print(f"Variante: {VARIANT}\nResultados: {folder}", flush=True)
    env = os.environ.copy()
    env.update(PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    subprocess.run([pixi, "run", "--as-is", "--manifest-path", str(original.MANIFEST),
                    "python", "-u", str(RUNNER), str(folder)],
                   cwd=original.LOOP, env=env, check=True)
    print(f"Percurso concluido. Consulte status.json e os acertos em: {folder}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(130)
    except (RuntimeError, OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"Erro: {exc}", file=sys.stderr)
        sys.exit(1)
