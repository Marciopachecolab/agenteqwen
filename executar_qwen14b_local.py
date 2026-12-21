#!/usr/bin/env python3
"""Executa o Loop 6 localmente com modelo, contexto e quantidade interativos."""

import argparse
import datetime
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "qwen14"
LOOP = OUT / "projeto_093a6d8"
DEFAULT_URL = "http://127.0.0.1:11434"


def request(url, path, data=None, timeout=10):
    payload = None if data is None else json.dumps(data).encode("utf-8")
    req = urllib.request.Request(url + path, data=payload,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return json.load(response)


def unload_all(url):
    loaded = request(url, "/api/ps").get("models", [])
    for entry in loaded:
        name = entry.get("name") or entry.get("model")
        if not name:
            raise RuntimeError("O Ollama retornou um modelo carregado sem nome; nao foi descarregado.")
        print("Descarregando", name, flush=True)
        request(url, "/api/generate",
                {"model": name, "prompt": "", "keep_alive": 0, "stream": False}, timeout=120)
    remaining = request(url, "/api/ps").get("models", [])
    if remaining:
        raise RuntimeError("Ainda ha modelos carregados; interrompa outras chamadas ao Ollama e tente novamente.")
    print("Nenhum modelo carregado no servidor Ollama principal.")


def choose(prompt, valid):
    while True:
        value = input(prompt).strip()
        if value in valid:
            return valid[value]
        print("Opcao invalida. Tente novamente.")


def choose_options():
    print("\nModelo:\n  1 - qwen3:8b\n  2 - qwen3:14b")
    model = choose("Escolha 1 ou 2: ", {"1": "qwen3:8b", "2": "qwen3:14b"})
    print("\nContexto em tokens:\n  1 - 4096 (mais leve)\n  2 - 8192\n"
          "  3 - 16384 (mais memoria)\n  4 - 32768 (muito exigente)")
    context = choose("Escolha de 1 a 4: ", {"1": 4096, "2": 8192, "3": 16384, "4": 32768})
    count = choose("\nQuantas palavras analisar (1 a 8)? ", {str(i): i for i in range(1, 9)})
    return model, context, count


def available_port():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def start_server(ollama, context, logfile):
    port = available_port()
    url = f"http://127.0.0.1:{port}"
    env = os.environ.copy()
    env.update(OLLAMA_HOST=f"127.0.0.1:{port}", OLLAMA_CONTEXT_LENGTH=str(context),
               OLLAMA_NUM_PARALLEL="1", OLLAMA_KEEP_ALIVE="-1",
               OLLAMA_MAX_LOADED_MODELS="1", OLLAMA_NO_CLOUD="1")
    flags = getattr(subprocess, "CREATE_NO_WINDOW", 0) if os.name == "nt" else 0
    process = subprocess.Popen([ollama, "serve"], env=env, stdout=logfile,
                               stderr=subprocess.STDOUT, creationflags=flags)
    try:
        for _ in range(90):
            if process.poll() is not None:
                raise RuntimeError("O servidor Ollama isolado terminou ao iniciar. Consulte ollama.log.")
            try:
                request(url, "/api/version", timeout=1)
                return process, url
            except (OSError, ValueError):
                time.sleep(1)
        raise RuntimeError("O servidor Ollama isolado nao iniciou em 90 segundos. Consulte ollama.log.")
    except BaseException:
        process.terminate()
        process.wait(timeout=15)
        raise


def validate_environment():
    ollama = shutil.which("ollama")
    if not ollama:
        raise RuntimeError("Ollama nao encontrado no PATH.")
    if not shutil.which("pixi"):
        raise RuntimeError("Pixi nao encontrado no PATH.")
    required = [LOOP / "src/run.py", LOOP / "src/tools/derivation.py",
                LOOP / "configs/qwen8b_agent-period-apply-rebuilt.json",
                LOOP / "data/dataset/phonetics/dev.json", LOOP / "pixi.toml", LOOP / "pixi.lock"]
    missing_files = [str(p) for p in required if not p.is_file()]
    if missing_files:
        raise RuntimeError("Arquivos necessarios ausentes: " + ", ".join(missing_files))
    return ollama


def new_run(model, context, count):
    entries = json.loads((LOOP / "data/dataset/phonetics/dev.json").read_text(encoding="utf-8"))
    if len(entries) < count:
        raise RuntimeError(f"O conjunto de dados contem apenas {len(entries)} palavras.")
    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    run_dir = OUT / "execucoes" / f"{stamp}_{model.replace(':', '_')}_ctx{context}_{count}palavras"
    data_dir = run_dir / "data" / "dataset" / "phonetics"
    data_dir.mkdir(parents=True)
    (data_dir / "dev.json").write_text(json.dumps(entries[:count], ensure_ascii=False, indent=2), encoding="utf-8")
    config = json.loads((LOOP / "configs/qwen8b_agent-period-apply-rebuilt.json").read_text(encoding="utf-8"))
    config.update(name=f"{model.replace(':', '_')}_loop6", model=model)
    (run_dir / "config.json").write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding="utf-8")
    metadata = {"model": model, "context": context, "word_count": count,
                "word_ids": [e["id"] for e in entries[:count]],
                "loop6_source_commit": "093a6d832b1987acbd00f806c55bae75bdee62e1"}
    (run_dir / "execucao.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Palavras selecionadas:", ", ".join(e["etymon"] for e in entries[:count]))
    return run_dir


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preparar", action="store_true",
                        help="instala o ambiente fixado pelo Pixi e verifica Ollama sem iniciar uma analise")
    args = parser.parse_args()
    ollama = validate_environment()
    pixi = shutil.which("pixi")
    manifest = str(LOOP / "pixi.toml")
    if args.preparar:
        subprocess.run([pixi, "install", "--locked", "--manifest-path", manifest], cwd=LOOP, check=True)
        models = request(DEFAULT_URL, "/api/tags").get("models", [])
        names = {m.get("name") for m in models} | {m.get("model") for m in models}
        print("Projeto, ambiente Pixi e Ollama: OK.")
        for model in ("qwen3:8b", "qwen3:14b"):
            print(f"{model}: {'instalado' if model in names else 'nao instalado'}")
        print("Preparacao verificada. Nenhum modelo foi descarregado e nenhuma analise foi iniciada.")
        return
    try:
        unload_all(DEFAULT_URL)
        models = request(DEFAULT_URL, "/api/tags").get("models", [])
    except (OSError, ValueError) as exc:
        raise RuntimeError("Nao foi possivel acessar o Ollama principal em 127.0.0.1:11434.") from exc
    model, context, count = choose_options()
    installed = {m.get("name") for m in models} | {m.get("model") for m in models}
    if model not in installed:
        raise RuntimeError(f"Modelo {model} nao instalado. Execute: ollama pull {model}")
    run_dir = new_run(model, context, count)
    print(f"\nArquivos da execucao: {run_dir}", flush=True)
    process = None
    with (run_dir / "ollama.log").open("w", encoding="utf-8") as logfile:
        try:
            process, url = start_server(ollama, context, logfile)
            print(f"Carregando {model}, contexto {context}; isso pode demorar...", flush=True)
            request(url, "/api/generate",
                    {"model": model, "prompt": "", "stream": False, "keep_alive": -1,
                     "options": {"num_ctx": context}}, timeout=900)
            active = request(url, "/api/ps").get("models", [])
            actual = next((m.get("context_length") for m in active
                           if model in (m.get("name"), m.get("model"))), None)
            if actual != context:
                raise RuntimeError(f"Contexto solicitado {context}, contexto informado pelo Ollama {actual}; execucao cancelada.")
            print(f"Modelo carregado e contexto confirmado: {actual} tokens.", flush=True)
            env = os.environ.copy()
            env.update(KAGGLE_BASE_URL=url + "/v1", PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
            subprocess.run([pixi, "run", "--as-is", "--manifest-path", manifest,
                            "python", "-u", str(OUT / "executar_loop.py"), str(LOOP), str(run_dir)],
                           cwd=LOOP, env=env, check=True)
            print(f"\nResultados: {run_dir}", flush=True)
        finally:
            if process is not None:
                try:
                    unload_all(url)
                except (OSError, ValueError, RuntimeError) as exc:
                    print(f"Nao foi possivel descarregar o modelo: {exc}", file=sys.stderr)
                process.terminate()
                try:
                    process.wait(timeout=15)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"\nErro: {exc}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nExecucao interrompida.", file=sys.stderr)
        sys.exit(130)
