"""Baixa e verifica a arvore integral do projeto fixada para o notebook."""

import hashlib
import io
import json
from pathlib import Path
import sys
import urllib.request
import zipfile

COMMIT = "093a6d832b1987acbd00f806c55bae75bdee62e1"
TARGET = Path(__file__).resolve().parent / "qwen14" / "projeto_093a6d8"
BASE = "https://github.com/sara-graca/agregation-agent"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "preparacao-notebook/1.0"})
    with urllib.request.urlopen(req, timeout=90) as response:
        return response.read()


def main():
    if TARGET.exists() and any(TARGET.iterdir()):
        raise RuntimeError(f"A pasta ja existe e nao sera substituida: {TARGET}")
    print("Consultando arquivos do commit", COMMIT, flush=True)
    tree = json.loads(get(f"https://api.github.com/repos/sara-graca/agregation-agent/git/trees/{COMMIT}?recursive=1"))
    if tree.get("truncated"):
        raise RuntimeError("A lista de arquivos retornada pelo GitHub esta incompleta.")
    expected = {x["path"]: x["sha"] for x in tree["tree"] if x["type"] == "blob"}
    print(f"Baixando {len(expected)} arquivos do projeto, inclusive resultados historicos...", flush=True)
    archive = zipfile.ZipFile(io.BytesIO(get(
        f"https://codeload.github.com/sara-graca/agregation-agent/zip/{COMMIT}")))
    prefix = f"agregation-agent-{COMMIT}/"
    contents = {}
    for item in archive.infolist():
        if item.is_dir():
            continue
        if not item.filename.startswith(prefix):
            raise RuntimeError("Arquivo inesperado no ZIP.")
        name = item.filename[len(prefix):]
        if not name or name.startswith("/") or ".." in Path(name).parts or name in contents:
            raise RuntimeError(f"Caminho invalido no ZIP: {name}")
        contents[name] = archive.read(item)
    if set(contents) != set(expected):
        raise RuntimeError(f"Lista de arquivos divergente: faltam {set(expected)-set(contents)}, "
                           f"sobram {set(contents)-set(expected)}")
    for name, content in contents.items():
        header = b"blob " + str(len(content)).encode("ascii") + b"\0"
        if hashlib.sha1(header + content).hexdigest() != expected[name]:
            raise RuntimeError(f"O conteudo nao corresponde ao commit: {name}")
    TARGET.mkdir(parents=True, exist_ok=True)
    for name, content in contents.items():
        dest = TARGET.joinpath(*name.split("/"))
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(content)
    print(f"Copia verificada: {TARGET}\nArquivos: {len(contents)}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError, zipfile.BadZipFile) as exc:
        print(f"Erro na preparacao: {exc}", file=sys.stderr)
        sys.exit(1)
